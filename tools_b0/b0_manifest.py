"""Command wrapper for the B0 runs (package v5 section 12).  Records what was run and what it produced.

Usage:  python tools_b0/b0_manifest.py [--record b0_manifest_<UTC>.json] [--watch DIR ...] -- <command ...>
Records: the command, start/end time (UTC), wall time, exit code, Python version, platform, peak memory of the
child process where the platform reports it, and the SHA-256 of every file under each --watch folder after the run.
The wrapper never changes the exit code of the command.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import platform
import subprocess
import sys
import time


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def peak_mb(pid_handle):
    try:
        import resource                                            # POSIX
        return round(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024, 1)
    except ImportError:
        pass
    try:                                                           # Windows, standard library only
        import ctypes
        from ctypes import wintypes

        class PMC(ctypes.Structure):
            _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                        ("PeakWorkingSetSize", ctypes.c_size_t), ("WorkingSetSize", ctypes.c_size_t),
                        ("QuotaPeakPagedPoolUsage", ctypes.c_size_t), ("QuotaPagedPoolUsage", ctypes.c_size_t),
                        ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t), ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                        ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]
        c = PMC()
        c.cb = ctypes.sizeof(PMC)
        if ctypes.windll.psapi.GetProcessMemoryInfo(int(pid_handle), ctypes.byref(c), c.cb):
            return round(c.PeakWorkingSetSize / 2 ** 20, 1)
    except Exception:  # noqa: BLE001
        pass
    return None


def main():
    argv = sys.argv[1:]
    if "--" not in argv:
        print(__doc__)
        return 2
    i = argv.index("--")
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", default=None)
    ap.add_argument("--watch", action="append", default=[])
    a = ap.parse_args(argv[:i])
    cmd = argv[i + 1:]
    start = dt.datetime.now(dt.timezone.utc)
    t0 = time.time()
    p = subprocess.Popen(cmd)
    handle = getattr(p, "_handle", None)
    code = p.wait()
    mem = peak_mb(handle) if handle is not None else peak_mb(None)
    end = dt.datetime.now(dt.timezone.utc)
    outs = {}
    for d in a.watch:
        for r, _, fs in os.walk(d):
            for f in sorted(fs):
                q = os.path.join(r, f)
                outs[os.path.relpath(q, d).replace(os.sep, "/") if len(a.watch) == 1 else q] = sha(q)
    rec = {"command": cmd, "start_utc": start.isoformat(), "end_utc": end.isoformat(),
           "wall_seconds": round(time.time() - t0, 1), "exit_code": code, "python": sys.version,
           "platform": platform.platform(), "peak_memory_mb": mem, "outputs_sha256": outs}
    path = a.record or f"b0_manifest_{start.strftime('%Y-%m-%d_%H%M%S')}Z.json"
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1, sort_keys=True)
    print(f"[b0_manifest] exit {code}, {rec['wall_seconds']} s, peak {mem} MB; record {path}  sha256 {sha(path)}")
    return code


if __name__ == "__main__":
    sys.exit(main())

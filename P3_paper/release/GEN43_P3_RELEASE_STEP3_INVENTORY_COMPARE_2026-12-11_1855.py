"""Compare GEN43 Paper 3 step-3 inventory v1 with v2. Read-only, standard library only.
Usage: python GEN43_P3_RELEASE_STEP3_INVENTORY_COMPARE_2026-12-11_1855.py V1.txt V2.txt"""
import hashlib, sys

def load(path):
    rows = {}
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        sha, size, name = line.rstrip("\n").split("  ", 2)
        if name in rows:
            sys.exit(f"DUPLICATE NAME {name} in {path}")
        rows[name] = (sha, int(size))
    return rows

v1p, v2p = sys.argv[1], sys.argv[2]
for p in (v1p, v2p):
    print(f"file {p}: sha256 {hashlib.sha256(open(p, 'rb').read()).hexdigest()}")
v1, v2 = load(v1p), load(v2p)
changed = [n for n in v1 if n in v2 and v1[n] != v2[n]]
dropped = [n for n in v1 if n not in v2]
added = sorted(n for n in v2 if n not in v1)
print(f"v1 entries: {len(v1)}   v2 entries: {len(v2)}")
print(f"v1 entries carried into v2 unchanged (name, SHA-256, size): {len(v1) - len(changed) - len(dropped)}")
print(f"v1 entries changed: {len(changed)}   v1 entries dropped: {len(dropped)}")
for n in changed + dropped:
    print("  PROBLEM", n)
print(f"entries added in v2: {len(added)}")
for n in added:
    print("  added", v2[n][0], v2[n][1], n)
ok = not changed and not dropped and len(added) == 25 and all("PAPER3_" in n for n in added)
print("RESULT:", "PASS (v1 kept unchanged; exactly 25 entries added, all Paper 3 paper files)" if ok else "FAIL")
sys.exit(0 if ok else 1)

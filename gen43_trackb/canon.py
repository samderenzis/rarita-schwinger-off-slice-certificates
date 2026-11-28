"""Canonical serialization (M6). Deterministic JSON: sorted keys, LF, UTF-8, no floats.

Every value that reaches a certificate or verifier output must be str, int, bool, None,
list or dict. Fractions are written as "p/q" strings (or "p" when q == 1).
"""
import hashlib
import json
from fractions import Fraction


class CanonError(ValueError):
    pass


def frac_to_str(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def str_to_frac(s):
    if isinstance(s, bool):
        raise CanonError("bool is not a rational")
    if isinstance(s, int):
        return Fraction(s)
    if not isinstance(s, str):
        raise CanonError(f"rational must be a 'p/q' string or int, got {type(s).__name__}")
    return Fraction(s)


def _check(obj, path="$"):
    if isinstance(obj, float):
        raise CanonError(f"float not allowed at {path}")
    if isinstance(obj, dict):
        for k, v in obj.items():
            if not isinstance(k, str):
                raise CanonError(f"non-string key at {path}")
            _check(v, f"{path}.{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            _check(v, f"{path}[{i}]")
    elif obj is None or isinstance(obj, (str, int, bool)):
        return
    else:
        raise CanonError(f"unsupported type {type(obj).__name__} at {path}")


def dumps(obj):
    _check(obj)
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, indent=1, separators=(",", ": ")) + "\n"


def to_bytes(obj):
    return dumps(obj).encode("utf-8")


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def write(path, obj):
    """Write canonical JSON with LF line endings on every platform (binary mode)."""
    b = to_bytes(obj)
    with open(path, "wb") as f:
        f.write(b)
    return sha256_bytes(b)

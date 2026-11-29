"""In-memory registration of the B0 handlers with the UNCHANGED frozen verifier (package v5 section 2.2).

No file is modified.  The frozen verifier keeps a module-level dict HANDLERS and looks a handler up at call time
(verifier.py line 596), so adding entries to that dict in this process makes verify_one / verify_batch dispatch
B0 claim types.  Before registering, the verifier source is checked against its recorded SHA-256 and the four
B0 claim types are checked not to collide with existing keys.
"""
import hashlib
import inspect

from gen43_trackb.mv import verifier as V

VERIFIER_SHA256 = "d4829a7288b5236676e4d8976c633586897b3918ca155a41d978e8e352c9cf4a"
B0_CLAIM_TYPES = ("g5_explicit_chain", "g5_structure_b0", "g5_detS0_point", "g5_structure_piprime")

# set by run_b0 before verify_batch: {claim_id: certificate dict} of the whole batch (package v5 2.2, 9.E)
B0_CONTEXT = {"batch": None}


class RegistrationError(Exception):
    pass


def verifier_source_sha256():
    with open(inspect.getsourcefile(V), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def register(handlers=None):
    """Register the B0 handlers (default: gen43_trackb_b0.checker.HANDLERS_B0).  Idempotent."""
    if handlers is None:
        from .checker import HANDLERS_B0 as handlers
    got = verifier_source_sha256()
    if got != VERIFIER_SHA256:
        raise RegistrationError(f"frozen verifier.py hash mismatch: {got}")
    for name, fn in handlers.items():
        cur = V.HANDLERS.get(name)
        if cur is not None and cur is not fn:
            raise RegistrationError(f"claim type {name!r} already registered by another handler")
    for name in handlers:
        if not name.startswith("g5_"):
            raise RegistrationError("B0 claim types must start with g5_ (the verifier then requires QQI)")
    V.HANDLERS.update(handlers)
    return sorted(handlers)


def set_batch(certs):
    B0_CONTEXT["batch"] = {c.get("claim_id"): c for c in certs if isinstance(c, dict)}


def clear_batch():
    B0_CONTEXT["batch"] = None

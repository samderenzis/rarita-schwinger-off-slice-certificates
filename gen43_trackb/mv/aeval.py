"""AEVAL: exact computation at a real algebraic number by dynamic evaluation (§4A, §4C).

theta is given by a polynomial p in Q[x] and a rational isolating interval (a, b).
No irreducibility is assumed.  Elements are univariate polynomials in theta, reduced
mod the current polynomial p_cur.  Q[x]/(p_cur) is in general a product of fields,
NOT a field; every result is read through the evaluation map b(x) -> b(theta).

Splitting rule (Della Dora-Dicrescenzo-Duval "D5" dynamic evaluation): whenever
g = gcd(p_cur, b) is a proper factor, an exact Sturm count on (a, b) decides whether
theta is a root of g, and p_cur is replaced by g or by p_cur / g.
"""
from fractions import Fraction

from . import poly as P
from .interval import Iv, upoly_eval


class AEvalError(ValueError):
    pass


class AEval:
    MAX_BISECT = 20000

    def __init__(self, p, a, b):
        p = P.norm(p)
        if P.deg(p) < 1:
            raise AEvalError("defining polynomial must have degree >= 1")
        self.submitted = p
        sf = P.squarefree_part(p)
        a, b = Fraction(a), Fraction(b)
        if not a < b:
            raise AEvalError("isolating interval needs a < b")
        if P.ev(sf, a) == 0 or P.ev(sf, b) == 0:
            raise AEvalError("isolating interval endpoint is a root")
        n = P.count_roots_open(sf, a, b)
        if n != 1:
            raise AEvalError(f"interval does not isolate exactly one root (Sturm count {n})")
        self.p_cur = sf
        self.lo, self.hi = a, b
        self.rational = None  # set if theta is found to be an exact rational
        self.log = [{"event": "init", "squarefree_degree": P.deg(sf), "sturm_count": n,
                     "interval": [str(a), str(b)]}]

    # ---- core dynamic evaluation ----
    def _reduce(self, f):
        return P.rem(P.norm(f), self.p_cur)

    def _theta_is_root_of(self, g):
        """g divides p_cur (so g(lo), g(hi) != 0 and g is square-free)."""
        if P.deg(g) < 1:
            return False
        return P.count_roots_open(g, self.lo, self.hi) == 1

    def is_zero(self, f):
        if self.rational is not None:
            return P.ev(P.norm(f), self.rational) == 0
        f = self._reduce(f)
        if not f:
            return True
        g = P.gcd(self.p_cur, f)
        if P.deg(g) == 0:
            return False
        if self._theta_is_root_of(g):
            self.p_cur = g
            self.log.append({"event": "split", "kept": "gcd", "degree": P.deg(g)})
            return True
        self.p_cur = P.monic(P.divmod_(self.p_cur, g)[0])
        self.log.append({"event": "split", "kept": "cofactor", "degree": P.deg(self.p_cur)})
        return False

    def inverse(self, f):
        if self.is_zero(f):
            raise ZeroDivisionError("element is zero at theta")
        if self.rational is not None:
            return (1 / P.ev(P.norm(f), self.rational),)
        f = self._reduce(f)
        g, s, _ = P.xgcd(f, self.p_cur)
        if g != P.ONE:  # cannot happen after the split in is_zero
            raise AEvalError("internal: gcd not 1 after split")
        return P.rem(s, self.p_cur)

    def mul(self, f, g):
        if self.rational is not None:
            return P.norm((P.ev(P.mul(f, g), self.rational),))
        return self._reduce(P.mul(f, g))

    # ---- interval refinement ----
    def _bisect_once(self):
        m = (self.lo + self.hi) / 2
        pm = P.ev(self.p_cur, m)
        if pm == 0:
            self.rational = m
            self.lo = self.hi = m
            return
        if P.count_roots_open(self.p_cur, self.lo, m) == 1:
            self.hi = m
        else:
            self.lo = m

    def interval(self):
        return Iv(self.lo, self.hi)

    def refine(self, width):
        width = Fraction(width)
        k = 0
        while self.rational is None and self.hi - self.lo > width:
            self._bisect_once()
            k += 1
            if k > self.MAX_BISECT:
                raise AEvalError("refinement limit reached")

    def enclose(self, f, width=Fraction(1, 2 ** 64)):
        """Certified rational enclosure of f(theta)."""
        self.refine(width)
        f = P.norm(f)
        if self.rational is not None:
            return Iv(P.ev(f, self.rational))
        return upoly_eval(f, self.interval())

    def sign(self, f):
        """Exact sign of f(theta): 0, +1 or -1. Zero is decided first, exactly."""
        if self.is_zero(f):
            return 0
        if self.rational is None:
            f = self._reduce(f)
        k = 0
        while True:
            if self.rational is not None:
                v = P.ev(f, self.rational)
                return (v > 0) - (v < 0)
            enc = upoly_eval(f, self.interval())
            if enc.excludes_zero():
                return enc.sign()
            self._bisect_once()
            k += 1
            if k > self.MAX_BISECT:
                raise AEvalError("sign refinement limit reached")

    def evidence(self):
        from ..canon import frac_to_str
        return {"submitted_degree": P.deg(self.submitted),
                "p_cur": P.to_json(self.p_cur),
                "final_interval": [frac_to_str(self.lo), frac_to_str(self.hi)],
                "rational_value": None if self.rational is None else frac_to_str(self.rational),
                "log": self.log}


def check_generator(ae, h, p_i, a_i, b_i):
    """Verify that h(theta) is the unique root of p_i in (a_i, b_i) (§4A, several generators).

    Returns (ok, detail)."""
    p_i = P.norm(p_i)
    sf = P.squarefree_part(p_i)
    a_i, b_i = Fraction(a_i), Fraction(b_i)
    if not a_i < b_i or P.ev(sf, a_i) == 0 or P.ev(sf, b_i) == 0:
        return False, "generator interval invalid or endpoint is a root"
    if P.count_roots_open(sf, a_i, b_i) != 1:
        return False, "generator interval does not isolate one root"
    if not ae.is_zero(P.compose(p_i, P.norm(h))):
        return False, "p_i(h(theta)) != 0"
    if ae.sign(P.sub(P.norm(h), (a_i,))) <= 0 or ae.sign(P.sub((b_i,), P.norm(h))) <= 0:
        return False, "h(theta) not inside the generator interval"
    return True, "ok"

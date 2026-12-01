# GEN43 persistence check C6 (exploratory; Claude-written 2026-11-29). Standard library + verifier code only.
"""C6: an independent proof that the crossing polynomial g (certificate B20) is irreducible over Q.

Until now this was EXACT-GEN only (SymPy factor_list in the generator).  Method here, independent of SymPy:

Lemma (restriction to a line).  Let g in Q[mu, eps, tau] have total degree D.  Choose rationals a, b in Q^3 and put
G(t) := g(a + t b).  If deg G = D and G is irreducible in Q[t], then g is irreducible in Q[mu, eps, tau].
Proof.  Suppose g = h k with h, k non-constant, of total degrees d_h, d_k >= 1, d_h + d_k = D.  Restriction gives
G = H K with deg H <= d_h and deg K <= d_k.  Since deg G = D = d_h + d_k, equality holds in both, so H and K are
non-constant and G is reducible.  Contradiction.  (Constant factors are units.)

Irreducibility of G in Q[t] is certified by the verifier's own "modular" test (gen43_trackb.mv.irreducible): for
several primes l, distinct-degree factorization of G mod l; the possible degrees of a rational factor must be subset
sums of the factor degrees for every l, and the intersection must be {0, D}.

The script tries a fixed, seeded sequence of small integer lines until one gives deg G = D and a CERTIFIED modular
test, and records the line and the primes so that anyone can re-check them.
"""
import json
import os
import random
import sys
import time
from fractions import Fraction

import persist_common as pc
from gen43_trackb.mv import irreducible as IRR
from gen43_trackb.mv.numth import is_prime

OUT = os.path.join(pc.HERE, "c6_result.json")
PRIMES = [p for p in range(3, 2000) if is_prime(p)]


def restrict(g, a, b):
    """G(t) = g(a + t b) for g in (x, mu, eps, tau) with x absent; a, b are 3-vectors for (mu, eps, tau)."""
    lin = [pc.UP.norm([Fraction(a[i]), Fraction(b[i])]) for i in range(3)]
    pw = [[pc.UP.norm([Fraction(1)])] for _ in range(3)]
    G = pc.UP.norm([])
    for e, c in g.t.items():
        if e[0]:
            raise SystemExit("x present in g")
        term = pc.UP.norm([Fraction(c)])
        for i in range(3):
            k = e[i + 1]
            while len(pw[i]) <= k:
                pw[i].append(pc.UP.mul(pw[i][-1], lin[i]))
            term = pc.UP.mul(term, pw[i][k])
        G = pc.UP.add(G, term)
    return G


def main():
    t_start = time.time()
    g = pc.b20_g()
    D = max(sum(e[1:]) for e in g.t)
    rng = random.Random(20261129)
    found = None
    tries = []
    for attempt in range(40):
        a = [rng.randint(-7, 7) for _ in range(3)]
        b = [rng.randint(-7, 7) for _ in range(3)]
        if all(x == 0 for x in b):
            continue
        G = pc.UP.norm(restrict(g, a, b))
        degG = pc.UP.deg(G)
        if degG != D:
            tries.append({"a": a, "b": b, "deg": degG, "result": "degree drop"})
            continue
        c = IRR._int_coeffs(G)
        primes = []
        verdict, detail = "INCONCLUSIVE", None
        for p in PRIMES:
            if c[-1] % p == 0:
                continue
            f = IRR._fp_norm(c, p)
            if len(IRR._fp_gcd(f, IRR._fp_deriv(f, p), p)) - 1 > 0:
                continue                      # not square-free mod p: skip this prime
            primes.append(p)
            verdict, detail = IRR.check(G, {"kind": "modular", "primes": primes})
            if verdict == "CERTIFIED" or len(primes) >= 25:
                break
        tries.append({"a": a, "b": b, "deg": degG, "result": verdict})
        if verdict == "CERTIFIED":
            found = {"a_mu_eps_tau": a, "b_mu_eps_tau": b, "degree": degG, "primes": primes, "detail": detail}
            break
    ok = found is not None
    # negative control: the same line and primes must NOT certify the reducible polynomial g * (tau + 2)
    control = None
    if ok:
        gr = g * (pc.mp_var(3) + pc.MPoly.const(4, 2))
        Gr = pc.UP.norm(restrict(gr, found["a_mu_eps_tau"], found["b_mu_eps_tau"]))
        cv, _ = IRR.check(Gr, {"kind": "modular", "primes": [p for p in found["primes"]]})
        control = cv
        ok = cv != "CERTIFIED"
    out = {"check": "C6 irreducibility of g over Q (line restriction + modular certificate)",
           "status": "EXPLORATORY (Claude-run)", "g_terms": len(g.t), "g_total_degree": D,
           "certificate": found, "negative_control_g_times_tau_plus_2": control, "attempts": tries, "pass": ok, "seconds": round(time.time() - t_start, 1)}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    if ok:
        print(f"g: {len(g.t)} terms, total degree {D}")
        print(f"line mu,eps,tau = a + t b with a = {found['a_mu_eps_tau']}, b = {found['b_mu_eps_tau']}: "
              f"deg G = {found['degree']}")
        print(f"modular certificate primes {found['primes']}: CERTIFIED irreducible over Q")
        print(f"negative control g*(tau+2) with the same line and primes: {control} (must not be CERTIFIED)")
        print("C6 PASS: g is irreducible over Q")
        return 0
    print("C6 INCONCLUSIVE: no certificate found (this does not mean g is reducible)")
    return 1


if __name__ == "__main__":
    sys.exit(main())

"""Krawczyk acceptance (§4D), exact rational interval arithmetic.

F: list of n MPoly in n unknowns followed by m algebraic constants c_1..c_m.
Constants enter only through certified rational enclosures [c] (computed by M-V upstream).
X: box of n rational intervals; xt: rational point in X; Y: rational n x n matrix.

  K(X) = xt - Y [F(xt)] + (I - Y J)(X - xt),   J  contains F'(x) for every x in X.

K-Y   det Y != 0 (exact).
K-EX  K-Y and K(X) subset X  =>  F has a zero in X   (Brouwer; Y nonsingular).
K-UN  K-Y and beta = max_i sum_j mag((I - Y J)_ij) < 1  =>  at most one zero in X.
K-RG  beta < 1  =>  every matrix in J (hence F'(x), x in X) is nonsingular (Neumann series).
Strict inclusion alone is NOT used for uniqueness or regularity (v0.2.2).
"""
from fractions import Fraction

from .interval import Iv
from .linalg import det_q


def _eval_point(f, xt, consts):
    if not consts:
        return Iv(f.ev(list(xt)))
    return f.ev_iv([Iv(x) for x in xt] + consts)


def run(F, n, X, xt, Y, consts, claims_requested):
    consts = list(consts)
    out = {}
    if len(F) != n or len(X) != n or len(xt) != n or len(Y) != n or any(len(r) != n for r in Y):
        return {"ERROR": "dimension mismatch"}
    xt = [Fraction(x) for x in xt]
    if not all(iv.contains(x) for iv, x in zip(X, xt)):
        return {"ERROR": "x_tilde not in X"}
    Y = [[Fraction(v) for v in row] for row in Y]
    detY = det_q(Y)
    ky = detY != 0
    out["K-Y"] = {"verdict": "CERTIFIED" if ky else "INCONCLUSIVE", "detY_nonzero": ky}
    box = list(X) + consts
    Fx = [_eval_point(f, xt, consts) for f in F]  # exact (degenerate) when no constants
    J = [[F[i].deriv(j).ev_iv(box) for j in range(n)] for i in range(n)]
    # I - Y J
    IYJ = []
    for i in range(n):
        row = []
        for j in range(n):
            acc = Iv(1 if i == j else 0)
            for t in range(n):
                acc = acc - Iv(Y[i][t]) * J[t][j]
            row.append(acc)
        IYJ.append(row)
    K = []
    for i in range(n):
        acc = Iv(xt[i])
        for t in range(n):
            acc = acc - Iv(Y[i][t]) * Fx[t]
        for j in range(n):
            acc = acc + IYJ[i][j] * (X[j] - xt[j])
        K.append(acc)
    incl = all(k.subset(x) for k, x in zip(K, X))
    beta = max(sum((IYJ[i][j].mag() for j in range(n)), Fraction(0)) for i in range(n))
    out["K-EX"] = {"verdict": "CERTIFIED" if (ky and incl) else "INCONCLUSIVE", "K_subset_X": incl}
    out["K-UN"] = {"verdict": "CERTIFIED" if (ky and beta < 1) else "INCONCLUSIVE", "beta": str(beta)}
    out["K-RG"] = {"verdict": "CERTIFIED" if beta < 1 else "INCONCLUSIVE", "beta": str(beta)}
    from .boxcheck import box_to_json
    out["_data"] = {"K": box_to_json(K), "F_xt": box_to_json(Fx), "exact_F_xt": not consts}
    return {k: v for k, v in out.items() if k in claims_requested or k == "_data"}

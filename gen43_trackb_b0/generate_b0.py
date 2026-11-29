"""B0 generator: writes the positive certificates B42 (chain), B43 (structure), B44 (det S^0), B45 (pi'-invariance)
for the four registered points.  It GENERATES; it proves nothing.  Every certificate is evidence only after the
checker (gen43_trackb_b0/checker.py, via the frozen verify_batch) passes it.

Implementation note (recorded in the release record): the generator is standard-library Python.  It works in the
field K = Q(i)[theta]/(p) and, unlike the checker, may invert field elements (xgcd), because it only proposes
candidates.  It reuses the frozen stdlib model (gen43_trackb/mv/g5.py) through checker.point_objects, so the
generator and the checker share that model transcription: their agreement is consistency, not independent
confirmation (the independent C4 checker is the separate check).
"""
import os
from fractions import Fraction

from gen43_trackb import canon
from gen43_trackb.mv import poly as UP

from . import B0_PACKAGE_VERSION
from . import checker as CK
from . import qitheta as QT

GENERATOR = f"gen43-trackb-b0-generator {B0_PACKAGE_VERSION}"
INPUT_HASHES = {
    "rarita-schwinger-off-slice/audit/RESTRICTED_SYMBOL_PROOF.md":
        "783ce5e7ff431207756ecafee867bbf021b3ed567fc87732a45b6ed765754251",
    "rarita-schwinger-off-slice/scripts/rs_model.py":
        "76cdd39e6b7ef4cb71390e6b0303e6e008b55f0f206a1c39de3e3bd2ca2310aa",
}
VARIABLES = {"branch": "lam=+sqrt(lam2) > 0 <=> mu > 0", "names": ["mu", "eps", "pip", "tau"],
             "reparametrization": "lt = sqrt(6)*lam; ray mode: mu = lt*m = sqrt(6)*m*lam at fixed m^2; q = (1+eps)*lt*m/3; "
                                  "xi' = (2tau, 0, 1-tau^2, 0); theta = mu*eps, mu^2 = w"}
PIPS = ("0", "1/3", "1/2", "1")
HALF = Fraction(1, 2)


# ---------------------------------------------------------------- field K = Q(i)[theta]/(p)  (generator only)
class Field:
    def __init__(self, p):
        self.p = p

    def red(self, a):
        return QT.zred(a, self.p)

    def mul(self, a, b):
        return self.red(QT.zmul(a, b))

    def inv(self, a):
        n = self.red(QT.zadd(QT.zmul((a[0], ()), (a[0], ())), QT.zmul((a[1], ()), (a[1], ()))))[0]   # re^2 + im^2
        g, s, _ = UP.xgcd(n, self.p)
        if g != UP.ONE:
            raise ZeroDivisionError("not invertible in K (p reducible or element zero)")
        return self.red((UP.mul(a[0], s), UP.neg(UP.mul(a[1], s))))

    def is_zero(self, a):
        return QT.zis_zero(self.red(a))


def rref(A, K):
    """Row-reduced echelon form over K; returns (R, pivot columns)."""
    R = [[K.red(x) for x in row] for row in A]
    n, m = len(R), len(R[0])
    piv, r = [], 0
    for c in range(m):
        pr = next((i for i in range(r, n) if not K.is_zero(R[i][c])), None)
        if pr is None:
            continue
        R[r], R[pr] = R[pr], R[r]
        iv = K.inv(R[r][c])
        R[r] = [K.mul(x, iv) for x in R[r]]
        for i in range(n):
            if i != r and not K.is_zero(R[i][c]):
                fct = R[i][c]
                R[i] = [K.red(QT.zsub(x, QT.zmul(fct, y))) for x, y in zip(R[i], R[r])]
        piv.append(c)
        r += 1
        if r == n:
            break
    return R, piv


def nullspace(A, K):
    R, piv = rref(A, K)
    m = len(A[0])
    free = [c for c in range(m) if c not in piv]
    basis = []
    for fc in free:
        v = [QT.ZERO] * m
        v[fc] = QT.zconst((Fraction(1), Fraction(0)))
        for i, pc in enumerate(piv):
            v[pc] = K.red((UP.neg(R[i][fc][0]), UP.neg(R[i][fc][1])))
        basis.append(v)
    return basis


def transpose(A):
    return [list(r) for r in zip(*A)]


def rank_certificate(A, K):
    """{rank, rows, cols, kernel, kernel_minor} for A (elements reduced mod p)."""
    _, cols = rref(A, K)
    _, rows = rref(transpose(A), K)
    rho = len(cols)
    ker = nullspace(A, K)
    q = len(ker)
    if q:
        Km = [[ker[c][i] for c in range(q)] for i in range(len(A[0]))]   # m x q
        _, krows = rref(transpose(Km), K)
    else:
        krows = []
    return {"rank": rho, "rows": rows[:rho], "cols": cols, "kernel": [QT.vec_to_json(v) for v in ker],
            "kernel_minor": {"rows": krows, "cols": list(range(q))}}


# ---------------------------------------------------------------- per point
def load_dependencies(cert_dir):
    """The frozen certificates B0 binds to: four B36 (by tau), B03, B09, B15."""
    deps, b36 = {}, {}
    for fn in sorted(os.listdir(cert_dir)):
        if not fn.endswith(".json"):
            continue
        with open(os.path.join(cert_dir, fn), "rb") as fh:
            import json
            c = json.loads(fh.read().decode("utf-8"))
        cid = c["claim_id"]
        if cid in CK.DEP_FIXED:
            deps[cid] = c
        if c.get("claim_type") == CK.B36_TYPE:
            b36[c["objects"]["point"]["tau"]] = c
    return deps, b36


def _sha(c):
    return canon.sha256_bytes(canon.to_bytes(c))


def _base(cid, ctype, objects, depends_on):
    return {"schema_version": "gen43-cert/1", "claim_id": cid, "claim_type": ctype, "system": "G-5",
            "coefficient_representation": {"type": "QQI"}, "variables": VARIABLES, "objects": objects,
            "depends_on": depends_on, "input_hashes": dict(INPUT_HASHES), "generator": GENERATOR,
            "verdict_generator": "CERTIFIED"}


def point_data(tau_s, b36, deps, pip_s="1/2"):
    tau = Fraction(tau_s)
    b = b36[tau_s]
    th = b["objects"]["theta"]
    p = QT.qpoly_from_json(th["p"])
    if QT.irreducible_over_q(p) is not True:
        raise RuntimeError(f"p at tau = {tau_s} is not shown irreducible; generator expects f_theta = p")
    K = Field(p)
    model = dict(CK.REGISTERED_MODEL)
    w = Fraction(CK.REGISTERED_W)
    xi = [2 * tau, Fraction(0), 1 - tau * tau, Fraction(0)]
    k = [xi[0], xi[1], 3 * xi[2], 3 * xi[3]]
    r = 1 + tau * tau
    pip = Fraction(pip_s)
    M, Minv = CK.m_const()
    Bc, Lm, C1, d0 = CK.point_objects(model, xi, w, pip)
    Bn = CK.bnum_from_code(Minv, Bc, p)
    rd0 = QT.zscale_q(d0, (r, Fraction(0)))
    B = [[K.red(QT.zsub(Bn[i][j], rd0) if i == j else Bn[i][j]) for j in range(16)] for i in range(16)]
    dep_ids = [b["claim_id"]] + list(CK.DEP_FIXED)
    dh = {b["claim_id"]: _sha(b), **{d: _sha(deps[d]) for d in CK.DEP_FIXED}}
    common = {
        "scope": "POINTWISE", "model": model, "point": {"tau": tau_s, "w": CK.REGISTERED_W, "pip": pip_s},
        "theta": {"p": th["p"], "interval": th["interval"], "f_theta": th["p"], "max_refine": 200},
        "covector": {"k": [QT.q_to_str(x) for x in k], "xi": [QT.q_to_str(x) for x in xi],
                     "k_ref": list(CK.K_REF), "xi_ref": list(CK.XI_REF), "tau_ref": CK.TAU_REF},
        "dependency_hashes": dh, "r": QT.q_to_str(r),
    }
    return dict(tau=tau, p=p, K=K, B=B, Bn=Bn, Lm=Lm, d0=d0, common=common, dep_ids=dep_ids, Minv=Minv)


def chain_vectors(D):
    """w in ker B^2 outside ker B; v = B w / d0 (so (P - r) w = v, (P - r) v = 0)."""
    K, B, p = D["K"], D["B"], D["p"]
    B2 = QT.mat_mul(B, B, p)
    for cand in nullspace(B2, K):
        Bw = QT.mat_vec(B, cand, p)
        if not all(K.is_zero(x) for x in Bw):
            d0i = K.inv(K.red(D["d0"]))
            v = [K.mul(x, d0i) for x in Bw]
            j = next(i for i, x in enumerate(v) if not K.is_zero(x))
            return v, cand, j
    raise RuntimeError("no Jordan chain of length 2 found at this point")


def multiplicity_dims(D):
    K, B, p = D["K"], D["B"], D["p"]
    dims, Bj = [], B
    for jj in (1, 2, 3):
        if jj > 1:
            Bj = QT.mat_mul(Bj, B, p)
        dims.append(16 - len(rref(Bj, K)[1]))
    return dims


def certificates(cert_dir):
    deps, b36 = load_dependencies(cert_dir)
    out = []
    for tau_s in CK.REGISTERED_TAUS:
        D = point_data(tau_s, b36, deps)
        v, w, j = chain_vectors(D)
        tt = tau_s
        # B42 chain (pi' = 1/2)
        o = dict(D["common"], v=QT.vec_to_json(v), w=QT.vec_to_json(w), nonzero_v_index=j)
        out.append(_base(f"G5-B42-explicit-chain-tau={tt}", "g5_explicit_chain", o, D["dep_ids"]))
        # B43 structure (pi' = 1/2)
        K, B, p = D["K"], D["B"], D["p"]
        rcs, Bj = [], B
        for jj in (1, 2, 3):
            if jj > 1:
                Bj = QT.mat_mul(Bj, B, p)
            rc = rank_certificate(Bj, K)
            rc["j"] = jj
            rcs.append(rc)
        dims = [16 - rc["rank"] for rc in rcs]
        Lc = [[K.red(e) for e in row] for row in D["Lm"]]
        o = dict(D["common"], rank_certificates=rcs, claimed_dims=dims, claimed_multiplicity=dims[1],
                 L_rank_certificate=rank_certificate(Lc, K),
                 onslice_reference={"multiplicity": 6, "dims": [4, 6, 6], "note": "report only (paper, on the slice)"})
        out.append(_base(f"G5-B43-structure-tau={tt}", "g5_structure_b0", o, D["dep_ids"]))
        # B44 det S^0
        o = {k_: D["common"][k_] for k_ in ("scope", "model", "point", "theta", "dependency_hashes")}
        o["d0"] = QT.elem_to_json(K.red(D["d0"]))
        out.append(_base(f"G5-B44-detS0-point-tau={tt}", "g5_detS0_point", o, D["dep_ids"]))
        # B45 pi'-invariance at all four pi' (OQ-4), same v, w
        for ps in PIPS:
            Dp = point_data(tau_s, b36, deps, pip_s=ps)
            o = dict(Dp["common"], v=QT.vec_to_json(v), w=QT.vec_to_json(w), nonzero_v_index=j,
                     multiplicity_report={"dims_ker_Bj_j_1_2_3": multiplicity_dims(Dp),
                                          "note": "report only, not certified; pi' = 1 collides with the quotient"})
            out.append(_base(f"G5-B45-structure-piprime-{ps.replace('/', '_')}-tau={tt}", "g5_structure_piprime",
                             o, Dp["dep_ids"]))
    return out

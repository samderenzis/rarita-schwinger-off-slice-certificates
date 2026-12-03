"""C26-L3 and C26-L3b as computations (Claude-written; pre-registration v3, section 2).

Input: Bm = (a nonzero scalar multiple of) A - r I, 12 x 12, over a field F, with the B07 block pattern
(rows 0..3 supported in columns 0..3, rows 8..11 in columns 8..11). Blocks: I = 0..3, II = 4..7, III = 8..11.
Output: the block-level classification and the Jordan type it predicts at r. This is compared with the direct
rank sequence of Bm^j (X4 for m = 1, X8 for m = 2). Plain products only; no conjugation.
"""
from . import linalg as LA


def _alg_mult(F, Blk):
    """Algebraic multiplicity of 0 for a 4x4 block: 4 - rank(Blk^4)."""
    return 4 - LA.rank(F, LA.matpow(F, Blk, 4))


def check_pattern(F, Bm):
    bad = []
    for i in range(0, 4):
        for j in range(4, 12):
            if not F.iszero(Bm[i][j]):
                bad.append((i, j))
    for i in range(8, 12):
        for j in range(0, 8):
            if not F.iszero(Bm[i][j]):
                bad.append((i, j))
    return bad


def classify(F, Bm, conj_mut=False):
    out = {}
    bad = check_pattern(F, Bm)
    out["block_pattern_ok"] = not bad
    if bad:
        out["applicable"] = False
        out["reason"] = f"B07 zero pattern fails at {bad[:3]}"
        return out
    B00 = LA.block(Bm, 0, 4, 0, 4)
    B22 = LA.block(Bm, 8, 12, 8, 12)
    B11 = LA.block(Bm, 4, 8, 4, 8)
    B10 = LA.block(Bm, 4, 8, 0, 4)
    B12 = LA.block(Bm, 4, 8, 8, 12)
    K0 = LA.nullspace(F, B00)
    K2 = LA.nullspace(F, B22)
    am0, am2 = _alg_mult(F, B00), _alg_mult(F, B22)
    hyp_a = (len(K0) == 2 and len(K2) == 2 and am0 == 2 and am2 == 2)
    out.update({"dimker_B00": len(K0), "dimker_B22": len(K2), "algmult_B00": am0, "algmult_B22": am2,
                "hyp_a": hyp_a})
    m = _alg_mult(F, B11)
    out["m_mid"] = m
    if not hyp_a:
        out["applicable"] = False
        out["reason"] = "hypothesis (a) fails"
        return out
    if m == 0:
        out.update({"applicable": True, "case": "m=0", "pred_type": [1, 1, 1, 1]})
        return out
    if m > 2:
        out.update({"applicable": False, "reason": f"m_mid = {m} > 2: not covered by L3/L3b"})
        return out
    B11m = LA.matpow(F, B11, m)
    Lam = LA.left_null(F, B11m)            # rows l with l B11^m = 0  (m of them)
    if conj_mut:                           # planted bug M9: conjugate the left null vectors
        Lam = [[F.canon((x[0], F.neg((x[0], x[1]))[1])) for x in row] for row in Lam]
    Vc = LA.nullspace(F, B11m)             # columns v with B11^m v = 0
    if len(Lam) != m or len(Vc) != m:
        out.update({"applicable": False, "reason": "generalized eigenspace dimension mismatch"})
        return out
    V = LA.cols_to_mat(Vc)                 # 4 x m
    # explicit verifications (review A3/B4): plain products, exact zero tests
    v_left = LA.is_zero_mat(F, LA.matmul(F, Lam, B11m))
    v_right = LA.is_zero_mat(F, LA.matmul(F, B11m, V))
    v_k = (LA.is_zero_mat(F, LA.matmul(F, B00, LA.cols_to_mat(K0)))
           and LA.is_zero_mat(F, LA.matmul(F, B22, LA.cols_to_mat(K2))))
    out["verify_left_null"], out["verify_right_null"], out["verify_outer_kernels"] = v_left, v_right, v_k
    if not (v_left and v_right and v_k):
        out.update({"applicable": False, "reason": "null-space verification failed"})
        return out
    LV = LA.matmul(F, Lam, V)              # m x m
    out["LambdaV_invertible"] = (LA.rank(F, LV) == m)   # det(Lambda V) != 0, checked exactly (review item B)
    if LA.rank(F, LV) != m:
        out.update({"applicable": False, "reason": "Lambda V singular (internal)"})
        return out
    U = LA.cols_to_mat(K0)                 # 4 x 2
    W = LA.cols_to_mat(K2)
    CU = LA.matmul(F, B10, U)              # 4 x 2
    EW = LA.matmul(F, B12, W)
    CE = [CU[i] + EW[i] for i in range(4)]  # 4 x 4  [C K0 | E K2]
    G = LA.matmul(F, Lam, CE)              # m x 4 ; for m = 1 this is the coupling row c
    rK = LA.rank(F, G)
    out["rank_K"] = rK
    if m == 1:
        out["c_zero"] = (rK == 0)
        out["case"] = "m=1"
        out["pred_type"] = [1, 1, 1, 1, 1] if rK == 0 else [2, 1, 1, 1]
        out["applicable"] = True
        return out
    # m == 2 (L3b)
    ND = LA.matmul(F, B11, V)              # B11 restricted to V (as a map into C^4)
    nd_zero = LA.is_zero_mat(F, ND)
    out["N_D_zero"] = nd_zero
    if nd_zero:
        pred = {0: [1] * 6, 1: [2, 1, 1, 1, 1], 2: [2, 2, 1, 1]}[rK]
    else:
        NDK = LA.matmul(F, LA.matmul(F, ND, LA.inverse(F, LV)), G)
        ndk_zero = LA.is_zero_mat(F, NDK)
        out["N_D_K_zero"] = ndk_zero
        pred = [2, 1, 1, 1, 1] if ndk_zero else [3, 1, 1, 1]
    out.update({"case": "m=2", "pred_type": pred, "applicable": True})
    return out

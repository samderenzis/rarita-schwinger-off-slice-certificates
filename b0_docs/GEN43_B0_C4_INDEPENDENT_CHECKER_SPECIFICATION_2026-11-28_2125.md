GEN43 B0 - STANDALONE INDEPENDENT-CHECKER SPECIFICATION (C4)
Date: 2026-11-28 21:25
Status: hand-off document (S9). Planned independence level I1 (implementation, not blind).
        A specification does not establish mathematical correctness. No independent checker exists yet,
        and none is claimed. Writing or running one needs separate owner authorization.

Audience: a second implementer who has NOT seen Claude's code. Write the checker from this file, the paper and the
frozen inputs only. Do not import or reuse gen43_trackb, gen43_trackb_b0 or any Claude-written checker. Standard
library only (fractions, itertools, json, hashlib) is recommended.

How this file was made. It assembles, word for word, the controlling sections of the approved planning documents,
in the order below. Where a later part differs from an earlier one, THE LATER PART GOVERNS. Nothing has been
reworded; only these headers were added.
  Part 1  Package v2, section 7.A-7.I            GEN43_B0_IMPLEMENTATION_PACKAGE_v2_2026-11-27_2355.md
  Part 2  Package v5, section 9 (9.A-9.J)        GEN43_B0_IMPLEMENTATION_PACKAGE_v5_2026-11-28_1915.md
                                                 SHA-256 ca147b3b12b5ae78463c00f1481f572c0b1b544eb916ce10a18719c1603e9ad0
  Part 3  Pre-registration v2, Addendum 1 (approved; decides OQ-1 = Option A)
                                                 GEN43_B0_PREREGISTRATION_v2_ADDENDUM_1_2026-11-28_2000.md
                                                 SHA-256 38a84e0cf31c257a28708ca47b37d80046f8b88e5a39508dc7789e51fb4191e3
  Part 4  Package v5, Amendment 1 rev 4, part A (approved; adds stage [M-CONST])
                                                 GEN43_B0_IMPLEMENTATION_PACKAGE_v5_AMENDMENT_1_PROPOSED_2026-11-28_2030.md
                                                 SHA-256 1d92781de0e48d8765f384b56b0b759b9dbdce31d9c519bebba7089f26724f62
Governing approval: GEN43_B0_FINAL_IMPLEMENTATION_SPECIFICATION_2026-11-28_2135.md
                    SHA-256 798c54e7faa18d741540ebf9f04bdf42aae1ab85615300c4447d2bbc8aa4f358

Resolved points the reader must apply (each is stated in Parts 3-4; listed here only as a guide):
  - OQ-1 is decided: Option A. Bnum := d0 P = Minv Bnum_code. Controlling chain equations (mod p):
      Bnum v - r d0 v == 0,   Bnum w - r d0 w == d0 v;  plus M Minv == I and Minv M == I.
    "Reading B" text in Part 2 9.C is superseded.
  - Stage [M-CONST] (Part 4) runs before [CHAIN-b].
  - Implementation note (not a change): the B0 checker certificates do NOT carry Minv; the checker rebuilds M from
    the registered Gamma matrices and checks the inverse identities itself. An independent checker may do the same.
  - Input of the checker: the folder of B0 certificates written by the formal run (outB0/deterministic/
    certificates_b0) and controls_b0, plus the dependency certificates and the frozen bundle.

######################################################################
# Part 1 - Package v2, section 7  (lines 476-768 of GEN43_B0_IMPLEMENTATION_PACKAGE_v2_2026-11-27_2355.md, verbatim)
######################################################################
7. INDEPENDENT-CHECKER SPECIFICATION (C4; I1, not blind)
======================================================================
Audience: a second implementer (ChatGPT) who has NOT seen Claude's code.
The checker must be written from this section, the paper and the frozen
inputs only. It must not import or reuse gen43_trackb, gen43_trackb_b0 or
any Claude-written checker. Standard library only (fractions, itertools,
json, hashlib) is recommended, so it runs anywhere with Python 3.

7.A Exact mathematical inputs
  Sources: paper v2 (main.pdf, SHA-256 41522f91...e3f3), sections 2.1-2.2
  (labels sec:background, sec:equations), 3.3 (sec:elim, Lemma 3.3
  lem:elim), 3.2 (prop:di, eq:di, for S^rho), 5.1 (sec:symbols),
  Prop. 5.1 (prop:structure), Prop. 5.2 (prop:chain). Frozen transcription:
  rarita-schwinger-off-slice/scripts/rs_model.py (76cdd39e...).

  Clifford algebra (4x4), eta = diag(-1, 1, 1, 1, 1):
    s0 = I2, s1 = [[0,1],[1,0]], s2 = [[0,-i],[i,0]], s3 = [[1,0],[0,-1]]
    Gamma^0 = i s3 (x) s0,  Gamma^1 = s1 (x) s1,  Gamma^2 = s1 (x) s2,
    Gamma^3 = s1 (x) s3,    Gamma^4 = s2 (x) s0      ((x) = Kronecker product)
    Gamma_A = eta_AA Gamma^A.
    Gamma^{ABC} = Gamma^A Gamma^B Gamma^C if A, B, C are distinct, else 0.
  Background constants: b1 = 1, b2 = 1/3.
    F_{12} = b1, F_{21} = -b1, F_{34} = b2, F_{43} = -b2, all other F_{AB} = 0
    (indices 0..4). Fslash = sum_{A,B} F_{AB} Gamma^A Gamma^B.
  Couplings, with the exact reparametrisation lt := sqrt(6) lambda:
    lambda c1 = i lt / 16          (c1 = i sqrt(3/128))
    X_A = -(m/3) Gamma_A + (i lt/16) (Fslash Gamma_A - (1/3) Gamma_A Fslash)
    q = (1 + eps) lt m / 3         (= (1 + eps) lambda sqrt(2/3) m)
  Constraint matrices S^rho (rho = 0..4), as in rs_model.py:
    Ein = (-(b1^2 + b2^2), -b2^2, -b2^2, -b1^2, -b1^2)
    S^rho = (1/2) Ein_rho Gamma^rho
            + sum_{A,B} [ (i q/2) F_{AB} Gamma^{AB rho}
                          + (1/2) Gamma^{AB rho} (X_A X_B - X_B X_A) ]
  d0 := det S^0.  adjS0 := adjugate of S^0 (so adjS0 * S^0 = d0 I).
  M (16x16): 4x4 block (i, k), i, k = 1..4, equals Gamma^{0ik}
    (zero when i = k).
  Bnum_code(xi) (16x16): block (i, k) =
    sum_{j=1..4} xi_j ( d0 Gamma^{ijk} - Gamma^{0ij} adjS0 S^k
                        + d0 pi' Gamma^0 Gamma^i Gamma^{0jk} )
  P(xi) = M^{-1} Bnum_code(xi) / d0       (paper sec:symbols)
  Bnum (pre-registration reading F-1) := d0 P = Minv * Bnum_code
  L(xi) (4x16): block (0, k) = sum_j xi_j Gamma^{0jk}, k = 1..4
  C1(xi) (4x4) = pi' sum_a xi_a Gamma^0 Gamma^a
  Vector ordering in C^16: Phi = (psi_1, psi_2, psi_3, psi_4), each psi_k in
  C^4; index 4(k-1) + s, s = 0..3 (0-based).

  Parameters and the point representation:
    m^2 = 823/142944, lambda^2 = 1/2, branch lambda > 0 (so lt > 0, mu > 0).
    Ray variable mu := lt m; at lambda^2 = 1/2, mu^2 = w := 6 lambda^2 m^2
    = 823/47648.
    theta := mu eps (a real algebraic number fixed by p and I below).
    Map of monomials (exact): build every entry as a polynomial in
    (m, lt, eps) with Gaussian-rational coefficients (xi and pi' rational
    numbers already substituted). Then
      m^a lt^b eps^c  ->  (m^2)^((a-b)/2) * w^((b-c)/2) * theta^c,
    which requires a - b even and b - c even. If any monomial violates this,
    stop with ERROR (it would contradict the B15 parity certificate).
    Result: every entry is (re, im), two polynomials in Q[theta].
  Covector (chart and frame):
    E(y0) = diag(b1, b1/sin(theta1), b2, b2/sin(theta2)) at y0 =
    (pi/2, 0, pi/2, 0), so E(y0) = diag(1, 1, 1/3, 1/3); xi = E(y0)^T k.
    Ray: xi'(tau) = (2 tau, 0, 1 - tau^2, 0); r = 1 + tau^2 = |xi'(tau)|.
    So k = (2 tau, 0, 3(1 - tau^2), 0).
  The four points (from the B36 certificates; coefficients low degree first):
    tau = 11/100:
      p = [3686787746515546729/11325601217988864000000000000, 0,
           -1739258785417221836895929/10952898424381440000000000000000, 0,
           166611500317200906529/1838968842240000000000000000]
      I = [22651673559/500000000000, 45303347119/1000000000000]
    tau = 9/100:
      p = [244476159049689960409/917373698657097984000000000000, 0,
           -36592483386285872064615203/295728257458298880000000000000000, 0,
           11018872989119733008209/148956476221440000000000000000]
      I = [46438236367/1000000000000, 2902389773/62500000000]
    tau = 1/20:
      p = [120408023817481/28993539118051491840000, 0,
           -2292048824560888409/28039419966416486400000000, 0,
           252010767273409/4707760236134400000000]
      I = [9175375873/40000000000, 114692198413/500000000000]
    tau = 1/10:
      p = [-10201/5956, 0, 1]
      I = [261742366627/200000000000, 81794489571/62500000000]
    The checker must take p and I from the B36 certificate files themselves
    (7.E) and compare them with this table.

7.B Algebraic-number representation
  1 Elements: z = (re, im), re and im in Q[theta]; z represents
    re(theta*) + i im(theta*). Complex conjugation is (re, -im); this is valid
    because theta* is real.
  2 Root isolation: compute the Sturm sequence of p and count real roots in
    the closed interval I = [lo, hi]. Require: p(lo) != 0, p(hi) != 0,
    count = 1. Otherwise INCONCLUSIVE [ISOLATION].
  3 Factorisation over Q (degree <= 4, even polynomials here):
    - degree 2 (a theta^2 + c): irreducible iff -c/a is not the square of a
      rational;
    - even quartic a t^4 + b t^2 + c: reducible over Q iff either
      (i) b^2 - 4ac is the square of a rational (it splits as a quadratic in
          t^2), or
      (ii) there are rationals u, s with s^2 = c/a and 2s - u^2 = b/a,
          u != 0 (it splits as (t^2 + u t + s)(t^2 - u t + s));
      also check for rational roots (rational root theorem on the cleared
      integer polynomial).
    The certificate states f_theta (the factor containing theta*). The checker
    re-derives the factorisation itself and requires: f_theta divides p
    exactly over Q, f_theta(lo) f_theta(hi) < 0, and every other factor has
    no root in I (Sturm). Otherwise REFUTED [FACTOR] (claim false).
  4 R2: if the certificate's f_theta is reducible over Q: REFUTED [FACTOR].
    Remark (why the ring is a field): if f_theta is irreducible over Q and has
    the real root theta*, it stays irreducible over Q(i). Over Q(i) it could
    only split as g*conj(g); then theta* real would be a root of both g and
    conj(g), a double root of the separable f_theta, which is impossible.
  5 Reduction: polynomial remainder by p (identities, 7.C) or by f_theta
    (ranks, 7.G), with exact rational arithmetic. No inverses are ever
    computed in Q(i)[theta]/(p) or Q(i)[theta]/(f_theta).
  6 Zero test: z is zero at theta* iff re and im are both 0 modulo f_theta
    (exact, since f_theta is irreducible and f_theta(theta*) = 0).
  7 Nonzero certification by intervals: rational interval arithmetic
    (Horner's rule with exact rational interval operations). Bisect I,
    keeping the half where f_theta changes sign (exact sign of f_theta at the
    midpoint; if f_theta(mid) = 0, theta* = mid is rational: evaluate
    exactly). Refine until the enclosure of re or of im excludes 0, at most
    max_refine = 200 bisections (certificate may set a smaller limit). If
    after the limit both enclosures contain 0: INCONCLUSIVE [NONZERO-*].
    The exact zero test (6) and the interval test must agree; if the exact
    test says zero, the claim is REFUTED.

7.C Exact chain verification (B42), in this order
  1 [SCHEMA], [ISOLATION], [FACTOR], [BINDING], [CONVENTION] as in 7.B, 7.E, 7.D.
  2 [R] r = 1 + tau^2 exactly, with tau from the bound B36 certificate.
    r is rational, so real. Else REFUTED.
  3 [CHAIN-b] L v == 0 and L w == 0: every one of the 4 entries of
    L v in C^4, and of L w, reduced modulo p, is zero. Else REFUTED.
  4 [CHAIN-c] with B := Bnum = Minv * Bnum_code (F-1), modulo p:
      B v - r d0 v == 0
      B w - r d0 w == d0 v
    and the M-form guard:
      Bnum_code v - r d0 M v == 0
      Bnum_code w - r d0 M w == d0 M v
    Also check M * Minv == I exactly (Minv is supplied) and, if the
    certificate gives claimed_d0, that it equals d0 modulo p. Any failure:
    REFUTED.
  5 Every entry of v, w is given reduced modulo p (degree < deg p); a
    non-reduced entry is ERROR [SCHEMA].
  6 [NONZERO-d0] d0 != 0 at theta*: exact zero test modulo f_theta, then the
    interval certificate (7.B.7). d0 == 0: REFUTED; undecided: INCONCLUSIVE.
  7 [NONZERO-v] v != 0 at theta*: the certificate names one index j with
    v_j != 0; checked as in 6. If v == 0 modulo f_theta in every entry:
    REFUTED; if the named entry cannot be decided: INCONCLUSIVE.
  8 [SCOPE] scope == "POINTWISE"; anything else: INCONCLUSIVE.
  All pass: CERTIFIED (the verdict counts only with every depends_on
  certificate CERTIFIED in the same batch, as in the existing verify_batch).

7.D Convention binding (done by the checker, not copied from metadata)
  (i)   xi == E(y0)^T k exactly, E(y0) = diag(b1, b1, b2, b2) at y0, using
        the model's b1, b2 (so k1 = xi1 and k3 = 3 xi3 at the witness).
  (ii)  xi == xi'(tau) = (2 tau, 0, 1 - tau^2, 0) exactly.
  (iii) reference, independent of the point: k* = (20/99, 0, 3, 0) must give
        E(y0)^T k* = xi* = (20/99, 0, 1, 0), and xi* == xi'(1/10) * 100/99.
  Each failure: REFUTED [CONVENTION].
  Boundary controls O7 (k3 = xi3), O8 (1 and 3 swapped), O9 (sign of xi4)
  must be REFUTED by (i) or (ii) as listed in 5.1.

7.E Dependency binding
  Each B42-B45 certificate carries:
    depends_on: ["G5-B36-offslice-crossing-tau=<t>-eps-approx-<e>",
                 "G5-B03-reduction-LP-C1L", "G5-B09-dispersion", "G5-B15-parity"]
    dependency_hashes: {claim_id: SHA-256 of that certificate's file bytes}
    input_hashes: the two frozen inputs, equal to the M0 record's values
      (rs_model.py 76cdd39e..., RESTRICTED_SYMBOL_PROOF.md 783ce5e7...)
    m0: {"owner_zip_digest": "5d92969c...", "status": "PASS"}
  The checker:
    - hashes each dependency file and compares with dependency_hashes;
    - reads the B36 file for the same tau and requires its point.tau,
      point.w, theta.p and theta.interval to equal the B0 certificate's
      tau, w, p, I exactly (as exact rationals);
    - requires input_hashes to equal the M0 record, and the M0 record to
      bind the frozen zip 5d92969c...;
    - for B45, requires the pi' in claim_id to equal objects.pip.
  Any mismatch: INCONCLUSIVE [BINDING] (not bound = not proven; the same
  rule as the existing verifier). A correct chain bound to a wrong input
  never passes.

7.F Structure verification (B43 at pi' = 1/2; B45 at pi' in {0, 1/3, 1/2, 1})
  Let B := Bnum - r d0 I = d0 (P - r). Since d0 != 0 at theta*,
  rank (P - r)^j = rank B^j. Arithmetic modulo f_theta.
  B43 (at each of the 4 points, pi' = 1/2):
    - rank certificates (7.G) for B, B^2, B^3, each giving an exact rank;
      dims = 16 - rank;
    - the certificate CLAIMS dims (4, 5, 5) and multiplicity 5; the checker
      computes and compares; a mismatch is REFUTED [STRUCTURE]. These values
      are not built into the checker as "success".
    - stabilisation: rank B^2 == rank B^3 proves ker B^2 = ker B^3, hence
      ker B^k = ker B^2 for all k >= 2, so the algebraic multiplicity of r
      equals dim ker B^2 (F-3). Missing j = 3: INCONCLUSIVE (control SH).
    - Prop. 5.1(b) pointwise, as a full matrix identity:
      L * Bnum == d0 * C1 * L (modulo p). Else REFUTED.
    - P(ker L) in ker L: the certificate gives 12 vectors n_1..n_12; check
      L n_i == 0, their independence (a nonzero 12x12 minor, 7.G), and
      L * Bnum * n_i == 0. Also rank L = 4 (a nonzero 4x4 minor plus the 12
      kernel vectors).
    - reported beside the paper's on-slice values (6; 4, 6, 6); report only.
  B45 (pi'-invariance, at tau = 1/10 unless the owner wants all 4 points):
    - for each pi' in {0, 1/3, 1/2, 1}, the same v, w satisfy 7.C steps 3-4
      with Bnum built at that pi'. Failure: REFUTED.
    - multiplicities of r for the full P at each pi' are computed and
      reported. pi' = 1 collision: the quotient eigenvalue pi' r equals r,
      so the full-P multiplicity of r changes; the pi' = 1/2 expected values
      are NOT applied at pi' = 1 (or at 0, 1/3); these are report-only.

7.G Rank and determinant verification
  Matrices tested: S^0 (4x4) for H3; L (4x16); B^j (16x16), j = 1, 2, 3;
  the 16 x 12 matrix of the vectors n_i.
  Exact rank rho is certified by two parts:
    lower bound: a rho x rho minor (row set R, column set C, 0-based,
      increasing) with nonzero determinant at theta*. The determinant is
      computed fraction-free (Bareiss, or cofactor expansion for small sizes)
      over Q(i)[theta] modulo f_theta, never inverting; nonzero by 7.B.6-7.
      A nonzero minor proves rank >= rho only.
    upper bound: 16 - rho (n - rho in general) kernel vectors K_1.., with
      A K_i == 0 modulo f_theta, and their independence shown by a nonzero
      (n - rho) x (n - rho) minor of [K_1 ... ]. This proves rank <= rho.
    Both parts together give rank = rho exactly.
  Minor selection rule (Q2): the generator chooses R and C by the first
  nonzero minor in lexicographic order of (R, C) found by its greedy search,
  and records R and C. The checker verifies the recorded minor is nonzero;
  it is not required to re-prove that the minor is lexicographically first
  (soundness does not depend on it).
  Intervals containing 0: if the determinant's enclosure still contains 0
  after max_refine, the rank claim is INCONCLUSIVE, never CERTIFIED.
  det S0 (H3): d0 itself, by 7.C step 6 (no minor needed).

7.H Certificate schema (B0; JSON, UTF-8, canonical: sorted keys, no
    trailing spaces)
  Number representations:
    rational: string "a/b" or "a" (b > 0, reduced)
    Gaussian rational: [re, im], two rational strings
    polynomial in theta: list of Gaussian rationals, lowest degree first,
      length <= deg p (entries reduced modulo p)
    real polynomial over Q (p, f_theta): list of rational strings, lowest first
    vector in C^16: list of 16 polynomials in theta
    matrix: list of rows; index sets: lists of 0-based integers
  Mandatory top-level fields:
    schema_version      "gen43-cert/1-b0"
    claim_id            e.g. "G5-B42-explicit-chain-tau=11/100"
    claim_type          "g5_explicit_chain" | "g5_structure_b0" |
                        "g5_detS0_point" | "g5_structure_piprime"
    system              "G-5"
    scope               "POINTWISE"
    variables           {"names": ["mu","eps","pip","tau"], "branch":
                         "lam=+sqrt(lam2) > 0 <=> mu > 0", "reparametrization":
                         (same string as the B36 certificates)}
    coefficient_representation {"type": "QQI_theta"}
    model               {"b1": "1", "b2": "1/3", "m2": "823/142944"}
    point               {"tau": t, "w": "823/47648", "pip": pi'}
    theta               {"p": [...], "interval": [lo, hi],
                         "f_theta": [...], "max_refine": 200}
    covector            {"k": [4 rationals], "xi": [4 rationals],
                         "k_ref": ["20/99","0","3","0"],
                         "xi_ref": ["20/99","0","1","0"], "tau_ref": "1/10"}
    depends_on, dependency_hashes, input_hashes, m0   (7.E)
    generator           generator name and version
    b0_checker_version  "gen43-mv-b0/0.8.0"
    verdict_generator   "CERTIFIED" for positives
  B42 objects: r, v, w, Minv (16x16 Gaussian rationals), nonzero_v_index,
    nonzero_proofs {"d0": {"interval": [lo, hi]}, "v": {"index": j,
    "interval": [lo, hi]}} (sub-intervals of I; optional, the checker
    may refine itself), claimed_d0 (optional).
  B43 objects: r, claimed_dims [d1, d2, d3], claimed_multiplicity,
    rank_certificates [{"j": j, "rank": rho, "rows": R, "cols": C,
    "kernel": [vectors], "kernel_minor": {"rows": R', "cols": C'}}],
    kerL_basis [12 vectors], kerL_minor {...}, L_rank_minor {...},
    onslice_reference {"multiplicity": 6, "dims": [4, 6, 6]} (report only).
  B44 objects: d0 (polynomial in theta), nonzero_proof {"interval": [...]}.
  B45 objects: v, w, Minv, pip, multiplicity_report (report only).
  Negative controls add: control_id, expected_verdict, expected_tag.
  Errors: unknown field types, missing mandatory fields, wrong lengths,
  non-reduced entries, non-canonical rationals -> ERROR [SCHEMA]; ERROR is
  never CERTIFIED.

7.I Independence and shared dependencies (A4, A6, C5)
  Level: I1 (independent implementation), not blind (N): the implementer
  has seen the expected results.
  Shared with Claude's checker: the paper's definitions (7.A); the frozen
  rs_model.py transcription of S^rho; the B09, B15, B36 certificates
  (p and I come from B36, which used SymPy); the certificate files
  themselves (v, w, Minv, kernel vectors are produced by Claude's generator).
  An error in the paper's definitions or in rs_model.py would be shared,
  not detected.
  Not shared: checker code; arithmetic routines; factorisation and Sturm code.
  To count (pre-registration 7, C4): certify the 4 points AND give the
  pre-stated verdict on every pre-registered negative control (5.1). The
  owner runs it on his PC.


######################################################################
# Part 2 - Package v5, section 9  (lines 764-930 of GEN43_B0_IMPLEMENTATION_PACKAGE_v5_2026-11-28_1915.md, verbatim)
######################################################################
9. INDEPENDENT-CHECKER SPECIFICATION (C4; I1, not blind)
======================================================================
A detailed specification does not establish mathematical correctness.
That needs implementation and independent checking later, under separate
authorization. The checker is written from this section, the paper and the
frozen inputs only; it must not import or reuse gen43_trackb,
gen43_trackb_b0 or any Claude-written checker.

9.A Exact mathematical inputs
  (Unchanged from v2 section 7.A: Clifford matrices, eta, Gamma^{ABC}, F,
  Fslash, X_A with lambda c1 = i lt/16, q = (1 + eps) lt m/3, Ein, S^rho, d0,
  adjS0, M = [Gamma^{0ik}], Bnum_code, P = M^{-1} Bnum_code / d0, L, C1,
  vector ordering, m^2 = 823/142944, w = mu^2 = 823/47648, theta = mu eps,
  the monomial map m^a lt^b eps^c -> (m^2)^((a-b)/2) w^((b-c)/2) theta^c with
  parity check, E(y0) = diag(1, 1, 1/3, 1/3), xi'(tau), r = 1 + tau^2, and
  the four (p, I) pairs. Source: GEN43_B0_IMPLEMENTATION_PACKAGE_v2_
  2026-11-27_2355.md section 7.A, SHA-256 236a9dfa...f9ad, included in this
  planning set. That text is carried into the standalone C4 file verbatim.)
  Added: "Bnum" in the pre-registration is undecided (OQ-1). The checker
  spec defines both objects - Bnum_code (= d0 M P) and d0 P = M^{-1} Bnum_code
  - and does not choose between them.
  (v4) The v3 line "kernel chart K from G5-B06 (needed by O1)" is withdrawn:
  O1 no longer uses B06 (9.J). The checker needs no kernel chart for O1.

9.B Algebraic-number representation
  1 Elements z = (re, im), re, im in Q[theta]; conjugation (re, -im) since
    theta* is real.
  2 [ISOLATION] Sturm count of p on [lo, hi] equals 1, with p(lo), p(hi) != 0.
  3 Irreducibility over Q, used by [FACTOR-IRRED] on the claimed f_theta:
    degree 1 always; degree 2 (a t^2 + c): -c/a not a rational square;
    general degree 2: discriminant not a rational square; even quartic
    a t^4 + b t^2 + c: reducible iff a rational root exists, or b^2 - 4ac is a
    rational square, or there are rationals u != 0, s with s^2 = c/a and
    2 s - u^2 = b/a. (General quartics: rational roots, then the quadratic-
    factor resultant test; not needed for the registered data.)
  4 [FACTOR-DIV], [FACTOR-ROOT], [FACTOR-IRRED] as in section 6.
    Evidence: all four registered p are irreducible over Q (SymPy, evidence
    file), so the correct f_theta is p at every point.
    Field remark: f_theta irreducible over Q with a real root stays
    irreducible over Q(i) (a split g conj(g) would give the real root
    multiplicity 2).
  5 Reduction modulo p (identities) or f_theta (ranks); no inverses.
  6 Zero test modulo f_theta; 7 interval certification by bisection with
    exact sign tests of f_theta, max_refine 200 (as v2).

9.C Chain verification (B42), stages 1-14 as in section 6. Stage 10 depends
  on OQ-1:
    Reading A (proposed in v2, NOT approved): Bnum := d0 P = Minv Bnum_code;
      check  Bnum v - r d0 v == 0,  Bnum w - r d0 w == d0 v  (mod p),
      plus  M Minv == I.
    Reading B: Bnum := Bnum_code; the pre-registered text would then be
      wrong as written, and the correct H12 equations need M:
      Bnum_code v - r d0 M v == 0,  Bnum_code w - r d0 M w == d0 M v.
      This would require an owner-approved correcting addendum.
    The M-form equations are equivalent to (P - r)v = 0, (P - r)w = v under
    either reading (M invertible, d0 != 0); the reading decides only which
    form is "the pre-registered check" and whether Minv is part of the
    certificate. No form is implemented until OQ-1 is decided.

9.D Convention binding. (i) is implemented as k_j == xi_j / E_jj with
  E = diag(b1, b1, b2, b2), i.e. k3 = xi3 (1/b2) (this is the factor B7-08
  mutates); (ii) xi == xi'(tau); (iii) k* = (20/99, 0, 3, 0) gives
  xi* = (20/99, 0, 1, 0), and xi* == xi'(1/10) * 100/99.

9.E Dependency binding. Fields inside objects (top level carries only the
  frozen schema's fields plus depends_on and input_hashes):
    objects.dependency_hashes: {claim_id: SHA-256 of the canonical bytes of
      that certificate, as the frozen verifier reports in
      "certificate_sha256" (canon.to_bytes)}
  The handler reads the dependencies from B0_CONTEXT (2.2). Checks: hashes
  equal; B36 (same tau) point.tau, point.w, theta.p, theta.interval equal the
  B0 values exactly; B45's pi' in claim_id equals objects.pip. Mismatch or
  missing context: INCONCLUSIVE [BINDING]. input_hashes against M0: frozen
  _bind_inputs (ERROR on mismatch). The independent checker reads the
  dependency files from disk and hashes their canonical form the same way.
  (v4) Bound dependency list for every B42-B45 certificate and control:
  G5-B36 (same tau), G5-B03, G5-B09, G5-B15. B06 and B07 are not bound
  (9.J). The independent checker needs no B06/B07 either.

9.J Dependency and provenance register (v4, Correction B)
  Status columns: "bound" = authenticated by hash and content at run time
  by the B0 checker or the frozen verifier; "explanatory" = mentioned in
  prose only, not authenticated, not relied on; "run-time" = established by
  the B0 checker's own verdicts in the same run.
  Local-copy hashes are status V (Claude's local copy only; see 3.1).

  Used by every B42-B45 certificate and control (including O1):
  Item                      Source artifact                           SHA-256 (local copy)                                               Authentication / binding                      Status
  G5-B36 (same tau)         gen43_trackb/stageb/certificates/          see 3.1 (a7aa28ac..., 5250a526..., 7d85899e..., 706b2744...)     dependency_hashes + content (p, I, tau, w)   bound; file V; CERTIFIED P,
                            G5-B36-offslice-crossing-tau=<t>-...json                                                                   via B0_CONTEXT; depends_on in verify_batch    re-established in the run
  G5-B03-reduction-LP-C1L   same folder                               823971bc802c536c9b3448eb50ce76b20192b3d045367b9af780fccc302658f2  dependency_hashes; depends_on                 bound; file V; CERTIFIED P
  G5-B09-dispersion         same folder                               2aef1318a7492903d0ffa88f25665e7e5f1cb55a2b03d4ac8cd032a03ea33bc0  dependency_hashes; depends_on                 bound; file V; CERTIFIED P
  G5-B15-parity             same folder                               0fb9667dfb4ac06ca82dcb45146a59988a1c035ca97f1ee979da67a824ad1fb0  dependency_hashes; depends_on                 bound; file V; CERTIFIED P
  frozen inputs rs_model.py frozen bundle 5d92969c...                 76cdd39e6b7ef4cb71390e6b0303e6e008b55f0f206a1c39de3e3bd2ca2310aa  input_hashes vs M0 (frozen _bind_inputs)      bound; V
   and RESTRICTED_SYMBOL_PROOF.md                                     783ce5e7ff431207756ecafee867bbf021b3ed567fc87732a45b6ed765754251

  Additionally for O1:
  positive G5-B42 tau=11/100 B0 certificate (does not exist yet)      A (created at build)                                               (v5) DIRECT MATHEMATICAL BASELINE of O1:      run-time; UNVERIFIED until run
                                                                                                                                       O1 copies its instance fields and v; the
                                                                                                                                       link is checked by T-O1LINK (field
                                                                                                                                       equality, recorded parent SHA-256,
                                                                                                                                       same-batch CERTIFIED). Test-level linkage,
                                                                                                                                       NOT a verifier depends_on binding. The
                                                                                                                                       positive's own dependencies (B36, B03,
                                                                                                                                       B09, B15, frozen inputs) stay in force
                                                                                                                                       and are bound for it, and, copied, for O1.
  generator's ker L basis   generate_b0.py output (SymPy)            A                                                                 not proof; pre-check only                     not relied on
  G5-B06-kernel-chart       same folder                               af8a04f4b908dec6d3cced26a857b358a2bd57d0d27800045eb68cee20209857  none                                          explanatory only; file V;
                                                                                                                                                                                     CERTIFIED P; not bound
  G5-B07-restricted-PK-KA   same folder                               5c1603beeb4f91513d1f50074218e15be31f13e38eca3bddac2524b010dbb981  none                                          explanatory only; file V;
                                                                                                                                                                                     CERTIFIED P; not bound
  G5-B36 restricted ranks   B36 (above)                               as above                                                          none for this purpose                         explanatory only (existence)
   [12, 8, 7, 7]

  Why B06/B07 need not be bound: O1's intended properties (L n = 0,
  (P - r) n != 0) are proved at run time by the B0 checker's own stages
  ([CHAIN-b] pass, [CHAIN-c] fail) together with the positive certificate.
  B06/B07/B36-ranks only predict, before the build, that a suitable n
  exists. If that prediction failed, the generator would report O1 as not
  constructible; nothing about B0's correctness would rest on them.
  Hosted copies (GitHub, Zenodo) and the owner's copies of B06 and B07: A.

9.F Structure (as v2 7.F): B = Bnum_d0P - r d0 I under reading A, or
  Minv (Bnum_code - r d0 M) under reading B - the same matrix, d0 (P - r);
  ranks of B, B^2, B^3 by 9.G; claimed dims and multiplicity compared, not
  hard-coded; stabilisation; full identity L Bnum = d0 C1 L; P ker L in
  ker L with a 12-vector basis; pi' = 1 collision report-only.
  Note (F-8): at pi' = 1/2, ker(P - r) is contained in ker L.

9.G Ranks: exact rank = nonzero rho x rho minor (lower bound) plus
  n - rho independent kernel vectors (upper bound); fraction-free
  determinants; intervals containing 0 after max_refine -> INCONCLUSIVE.
  Minor rule: generator's first nonzero lexicographic choice, recorded; the
  checker verifies the recorded minor only.

9.H Certificate schema (corrected, F-9)
  Top level (frozen REQUIRED plus binding fields):
    schema_version "gen43-cert/1"; claim_id; claim_type (one of the four
    "g5_..." names); system "G-5"; coefficient_representation {"type": "QQI"};
    objects; depends_on; input_hashes; generator; verdict_generator.
    Canonical JSON (no floats; rationals as strings).
  objects (all B0 fields): b0_checker_version "gen43-mv-b0/0.8.0";
    scope "POINTWISE"; model; point {tau, w, pip}; theta {p, interval,
    f_theta, max_refine}; covector {k, xi, k_ref, xi_ref, tau_ref};
    dependency_hashes; and per type:
    B42: r, v, w, nonzero_v_index, nonzero_proofs, and Minv only if OQ-1
         chooses reading A.
    B43: r, claimed_dims, claimed_multiplicity, rank_certificates,
         kerL_basis, kerL_minor, L_rank_minor, onslice_reference (report).
    B44: d0, nonzero_proof.   B45: v, w, pip, multiplicity_report (report).
    Controls add control_id, expected_verdict, expected_tag.
    (v5) O1 also adds objects.o1_perturbation {n, basis_index, source} and
    objects.o1_parent {claim_id, certificate_sha256} (7.1 O1). The B0
    handler ignores both (they are read only by T-O1LINK); the frozen
    verifier allows extra fields.
  The optional claimed_d0 field of v2 is removed (no control or criterion
  needed it once SF was redesigned).
  Number formats as v2 (rationals "a/b"; Gaussian [re, im]; polynomials low
  degree first; 0-based index sets).

9.I Independence and shared dependencies: as v2 7.I. Planned level I1, not
  blind. Shared: paper definitions; rs_model.py; B03, B09, B15, B36 (v4:
  B06, B07 removed; they are explanatory only, 9.J);
  SymPy (generator, and the planning evidence in this revision); the
  certificate contents. Not shared: checker code and arithmetic.

======================================================================

######################################################################
# Part 3 - Pre-registration v2, Addendum 1 (whole file, verbatim)
######################################################################
GEN43 B0 - PRE-REGISTRATION v2, ADDENDUM 1
Clarification of the Bnum convention

Date: 2026-11-28
Status: CANDIDATE TEXT FOR OWNER APPROVAL (not yet approved)
Owner decision: OQ-1, Option A selected
Controlling document: GEN43_B0_PREREGISTRATION_v2_2026-11-27_2230.md
  SHA-256 f777f7a1bb79e312980f01d95a146a69857a53fe673ad2d8a44195b3cdc253c1
Candidate planning baseline: GEN43_B0_IMPLEMENTATION_PACKAGE_v5_2026-11-28_1915.md
  SHA-256 ca147b3b12b5ae78463c00f1481f572c0b1b544eb916ce10a18719c1603e9ad0
Supersedes the candidate text GEN43_B0_PREREGISTRATION_v2_ADDENDUM_1_2026-11-28_1945.md
  (kept unedited; SHA-256 0f8d5f02e277d545176ba7c4302c0b15972be5f76bd5cf996c8d5a8708173d3c).
  Changes: the [R-1] paragraph (section 3) now names the frozen source by path,
  hash and lines, and section 6 item 1 adds the entrywise comparison with the
  frozen Mmat. Nothing else changed.
Source of this text: the owner's draft of 2026-11-28 19:12 (saved unedited as
  GEN43_B0_PREREG_v2_ADDENDUM_1_DRAFT_AS_RECEIVED_2026-11-28_1912.txt), with the
  notation written out in plain text and one addition marked [R-1] (review note
  GEN43_B0_ADDENDUM_1_REVIEW_NOTE_2026-11-28_1940.md; source verification
  GEN43_B0_ADDENDUM_1_SOURCE_VERIFICATION_REPORT_2026-11-28_2000.md).

1. Purpose
This addendum resolves OQ-1: the meaning of the symbol Bnum in section 5.2(c)
of pre-registration v2, where it is used without a definition.
Two related matrices exist in the project:
  (1) the operator obtained by clearing the denominator of P;
  (2) the code-level matrix assembled before multiplication by M^{-1}.
This addendum states which one the pre-registered symbol Bnum denotes.

2. Owner-selected convention (Option A)
  Bnum := d0 * P,   equivalently   Bnum = M^{-1} * Bnum_code,
  where the code-level matrix is   Bnum_code := d0 * M * P.
Here:
  - P is the paper's operator (paper section 5.1);
  - M = [Gamma^{0ik}]_{ik}, the fixed 16x16 matrix of the paper's convention;
  - d0 = det S^0;
  - Bnum_code is the code-level numerator matrix (the code's G5.Bnum);
  - Bnum is the denominator-cleared operator used in the pre-registered chain
    equations.
So Bnum in pre-registration v2 section 5.2(c) means d0 P, not d0 M P.

3. Exact inverse-matrix requirement
The checker uses an exact inverse Minv of M. It is never obtained by
floating-point arithmetic or an approximate numerical inverse.
The implementation constructs or independently verifies an exact Minv with
    M * Minv = I_16   and   Minv * M = I_16,
and the checker verifies both identities exactly.
The project records det M = 81 (certificate G5-B00-clifford). This value is
checked independently against the exact M used by the B0 checker. Minv may be
constructed as Minv = adj(M) / 81, provided the determinant and both inverse
identities are verified.
The entries of Minv lie in the project's exact coefficient field Q(i).
Minv is a constant matrix. No modular or quotient-ring inversion is
authorized or needed to obtain it.
[R-1] Sign of M. M is built entrywise as Gamma^{0ik}, with
  Gamma^0 = i s3 (x) s0, Gamma^1 = s1 (x) s1, Gamma^2 = s1 (x) s2,
  Gamma^3 = s1 (x) s3, Gamma^4 = s2 (x) s0 (Pauli matrices s0..s3),
  Gamma^{abc} = Gamma^a Gamma^b Gamma^c for distinct indices and 0 otherwise,
  and M[4(i-1)+s][4(k-1)+t] = (Gamma^{0ik})[s][t] for i, k = 1..4, s, t = 0..3
  (zero blocks when i = k).
The checker verifies, entry by entry and exactly:
  (a) M equals this construction;
  (b) M = -Mmat, where Mmat is the matrix of the frozen source
      rarita-schwinger-off-slice/scripts/rs_model.py (SHA-256
      76cdd39e6b7ef4cb71390e6b0303e6e008b55f0f206a1c39de3e3bd2ca2310aa,
      line 74: Mmat[i][j] = Gamma^{a0k} with a = i//4 + 1, k = j//4 + 1);
      equivalently M equals that file's MMmat (line 75).
Mmat must never be used in place of M.
The determinant check does not fix the sign of M: det(-M) = det M for a 16x16
matrix. The entrywise checks (a) and (b) are the controlling sign checks.
Source verification before this addendum (planning evidence, not B0):
M = -Mmat holds entrywise from the frozen lines and from an independent exact
construction; see the source-verification report named above.

4. Controlling chain equations
Section 5.2(c) of pre-registration v2 is unchanged in substance. With the
clarified definition, the checker verifies, reduced modulo the registered
polynomial p:
    Bnum v - r d0 v = 0
    Bnum w - r d0 w = d0 v.
Substituting Bnum = d0 P gives
    d0 (P - r I) v = 0,    d0 (P - r I) w = d0 v.
Because the pre-registered condition d0 != 0 holds at the selected algebraic
root, these are equivalent to
    (P - r I) v = 0,       (P - r I) w = v.
The other chain requirements still apply: L v = 0, L w = 0, v != 0.
No chain requirement is removed or weakened.

5. Equivalent code-level M-form
For an independent consistency check, the checker also verifies
    Bnum_code v - r d0 M v = 0
    Bnum_code w - r d0 M w = d0 M v.
These follow by multiplying the controlling equations by M. They are
supplementary consistency checks; they do not replace the controlling
definition or the section 5.2(c) equations. The equivalence rests on the exact
identities of section 3.

6. Certificate and checker consequences
The checker:
  1. constructs the exact M and checks it entrywise against the Gamma^{0ik}
     construction and against -Mmat of the frozen rs_model.py (section 3, [R-1]);
  2. constructs or obtains the exact Minv;
  3. verifies M Minv = I_16;
  4. verifies Minv M = I_16;
  5. verifies det M = 81 exactly;
  6. reconstructs Bnum_code from the authenticated mathematical inputs;
  7. forms Bnum = Minv * Bnum_code;
  8. verifies the section 5.2(c) equations modulo p;
  9. verifies the M-form equations as a consistency check;
  10. verifies d0 != 0 at the selected algebraic root.
The checker does not trust a certificate-supplied Bnum, M or Minv without
reconstructing it or independently validating the identities above.
The exact-arithmetic and coefficient-field requirements of pre-registration
v2 remain controlling.

7. Preserved requirements
This clarification does not change: the target chain equations of
pre-registration v2 section 1; the registered points and parameters; the
defining polynomials and isolating intervals; the convention-binding
requirements; the d0 != 0 requirement; exact arithmetic; the independent-
checker requirement; the negative controls; the planted bugs; the
additive-only architecture; the no-existing-file-edits rule; the pointwise /
neighbourhood distinction; the evidence and independence classifications.
Pre-registration v2 itself is not edited and keeps its SHA-256.

8. Timing and authorization
This clarification is recorded before any B0 implementation, certificate
generation or execution. No B0 result has been generated or examined under
either interpretation.
This addendum must be approved and hashed before any B0 build begins.
Approving it resolves OQ-1 only. It does not authorize implementation or
execution. Separate owner authorization is still required for:
  1. final implementation specification approval;
  2. B0 implementation;
  3. B0 execution and certificate generation;
  4. negative-control and planted-bug execution;
  5. any release or publication.

Owner decision recorded: Option A selected.
Owner approval of this addendum text: PENDING.
SHA-256 of this file: recorded in the planning index once the owner approves
this text unchanged. (A hash cannot be stated inside the file it covers.)

######################################################################
# Part 4 - Amendment 1 rev 4, whole file, verbatim (part A is the change; B-D are context)
######################################################################
GEN43 B0 - PACKAGE v5, AMENDMENT 1 (PROPOSED, revision 4) (2026-11-28 20:30)

Status: PROPOSED. Owner approval PENDING. Takes effect only if the owner
approves both this amendment and pre-registration v2 addendum 1. Package v5
stays frozen (ca147b3b...9ad0).
Supersedes revision 3,
GEN43_B0_IMPLEMENTATION_PACKAGE_v5_AMENDMENT_1_PROPOSED_2026-11-28_2015.md
(kept unedited; SHA-256 e5241218c4bd8ef7baec47ecb9cacc2bec86bac4bb2e7eb574a4bfc02c4967d1),
which superseded revision 2 (..._2000.md, 9cdfd3e19441a6e460887e39ac1ad6ec135dbddde2f3fe2d94b18fb7f445869a)
and revision 1 (..._1945.md, 2bde59936a00292bba075a6f89a11bfaeafd9f1f68ffed5d3f13bf2d8c2c7eed).
Revision 4 changes only: U-15 now lists T0-T7 (and keeps T8, T9 as planned
mutation assertions); change log entry in section D.
Revision 3 added only: representation binding of the Gamma matrices ([M-CONST]
check (0) and T-MINV assertions T0, T9), and the change log in section D.
Revision 2 added: the frozen-source comparison in [M-CONST]; exact T-MINV
assertions; a source-provenance register (section B); U-15/U-16 restated.
Applies with: addendum 1 candidate text
GEN43_B0_PREREGISTRATION_v2_ADDENDUM_1_2026-11-28_2000.md.

A. CHANGES TO v5 IF APPROVED
  v5 section       Change
  11 OQ-1          OPEN -> RESOLVED (Option A), effective only on owner approval of
                   addendum 1. Until then OQ-1 stays OPEN.
  6 stage 10       [CHAIN-c]: the reading-A equations (Bnum = Minv Bnum_code) plus
                   the M-form as a consistency check; both must hold.
  6 new stage 9a   [M-CONST], before [CHAIN-b]. Exact checks, each REFUTED on failure:
                     (0) each checker Gamma^A (A = 0..4) equals, entry by entry,
                         the registered matrix listed in T0 below (the
                         representation of v5 9.A and rs_model.py lines 25-26);
                     (a) M equals the Gamma^{0ik} construction entrywise
                         (addendum 1, section 3 [R-1](a));
                     (b) M equals -Mmat of the frozen rs_model.py entrywise
                         ([R-1](b)); the checker builds Mmat with its own
                         transcription of the frozen file's line-74 rule
                         (Mmat[i][j] = Gamma^{a0k}) and its own Clifford matrices.
                         It does not execute frozen code. The rule's source is
                         rs_model.py, whose bytes are bound by the M0 input hash;
                     (c) M Minv = I_16;
                     (d) Minv M = I_16;
                     (e) det M = 81.
                   Later stage numbers shift by one; tags are unchanged, so control
                   and test expectations are unaffected.
  9.C              Reading A is the controlling form; Reading B kept as history.
                   Minv is built by the checker (adj(M)/81 or exact Gauss-Jordan
                   over Q(i) on the constant matrix); a certificate-supplied Minv,
                   if present, must equal it entrywise.
  9.H              B42 objects.Minv optional; checked against the checker's Minv.
  8.2 new B7-20    "use the frozen Mmat (= -M) in place of M". Detectors: [M-CONST]
                   (a)/(b) (verdict-level on all positive B42: CERTIFIED ->
                   REFUTED). The det check (e) alone would not detect it
                   (det(-M) = det M). PLANNED.
  8.2 new B7-21    "skip Minv M = I". EQUIVALENT mutant: for square matrices over
                   a field, M Minv = I implies Minv M = I. Both identities stay
                   required by addendum 1; (d) is not claimed as an independent
                   detection test. Reported as equivalent, never as caught.
  7.3 new T-MINV   synthetic-free unit test (constant matrices only), assertions:
                     T0 representation binding: each checker Gamma^A equals the
                        registered matrix below in all 16 entries (exact Q(i);
                        rows listed top to bottom, entries left to right):
                          Gamma^0 = [ i  0  0  0;  0  i  0  0;  0  0 -i  0;  0  0  0 -i]
                          Gamma^1 = [ 0  0  0  1;  0  0  1  0;  0  1  0  0;  1  0  0  0]
                          Gamma^2 = [ 0  0  0 -i;  0  0  i  0;  0 -i  0  0;  i  0  0  0]
                          Gamma^3 = [ 0  0  1  0;  0  0  0 -1;  1  0  0  0;  0 -1  0  0]
                          Gamma^4 = [ 0  0 -i  0;  0  0  0 -i;  i  0  0  0;  0  i  0  0]
                        These are the explicit entries of v5 9.A:
                        Gamma^0 = i s3 (x) s0, Gamma^1 = s1 (x) s1,
                        Gamma^2 = s1 (x) s2, Gamma^3 = s1 (x) s3,
                        Gamma^4 = s2 (x) s0, with s0 = [1 0; 0 1],
                        s1 = [0 1; 1 0], s2 = [0 -i; i 0], s3 = [1 0; 0 -1] and
                        (A (x) B)[2a+b][2c+d] = A[a][c] B[b][d] (0-based).
                        The table is written into the test, not taken from the
                        checker's own code, so a wrong Kronecker order or a
                        different but Clifford-valid representation fails T0.
                        Why T0 is needed: the Clifford relations (T1) hold for
                        every representation S Gamma^A S^{-1}, and M changes
                        with S; only T0 pins the registered one. (The table was
                        derived from the definitions for this document; that
                        derivation is not a run of T0.)
                     T1 the checker's Clifford matrices satisfy
                        {Gamma^a, Gamma^b} = 2 eta^ab I exactly;
                     T2 checker M == Gamma^{0ik} construction, all 256 entries;
                     T3 checker M == -Mmat built by the line-74 rule, all 256
                        entries; and M != Mmat;
                     T4 the diagonal 4x4 blocks of M are zero;
                     T5 det M == 81 and det(-M) == 81 (documents that the
                        determinant does not fix the sign);
                     T6 M Minv == I_16 and Minv M == I_16;
                     T7 81 * Minv has Gaussian-integer entries;
                     T8 B7-20 mutant (Mmat in place of M) fails T2/T3.
                     T9 a mutant using a different Clifford-valid representation
                        (e.g. Gamma^A -> -Gamma^A for all A, or the other
                        Kronecker order) passes T1 but fails T0.
                   B7-20 and B7-21 entries above are unchanged.
                   Specification only; not executed.
  14 new U-15      matrix-convention acceptance requirement for the B0 checker
                   (at build): its Gamma matrices, M and Minv pass every
                   acceptance assertion of T-MINV:
                     T0 exact registered Gamma representation (entrywise);
                     T1 Clifford relations;
                     T2 M = Gamma^{0ik}, entrywise;
                     T3 M = -Mmat, entrywise (and M != Mmat);
                     T4 zero diagonal 4x4 blocks;
                     T5 det(M) = det(-M) = 81;
                     T6 M Minv = I_16 and Minv M = I_16;
                     T7 81 Minv has Gaussian-integer entries.
                   The mutation assertions T8 (B7-20: wrong-sign M fails T2/T3)
                   and T9 (a Clifford-valid alternative representation passes
                   T1 but fails T0) stay in the planned T-MINV suite. None of
                   T0-T9 has been executed; U-15 stays UNVERIFIED until the
                   authorized run.
  14 new U-16      G5-B00-clifford's CERTIFIED verdict and step1_slice_regression's
                   result are recorded outputs (P), not re-run.
  13/17 log        recorded as v5 amendment 1 (revision 2).

B. SOURCE-PROVENANCE REGISTER FOR THE M CONVENTION (additions to v5 9.J)
  Status: V = local copy hashed/computed by Claude in this session; P = recorded
  output, not re-run; A = not verified. "Bound" = authenticated at run time.
  Item                                    SHA-256 (local copy)                                               Role                                   Status
  rarita-schwinger-off-slice/scripts/     76cdd39e6b7ef4cb71390e6b0303e6e008b55f0f206a1c39de3e3bd2ca2310aa  CONTROLLING frozen definition: line 74  V; bound at run time
   rs_model.py (in frozen bundle                                                                             Mmat = Gamma^{a0k}, line 75 MMmat =    (M0 input hash)
   5d92969c...)                                                                                              -Mmat = paper M, line 14 sign note
  gen43_trackb/mv/g5.py                   4c4fbf0ba37bc6d920daa5a7a369e569602a58b4f45da696f276937c15c1a442  stdlib transcription (MM_const,       V; existing code,
                                                                                                             MM_code_def); B0 imports read-only     not edited
  gen43_trackb/mv/g5_claims.py            908d0e05d7ce48cb162eef154a884c1322e6525099bb8e4c9fa05974a92da7dd  handler of G5-B00 (lines 180-195)      V
  gen43_trackb/stageb/certificates/       ee72a50e2db7e645a0bc8b83ca7e5491defa0a548b989a1b60f6d0ac614844e8  certifies paper M = MMmat transcription V (file);
   G5-B00-clifford.json                                                                                      and det M = 81                         CERTIFIED P
  reference_outputs/deterministic/        0a5591eb01c57a95dc9929f7dfa9f616b5a59d47aa99810d7f4468b03c551ff6  records G5-B00 hash and all certified  V (file); content P
   stage_b_report.json
  reference_outputs/b66_build_machine/    308647246a374c57a19f32028b0f0f7363ad177920a9565067b08b4b6390ffd1  console line "G5-B00-clifford CERTIFIED" V (file); content P
   stageb_console.txt
  rarita-schwinger-off-slice/scripts/     16a719132e154832c1bb6a321762d0aec1e7303ee2043c44545355cf9d750e0b  frozen cross-check (lines 145-146)     V (file); result P
   step1_slice_regression.py
  gen43_trackb/stageb/g5_model.py         40d8a499aea8235b06dc9a10542f7bf7d16f05b31acb13afd6489339704cae2e  generator: self.MM = paper M (line 65)  V
  Planning evidence (not B0): GEN43_B0_PLANNING_EVIDENCE_ADDENDUM_2_M_SIGN_2026-11-28_1955.txt
    (3cc53f06...1ca4): M = -Mmat entrywise from the frozen lines and
    independently; det M = 81; both inverse identities; 81 Minv in Z[i].
  Owner's copies, GitHub and Zenodo copies of all of the above: A.

C. NOT CHANGED
  Everything else in v5, including O1 (T-O1LINK already uses the M-form), the
  nine pre-registered controls, the eight pre-registered planted bugs, B7-06,
  T-IRRED, the additive architecture and the no-existing-file-edits rule.
  The readiness register's item 1 (OQ-1) moves to RESOLVED only after owner
  approval of addendum 1.

D. CHANGE LOG
  Revision 4 (2026-11-28 20:30), per "GEN43 B0 - FINAL ACCEPTANCE-CRITERIA
  ALIGNMENT" (owner message 19:27, saved as
  GEN43_B0_ACCEPTANCE_ALIGNMENT_DIRECTIVE_2026-11-28_2025.txt):
    A, 14 U-15      "pass T1-T7" -> explicit list T0-T7; T8, T9 kept as
                    planned mutation assertions; not executed               C
    header          revision 4 status and supersession                      T
    D               this entry                                              T
    Consistency search: no other current reference to "T1-T7" in this
    amendment or the current index. The rev. 3 and rev. 2 change-log entries
    ("T1-T8 kept", "T-MINV T1-T8") describe what those revisions did and are
    left as history.
  Revision 3 (2026-11-28 20:15), per "GEN43 B0 - FINAL MINOR DOCUMENTATION AND
  TEST-SPECIFICATION CORRECTIONS" (saved as
  GEN43_B0_MINOR_CORRECTIONS_DIRECTIVE_2026-11-28_2010.txt):
    A, 6 stage 9a   [M-CONST] check (0) added: Gamma^A equal the registered
                    matrices entrywise                                       C
    A, 7.3 T-MINV   T0 added with the explicit registered matrices and the
                    Kronecker convention; T9 added (Clifford-valid but wrong
                    representation passes T1, fails T0); T1-T8 kept           C
    header          revision 3 status; approval PENDING                       T
    D               this change log                                          T
  Not changed in revision 3: all other text of revision 2, including the
  Clifford-relation check, M = Gamma^{0ik}, M = -Mmat, det M = 81, both inverse
  identities, B7-20 and the B7-21 equivalent-mutant classification.
  Revision 2 (20:00): frozen-source comparison, T-MINV T1-T8, provenance
  register, U-15/U-16.  Revision 1 (19:45): first proposal.

GEN43 B0 - IMPLEMENTATION PACKAGE v5 (2026-11-28 19:15)

Owner: Sam DeRenzis    Implementer: Claude    AI reviewers: ChatGPT, Perplexity
STATUS: PLAN ONLY. NOTHING HAS BEEN BUILT OR EXECUTED.
Implementation authorization: NOT GRANTED. Execution authorization: NOT GRANTED.
Supersedes: GEN43_B0_IMPLEMENTATION_PACKAGE_v4_2026-11-28_0040.md (kept unedited;
            SHA-256 5b3ff51a261fb59b9e070ef20a0dec85ab62fe1548021a85ac7911070dbcaf04).
v5 is v4 with one clarification only: the O1-to-positive-B42 linkage
(directive "GEN43 B0 - FINAL O1 LINKAGE CLARIFICATION", saved as
GEN43_B0_O1_LINKAGE_DIRECTIVE_CHATGPT_2026-11-28_1905.txt). Changed passages:
sections 2.2, 6 (stage trace), 7.1 O1, 7.4 (new unit test T-O1LINK), 9.J,
14 (U-3, U-3b, U-13, U-14), 17 (v4 -> v5 change log). Everything else is v4.

v4 header (kept for reference):
Supersedes: GEN43_B0_IMPLEMENTATION_PACKAGE_v3_2026-11-28_0015.md (kept unedited;
            SHA-256 bd997ca7b7c640bca0858899def01250fcd2aa6edd2a61ff408957eaf726f99e).
v4 is v3 with two targeted corrections only (directive "GEN43 B0 - FINAL
TARGETED CORRECTION DIRECTIVE", saved as
GEN43_B0_FINAL_TARGETED_CORRECTION_DIRECTIVE_CHATGPT_2026-11-28_0030.txt):
  Correction A - B7-06 / O6 mutated path (sections 0, 7.1 O6, 8.1 B7-06,
                 14, 16).
  Correction B - O1 dependency provenance (sections 0, 2.2, 7.1 O1, 9.E,
                 new 9.J, 14, 16).
Section 16 is the v3 -> v4 change log; section 13 (v2 -> v3) is unchanged.
v3 header for reference: responded to "GEN43 B0 - FINAL PLANNING CORRECTION
DIRECTIVE" (saved as GEN43_B0_FINAL_CORRECTION_DIRECTIVE_CHATGPT_2026-11-28_0005.txt).
Evidence files: GEN43_B0_PLANNING_EVIDENCE_2026-11-28_0010.txt and
            GEN43_B0_PLANNING_EVIDENCE_ADDENDUM_2026-11-28_0035.txt (exact SymPy
            computations on registered inputs and synthetic polynomials,
            verifier source facts, B06/B07 local-copy hashes; planning
            evidence only, not B0 execution).
Controlling document: B0 pre-registration v2 (f777f7a1...53c1). It wins any
            conflict. Nothing here changes it; proposed changes are listed as
            proposed owner-approved addenda (section 11).

Design kept from v2 (not redesigned): additive add-on package; no existing
file edited; independent checker separated; R1/R2; POINTWISE scope only.

Contents
  0  Response summary (C-1 to C-5, clarifications 6A-6D)
  1  Findings register (v2 findings, status updated; new F-8 to F-12)
  2  Architecture, and the handler-registration assumption (C-5)
  3  Release plan, provenance and hashes
  4  Addenda 1-3 mapping
  5  Compliance matrix (pre-registration v2)
  6  Checker stages and failure tags
  7  Negative-control matrix
  8  Planted-bug matrix
  9  Independent-checker specification (I1, not blind)
  10 Resolved Q1-Q6
  11 Open-question register
  12 Commands
  13 Change log (v2 -> v3)
  14 UNVERIFIED assumptions
  15 Statement

======================================================================
0. RESPONSE SUMMARY
======================================================================
C-1 O1 and O3 were the same perturbation (w + e1). Fixed. O1 is now
    w + n with L n = 0 and (P - r) n != 0. (v4, Correction B: n now comes
    from the generator's own ker L basis, and its properties are established
    at run time by the checker's own verdicts; B06/B07/B36-ranks are only an
    explanatory existence argument. See 7.1 O1 and 9.J.) O3 stays w + e1,
    and L e1 != 0 is shown by hand. O1 passes [CHAIN-b] and first fails
    [CHAIN-c]; O3 first fails [CHAIN-b]. The run-time demonstration is
    pending the build.
    Same defect found in O2 and fixed: with v := 0 alone, the chain
    equation (P - r) w = v also fails, so O2 did not isolate the v != 0
    check. O2 is now v := 0, w := v_old (only [NONZERO-v] fails).
C-2 O6 used [0, 1], which holds exactly one root of p at tau = 11/100
    (review was right). Exact Sturm counts (evidence file): [0, 2] holds 2
    roots; p(0) != 0 and p(2) != 0. O6 is now [0, 2]. [ISOLATION] comes before
    [BINDING] in the fixed check order, so O6 is rejected at [ISOLATION],
    not by a binding mismatch.
C-3 SS-2 could be rejected at divisibility. Fixed by splitting [FACTOR]
    into [FACTOR-DIV], [FACTOR-ROOT] and [FACTOR-IRRED]. All four registered
    polynomials are irreducible over Q (evidence file), so their only
    non-constant divisor is p itself: no registered certificate can reach
    [FACTOR-IRRED] with a reducible factor. The test is therefore the synthetic
    unit test T-IRRED, (theta^2 - 2)(theta^2 - 3) on [7/5, 3/2], which passes
    DIV and ROOT and is rejected only at IRRED (evidence file). B7-11 is
    planned against T-IRRED, not claimed caught.
C-4 Bnum reading: kept OPEN as OQ-1 (section 11), with the exact decision,
    the options, and every equation and identity that depends on it.
    Nothing implements either reading.
C-5 Handler registration: checked against the frozen verifier source
    (verifier.py d4829a72..., "gen43-mv/0.7.3-B6.6"). Status:
    SOURCE-VERIFIED, RUNTIME UNVERIFIED (section 2.2). The check found that the
    v2 schema ("gen43-cert/1-b0", representation "QQI_theta") would have been
    rejected as ERROR; corrected to "gen43-cert/1" and "QQI" (F-9). It also
    found that an input-hash mismatch is ERROR in the frozen verifier, not
    INCONCLUSIVE; control SC corrected (F-10). A compliant fallback is given
    in 2.3.
6A  A6: the blind chain review C1 is a PLANNED I2-B classification; no
    independent derivation exists yet (section 4).
6B  B7-08 mapping corrected (F-11): the mutant changes the 1/b2 factor in the
    checker's convention test; positives fail, O7 does not distinguish it, and
    a new supplementary control SS-9 (k3 = b2 xi3) shows it at verdict level.
6C  Hash table: V now says exactly what was hashed (a local copy in this
    session), and that this does not verify the owner's copies or hosted
    copies (section 3.1).
6D  Section 9 states that the specification does not establish
    mathematical correctness.
v4 Correction A (B7-06): with [ISOLATION] skipped, O6 does not reach
    [BINDING]. It is stopped at [FACTOR-ROOT] (stage 4): f_theta = p, and
    p(0) > 0, p(2) > 0 exactly (evidence addendum), so there is no sign
    change on [0, 2]. The verdict changes from INCONCLUSIVE (correct checker,
    [ISOLATION]) to REFUTED (mutant, [FACTOR-ROOT]). B7-06 is therefore
    detected by O6 at VERDICT level (planned, not yet run). v3's
    "tag-level only" statement for B7-06 was wrong.
v4 Correction B (O1): O1 no longer uses B06 or B07 to build or to justify
    the control. The generator takes n from its own exact basis of ker L,
    and the proof-bearing checker itself establishes L n = 0 and
    (P - r) n != 0 when it processes O1, given that the positive B42 at
    tau = 11/100 is CERTIFIED in the same run. O1's one bound dependency is
    that positive certificate (plus the dependencies every B42 has). B06,
    B07 and B36's restricted ranks appear only in an explanatory existence
    argument; they are not bound and not relied on (9.J).

======================================================================
1. FINDINGS REGISTER
======================================================================
  ID    Class  Status        Summary
  F-1   C      OPEN (OQ-1)   Reading of "Bnum" in pre-reg 5.2(c); section 11
  F-2   C      kept          identities modulo p; ranks modulo f_theta.
                             Evidence: every registered p is irreducible, so
                             f_theta = p at all 4 points
  F-3   C      kept          multiplicity from kernel stabilisation (9.F)
  F-4   T      kept          theta = mu*eps
  F-5   T      kept          the "Q1-Q10" reference is withdrawn
  F-6   C      kept          SG caught only by binding; char_P control is DR-1
  F-7   C      kept          B7-12, B7-18, B7-19 are not B0 verdict tests
  F-8   C      NEW           At pi' = 1/2, check (b) is implied by check (c).
                             If (P - r)x = y and L y = 0, then by Prop. 5.1(b)
                             (C1 - r) L x = L (P - r) x = L y = 0, and C1 - r
                             is invertible because the eigenvalues of C1 are
                             +-pi' r != r for pi' != +-1. So L v = 0 follows
                             from (P - r)v = 0, and L w = 0 from (P - r)w = v.
                             Consequences: (b) stays (pre-registered; it is
                             what Prop. 5.2 states), but no certificate at
                             pi' = 1/2 can pass (c) and fail (b). A mutant that
                             skips (b) (B7-01) can only be seen at tag level
                             at pi' = 1/2, or at pi' = 1 (C1 - r singular) if
                             a suitable vector exists there (UNVERIFIED, 14).
                             Also: ker(P - r) is contained in ker L at pi' = 1/2.
  F-9   C      NEW (C-5)     Frozen verifier requires schema_version
                             "gen43-cert/1" and representation "QQI" for every
                             g5_* claim. v2's "gen43-cert/1-b0" and "QQI_theta"
                             would be ERROR. Corrected in 9.H.
  F-10  C      NEW (C-5)     Frozen _bind_inputs: an input hash that differs
                             from the M0 record gives ERROR; a G-5 claim
                             without verified input hashes has CERTIFIED
                             lowered to INCONCLUSIVE. SC's expected verdict is
                             now ERROR. B0's own dependency binding (to B36
                             contents) is a B0 rule and gives INCONCLUSIVE.
  F-11  C      NEW (6B)      v2's B7-08 note ("O7 then passes wrongly") was
                             wrong; corrected in 8.1 with SS-9.
  F-12  C      NEW           verify_batch resolves depends_on only within the
                             same batch, and does not compare B36's p and I
                             with the B0 certificate. B0's batch therefore
                             contains all existing certificates plus B0's, and
                             the B0 handler gets dependency contents through
                             an in-memory context (2.2).

======================================================================
2. ARCHITECTURE, AND THE HANDLER-REGISTRATION ASSUMPTION (C-5)
======================================================================
2.1 Layout (unchanged from v2)
  <release root>/
    gen43_trackb/  tools/  reference_outputs/     UNCHANGED, byte-identical to B6.6.1
    gen43_trackb_b0/                              NEW add-on package
      __init__.py   B0_PACKAGE_VERSION = "0.8.0-stageB-B0"
                    B0_CHECKER_VERSION = "gen43-mv-b0/0.8.0"
      __main__.py   python -m gen43_trackb_b0 run ...
      checker.py    handlers g5_explicit_chain (B42), g5_structure_b0 (B43),
                    g5_detS0_point (B44), g5_structure_piprime (B45)
      qitheta.py    Q(i)[theta] arithmetic, Sturm, intervals, factor tests
      register.py   in-memory registration (2.2)
      generate_b0.py  negative_b0.py  run_b0.py
      certificates/   tests/test_stage_b0.py  tests/test_synthetic_b0.py
    tools_b0/  planted_bug_check_b0.py  run_planted_b0.py
               b0_detS0_map.py  b0_manifest.py
    C4_INDEPENDENT_CHECKER_SPEC_<date_time>.md   RELEASE_RECORD_B0_<date_time>.md
    SHA256SUMS.txt
  No existing file is edited. No file is copied (if one ever must be, it gets
  a provenance header with the source path and SHA-256, and is listed).

2.2 What the registration relies on, and its status
  Frozen verifier: gen43_trackb/mv/verifier.py,
    SHA-256 d4829a7288b5236676e4d8976c633586897b3918ca155a41d978e8e352c9cf4a,
    VERIFIER_VERSION "gen43-mv/0.7.3-B6.6" (package "0.7.8-stageB-B6.6.1").
  Interfaces relied on (all read from that source; line numbers of that file):
    I-1 HANDLERS is a module-level dict (line 489), already extended at import
        time by HANDLERS.update(...) from the B3-B6 modules (lines 507-516).
    I-2 verify_one looks the handler up at call time:
        h = HANDLERS.get(cert["claim_type"]) (line 596). So an entry added to
        the dict before the call is used.
    I-3 handler signature h(cert, rep) -> (verdict, reason, details); the
        exceptions Verdict, G5Error and Inconclusive are converted to
        verdicts; any other exception gives ERROR, never CERTIFIED
        (lines 579-626).
    I-4 checks done before the handler: canonical JSON (no floats, string
        keys); REQUIRED fields (line 41); schema_version == "gen43-cert/1"
        (line 40); system in ("G-5", "R-4", "synthetic"); claim_type starting
        "g5_" requires representation type "QQI" (line 601). Extra fields are
        allowed.
    I-5 after the handler: _bind_inputs (line 532): input-hash mismatch with
        the M0 record -> ERROR; G-5 without verified input hashes -> CERTIFIED
        lowered to INCONCLUSIVE.
    I-6 verify_batch (line 659) resolves depends_on only among certificates
        in the same batch; a claim is CERTIFIED only if its whole dependency
        closure is CERTIFIED. It does not compare dependency contents.
    I-7 no existing handler uses the four B0 claim_type names (grep).
  Registration plan:
    register.py imports gen43_trackb.mv.verifier, asserts that none of the
    four B0 names is already a key (I-7), adds the four handlers to
    verifier.HANDLERS, and stops with an error if any assertion fails.
    run_b0.py puts all existing certificates and the B0 certificates in one
    batch (I-6, F-12) and sets an in-memory context
    B0_CONTEXT = {claim_id: certificate} so that the B0 handler can read the
    B36, B03, B09 and B15 certificates it binds to. A B0 handler called
    without the context returns INCONCLUSIVE [BINDING].
    (v4) B06 and B07 are in the batch only as existing certificates; no B0
    certificate or control binds to them (9.J). O1's interpretation uses the
    verdict of the positive B42 tau = 11/100 from the same batch result; that
    is read by the unit test from the batch output, not through B0_CONTEXT.
    (v5) Precisely: O1 does NOT list the positive B42 in depends_on, and its
    handler does not read the positive. The O1-to-positive link is a
    TEST-LEVEL linkage checked by unit test T-O1LINK (7.4): field equality,
    a recorded parent certificate_sha256, and the same-batch verdict. It is
    not a verifier dependency binding. (If O1 listed the positive in
    depends_on, verify_batch would only use it to downgrade a CERTIFIED O1;
    for a REFUTED O1 it would have no effect, so it would add nothing.)
    Source facts used (verifier.py d4829a72..., read-only): each batch result
    carries claim_id, certificate_sha256 (SHA-256 of the canonical
    certificate bytes), verdict, reason, details and input_hashes_status
    (lines 586, 631); claim_ids are unique in a batch, case-insensitive
    (duplicates become ERROR, lines 680-696); verify_batch changes a verdict
    only by downgrading CERTIFIED, and keeps a REFUTED claim's own reason
    and details (lines 745-787).
    The existing results inside that batch must equal the B6.6.1 reference
    verdicts (an extra regression check), as well as the separate unchanged
    run of python -m gen43_trackb stageb.
  Status: SOURCE-VERIFIED (I-1 to I-7 read from the frozen source).
    RUNTIME UNVERIFIED: no code has been run. Evidence that would establish
    it at build: (a) a registration test that imports the unchanged verifier,
    registers a trivial synthetic handler, and gets its verdict from
    verify_one; (b) the SHA-256 of verifier.py and every other existing file
    unchanged after the whole B0 run; (c) the existing 328 verdicts
    byte-identical in the unchanged run.
  This is an architectural proposal checked against source, not verified
  compatibility.

2.3 Compliant fallback (for owner review, used only if 2.2 fails at build)
  run_b0.py would verify the existing certificates with the unchanged
  verify_batch, and the B0 certificates with its own small batch driver in
  gen43_trackb_b0. That driver calls the unchanged verify_one for each B0
  certificate after registration, or, if registration itself fails, calls the
  B0 handler directly and then the unchanged _bind_inputs. It enforces
  depends_on by requiring every named dependency to be CERTIFIED in the
  unchanged batch's results.
  Cost: it re-implements part of verify_batch's dependency logic in new
  code, which would need its own controls (a missing dependency, an
  uncertified dependency, a cycle). It would be a change to the
  pre-registered "CERTIFIED by verify_batch" criterion, so it needs an owner-
  approved addendum before use (OQ-5). No existing file is edited either way.

======================================================================
3. RELEASE PLAN, PROVENANCE AND HASHES
======================================================================
3.1 Hash table
  V = Claude hashed a LOCAL COPY of the file in this session (2026-11-27/28).
      This does not verify the owner's copies, the GitHub-hosted files or the
      Zenodo deposit.
  P = reported from an earlier record; not re-hashed now.
  A = not yet verified; at build time or on the owner's PC.
  A value appearing in a planning document is not itself verification.

  Item                                   SHA-256                                                           Status
  B0 pre-registration v2                 f777f7a1bb79e312980f01d95a146a69857a53fe673ad2d8a44195b3cdc253c1  V
  frozen off-slice bundle (zip)          5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4  V
    inside: scripts/rs_model.py          76cdd39e6b7ef4cb71390e6b0303e6e008b55f0f206a1c39de3e3bd2ca2310aa  V
    inside: audit/RESTRICTED_SYMBOL_PROOF.md 783ce5e7ff431207756ecafee867bbf021b3ed567fc87732a45b6ed765754251  V
  B6.6.1 package (zip)                   7629505fdd64ebf47ed1c9439b2b8e6aa930079e896dc4caa726e191b841dbae  V
  paper main.pdf (local repo copy)       41522f919bed08719fa9ec16314162ad44c1155d3896dcb3f450a4c69adbe3f3  V
  main.pdf against tag v1.0.11's SHA256SUMS (pre-registration 2)              A
  Zenodo v1.0.11, DOI 10.5281/zenodo.24446736                                 P
  B6.6.1 GitHub release asset (tag 463b431) equals 5d92969c... zip            P
  G5-B03-reduction-LP-C1L.json           823971bc802c536c9b3448eb50ce76b20192b3d045367b9af780fccc302658f2  V
  G5-B04-detS0-factorization.json        7c349c5f25b11ab5e6a15537190bee421acca9ea9b30edbfa1de9936609738c1  V
  G5-B09-dispersion.json                 2aef1318a7492903d0ffa88f25665e7e5f1cb55a2b03d4ac8cd032a03ea33bc0  V
  G5-B15-parity.json                     0fb9667dfb4ac06ca82dcb45146a59988a1c035ca97f1ee979da67a824ad1fb0  V
  G5-B36 tau=11/100                      a7aa28ac3d6830fd16e2c5e831d5768c0a0d951ececb2a10652181a821249222  V
  G5-B36 tau=9/100                       5250a526336105368a3bb1e21ff2ba0f30369eb1633f0196bbb3ab1b8e61f4d3  V
  G5-B36 tau=1/20                        7d85899e333e7a945535aef84a2d2dd603cae587a04ed7722c41175f172b2315  V
  G5-B36 tau=1/10                        706b2744b3f57a30222543c2f345ec075b3f12347c1e614c15860d3f8f7a1f72  V
  CERTIFIED status of B03, B06, B07, B09, B15, B36 in B6.6.1 (328 verdicts)   P
  Unchanged code imported by B0:
    gen43_trackb/mv/verifier.py          d4829a7288b5236676e4d8976c633586897b3918ca155a41d978e8e352c9cf4a  V
    gen43_trackb/__init__.py             bfe2cebf00345f6c3e761df19737f56d3a2895c2b8819de1bc73b2c072d2883d  V
    gen43_trackb/stageb/run.py           6ca78fea46058b7a13246cae34e82d6f17eb318d99e9790b0a94d4c2e475ab1b  V
    gen43_trackb/stageb/g5_model.py      40d8a499aea8235b06dc9a10542f7bf7d16f05b31acb13afd6489339704cae2e  V
    gen43_trackb/stageb/bundle_m0.py     6acfd72f7bcc3e8988edf23fcb474d8e56332bfccb5ae9e414627a216a7bea69  V
    gen43_trackb/m0_provenance.py        fe85cfb33e77a0d13accf8e7d3f10b32d062a46abbb96278bc53fc3b70ffd4cd  V
    tools/planted_bug_runner.py          30b9f89b8f27d823626bd2a92489475e3b8f09bc950d92c2b63f1e20a059d9f1  V
    tools/mutation_scan.py               a60a2e7512c1dc2a51b7c1ace55edf41957e6fee70242188336e68e1f703a5a9  V
  Whole unchanged tree against the B6.6.1 SHA256SUMS (build stops on any mismatch)  A
  The owner's own copies of everything above                                  A
  B42-B45 certificates, outputs, runtimes                                     A (do not exist)
  "Local copy" for the code and certificates = Claude's working copy of the
  rarita-schwinger-off-slice-certificates repo as uploaded by the owner on
  2026-11-27; for the zips = the copies in Claude's workspace.

3.2 Release record (unchanged from v2): release id
  GEN43_TRACKB_STAGE_B0_<date_time> (package 0.8.0-stageB-B0); provenance;
  input and certificate hashes; checker versions (gen43-mv-b0/0.8.0 and
  unchanged gen43-mv/0.7.3-B6.6); generator version; shared dependencies;
  measured runtime, peak memory, exit codes and output hashes. Estimates
  (minutes for B0; 35-45 min planted bugs; 40+ min mutation scan; < 1 GB)
  are not evidence.

======================================================================
4. ADDENDA 1-3 MAPPING (as v2, with A6 clarified)
======================================================================
  A1/C1  char_P normalisation, no extra d0             D-report only; DR-1
  A2     POINTWISE / NEIGHBORHOOD on every claim       objects.scope = "POINTWISE"; SS-8
  A3     H3, H12 pending; H2, H4, H11 closed; H8 review B44, B42
  A4     ESTABLISHED = MC + REPRODUCED + I1/I2         report labels; 9.I
  A5     analytic proofs at most AI-REVIEWED           H8, Theorem 4.4
  A6     I0 re-run / I1 implementation / I2 derivation; owner run = I0 (reproduction,
         blind is an attribute                          planned); C4 checker = I1-N
                                                        (planned); C1 blind chain review =
                                                        I2-B (planned). These are PLANNED
                                                        classifications. No independent
                                                        implementation or derivation exists
                                                        yet, and none is claimed.
  A7     multiplicity, kernel dims, P ker L in ker L   B43 (9.F)
  A8     pre-reg hash re-checked                       3.1 (V)
  C2     xi*, k*                                       9.D (iii); SS-4
  C3     no mod-p division                             none in B0
  C4     second verifier from spec only                section 9
  C5     shared dependencies listed                    9.I
  C6     controls for each new check                   sections 7, 8
  C7     328 / 98 / 147 unchanged                      2.2
  R1     selected root; no inversion; residues;         9.B; no inversion in the checker
         intervals; Bezout/projector                    (Bezout/projector: D-report only)
  R2     reject a reducible selected factor             [FACTOR-IRRED]; T-IRRED (synthetic)
  M1     ALL-CROSSINGS method; dC/dtau differs from     not used in B0; note kept for P1:
         dQhat/dx at r                                  dC/dtau = Qhat_x(r(tau)) r'(tau)
                                                        + Qhat_tau(r(tau))
  M2     off-ray outside B0                             10.Q3
  M3     own pre-registration for NEIGHBORHOOD          none in B0

======================================================================
5. COMPLIANCE MATRIX (pre-registration v2)
======================================================================
  Pre-reg  Requirement                                   Where              Status
  1        H3, H12 at the 4 points                       B44, B42           planned
  2        pinned inputs                                 3.1                V / P / A as listed
  3        4 points, same p and I as B36                 9.A, 9.E           planned
  4        xi = E(y0)^T k; xi = xi'(tau); xi*, k*         9.D                planned
  4        3 boundary controls REFUTED                   O7, O8, O9         planned
  5.1      generator SymPy, Q(i)[theta]/(p)              generate_b0.py     planned
  5.2(a)   d0 != 0 at the root                           9.C step 6         planned
  5.2(b)   L v = L w = 0 mod p                           9.C step 3         planned (F-8 note)
  5.2(c)   chain equations mod p                         9.C step 4         BLOCKED on OQ-1
  5.2(d)   v != 0 at the root                            9.C step 7         planned
  5.2(e)   r = 1 + tau^2                                 9.C step 2         planned
  5.2(f)   convention binding                            9.D                planned
  5.2(g)   M0, B36 p and I, depends_on B36 and B03       9.E; 2.2           planned
  5.2      irreducibility not assumed                    9.B (F-2)          planned
  5.3      multiplicity 5, dims (4, 5, 5) at pi' = 1/2    B43, 9.F           planned
  5.3      pi'-invariance incl. pi' = 1                  B45, 9.F           planned
  5.3      P ker L in ker L                              B43                planned
  5.4      det S0 map, report only                       tools_b0           planned
  5.5      the pre-registered negative controls          section 7          planned
  5.6      the 8 pre-registered planted bugs             section 8          planned
  5.7      unit tests; mutation scan on new code         2.1, 12            planned
  6        all B42 CERTIFIED by verify_batch             2.2                SOURCE-VERIFIED path;
                                                                             runtime UNVERIFIED
  6        controls, planted bugs, 328/98/147, mutation  sections 7, 8, 12  planned
  6        owner reproduction                            12                 planned
  7        C1-C4, P1, F5                                 unchanged          planned
  9        no existing file edited; package 0.8.0        section 2          planned

======================================================================
6. CHECKER STAGES AND FAILURE TAGS
======================================================================
Fixed order inside each B0 handler; every reason begins with the tag of the
first failing stage. Then the frozen verifier's own post-checks apply.
  1  [SCHEMA]        fields, types, lengths, reduced entries        -> ERROR
  2  [ISOLATION]     Sturm count of p on I == 1; p(lo), p(hi) != 0  -> INCONCLUSIVE
  3  [FACTOR-DIV]    claimed f_theta divides p exactly over Q       -> REFUTED
  4  [FACTOR-ROOT]   f_theta(lo) f_theta(hi) < 0, and the cofactor
                     p/f_theta has no root in I (Sturm)             -> REFUTED
  5  [FACTOR-IRRED]  f_theta irreducible over Q (9.B.3 tests)       -> REFUTED
  6  [BINDING]       dependency contents and hashes; pi' in id      -> INCONCLUSIVE
  7  [CONVENTION]    (i) k = E(y0)^{-T} xi, (ii) xi = xi'(tau),
                     (iii) reference xi*, k*                        -> REFUTED
  8  [R]             r = 1 + tau^2                                  -> REFUTED
  9  [CHAIN-b]       L v, L w == 0 mod p                            -> REFUTED
  10 [CHAIN-c]       chain equations mod p (form depends on OQ-1)   -> REFUTED
  11 [NONZERO-d0]    d0 != 0 at theta*                              -> REFUTED if d0 == 0 mod f_theta;
                                                                       INCONCLUSIVE if undecided
  12 [NONZERO-v]     named v_j != 0 at theta*                       -> as 11
  13 [STRUCTURE]     B43/B45 rank certificates and claims           -> REFUTED / INCONCLUSIVE (9.F)
  14 [SCOPE]         objects.scope == "POINTWISE"                   -> INCONCLUSIVE
  Then (frozen): _bind_inputs (mismatch -> ERROR [frozen reason "input hash
  mismatch"]); verify_batch dependency closure.
  (v5) Stage trace: every B0 handler returns, in details, the key
  "b0_stages": an ordered list of [tag, "PASS" | "FAIL" | "SKIPPED"], one per
  stage it evaluated, ending at the first FAIL (later stages "SKIPPED").
  Unit tests read this trace, so "[CHAIN-b] PASS" is asserted directly, not
  only inferred from the first-failure tag. The frozen verifier keeps
  details unchanged for REFUTED results (2.2), so the trace survives.
"Detected" (sections 7 and 8) means: the (verdict, tag) pair differs from
its expected value. A detection where only the tag changes is reported as
"tag-level"; where the verdict changes, "verdict-level". The unit tests
assert both verdict and tag.

======================================================================
7. NEGATIVE-CONTROL MATRIX
======================================================================
Columns: ID | exact modification | property tested | expected first failure |
expected verdict | evidence the stage is reached | registered or synthetic.
"Registered" = built from a registered B0 certificate (tau = 11/100 unless
stated). "Synthetic" = a unit-test input, not a registered certificate.
"Stage reached" arguments are mathematical; run-time demonstration happens
only at the authorized build.

7.1 Pre-registered controls (all nine kept)

O1  (v4, Correction B) Modification: w := w + n, where n is the first vector
      of the generator's own exact basis of ker L at tau (computed by the
      generator from L, rational entries since L depends only on xi) for
      which (P - r) n != 0 modulo p. No certificate is used to build n.
      The generator records n, the basis index, and its own pre-checks
      (L n == 0, (P - r) n != 0 mod p). Generator checks are not proof.
    Property: (P - r) w = v (CHAIN-c) with L w = 0 kept.
    How the intended properties are established (proof-bearing, at run time):
      the B0 checker processes the positive B42 (tau = 11/100) and O1 in the
      same batch. Positive CERTIFIED gives L w = 0 and the chain equations
      for w. O1 passing [CHAIN-b] gives L (w + n) = 0, hence L n = 0. O1
      failing [CHAIN-c] gives (P - r)(w + n) != v, hence (P - r) n != 0.
      So the checker's own verdicts on the two certificates authenticate the
      construction. The unit test requires: positive B42 tau = 11/100
      CERTIFIED, and O1 = (REFUTED, [CHAIN-c]). If the positive is not
      CERTIFIED, O1's result is reported as not interpretable.
    Existence of n before the build (explanatory only, not relied on, not
      bound): B07 (P K = K A on ker L), B36 (rank (A - r) = 8 on the 12-dim
      chart) and B06 (K of rank 12) together imply that (P - r) is nonzero
      on ker L, so some basis vector n works. Their CERTIFIED status in
      B6.6.1 is status P. If the generator finds no such n, O1 is reported
      as not constructible; nothing is substituted.
    First failure: [CHAIN-c]. Stage reached: stages 1-8 read no part of w;
      [CHAIN-b] passes because L n = 0; (P - r)(w + n) = v + (P - r) n != v.
    Verdict: REFUTED.   Registered.
    Dependency and provenance: see 9.J.
    (v5) Exact relationship to the positive certificate.
      Positive (parent): claim_id "G5-B42-explicit-chain-tau=11/100" (same
        pattern as the existing "G5-B36-offslice-crossing-tau=11/100-..."
        ids; final string fixed at build and recorded).
      O1: claim_id "G5-B42-NEG-O1-tau=11/100".
      Construction:  v_O1 = v_pos,   w_O1 = w_pos + n,
        with L n = 0 and (P - r) n != 0, n a rational vector in Q(i)^16
        (L depends only on xi, which is rational), reduced trivially mod p.
      Fields COPIED byte-for-byte from the positive certificate (top level
      and objects):
        schema_version, system, claim_type, coefficient_representation,
        variables, depends_on, input_hashes, generator (plus "control" note),
        objects.model, objects.point {tau, w, pip}, objects.theta {p,
        interval, f_theta, max_refine}, objects.covector {k, xi, k_ref,
        xi_ref, tau_ref}, objects.scope, objects.b0_checker_version,
        objects.dependency_hashes, objects.r, objects.v, objects.nonzero_v_index,
        objects.nonzero_proofs, and objects.Minv if OQ-1 chooses reading A.
      Fields DERIVED for O1:
        objects.w := w_pos + n (entrywise exact sum);
        objects.o1_perturbation := {"n": n, "basis_index": j,
          "source": "generator ker L basis"};
        objects.o1_parent := {"claim_id": parent claim_id,
          "certificate_sha256": canonical SHA-256 of the parent certificate};
        claim_id; control_id "O1"; expected_verdict "REFUTED";
        expected_tag "[CHAIN-c]"; verdict_generator "REFUTED".
      Fields that cannot be inherited: none of the instance fields. P, L, C1,
        M, d0 and Bnum_code are NOT certificate fields; the checker rebuilds
        them from the copied fields (model, point, covector, theta) by 9.A.
        Equal copied fields therefore give the same P, L in the same checker
        run. This is the meaning of "same instance": equality of every field
        that determines P, L, r and the root, not equality of tau alone.
      Independently checked (by T-O1LINK, 7.4): all copied fields equal; the
        parent hash; v_O1 == v_pos; w_O1 - w_pos == n; L n == 0;
        (P - r) n != 0; the positive CERTIFIED and input-bound in the same
        batch; O1's stage trace and verdict.
      Reading-independence of the n test: (P - r) n != 0 is tested in the
        M-form, (Bnum_code - r d0 M) n != 0 modulo p. Since M is invertible
        and d0 != 0 at theta*, this is equivalent to (P - r) n != 0 under
        either reading of OQ-1, so T-O1LINK does not depend on OQ-1.
        "Not 0 modulo p" equals "not 0 at theta*" because p is irreducible
        (f_theta = p; planning evidence, recomputed by the checker).
    (v5) Expected stage path for O1:
      [SCHEMA] PASS, [ISOLATION] PASS, [FACTOR-DIV] PASS, [FACTOR-ROOT] PASS,
      [FACTOR-IRRED] PASS, [BINDING] PASS, [CONVENTION] PASS, [R] PASS,
      [CHAIN-b] PASS, [CHAIN-c] FAIL; later stages SKIPPED.
      Verdict REFUTED, reason beginning "[CHAIN-c]". Then the frozen
      _bind_inputs leaves REFUTED unchanged (it only lowers CERTIFIED or
      raises ERROR on a hash mismatch; the copied input_hashes match).
O2  Modification: v := 0 and w := v_old (the original v).
    Property: v != 0 (the only defect).
    Why both fields: with v := 0 alone, (P - r) w = v_old != 0 = v would fail
      [CHAIN-c] first. With w := v_old: L v = 0, L w = L v_old = 0,
      (P - r) v = 0, (P - r) w = (P - r) v_old = 0 = v. All identities hold.
    First failure: [NONZERO-v] (every entry of v is 0 modulo f_theta).
    Verdict: REFUTED.   Registered.
O3  Modification: w := w + e_1 (first standard basis vector).
    Property: L w = 0 (CHAIN-b).
    Evidence: with xi = (2 tau, 0, 1 - tau^2, 0), the first block column of L
      is sum_j xi_j Gamma^{0j1} = (1 - tau^2) Gamma^0 Gamma^3 Gamma^1 (the j = 1
      term vanishes; xi_2 = xi_4 = 0). Gamma^0 Gamma^3 Gamma^1 is invertible and
      1 - tau^2 != 0, so L e_1 != 0. Stages 1-8 do not read w.
    First failure: [CHAIN-b].  Verdict: REFUTED.  Registered.
    O1 versus O3: O1 has L(w_new) = 0 and fails only (c); O3 has L(w_new) != 0
      and fails (b) first. They test different conditions. (By F-8, O3 would
      also fail (c), but (b) is checked first.)
O4  Modification: r := 1 + tau^2 + 1/100.  Property: r = 1 + tau^2.
    First failure: [R] (stages 1-7 do not read r).  REFUTED.  Registered.
O5  Modification: objects.nonzero_proofs.d0 := {interval: J, max_refine: 0},
      J a sub-interval of I containing theta* on which the enclosures of
      Re d0 and Im d0 both contain 0 (chosen and recorded by the generator).
      Note: B36 established d0 real, so Im d0 = 0 and the enclosure test
      concerns Re d0.
    Property: an undecidable nonzero claim is not certified.
    First failure: [NONZERO-d0] (stages 1-10 do not read the nonzero proofs).
    Verdict: INCONCLUSIVE.  Registered.
    Existence of J: UNVERIFIED until build (14); if I itself already excludes
      0 from the enclosure, J := a wider rational interval than I is not
      allowed (it must lie in I), and then O5 is reported as not constructible
      for this point and moved to another of the 4 points.
O6  Modification: theta.interval := [0, 2] (p and tau unchanged).
    Property: a non-isolating interval is rejected.
    Evidence (exact Sturm count, evidence file): p at tau = 11/100 has 4 real
      roots, 2 of them in [0, 2]; p(0) != 0, p(2) != 0. So count = 2 != 1.
    First failure: [ISOLATION]. [ISOLATION] (stage 2) precedes [BINDING]
      (stage 6), so the B36 binding mismatch is never reached.
    Verdict: INCONCLUSIVE.  Registered.
    Paths (v4, Correction A), following the stage order of section 6:
      Correct checker: stage 1 [SCHEMA] pass -> stage 2 [ISOLATION]: Sturm
        count on [0, 2] = 2 != 1 -> STOP. INCONCLUSIVE [ISOLATION].
      Mutant B7-06 (stage 2 skipped): stage 1 pass -> stage 3 [FACTOR-DIV]:
        claimed f_theta = p divides p -> pass -> stage 4 [FACTOR-ROOT]:
        f_theta(0) f_theta(2) = p(0) p(2) > 0 (both positive, exact; evidence
        addendum) -> no sign change -> STOP. REFUTED [FACTOR-ROOT].
        [BINDING] (stage 6) is never reached.
      The mutant does not pass O6; it rejects it with a different verdict.
O7  Modification: k3 := xi3 (b2 factor wrong; xi unchanged).
    First failure: [CONVENTION] (i).  REFUTED.  Registered.
O8  Modification: components 1 and 3 swapped consistently:
      xi := (1 - tau^2, 0, 2 tau, 0), k := (1 - tau^2, 0, 6 tau, 0).
    (i) passes (k = E^{-T} xi); first failure: [CONVENTION] (ii).
    REFUTED.  Registered.
O9  Modification: k4 := 3/10, xi4 := -1/10 (E^{-T} xi would give k4 = -3/10).
    First failure: [CONVENTION] (i).  REFUTED.  Registered.

7.2 Supplementary controls (not acceptance criteria unless approved, OQ-2)
SS-1  f_theta := theta - c, c the rational midpoint of I.
      c is in I, so f changes sign on I (it would pass [FACTOR-ROOT]), but
      f does not divide p (p is irreducible of degree >= 2).
      First failure: [FACTOR-DIV].  REFUTED.  Registered.
SS-2  (replaced; registered version impossible) -> synthetic T-IRRED (7.3).
SS-4  reference covector := erratum values (99/20, 0, 1, 0), tau_ref = 9/11.
      First failure: [CONVENTION] (iii).  REFUTED.  Registered.
SS-5  B43 claimed_dims := (5, 5, 5).  [STRUCTURE].  REFUTED.  Registered.
SS-6  (optional, needs a new input; OQ-3) det S0 claimed nonzero at a point
      where it vanishes.  [NONZERO-d0].  REFUTED.
SS-7  (replaced; registered version impossible because f_theta = p at every
      point) -> synthetic T-MODF (7.3).
SS-8  objects.scope := "NEIGHBORHOOD".  First failure: [SCOPE].
      INCONCLUSIVE.  Registered.
SS-9  NEW. k3 := b2 xi3 = xi3/3 (the value the B7-08 mutant expects).
      First failure: [CONVENTION] (i).  REFUTED.  Registered.
SA    p and I := the tau = 9/100 values; tau kept at 11/100.
      Stages 2-5 pass (I isolates one root of that p; p irreducible);
      first failure: [BINDING].  INCONCLUSIVE.  Registered.
SB    I := -I. p is even, so -I isolates -theta* (same exact count, sign
      change) and stages 2-5 pass; first failure: [BINDING].
      INCONCLUSIVE.  Registered.
SC    input_hashes["rarita-schwinger-off-slice/scripts/rs_model.py"] altered
      in one hex digit. The handler's verdict is overridden by the frozen
      _bind_inputs: ERROR, reason "input hash mismatch" (F-10).
      ERROR.  Registered.
SD    objects.dependency_hashes["G5-B03-reduction-LP-C1L"] altered in one hex
      digit.  First failure: [BINDING].  INCONCLUSIVE.  Registered.
SE    w := w + n4, n4 a rational vector with L n4 = (0, 0, 0, c), c != 0
      (computed and recorded by the generator).
      First failure: [CHAIN-b]. Targets a checker that tests only some
      entries of L w. REFUTED.  Registered.
SF    REDESIGNED. w := d0^{-1} w, the inverse taken modulo p by the
      generator (allowed: the generator may invert; the checker never does).
      d0 is invertible modulo p because p is irreducible and d0(theta*) != 0
      (B36). Then L w' = 0 and (P - r) w' = v / d0 != v unless d0 == 1 modulo p.
      First failure: [CHAIN-c].  REFUTED.  Registered.
      Constructible only if d0 != 1 modulo p (checked by the generator;
      UNVERIFIED until build).
SG    B45 for pi' = 1/3 with objects.pip := 1/2.  [BINDING] (pi' in claim_id
      differs). The chain itself still holds (Prop. 5.1(a)).
      INCONCLUSIVE.  Registered.
SH    B43 without the j = 3 rank certificate.  [STRUCTURE] (stabilisation
      not shown).  INCONCLUSIVE.  Registered.
DR-1  char_P with the extra d0 factor: D-report checker, outside B0.

7.3 Synthetic unit tests (unit-test inputs only; never registered certificates)
  Checked exactly with SymPy as planning evidence (evidence file):
T-IRRED    p = (theta^2 - 2)(theta^2 - 3), I = [7/5, 3/2], candidate f = p.
           I isolates sqrt(2) (count 1, sign change); f divides p; cofactor 1
           has no root in I; f is reducible. Correct checker: REFUTED
           [FACTOR-IRRED]. A checker without the irreducibility test accepts f.
T-FACTSEL  p = (theta - 5)(theta^2 - 2), I = [1, 2]. Factors in degree order:
           theta - 5 (no sign change on I), theta^2 - 2 (sign change; cofactor
           theta - 5 has no root in I). The correct selection is theta^2 - 2.
T-MODF     p = (theta^2 - 2)(theta^2 - 3), f = theta^2 - 2, I = [7/5, 3/2];
           an element congruent to 0 modulo f but not modulo p
           (e.g. theta^2 - 2): the identity test modulo p must report nonzero.
T-ISO      the Sturm routine on the O6 data and on a synthetic interval with
           0 roots must not return 1.
T-REFINE   a value whose enclosure on I contains 0 but excludes 0 on a
           refined sub-interval must be certified nonzero.
T-STATIC   source scan of checker.py and qitheta.py: no modular inverse or
           division of ring elements.
T-REG      registration: a synthetic handler registered by register.py is
           dispatched by the unchanged verify_one (evidence for C-5).

7.4 Unit test T-O1LINK (v5; registered-certificate test; specification
    only, NOT executed)
  Location: gen43_trackb_b0/tests/test_stage_b0.py.
  Input: the batch result R of the single verify_batch call made by
  run_b0.py (one call, one result list), the certificate list C passed to
  that call, and the canonical-bytes hashing used by the frozen verifier.
  Exact arithmetic only (fractions; Q(i)[theta] routines of qitheta.py; no
  floats). Every assertion below must hold; any failure fails the test.
  A  Same run
     A1 exactly one result in R has claim_id == "G5-B42-explicit-chain-tau=11/100"
        (claim_ids are unique in a batch; zero or two matches fail);
     A2 exactly one result in R has claim_id == "G5-B42-NEG-O1-tau=11/100";
     A3 both come from the same R (the same verify_batch call).
  B  Positive status
     B1 pos.verdict == "CERTIFIED";
     B2 pos.input_hashes_status == "VERIFIED against M0 record";
     B3 pos.claim_type == "g5_explicit_chain" (read from C).
  C  Exact instance identity (certificates from C)
     C1 every COPIED field listed in 7.1 O1 (v5) is equal in the two
        certificates (exact JSON equality of canonical forms);
     C2 O1.objects.o1_parent.claim_id == pos.claim_id;
     C3 O1.objects.o1_parent.certificate_sha256 == pos.certificate_sha256
        (as reported in R) == canonical SHA-256 of the positive in C;
     C4 the P and L built by the checker's model routine from O1's fields
        equal those built from the positive's fields (entrywise, exact).
  D  Vector identity
     D1 O1.objects.v == pos.objects.v (all 16 entries).
  E  Perturbed vector
     E1 for every index i: O1.w[i] == pos.w[i] + n[i], exactly, with
        n = O1.objects.o1_perturbation.n;
     E2 n is not the zero vector.
  F  Perturbation properties
     F1 L n == 0 (every one of the 4 entries, exactly);
     F2 (Bnum_code - r d0 M) n is not 0 modulo p in at least one entry
        (the M-form; equivalent to (P - r) n != 0, independent of OQ-1).
  G  Checker behaviour
     G1 O1.details["b0_stages"] lists [SCHEMA] .. [R] as PASS,
        [CHAIN-b] as PASS, [CHAIN-c] as FAIL, nothing after as PASS;
     G2 O1.verdict == "REFUTED";
     G3 O1.reason starts with "[CHAIN-c]".
  The test fails, as required, if: the positive is absent (A1) or not
  CERTIFIED (B1) or not input-bound (B2); O1 uses a different instance
  (C1-C4); v_O1 differs (D1); w_O1 is not w_pos + n (E1, E2); L n != 0 (F1)
  or (P - r) n == 0 (F2); or O1 fails at an earlier stage (G1, G3).
  What the test is and is not: it is a consistency test run on the batch
  output; it is not a verifier dependency binding and not a cryptographic
  binding of O1 to the positive beyond the recorded parent hash (C3).

======================================================================
8. PLANTED-BUG MATRIX (group B7)
======================================================================
Columns: ID | exact defective behaviour | affected stage | detector |
expected outcome under the mutant | status. Every status is PLANNED: no
mutant has been run. A mutant is never counted as caught because an
earlier stage happens to reject the test input.

8.1 The eight pre-registered planted bugs
B7-01 skip the L w = 0 test (stage 9, w part).
      Detector: O3 and SE, TAG-LEVEL only: under the mutant, O3 and SE are
      still REFUTED, at [CHAIN-c] instead of [CHAIN-b]. By F-8 no registered
      certificate at pi' = 1/2 can pass (c) and fail (b), so verdict-level
      detection is impossible there. Possible verdict-level detector: a B45
      control at pi' = 1 with w + n, n in ker(P_1 - r) and L n != 0, if such n
      exists (UNVERIFIED, 14). PLANNED.
B7-02 accept v = 0 (skip stage 12's zero test).
      Detector: O2 (redesigned) - verdict-level: REFUTED -> CERTIFIED. PLANNED.
B7-03 skip the reduction modulo p (raw products compared with 0).
      Detector: the 4 positive B42 - verdict-level: CERTIFIED -> REFUTED,
      provided an unreduced residual is nonzero (expected; shown at build).
      PLANNED.
B7-04 compare (P - r) w with 0 instead of v (stage 10).
      Detector: the 4 positive B42 - verdict-level (v != 0, so the true
      chain fails the mutated test). PLANNED.
B7-05 drop d0 in the second chain equation (test ... == v, not d0 v).
      Detectors: the 4 positive B42 (verdict-level, as d0 != 1 modulo p,
      checked at build) and SF (verdict-level: REFUTED -> CERTIFIED).
      PLANNED. (v2 listed the old SF, which did not detect this; corrected.)
B7-06 accept a non-isolating interval (stage 2 skipped).
      (v4, Correction A) Detector: O6, VERDICT-LEVEL. Correct checker:
      INCONCLUSIVE [ISOLATION]. Mutant: stage 4 [FACTOR-ROOT] is the first
      failure, because p(0) p(2) > 0 on [0, 2] (exact); REFUTED [FACTOR-ROOT].
      The verdict changes INCONCLUSIVE -> REFUTED, so the mutant is detected
      by the verdict, not only by the tag. The mutant does not pass O6.
      Also T-ISO (synthetic, verdict-level on the Sturm routine itself).
      Note: O6 detects B7-06 only because [FACTOR-ROOT] happens to reject an
      interval with an even number of roots; an interval with an odd number
      (>= 3) of roots would pass [FACTOR-ROOT] under the mutant. No such
      registered interval is needed: T-ISO covers the routine. PLANNED.
      (v3 said "tag-level only, mutant reaches [BINDING]"; that was wrong.)
B7-07 skip the k = E(y0)^{-T} xi test (stage 7 (i)).
      Detector: O7 verdict-level (xi unchanged, so (ii), (iii) and the chain
      pass: REFUTED -> CERTIFIED). O9 is tag-level only (its xi change fails
      (ii)). PLANNED.
B7-08 use b2 instead of 1/b2: the checker's test (i) computes
      k3_expected = xi3 * (1/b2) = 3 xi3; the mutant computes xi3 * b2 = xi3/3.
      Expected incorrect output: positive certificates (k3 = 3 xi3) REFUTED
      at [CONVENTION]; a certificate with k3 = xi3/3 CERTIFIED.
      Detectors: the 4 positive B42 (CERTIFIED -> REFUTED, verdict-level) and
      SS-9 (REFUTED -> CERTIFIED, verdict-level). O7 (k3 = xi3) does NOT
      detect it: REFUTED under both. PLANNED. (Corrects v2, F-11.)

8.2 Additional mutations (supplementary)
B7-09 factor selection without the sign-change test (first factor taken).
      Registered data: equivalent mutant (every p is irreducible, so the
      only factor is p). Detector: T-FACTSEL (takes theta - 5). PLANNED.
B7-10 skip the divisibility test (stage 3).
      Detector: SS-1 - expected REFUTED -> CERTIFIED (theta - c then serves as
      the modulus for the zero tests; the chain identities are modulo p and
      unaffected). Whether the zero tests then pass is shown at build. PLANNED.
B7-11 skip the irreducibility test (stage 5).
      Registered data: cannot be reached (C-3). Detector: T-IRRED (synthetic).
      PLANNED; not claimed caught until run.
B7-12 inversion replacing a fraction-free step.   T-STATIC (source rule; not
      a verdict test). PLANNED.
B7-13 no interval refinement.   T-REFINE (synthetic). PLANNED.
B7-14 off-by-one kernel dimension.   positive B43 verdict-level (computed
      (5, 6, 6) differs from the claim (4, 5, 5)); SS-5 is REFUTED under both
      and does not detect it. PLANNED.
B7-15 sign flip in C1.   positive B43 verdict-level (the full identity
      L Bnum = d0 C1 L fails: L != 0 and C1 is invertible at pi' = 1/2).
      PLANNED.
B7-16 reduce chain identities modulo f_theta instead of p.
      Registered data: equivalent (f_theta = p). Detector: T-MODF. PLANNED.
B7-17 accept NEIGHBORHOOD.   SS-8 verdict-level (INCONCLUSIVE -> CERTIFIED).
      PLANNED.
B7-18 skip Bezout c(theta*) != 0;  B7-19 skip E^2 = cE.   D-report checker,
      outside B0. PLANNED there.
Existing 147 planted bugs: unchanged runner; expected all caught.
"Equivalent on registered data" mutants are reported as such in the
mutation and planted-bug reports; they are explained, not caught.

======================================================================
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
10. RESOLVED Q1-Q6 (as v2; Q1 now has evidence)
======================================================================
  Q1 factor exactly; select by root; verify isolation; R1/R2. Evidence: the
     four registered p are irreducible over Q, so f_theta = p.
  Q2 lexicographic minor rule plus upper-rank proof.
  Q3 off-ray excluded from B0.   Q4 det S0 map report-only.
  Q5 withdrawn (no Q1-Q10 list exists in the saved reviews).
  Q6 Q(i) throughout.

======================================================================
11. OPEN-QUESTION REGISTER
======================================================================
OQ-1 OPEN - BLOCKS THE BUILD. Reading of "Bnum" in pre-registration v2
     section 5.2(c).
     Decision required from the owner: choose
       A  Bnum := d0 P = M^{-1} Bnum_code (the pre-registered text then holds
          as written; Minv becomes a certificate field checked by M Minv = I);
       B  Bnum := Bnum_code (= d0 M P); the pre-registered equations are then
          incorrect as written and must be corrected to the M-form; or
       C  another convention stated by the owner.
     Then approve a short pre-registration addendum ("B0 pre-registration v2,
     addendum 1") that records the choice. Until both happen, no form of
     the chain check is implemented.
     Depends on it: section 6 stage 10; 9.C; 9.F (how B is formed); 9.H
     (Minv field); planted bugs B7-03, B7-04, B7-05 (which equations they
     mutate); controls O1, O2, SF (their stated equations; their
     constructions do not change); C4 spec wording.
     Recommendation (Claude, not a decision): A, with the M-form also
     checked, because A keeps the controlling text true without editing it.
OQ-2 Supplementary controls as acceptance criteria? Default: no; run and
     report.
OQ-3 SS-6 (needs a new input). Default: no.
OQ-4 B45 at all 4 points or tau = 1/10 only. Default: all 4.
OQ-5 NEW. If runtime registration fails at build (2.2), approve the fallback
     batch driver (2.3)? It changes how the "CERTIFIED by verify_batch"
     criterion is met, so it would need an addendum. Default: decide only if
     needed.
OQ-6 (narrowed in v4) B7-01 is tag-level only on registered data (F-8,
     8.1). Accept tag-level detection for it, and a pi' = 1 control if one
     exists? Default: yes, reported as such. B7-06 is no longer in this
     question: O6 detects it at verdict level (Correction A).

======================================================================
12. COMMANDS (unchanged from v2 section 9, plus the synthetic tests)
======================================================================
  Each wrapped: py -3.14 tools_b0\b0_manifest.py -- <command>
  1 regression: py -3.14 -m gen43_trackb stageb --zip <zip> --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --out outB
  2 B0:         py -3.14 -m gen43_trackb_b0 run --zip <zip> --owner-zip-digest 5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4 --out outB0
  3 tests:      py -3.14 -m unittest discover -s gen43_trackb\tests -t .
                py -3.14 -m unittest discover -s gen43_trackb_b0\tests -t .   (incl. T-* synthetic)
  4 planted:    py -3.14 tools_b0\run_planted_b0.py --zip <zip> --owner-zip-digest 5d92969c...ba362d4
  5 mutation:   py -3.14 tools\mutation_scan.py --modules gen43_trackb_b0.checker,gen43_trackb_b0.qitheta --out mutation_scan_b0
  6 C4 checker: py -3.14 <its file> outB0\certificates
  <zip> is the owner's path to rarita-schwinger-off-slice_github_2026-11-25_2230.zip.
  None of these has been run.

======================================================================
13. CHANGE LOG (v2 -> v3)
======================================================================
  v2 sec   Correction                                                    Class  Directive
  0        F-1 restated as OPEN; F-8 to F-12 added                       C      C-4, C-5
  1.2      registration interfaces listed with source lines; status      C      C-5
           SOURCE-VERIFIED / RUNTIME UNVERIFIED; batch includes all
           certificates; B0_CONTEXT; fallback 2.3
  2.1      V/P/A definitions sharpened; hosted copies P or A             T      6C
  3        A6 marked as planned classifications                          T      6A
  4        compliance status column; 5.2(c) BLOCKED on OQ-1              T      7
  5.1 O1   redesigned: w + K e_j (L n = 0, (P - r) n != 0)                C      C-1
  5.1 O2   redesigned: v := 0, w := v_old                                C      C-1 (same defect)
  5.1 O3   L e_1 != 0 shown                                              T      C-1
  5.1 O5   existence of J flagged UNVERIFIED; d0 real noted              T      7
  5.1 O6   [0, 1] -> [0, 2], exact Sturm count                           C      C-2
  5.2 SS-1 f + 1 -> theta - c (reaches divisibility with a sign change)  C      7
  5.2 SS-2 registered version impossible -> synthetic T-IRRED            C      C-3
  5.2 SS-7 registered version impossible -> synthetic T-MODF             C      C-3
  5.2 SS-9 new control for B7-08                                         C      6B
  5.2 SC   expected INCONCLUSIVE -> ERROR (frozen _bind_inputs)          C      C-5
  5.2 SF   redesigned (w := d0^{-1} w) to detect B7-05                   C      7
  new 6    stage table; [FACTOR] split into DIV/ROOT/IRRED;              C      C-3, 7
           tag-level vs verdict-level detection defined
  6.1/6.2  every mutant mapped with its detector, outcome and status    C      7, 6B
           PLANNED; B7-01, B7-06 tag-level; B7-09, B7-16 equivalent on
           registered data; B7-05 and B7-14 detectors corrected
  7.C      both Bnum readings shown; none chosen                         C      C-4
  7.D      test (i) written as k = E^{-T} xi                             T      6B
  7.E      dependency_hashes inside objects; canonical SHA-256           C      C-5
  7.H      schema "gen43-cert/1", type "QQI"; claimed_d0 removed         C      C-5
  7        statement that the spec does not establish correctness        T      6D
  11       OQ-1 OPEN and blocking; OQ-5, OQ-6 added                      C      C-4
  new 14   UNVERIFIED assumptions                                        T      9.9
  Not changed: the pre-registration; the 4 points; pass criteria; claim
  limits; the nine pre-registered controls and eight planted bugs (all kept,
  O1/O2 constructions corrected to test what they name); Addenda 1-3; R1/R2;
  independence and shared-dependency rules; POINTWISE scope.

======================================================================
14. UNVERIFIED ASSUMPTIONS
======================================================================
  U-1  Runtime handler registration (2.2): source-verified, not run.
  U-2  The B0 batch containing all existing certificates reproduces their
       B6.6.1 verdicts.
  U-3  (v4) O1: a ker L basis vector n with (P - r) n != 0 is expected to
       exist (explanatory argument from B06, B07, B36; not relied on); the
       vector is constructed only at build, and its properties are
       established only by the run-time verdicts (9.J).
  U-3b (v4, sharpened in v5) O1's interpretation requires the positive B42
       tau = 11/100 to be CERTIFIED and input-bound in the same batch, with O1
       copying its instance fields and v (T-O1LINK, 7.4). The positive does
       not exist yet; the link is UNVERIFIED until the run.
  U-13 (v5) The final claim_id strings for the positive and O1 follow the
       existing B36 pattern but are fixed only at build.
  U-14 (v5) The b0_stages trace in details is a new B0 handler requirement;
       that the frozen verify_batch keeps it for REFUTED results is read
       from source (lines 745-787), not yet run.
  U-4  O5: a sub-interval J with an undecided d0 enclosure exists at some
       point.
  U-5  SF: d0 != 1 modulo p at tau = 11/100.
  U-6  B7-03: an unreduced residual is nonzero for the positive certificates.
  U-7  B7-10: under the mutant, SS-1 actually gets CERTIFIED (zero tests at
       theta = c pass).
  U-8  B7-01 verdict-level detector at pi' = 1: a vector n in
       ker(P_1 - r) with L n != 0 may not exist.
  U-9  The expected B0 results themselves (multiplicity 5, dims (4, 5, 5),
       chains at all 4 points) - consistent with B36 but not yet certified
       for the full 16x16 P.
  U-10 Owner's copies of all inputs (3.1, status A).
  U-11 The factorisation and Sturm facts in the evidence file come from
       SymPy (a shared dependency); both checkers must recompute them.
  U-12 OQ-1 undecided.

======================================================================
15. STATEMENT
======================================================================
No existing project file was modified: no source file, frozen baseline or
registered historical artifact. Nothing was built. No B0 generator, checker,
test, negative control, planted bug or mutation scan was run. No certificate
was generated. Nothing was committed, pushed, published or released.
Actions taken for this revision: reading the frozen verifier and B5 handler
source; hashing local copies; exact SymPy computations of root counts and
factorisations of the four registered B36 polynomials and of synthetic
unit-test polynomials (planning evidence, recorded in the evidence file);
writing planning documents.
The owner alone approves the final specification and separately authorizes
implementation and execution.
v4 additions: one more exact SymPy computation (p(0), p(2) at tau = 11/100)
and local-copy hashes of B06 and B07, recorded in the evidence addendum.
No project file was modified for v4 either.

======================================================================
16. CHANGE LOG (v3 -> v4)
======================================================================
  Document / section                Change                                         Class  Directive
  v4 header                         supersedes v3; scope of v4 stated               T      -
  0 (response summary)              v4 Correction A and B paragraphs added          T      A, B
  2.2                               B06/B07 not bound; O1 reads the positive        C      B
                                    B42 verdict from the batch output
  7.1 O6                            correct and mutated paths written out           C      A
  7.1 O1                            n from the generator's own ker L basis, not     C      B
                                    from B06; properties established at run time
                                    by the checker; existence argument marked
                                    explanatory; not-constructible rule
  8.1 B7-06                         tag-level -> verdict-level (INCONCLUSIVE ->      C      A
                                    REFUTED at [FACTOR-ROOT]); odd-root caveat
  0 C-1 paragraph                   O1 description aligned with Correction B        T      B
  9.A                               "kernel chart from B06 (needed by O1)" withdrawn T      B
  9.I                               B06, B07 removed from shared dependencies        T      B
  9.E                               bound dependency list stated explicitly         T      B
  9.J (new)                         dependency and provenance register             C      B
  11 OQ-6                           narrowed to B7-01                               T      A
  14 U-3, U-3b                      O1 assumptions restated                         T      B
  15                                v4 actions added                                T      -
  New files: GEN43_B0_PLANNING_EVIDENCE_ADDENDUM_2026-11-28_0035.txt;
  GEN43_B0_FINAL_TARGETED_CORRECTION_DIRECTIVE_CHATGPT_2026-11-28_0030.txt;
  GEN43_PLANNING_INDEX_2026-11-28_0045.md.
  Not changed: everything else in v3, including the stage order (section 6),
  which is the order both corrections were traced against; the nine
  pre-registered controls and eight planted bugs; O1/O3 distinctness; O6's
  interval; T-IRRED; OQ-1 OPEN; registration RUNTIME UNVERIFIED; A6 planned;
  B7-08 and SS-9; Addenda 1-3; pre-registration v2.

======================================================================
17. CHANGE LOG (v4 -> v5)
======================================================================
  Section                 Change                                              Class
  header                  supersedes v4; v5 scope stated                      T
  2.2                     O1-to-positive link defined as a TEST-LEVEL         C
                          linkage (not depends_on); why depends_on would add
                          nothing; source facts on batch result fields,
                          claim-id uniqueness and REFUTED details (lines cited)
  6                       b0_stages trace required in handler details         C
  7.1 O1                  exact relationship: parent and O1 claim_ids;        C
                          v_O1 = v_pos, w_O1 = w_pos + n; copied, derived and
                          independently checked fields; P, L rebuilt from
                          copied fields; reading-independent n test (M-form);
                          expected stage path and verdict
  7.4 (new)               unit test T-O1LINK with assertions A1-G3            C
  9.H                     O1 fields o1_perturbation, o1_parent                T
  9.J                     positive B42 stated as O1's direct mathematical     T
                          baseline; test-level linkage, not a verifier
                          binding; positive's own dependencies in force
  14                      U-3b sharpened; U-13, U-14 added                    T
  Not changed: pre-registration v2; Addenda 1-3; additive-only architecture;
  no existing file edited; the nine pre-registered controls and eight planted
  bugs; the B7-06/O6 correction; T-IRRED; checker separation; shared-
  dependency disclosures; POINTWISE scope; OQ-1 OPEN (blocks the build);
  handler registration RUNTIME UNVERIFIED; B06/B07 explanatory only.
  Actions for v5: read-only inspection of the frozen verifier (result
  fields, claim-id rules, verify_batch) and of existing B36 claim_ids. No
  computation, build or test was run. No project file was modified.

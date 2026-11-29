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

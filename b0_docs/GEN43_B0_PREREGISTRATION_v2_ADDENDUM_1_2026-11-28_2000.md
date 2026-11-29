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

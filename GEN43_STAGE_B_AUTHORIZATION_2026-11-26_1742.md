# GEN43 Track B — Stage B authorization record

- **Recorded:** 2026-11-26 17:42 CT.
- **Owner:** Sam DeRenzis.
- **Recorded by:** Claude (implementer). This is a record of the owner's instruction, not a review.

## Authorization (owner's words, verbatim)

> Stage B authorized: M2-B symbolic prerequisites only, read-only access to the frozen G-5 definitions

Owner message timestamp: 2026-11-26 17:42 CT.

## Scope

| Item | In scope? |
|---|---|
| M2-B symbolic prerequisites (plan v0.2.7 §3 M2-B (a)–(i), the variable-dependence table, char_A factorization, Clifford checks) | yes |
| Read-only access to the frozen G-5 definitions in the off-slice bundle | yes |
| The first Stage B commit items carried over from Stage A (fullmatch fix, input_hashes binding, consumer rules) | yes |
| Modifying any frozen file, code, certificate or report | **no** |
| Phase 2.1 reopening, N0b, Phase 2.2 | **no** |
| Stage A-F (frozen q_slice comparison), M2-F, M2-A | **no** (each needs its own authorization) |
| Stages C, D, E-T1, E-T2; T1/T2 certificates; Jordan analysis at real points; rectangles | **no** |
| Reclassifying any of U1–U31 | **no**; only proposals for owner and reviewer consideration |
| Commits or pushes to GitHub | **no** (the owner updates GitHub) |

Stage A remains frozen at R3 (`7ad6f647…a0fb`). Stage B code is a new package derived from a copy; the R3 package itself is not modified.

## Frozen input

- File: `rarita-schwinger-off-slice_github_2026-11-25_2230.zip`.
- SHA-256: `5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4`.
  - Computed by Claude from the uploaded copy (2026-11-26 17:39 CT).
  - Computed independently by the owner on his Windows PC with `certutil -hashfile … SHA256` (2026-11-26 17:41 CT). Result: identical.
  - The handoff records the 8-character prefix `5d92969c`, which is consistent.

## Trust anchor: deviation from plan v0.2.7 §3 M0 item 1 (OWNER DECISION, FOR REVIEW)

**Plan text:** the anchor is "the expected SHA-256 digest of SHA256SUMS, provided by the owner at run time from a record the owner keeps outside the bundle".

**What was done instead (Option B, chosen by the owner):**

1. The owner supplied the SHA-256 of the whole bundle zip, computed on his own PC, outside this session's upload path.
2. Stage B tooling checks the uploaded zip bytes against that digest before reading anything from the zip.
3. Only after that check passes, the SHA-256 of the `SHA256SUMS` member is taken from the verified zip bytes. That value becomes the M0 anchor.
4. M0 then runs unchanged: it authenticates the on-disk `SHA256SUMS` against that anchor, and only then checks the entries.

**Why this preserves the property the plan requires:** the root of trust is still a digest held by the owner, independent of the uploaded bundle. The zip digest binds every byte of the zip, including `SHA256SUMS`. A substituted or corrupted upload fails step 2.

**What is weaker or different:**

- The anchor for `SHA256SUMS` is derived, not owner-recorded. It is exactly as strong as the owner's zip digest, which is a SHA-256 over a superset of the same bytes.
- The owner's digest was computed on the same day from the owner's working copy, not from an older archival record. It shows that the uploaded zip equals the owner's copy. It does not show that the owner's copy equals the GitHub release.
- This differs from the letter of §3 M0 item 1. It needs reviewer acknowledgement before any Stage B result is relied on.

**Recorded in every M0 provenance record as:** `anchor_derivation = "owner_zip_digest -> SHA256SUMS member digest"` with both digests.

## Standing rules restated for this stage

- SHA-256 on every file. Versioned file names use date and time.
- Claude does not commit or push.
- Never claim human verification. AI agreement is not human review.
- Passing tests do not establish mathematical correctness.
- Phase 2.1 is CLOSED and FROZEN.
- The flooring PDF (`b748a1e7…_signed.pdf`) is not used.
- Personal paths stay out of every output file.

## Status at the time of this record

- Stage A: ACCEPTED (frozen at R3).
- Stage B: **OPEN (authorized).**
- U1–U31: OPEN / NOT VERIFIED.
- No human verification.
- No G-5 or R-4 mathematical conclusions established.

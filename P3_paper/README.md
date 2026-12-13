# Paper 3: release P3 (package 0.13.0-P3)

**Certified Jordan classification at sampled light-cone crossings in a fixed-background, Pauli-coupled charged
Rarita–Schwinger model.** Sam DeRenzis. Release P3 (version 1.0), December 2026.

**AI-collaborative work; reviewed by AI systems only, not by a human expert.** Claude (Anthropic) implemented and ran
the computations and drafted the text; ChatGPT (OpenAI) reviewed every pre-registration, amendment, results record and
release step adversarially; Perplexity checked the literature and citations. The owner re-ran every computational stage
on his own PC; that is reproduction of the same code, not independent replication.

- The paper: [`paper/GEN43_P3_PAPER3_RELEASE_V1_0_2026-12-12_2000.md`](paper/GEN43_P3_PAPER3_RELEASE_V1_0_2026-12-12_2000.md)
  (source of record) and its PDF, `paper/GEN43_P3_PAPER3_RELEASE_V1_0_2026-12-12_2000.pdf` (22 pages).
- Archive: Zenodo concept DOI [10.5281/zenodo.24645483](https://doi.org/10.5281/zenodo.24645483) (all versions of this
  repository). The version DOI of release P3 is given in the repository's README and `CITATION.cff` once Zenodo has
  issued it.

## What the paper claims (from §1.3 of the paper)

Scope: each of the 46 frozen parameter points of §3; both branches, +r and −r; the ray chart
ξ′(τ) = (2τ, 0, 1 − τ², 0) in the admissible domain d₀ ≠ 0, −1 < τ < 1. Within that scope, every admissible simple
light-cone crossing has certified Jordan type J₂⊕3J₁ (u ≠ 0), and no semisimple simple crossing occurs. The paper also
states a formulation result (§7.3, C7), which covers +r at 45 points and −r at 41 only.

## What it does not show (from §1.4 of the paper)

- a classification between the frozen points, or on any continuous parameter region;
- a classification at the chart edge τ = ±1;
- a classification at crossings of higher multiplicity (m_Q ≥ 2); these are observations only (§8.2);
- anything about the Jordan structure of the full constraint pencil;
- anything about well-posedness of the full partial differential equation, Levi conditions, or C^∞ or Gevrey
  well-posedness;
- any physical instability, or any physical validation of the model;
- any result for charged Rarita–Schwinger systems in general.

The paper is the authority on its claims; this README only summarises them.

## Folder map

| Folder | Contents | Files |
|---|---|---|
| `paper/` | the release copy and its PDF; the accepted text v0.7 and its acceptance record | 4 |
| `paper/history/` | drafts v0.1–v0.6, v0.8, v0.9, their diffs, every paper review prompt and ChatGPT reply, the bibliography check (Perplexity) and its prompt | 26 |
| `plan/` | Plan v5.2 | 1 |
| `stage_R/` | Stage R (the literature and source checks) | 30 |
| `stage_0/` | Stage 0 (independent re-derivation of the model) | 33 |
| `stage_1/` | Stage 1 (the validation ladder, runs R1–R10) | 129 |
| `stage_2/` | Stage 2 (equal spheres, b₂ = 1) | 27 |
| `stage_34/` | Stage 3/4 (the −r branch, the formulation result), including the note on the missing A1 v4 record | 52 |
| `writeup/` | the write-up outline versions, the owner's approval, reviews | 10 |
| `witness_check/` | the witness-check script (v1.2, with RC1 and RC2), its results record, owner runs, acceptance, reviews | 24 |
| `release/` | the canonical-digest tool and the records of release steps 2–4 (plans, inventories, reviews, earlier release copies and PDFs, stylesheets, diffs, acceptances) | 56 |

Each stage folder holds every version of that stage's records, its runners, outputs and diagnostics, the owner's run
records, and every review prompt and AI reply that was kept. File names are unchanged from the project archive, and
every file is byte-for-byte the archived file.

## Status of the records

- **Accepted:** the records listed in Appendix E of the paper (each with its canonical digest there). These are the
  ratified or owner-accepted versions; the paper relies on them.
- **Superseded:** every other version of the same record (earlier pre-registrations, results records, drafts, plans,
  release copies). Kept as history; not relied on.
- **Historical:** review prompts and AI replies, builder diagnostics and diffs. Kept so the review can be checked.
- **Disclosed missing:** amendment A1 v4 (GEN43_P3_STAGE_34_AMENDMENT_A1_2026-12-08_1915.md, ratified 2026-12-08
  18:44 CT) and ChatGPT's A1 round-3 reply are not in the project archive. They were not reconstructed. See
  `stage_34/GEN43_P3_STAGE_34_A1_V4_MISSING_RECORD_NOTE_2026-12-10_2050.md` and Appendix E of the paper.
- Some ChatGPT replies to the stages of 2026-12-01 to 2026-12-06 were not kept in the archive; where so, the stage's
  acceptance or closure record states the outcome.

## Manifests

- `SHA256SUMS`: the SHA-256 of every payload file. `DIGESTS.txt`: the canonical digest of every payload file
  (gen43-canon/1 for JSON, gen43-canon-text/1 for other UTF-8 text, plain SHA-256, marked `raw`, for binary files:
  zip, png, pdf).
- **Payload** means every file in `P3_paper/` except these two manifests; this README is part of the payload. Neither
  manifest lists itself or the other. The repository's root `SHA256SUMS.txt` lists both.
- The canonical-digest tool is `release/GEN43_P3_CANON_DIGEST_V1_0_2026-12-10_2045.py` (Python standard library).

## Paths in the records

No personal path is in any file (checked, including the text files inside every zip). Twenty-one files, all console logs,
diagnostics scripts and diffs made on the builder's cloud machine, show that machine's working paths (`/home/claude/…`,
`/tmp/…`). They are left as recorded, because archived records are never edited.

## Re-running a stage

Each stage's results record gives the runner, its inputs, the command and the expected digests. Runners use Python;
see the record for the version and packages used.

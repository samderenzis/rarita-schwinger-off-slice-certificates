# Release record: B6.6.1 on GitHub (2026-11-27 20:45, America/Chicago)

**Repository:** https://github.com/samderenzis/rarita-schwinger-off-slice-certificates
**Owner:** Sam DeRenzis. **Implementer:** Claude (Anthropic). **AI review:** ChatGPT, Perplexity.
**Status:** AI-collaborative; AI-reviewed (accepted with items); **not human-verified.**

## 1. What this release contains

| Part | Source | Changed? |
|---|---|---|
| Everything listed in `SHA256SUMS` | B6.6.1 package `GEN43_TRACKB_STAGE_B_B6_6_1_2026-11-27_1825.zip`, SHA-256 `7629505fdd64ebf47ed1c9439b2b8e6aa930079e896dc4caa726e191b841dbae` | No. `sha256sum -c SHA256SUMS` passes on the uploaded folder. |
| `README.md`, `LICENSE`, `CITATION.cff`, `CHANGELOG.md`, `.gitignore`, this record, `SHA256SUMS.txt` | written for GitHub | new |
| `reference_outputs/owner_run_B6_6_1_2026-11-27/` | the owner's own B6.6.1 run | new; Windows user name in the console logs redacted to `<owner>`, nothing else changed |

The `.gitignore` was checked with git itself: all 1140 files are tracked and none is ignored. It ignores only the output folders that running the checks creates in the top folder.

## 2. Input bundle (not in the repository; attach to the GitHub release)

`rarita-schwinger-off-slice_github_2026-11-25_2230.zip`, SHA-256 `5d92969c8755c3d799910d561379c193b53b114c5a069790ac4f2c265ba362d4`. This is the frozen 2026-11-25 snapshot of `rarita-schwinger-off-slice`. The `stageb` command and the planted-bug runner check it against this hash before running. It is attached unchanged to the GitHub release, because a GitHub "Download ZIP" of that repository has a different hash.

## 3. Checks run on this exact folder before upload (Linux build machine)

| Check | Result |
|---|---|
| `sha256sum -c SHA256SUMS` (package list) | all OK |
| `python -m unittest discover -s gen43_trackb/tests -t .` | `Ran 226 tests … OK` |
| `python -m gen43_trackb selftest` | `ALL PASS`; deterministic SHA256SUMS sha256 `31f1a6eea3f347b85131b31b53b0debf5cb9678b84eb617b153f52ee94e343f5` (expected value) |
| `python -m gen43_trackb stageb` with the input bundle | `M0: PASS`, 129/129 MATCH, 328 CERTIFIED, negative controls 98/98, `STAGE B CHECKS ALL PASS`; deterministic SHA256SUMS sha256 `e3ce751a9fdb75f3b2e832c668c00c4d82f5e1e1bc167001bd3e8bd05aa8bb2c` (expected value) |
| Personal-path scan of every file | no Windows user name, no build-machine or temporary paths (the only `C:\Users\` occurrences read `C:\Users\<owner>`) |

## 4. Owner reproduction on Windows (2026-11-27)

Owner's PC, Python 3.14, unmodified package: 226 tests OK (3 skipped); 10/10 AGREE; 38/40 J2 + 3J1; b64 9/12 with the expected survivors; planted bugs `COMPLETE_PASS 147/147` (`planted_bug_results.json` `64d539ad1ebfcc6137b969abd5197117687b01e54bc9b1a167462f16a8b61e4f`); mutation scan 522/557 with exactly the 35 expected survivors (`mutation_scan.json` `cddf073463c64b0faf68f6dcbbbbcab7e2fb5b95d3790796f61b6864667af9ed`).

## 5. Review record

`review/GEN43_STAGE_B_REVIEW_RECORD_2026-11-27_1715.md`. The private answer key used to grade the AI reviewers is **not** published. Its SHA-256, `0a35f232654d6969281be94082d55fe536d5c141e6fa7a71fe66f013e8b4eb1a`, was fixed before the review began, so its content can be checked later if it is released.

## 6. What this release does not claim

- No human expert has verified any of it.
- Passing tests is not mathematical correctness beyond the exact certified claims.
- Whether Theorem 4.4 of the paper extends off the Pauli slice is a hypothesis.
- The published paper, release v1.0.11, and the 2026-11-25 off-slice snapshot are unchanged by this release.

# gen43_sweep 1.0.0: deviations and build notes (pre-registration v3)

Written by Claude (builder) during the build on 2026-12-01, before any grid coupling was computed.

## Development couplings (not part of the grid)

The sweep layer was debugged at two couplings that are **off the grid**: μ = 0.101 and μ = 0.151. The grid uses even
thousandths only. These results are not reported as grid results and are not used anywhere in the sweep.

- **μ = 0.101:** COMPLETE. It had no m_Q ≥ 2 points in the domain.
- **μ = 0.151:** first run INCONCLUSIVE. The reason was two cases the C26 code had never met at the witness (D-S4,
  D-S5 below). After the fixes it was COMPLETE.

The witness was also run directly while debugging, to check the digests. No grid coupling was run before the
calibration stage.

## Changes to the reviewed c26 package (all keep the witness results unchanged; Y1 checks this)

| ID | File | Change | Why |
|---|---|---|---|
| D-S1 | l5check.py | `main(..., w=None)`: rebuilds from the job's expected w (default: the witness). Check (5) compares the real-root count of each m_Q ≥ 2 factor with the L5 record, instead of the hard-coded witness value 4. | Needed to run the checker at any coupling. This is the "independent rebuild from the expected w" of §4.3 (S-M1). |
| D-S2 | l5gen.py | `run(..., w=None, audit_out=None)`, with expected w. Implements G1–G4 of §3.4 and writes an audit record with the degrees a, b, c, e, the Sylvester bound, the sample points used and skipped, the extra point, and the non-degeneracy flags (ChatGPT round-3 reminder). Sample points are skipped by testing the leading θ-coefficients exactly (G3); before, degree drops were tested after substitution, which is equivalent. | §3.4 and the round-3 implementation reminder |
| D-S3 | l5.py (`run`, m_Q ≥ 2 part) | A repeated common θ (disc = 0 in K), or a zero divisor in K(θ), is marked UNSETTLED instead of crashing (`sign_at` could not terminate on disc = 0). The sweep's general treatment (`sweep_mq2.py`) then settles it. | Met at μ = 0.151: the slice node there has common θ = 0 with multiplicity 2 |
| D-S4 | l5.py, l5check.py, l5gen.py | **New settlement "excluded (E1)"** for an algebraic candidate τ. It applies when every common θ of g and the row-0 conditions over Q[τ]/(f) is a root of d₀·Q′(r), so each such point has d₀ = 0 or m_Q ≥ 2. The certificate is d₀·Q′(r) = q·d in Q[τ]/(f)[θ], and the SymPy checker verifies it. | At the witness the slice node had rational τ = ±1/10 and went through the rational pipeline. At other couplings the slice node has algebraic τ, so its τ appears as an algebraic candidate factor. This is the exceptional set E1 of the C26 L5 design (m_Q ≥ 2 points are not simple-root points; they are classified in the m_Q ≥ 2 part), applied to algebraic τ. **Flagged for review.** |
| D-S5 | l5.py, l5check.py, l5gen.py | A rational candidate τ with no real crossing root (d₀ ≠ 0) is recorded in `rational_candidates_without_points`. The checker accepts it only after re-checking, independently, that g(θ, τ) has no real root with d₀ ≠ 0. | Met at μ = 0.151 (τ = 0 had no real crossing point) |

## New files

- `gen43_sweep.py`: the driver and per-coupling job.
- `c26/sweep_mq2.py`: the general m_Q ≥ 2 treatment of §3.3 (rational τ*, linear or repeated common θ over K(i),
  split θ = 0 / −p1, quadratic over K(θ)(i)).
- `c26/readback.py`: the S-M1 read-back of the w actually used.

## Cost

One coupling takes about 7 minutes on one core in the sandbox (the witness about 2.5 minutes). This is more than the
pre-registration's estimate (1–2 h for the whole grid on 2 cores). The full grid in the sandbox takes about 2.5 h.

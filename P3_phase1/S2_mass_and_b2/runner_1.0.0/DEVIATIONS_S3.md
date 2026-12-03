# gen43-s3 1.0.0: deviations from, and interpretations of, the S3 pre-registration v9

Recorded by Claude (builder), 2026-12-02. These are listed for review. None was chosen after seeing a grid result,
except where the entry says so.

## Deviations

**D-S3-1. How the parametrised models are plugged in.**
- v9 §7 names `c26/model_c.py` (E1-c, E2-c) and a driver. The C26/S1 pipeline is otherwise reused unchanged.
- To reach the pipeline without editing frozen files, `model_c.install(c)` acts in the running process only:
  - it pre-populates the verifier's model cache `g5._MODELS` with ModelC(c) under the witness key;
  - it replaces the attribute `bhmap_defs.Model` with the class E1C(c).
- No file on disk is changed. Each process sees exactly one c, and c is read back from the job's evidence.
- E2-c's regression against the frozen constructor captures the frozen local `X` by running the frozen
  constructor under `sys.settrace`. No copy of the frozen code is used for that comparison.

**D-S3-2. The certificate guard is in the S3 copy of `c26/common.py`.**
- `load_cert` refuses any pinned certificate when an installed c ≠ −1/3 (v9 §2.3; tested by P-M6).
- This is the only change to that file.

**D-S3-3. A `--c` option in the S3 copy of `gen43_sweep.py`.**
- It installs c at the start of a job. It is used for X1: the witness job at c = −1/3 through the parametrised
  engines.
- With no `--c`, the S3 copy behaves exactly as S1. The S1 calibration (stage calib) runs without it.

**D-S3-4. The APPLICABLE branch for c ≠ −1/3 (§4 items 2–3) is a guarded stop.**
- If any c ≠ −1/3 turns out APPLICABLE, the driver stops. The S1 job and pointwise grid would then have to be wired
  to c-specific g_c, d₀ and Q′, with a checker rebuild, before continuing.
- **This was decided after development data were seen.** While the Ŷ solver was being written, the system was found
  inconsistent with c symbolic. Solvability was also evaluated at c = 0, −1 and 1 (see I-3). The S3-0 code then
  showed the same thing as a pre-registered outcome.
- If any reviewer wants the full branch built and exercised anyway (for example at −1/3), that can be done.

**D-S3-5. Zero test for the Ŷ equations.**
- v9 §2.1 says coefficients are matched "monomial by monomial in cot θ₁, cot θ₂".
- The implementation rewrites each first-derivative coefficient with `bhmap_defs.to_poly_trig`, clears the
  denominator (a power of sin θᵢ), reduces modulo C_i² + S_i² − 1, and matches monomials in (C₁, S₁, C₂, S₂). This is
  the frozen B6 audit's exact zero test on the chart.
- In the run, every coefficient was a constant (no trig monomial survived), so the two readings coincide.

**D-S3-6. Structure (§2.3) at NOT APPLICABLE values.**
- v9 §4 item 1 lists §2.1–2.2 and §2.3 together as giving one status. It does not say which wins when the divergence
  derivation fails and the structure is unchanged.
- The driver gives NOT APPLICABLE (decided at §2.1) as the status and records the structure re-derivation alongside
  it, as information.

## Interpretations (for the reviewer to accept or reject)

**I-1. Check 2(b) when the symbolic solution space is empty.**
- v9 §2.1 2(b) says: "for symbolic c, the derived solution equals the proposed Y(c)", and its failure is a STOP.
- The derived solution space over K(c) turned out to be **empty**: there is no constant Ŷ for generic c. So 2(b)
  has nothing to compare at symbolic c.
- It was evaluated wherever a derived solution exists. That is only c = −1/3 (the symbolic solve is
  non-specialisable there, and the direct solve gives a unique Ŷ). There it holds: the proposed Y(−1/3) equals the
  derived one, which is also the frozen Y (2(a)).
- This is treated as "not evaluable", not as a failure and not as a STOP. The reviewer should confirm this reading.

**I-2. "Pivots used in the symbolic solve" (2(d)).**
- The symbolic elimination has 80 pivots, all non-zero constants in Q(i), because M does not depend on c.
- The augmented column then has 240 residual entries r_k(c) = r0_k + c·r1_k over K. The first non-zero one is the
  pivot that witnesses inconsistency. The symbolic solve is "valid at c" when that pivot is non-zero at c.
- All non-zero residuals are recorded with their roots in c.

**I-3. Order of work (disclosed).**
- v9 §7 puts the Ŷ derivation and planted bugs before any grid value is read.
- While the Ŷ solver was being developed, before the S3-0 run, the solvability of the Ŷ system (rank of M against
  [M | b]) was computed at the grid values c = 0, −1 and 1, as well as at the development values. All three were
  inconsistent.
- No Jordan, L5 or structure quantity at any grid value was computed before the S3-0 run.
- The S3-0 checks, the planted bugs and the grid were then run in the registered order by the driver.

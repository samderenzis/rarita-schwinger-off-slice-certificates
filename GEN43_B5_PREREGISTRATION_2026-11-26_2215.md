# GEN43 — revision B5 (self-review and enhancement): pre-registration

- **Recorded:** 2026-11-26 22:15 CT, by Claude, before any B5 computation.
- **Owner instruction (2026-11-26 22:07 CT, verbatim):** *"Good i cannot use chagpt yet, do further analysis on the results see what you want to correct or enhance"*, under the 21:03 CT authorization ("i authorize it all").
- **Rules unchanged:** frozen read-only; no commit or push; no human-verification claim; tags CERT / EXACT-GEN / NUM / DERIVED / HYP; a negative control for every new claim.

| ID | Work | Pre-registered expectation |
|---|---|---|
| E1 | Exact arithmetic in ℚ(i)(√v) for M-V (v rational, not a square); rank sequences at points with μ rational and ε = √v | S13 points (μ = 1/10, 13/100, 137/1000 on the τ = 0 curve): ranks (A² − y₀)ᵏ = (12, 8, 8), **semisimple** (as EXACT-GEN found) |
| E1′ | Search for an exact off-slice crossing in ℚ(i)(√v): rational μ, τ, with v = ε² rational | if one exists: ranks (A − r)ᵏ = (12, 8, 7, 7), i.e. **J₂ ⊕ 3J₁** (frozen Theorem J). Anything else is a finding against the record. If none is found in the search, T-J′ stays NOT DONE |
| E2 | Adaptive box tiling for real extra roots over a large compact part of C₀: μ ∈ [1/20, 17/100], \|ε\| ≤ 9/10 of the first det S⁰ zero, τ ∈ [0, 1] | all leaves CERTIFIED except near the τ = 0 tangential zero of D. There, use D = D(μ, ε, 0) + τ·R with D(·, ·, 0) a certified square, and try R ≥ 0 |
| E3 | Test the hypothesis "det S⁰ = 0 bounds hyperbolicity": classify exact points just inside and just outside each det S⁰ = 0 curve near the witness band; test a₀ ≠ 0 on the curves | inside: real roots; just outside: one y < 0 (when d₀ flips with a₀ fixed). Any real-roots point just outside, or a non-real point inside, contradicts the hypothesis |
| E4 | Line-by-line wording audit of the B1–B4 reports against the certificates | an errata list; nothing is silently rewritten |

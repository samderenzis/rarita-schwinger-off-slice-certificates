# GEN43 — deep exploration (B4): plan and pre-registration

- **Recorded:** 2026-11-26 21:10 CT, by Claude, before any section below is run.
- **Owner authorization (2026-11-26 21:03 CT, verbatim):** *"We need to do some more work on it, analyze your results and stuff then enhance it, we want a heavy hitting py to really show details we may need or miss in adjacent areas or deeper in the same ones, i authorize it all."*
- **Rules kept:** frozen files read-only; no commit or push; no human-verification claim; every result tagged EXACT-GEN, NUM or CERT; anything promoted to CERT gets a negative control.

## Sections and pre-registered expectations

| § | Question | Pre-registered expectation (source) | Counts against the transcription or the record if… |
|---|---|---|---|
| S1 | Crossing thresholds at the witness. The crossing reaches τ = 0 at ε_L and τ = 1 at ε_U | ε_L² = (34404 − 12√5659689)/823, ε_L ≈ 2.6674; ε_U² = (58228 − 20√1645345)/823, ε_U ≈ 6.2912 (frozen JORDAN_STRUCTURE_COMPLETE) | g(μ_w, ε, τ = 0) or g(μ_w, ε, τ = 1) is not divisible by the corresponding quadratic in v = ε² |
| S2 | Number of crossings τ ∈ (0, 1) over a rational (μ, ε) grid (exact Sturm counts) | 2 crossings for 0 < \|ε\| < ε_L at the witness μ (frozen); elsewhere unknown | at μ near μ_w the count is not 2 for small ε ≠ 0 |
| S3 | Root-location phase map of the extra roots over (μ, ε, τ): any complex pair or y < 0 (loss of real characteristic roots)? | unknown. If it occurs with det S⁰ ≠ 0, it is a principal-symbol non-hyperbolicity finding | — (data) |
| S4 | Largest extra-root ratio max_τ y/r² over (μ, ε) | unknown; > 1 at the witness (B26, τ = 0) | — (data) |
| S5 | Real triple crossings at the witness (Q̂(r) = ∂_y Q̂(r) = 0 with ε ≠ 0) | ε ≈ 10.133 and 10.397 (frozen table; also beyond the det S⁰ zero at 10.118) | no common root near these values |
| S6 | Eigenvalue splitting near the slice crossing (Puiseux exponent) | a J₂ block ⇒ splitting ∝ δ^{1/2} | exponent ≈ 1 (no block) |
| S7 | Full P (constraint modes included) at the slice crossing for π′ ∈ {1/2, 1, 2} | π′ = 1/2: constraint roots ±\|ξ\|/2, so P inherits A's structure at r; π′ = 1: constraint roots coincide with the light cone, so the structure of P at r may change | — (data; new) |
| S8 | Other backgrounds (b₁, b₂) = (1, 1/2), (1, 1), (1/2, 1/3): do the zero blocks, R8 and the light factor (x² − r²)⁴ persist? | unknown; if they fail, the B07–B09 structure is witness-specific | — (data) |
| S9 | Conditioning near crossings (NUM) | cond(V) grows like a power of the distance to the crossing | — |
| S10 | Lower-order (Levi) terms | **not attempted**: needs the subprincipal symbol from the full operator | — |

## Addendum (21:14 CT, still before any run)

| § | Question | Pre-registered expectation |
|---|---|---|
| S6′ | On the slice (ε = 0), the extra pair of Q̂ is a double root y₀(τ) at every τ (disc_y ∝ ε²). Is that eigenvalue pair of A a Jordan block or semisimple? Decided exactly by the ranks of (A² − y₀I)ᵏ at rational slice points | **unknown.** Ranks (12, 8, 8) ⇒ semisimple; (12, 8, 6, 6) or similar ⇒ Jordan structure on an open set of directions on the slice |

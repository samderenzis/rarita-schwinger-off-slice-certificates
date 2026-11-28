# GEN43 — revision B6 (continued checking and refinement): pre-registration

- **Recorded:** 2026-11-26 23:50 CT, by Claude, before any B6 computation.
- **Owner instruction (2026-11-26 23:45 CT, verbatim):** *"We must wait for chatgpt, until I can get him to evaluate lets continue checking and refining it all, we can reference online and our own work so far"*. This falls under the 21:03 CT authorization ("i authorize it all").
- **Rules unchanged:**
  - Phase 2.1 is frozen and read-only; no N0b or Phase 2.2 work.
  - No commit or push.
  - No human-verification claim; AI agreement is not human review.
  - Tags CERT / EXACT-GEN / NUM / DERIVED / HYP.
  - Every new certificate gets a negative control; every new check gets a control or a broken-object unit test.
- **Literature** is context only. A paper agreeing with us is not verification of our results.

| ID | Work | Pre-registered expectation |
|---|---|---|
| F1 | Re-run the 57 B2–B4 planted-bug mutants on the B5 code (B5 report §7 gap) | 57/57 caught. Anything less is a regression and is reported |
| F2 | Extend the real-roots certification in C₀ from \|ε\| ≤ 3 up to a staircase under the first det S⁰ zero, for μ ∈ [0.10, 0.17]; leaves use either the plain D > 0 proof (B31 handler) or the square-split proof (B38 handler) | CERT up to about 0.97 × the zero. In the last few percent, d0 → 0 makes Bernstein slow. Leaves that fail are reported as INCONCLUSIVE (method limit) unless an exact point shows non-real roots, which would be a finding against the B4/B5 point evidence |
| F3 | Independent numerical cross-check (mpmath, 50 digits, a different algorithm: numerical rank from singular values of (A − λ)ᵏ in the original 16-dimensional P, not in the 12-dimensional chart) at the B36 and B37 points | Same Jordan types: J₂ ⊕ 3J₁ at the light root at B36, and semisimple at B37. A disagreement means one of the two methods is wrong and is investigated, not resolved by preference |
| F4 | Literature check of the framing: Velo–Zwanziger acausality; the charged massive spin-3/2 results of Johnson–Sudarshan, Deser–Pascalutsa–Waldron and Porrati–Rahman; strong vs weak hyperbolicity (Kreiss) | Our use of the terms matches the standard definitions. Any mismatch goes into the errata |
| F5 | Wording audit of the B5 report (same procedure as E4) | Short errata list, possibly empty |

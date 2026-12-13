# runner 1.2.0: changes from runner 1.1.0 (code hash bab93ba3…e5c7)

Made 2026-12-05 by Claude on the owner's instruction (10:40 CT): "Enhance the system logic so it obtains even sharper
detail and rerun". Options chosen by the owner: type whole curve pieces; classify the −r branch; fuller certificates;
fix the F2/F4 gap. Runner 1.0.0 and 1.1.0 are kept unchanged. Reviewed by AI only (pending). Everything below is on
the E2 component path only; the 1.0.0 code path, which the model's points take, is unchanged (the calibration digests
are the test).

| File | Change |
|---|---|
| `c26/l5comp.py` | (1) **Whole-component typing.** When every condition of every row vanishes identically on a component, the component is classified whole: 5J₁ at every point with d₀ ≠ 0 and m_Q = 1 (previously INCONCLUSIVE). (2) **A statement per component:** J₂⊕3J₁ at every such point not over a listed candidate τ\*, or 5J₁ for a whole component, or excluded (d₀ ≡ 0). (3) **The −r branch:** rank sequence and type at −r for every L5 rational candidate point and every classified algebraic point (the latter over K(i) with the shift +r·d₀). (4) The evidence marks whole components. |
| `c26/l5check.py` (T5a) | (C9) the whole-component claim must agree with "no usable condition in any row" (the vanishing itself is checked by C3). For classified points, the −r rank sequence is recomputed with T5a's own K(i) code. |
| `c26/l5gen.py` (T5b) | A component with no usable condition (computed by T5b itself) must be claimed whole by the evidence; previously this was a G failure. |

**Why whole-component typing is sound (L3).** Take a simple crossing (m_Q = 1) with d₀ ≠ 0. There rank B₁₁ = 3, so
adj(B₁₁) ≠ 0 and some row ℓ_j is a non-zero left null vector. The outer blocks have rank exactly 2: at most 2 by B08,
and at least 2 because r has algebraic multiplicity 2 in each (B09: (x² − r²)², r ≥ 1). So "every 3×3 minor of
[B₀₀; ℓ_jB₁₀] and of [B₂₂; ℓ_jB₁₂] vanishes" holds if and only if ℓ_jB₁₀ and ℓ_jB₁₂ lie in the row spaces, if and
only if c = 0. If every condition of every row vanishes on the component, then c = 0 at each such point, so the type is
5J₁. By the same equivalence, a point where some usable condition is non-zero has c ≠ 0 and type J₂⊕3J₁.

**Driver 1.2.0 (not part of the runner hash).**
- Fuller certificates: for every typed point with rational τ, the E1 and E2 rank sequences and block sizes at +r and
  at −r. Issuance now also requires E1 = E2 at both shifts.
- F2 moved to host 4e and F4 to host 4c (D-1-14).

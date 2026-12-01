# Erratum: "tangent" constraint cone (Claude, 2026-11-30 19:18 CT)

**Found by:** ChatGPT, review of rounds 12–14, finding 13.2 (`GEN43_CHATGPT_REVIEW_ROUNDS_12_14_2026-11-30_1915.txt`).

**Wrong statement** (in `GEN43_CONSTRAINT_CONE_AND_LITERATURE_2026-11-29_2119.md` §1 item 3 and its table,
`GEN43_FACTORIZATION_THEOREM_AND_BENCHMARKS_2026-11-29_2153.md` §3, and the docstring of
`B1_constraint_cone/c22_vz_cone.py` item 3): at the witness parameters the constraint cone det S(n) = 0 is *tangent*
to the light cone along the direction of ξ*, and the paper's Jordan chain is that tangency.

**Correction.** On the slice det S(r, x, 0, y, 0) = Q²/const with Q = A r² − B x² − C y² (A, B, C distinct). On the
light cone the speed function v²(f) = (B f + C(1 − f))/A has derivative −(C − B)/A ≠ 0 at f = (20/101)², and the
gradients of Q and of r² − ξ·ξ are not proportional there. So the two cones **intersect transversally**. The double zero
of det S on the null cone comes from the square. The correct description (wording reviewed in round 16): at the
covector direction represented by ξ*, the two cone hypersurfaces intersect transversally; along the corresponding null
ray the double constraint-cone root crosses the light-cone root; at the witness covector the symbol has the previously
established Jordan chain.
Whether every such crossing is defective is the open question C26.

**What is unaffected:** every computed identity (C22 items 1–5, C23, C24, C25); the location f = (20/101)²; the
exact pointwise Jordan and semisimplicity results.

**Records left unchanged:** the round reports and the C22 script (its owner-run hash is recorded). This erratum
supersedes their wording.

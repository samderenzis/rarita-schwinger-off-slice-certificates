# S3 pre-registration v3 — referee review

**Overall verdict: GO WITH FIXES.**

Version 3 is a substantial improvement. Most of the six changes from the previous review are now addressed. The exact intertwiner is a particularly good improvement over relying only on similarity invariants.

I would not authorize implementation quite yet. There are two mathematical details to tighten: the definition of the formal adjoint, and the completeness of the independent checker. There is also one literature-table correction.

## 1. Status of the six required changes

| # | Required change | Verdict | Assessment |
|---|---|---|---|
| 1 | Formal-adjoint verification of \(Y(c)\) | **PARTLY DONE** | The new procedure is useful, but the candidate relations are not guaranteed to cover the actual formal adjoint. |
| 2 | Exact basis map/intertwiner | **DONE, with a small addition** | The correction to the C26 history is honest, and the intertwiner equations are mathematically appropriate. |
| 3 | Complete fixed model inputs | **DONE** | The table specifies the previously missing quantities and branches. |
| 4 | C19 \(l_5\)/DPW wording | **DONE** | Correctly limits the claim to C19's parametrisation. |
| 5 | Explicit per-\(c\) statuses | **DONE** | The outcome/failure distinction is clear. |
| 6 | Literature update | **PARTLY DONE** | Much better coverage, but the exceptional-point paper needs a more precise description. |

## 2. Adjoint check — PARTLY DONE

The basic idea is good:

1. Start with the frozen \(c=-1/3\) definitions.
2. Determine the actual relation between \(X\) and \(Y\).
3. Derive why that relation follows from the field equation or action.
4. Test it at every grid value and symbolically in \(c\).

However, I would not restrict the search to the three listed candidates.

**The formal adjoint of the full field operator is not necessarily the same thing as applying one of three spinor-matrix conjugations to each \(X_A\) separately.**

Depending on the action and conventions, the operation may also involve:

- Raising or lowering the vector index.
- Interchanging vector indices.
- Integration by parts and derivative terms.
- Complex conjugation of coefficients.
- A sign or phase associated with the field bilinear.

In particular, the formal adjoint should be derived from the actual quadratic action or field equation, not selected from a finite list of plausible matrix transformations.

### Required amendment

Keep the three candidate tests, but make them diagnostic rather than exhaustive. Require the builder to derive the adjoint operation from the frozen action and its conventions, including the vector indices and integration-by-parts terms. Then verify that the proposed \(Y(c)\) is the resulting partner.

If one of the three candidates matches, record it. If none matches, derive the correct relation rather than assuming the construction is invalid.

Also require the derivation to establish the relation for symbolic \(c\), not merely interpolate agreement at the nine rational values.

## 3. Intertwiner — DONE, with one addition

The correction about C26 is honest and important. The earlier description of a fixed C26 basis map was inaccurate, and v3 now explains the actual situation.

The new equations are correct.

Given
\[
B=KS,
\]
and
\[
PB=BT_{\mathrm{E1}},\qquad
PK=KT_{\mathrm{E2}},
\]
we obtain
\[
T_{\mathrm{E2}}S=ST_{\mathrm{E1}}.
\]

If \(S\) is invertible, the two restricted matrices are similar. This is a direct exact comparison, stronger than merely comparing traces and rank sequences.

**One addition:** explicitly record the exact checks
\[
LB=0,\qquad LK=0,
\]
and
\[
\operatorname{rank}B=\operatorname{rank}K=12.
\]

The plan calls these exact bases of \(\ker L\), but recording these conditions makes the basis and intertwiner evidence self-contained.

Also make clear that the intertwiner is required at every point where both engines are being compared, not necessarily at points where E1 is not run.

## 4. Literature — PARTLY DONE

The comparison table is much better than the previous version. The distinctions between flat-space electromagnetic models, curved backgrounds, EFT formulations and the GEN43 reduced symbol are useful.

I found one material issue.

### The 2026 chiral Feshbach–Villars paper

The entry for arXiv:2611.30225 says:

> A different (chiral Feshbach–Villars) charged spin-3/2 model whose principal symbol is normally hyperbolic.

The paper's abstract also explicitly reports a **second-order exceptional point** at a critical spin-\(3/2\) channel. [arXiv](https://arxiv.org/abs/2611.30225?utm_source=chatgpt.com)

That matters because exceptional points are closely related to eigenvalue coalescence and possible non-diagonalizability.

However, do not overstate the connection: the reported exceptional point concerns its chiral Feshbach–Villars Hamiltonian/Landau-level problem. It is not automatically a classification of the Jordan structure of its principal symbol, much less the GEN43 symbol.

I recommend changing the table entry to:

| Work | Jordan structure classified? |
|---|---|
| Siahaan, arXiv:2611.30225 | Second-order exceptional-point behaviour reported in a different chiral Feshbach–Villars model; not a classification of the GEN43 reduced principal symbol. |

That is more accurate and makes the distinction scientifically useful.

### Benakli 2026 publication information

One small update: the journal version of arXiv:2512.10001 is now independently confirmed as *JHEP* 2026, article 193, published 18 February 2026. [Springer](https://link.springer.com/article/10.1007/JHEP02%282026%29193?utm_source=chatgpt.com)

The paper's EFT formulation is still distinct from GEN43. Its coefficient should not be identified with GEN43's \(c\). [arXiv](https://arxiv.org/abs/2512.10001?utm_source=chatgpt.com)

The other recent entries are accurately identified at a high level:

- Delplanque–Skvortsov's 2024 action is for a massive spin-\(3/2\) field in a constant electromagnetic background. [Springer](https://link.springer.com/article/10.1007/JHEP08%282024%29173?utm_source=chatgpt.com)
- Benakli–Daniel–Ke's 2023 work derives interacting spin-\(3/2\) and spin-\(1/2\) equations from the first massive level of the open charged superstring. [Springer](https://link.springer.com/article/10.1007/JHEP03%282023%29212?utm_source=chatgpt.com)
- The 2026 Einstein–Maxwell paper addresses the consistency bound for charged massive spin-\(3/2\) fields when gravity is included. [APS Journals](https://journals.aps.org/prd/abstract/10.1103/qpnl-91n5?utm_source=chatgpt.com)

I agree with the modest wording that the literature search is selective and does not establish novelty.

## 5. New problems in v3

There are two additional points I would address.

### A. Independent checker coverage

Section 2.3 says every derived object is rebuilt at each \(c\), including:

- \(\widehat Q_c\);
- \(g_c\);
- \(Q'_c\);
- L5 elimination inputs;
- D-S4 exclusion data.

But §2.4 says the independent checker rebuilds:
\[
X(c),\quad S^\rho(c),\quad d_0(c),\quad A_c,\quad g_c.
\]

That list does not explicitly include all the downstream objects claimed in §2.3.

I recommend explicitly requiring the independent checker to rebuild or independently verify the complete set of objects needed for the L5 and D-S4 arguments. Otherwise, the phrase “the independent checker rebuilds everything” is stronger than the listed implementation requirements.

### B. EXACT-X wording

The new explanation is good. One subtlety should remain explicit: the two engines share the stated mathematical model, so their agreement does not independently validate the derivation of that model.

The current §6 already acknowledges this. I would retain it unchanged.

---

## 6. Suggested exact amendments for v4

These are the changes I would send to Claude.

```text
GEN43 PAPER 3 — S3 PRE-REGISTRATION v4
PROPOSED REFEREE AMENDMENTS ONLY

1. FORMAL-ADJOINT DERIVATION (§2.1)

Retain the three candidate matrix relations as diagnostic tests.

However, they are not assumed to exhaust the possible formal-adjoint
operation.

The formal adjoint must first be derived from the frozen quadratic
action or field equation, using the paper's conventions. The derivation
must account for:

- spinor conjugation;
- vector-index raising/lowering and any index interchange;
- complex conjugation of coefficients;
- integration-by-parts terms where applicable;
- signs and phases fixed by the field bilinear.

The resulting relation is then checked entry by entry at c = -1/3
and derived for symbolic c.

If one of the three candidate relations matches, record it.
If none matches, derive the correct relation from the action rather
than assuming that the proposed Y is invalid.

The proposed Y(c) must agree with the derived formal-adjoint
construction. Any disagreement is a STOP and a builder/model
derivation issue, not a mathematical result about the Jordan defect.

2. BASIS VALIDATION (§2.2 ITEM 4)

In addition to B = K S, det(S) != 0 and
T_E2 S = S T_E1, explicitly verify:

L B = 0,
L K = 0,
rank(B) = rank(K) = 12.

Record these exact checks at every point where the two engines
are compared.

The intertwiner is accepted only if both matrices are verified
bases of the same ker L and the exact similarity residual is zero.

3. LITERATURE CORRECTION (§0.1)

For arXiv:2611.30225, amend the comparison-table entry:

"Second-order exceptional-point behaviour is reported in a different
chiral Feshbach–Villars Hamiltonian/Landau-level problem. This is not
a classification of the Jordan structure of the GEN43 reduced
principal symbol."

Do not describe the reported exceptional point as a classification
of the principal symbol unless that is independently established.

Update arXiv:2512.10001 to record its confirmed journal publication:
JHEP 2026, article 193, published 18 February 2026.
Its EFT coefficient remains distinct from GEN43's c.

4. INDEPENDENT CHECKER COVERAGE (§2.4)

List the complete objects rebuilt or independently verified by the
checker, including:

- Qhat_c and g_c;
- d0_c and Q'_c;
- the L5 elimination polynomials and candidate conditions;
- the D-S4 exclusion inputs and settlement identities.

If any object is generated by the runner rather than independently
rebuilt, identify it explicitly and state what independent evidence
checks it.

Do not describe the checker as rebuilding "everything" unless
the full downstream chain is covered.
```

## Final verdict

| Area | Assessment |
|---|---|
| Research question and scope | OK |
| Nine-value grid | OK |
| Complete model inputs | DONE |
| C19/DPW distinction | DONE |
| Per-\(c\) statuses | DONE |
| Exact intertwiner | DONE, add basis-kernel checks |
| Formal-adjoint derivation | Needs clarification |
| Literature comparison | Correct one exceptional-point entry |
| Independent checker coverage | Needs explicit completeness |

**Verdict: GO WITH FIXES.**

I consider v3 close to approval. The research design remains worthwhile, and I would keep the grid, the no-prediction policy, and the one-coupling scope unchanged. The main outstanding issue is ensuring that \(Y(c)\) really is the operator dictated by the underlying field construction, rather than merely a parametrisation that passes selected algebraic tests.

This review is of the supplied pre-registration text and the cited literature, not an inspection of the frozen source files or an independent derivation of the GEN43 field equations.
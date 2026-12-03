# Referee review — S3 pre-registration v2

**Overall assessment: the research question is worthwhile, and the plan has a good foundation. However, I recommend GO WITH FIXES, not GO yet.** The main concerns are not the choice of nine values or the decision to make no prediction. They are the precise definition of the parametrised model, validation of the adjoint operator, and a few details needed to make the proposed exact checks genuinely auditable.

Nothing in this review assumes that S3 has been computed.

## 1. Scope — OK, with one clarification

The central question is clear: at the fixed witness coupling and fixed background, does the Jordan defect at simple light-cone crossings persist as the Pauli coefficient \(c\) varies, or do some values produce semisimple crossings?

That is a useful first experiment. It isolates one model parameter while keeping the other conditions fixed. It is deliberately narrower than a full parameter-space study, but that is a strength for a first investigation, not a reason to reject it.

The distinction from S4 is also appropriate. S3 tests a linear-in-\(F\) family; it does not test the all-orders Porrati–Rahman construction.

**Clarification:** State explicitly that the conclusion is about the specified reduced symbol and its crossing eigenspaces, not about curing the full field theory. A disappearance of the Jordan defect in this symbol would be a candidate cure direction, not evidence of causal propagation or strong hyperbolicity.

## 2. The grid — OK

The nine values are fixed in advance and cover useful algebraic forms:

- \(c=-1\) and \(c=1\): commutator and anticommutator endpoints.
- Values on either side of \(-1/3\).
- \(c=0\): removes one of the two ordered terms.
- \(c=-1/3\): regression value.

I don't see an obviously purposeless value. Nor is there a compelling missing value that must be added before the first run.

The important limitation is already stated: eight new values do not establish what happens throughout the continuum of \(c\). Keep that limitation prominent in any results summary.

## 3. Validation — FIX

The two parametrisations, exact regression, generic-\(c\) identity, and planted bugs are a strong start. The five P-M mutants address several realistic implementation errors.

I would add three requirements.

1. **Validate the basis transformation at every \(c\).** The plan says the engines produce the same \(A_c\) up to the C26 basis map. Verify exactly that the map is invertible at every applicable grid value, and that the transformed matrices are related by the stated similarity. Do not assume the C26 map remains valid merely because the formula is unchanged.

2. **Check the parametrised model's structural identities independently.** The generic-\(c\) identity checks the change in \(X_A\), but it does not by itself establish that every downstream construction uses the intended \(X_A(c)\). The independent checker should rebuild the relevant objects from the expected \(c\), rather than accepting matrices or coefficients supplied by the runner.

3. **Record the exact regression objects.** The digest comparison is useful, but preserve the entry-by-entry matrix comparison, basis-map verification, and the exact objects entering the digest. A digest match alone does not explain what was compared.

The calibration suite should also include tests specifically aimed at the new parametrisation and its derived matrices. The S1 mutants are useful regression tests, but they cannot be assumed to cover every new S3-specific failure mode.

## 4. The Y parametrisation — FIX

This is the most important mathematical clarification.

The plan gives \(Y\) the same \(c\) as \(X\), and says this is derived rather than assumed. That is the right intention. But **the divergence identity alone is not necessarily a sufficient test that \(Y(c)\) is the correct adjoint-form operator associated with \(X(c)\).**

I recommend requiring both:

- An exact derivation and verification of the formal-adjoint relation between \(X(c)\) and \(Y(c)\), using the paper's gamma-matrix, index, and conjugation conventions.
- The exact divergence-identity check already proposed.

The first checks that the adjoint operator has been parametrised correctly. The second checks that the resulting constraint structure satisfies the required identity.

If the divergence identity fails, reporting that the C26 pipeline is not applicable is reasonable. But phrase the outcome carefully: it means **not applicable to the proposed C26 analysis at that \(c\)**. It does not establish that the underlying model has no meaningful analysis or that the value of \(c\) is physically excluded.

## 5. Structure re-derivation — FIX

Recomputing B07, B08, B09 and B20 at every \(c\) is exactly the right principle. The plan correctly avoids assuming that the C26 certificate structure survives a change of coefficient.

I would make two things explicit:

- The rank bound and block pattern must be checked as exact identities under the same conventions and basis map used by the pointwise analysis.
- Every derived object used by the C26/S1 pipeline must be rebuilt from the new \(A_c\), including the relevant \(d_0\), \(Q'\), and elimination inputs. No pinned C26 polynomial or certificate should silently be reused as though it were valid at new \(c\).

The plan mostly says this already, but a single explicit sentence would remove ambiguity.

The `STRUCTURE CHANGED` outcome is appropriate. It is important that such a result not be forced through the old C26 machinery.

## 6. No predictions — OK

I agree with the decision not to predict the outcome at the new values.

C19's \(l_5\) result singles out \(c=-1/3\) in one exact sense, but the plan correctly says there is no demonstrated derivation connecting that fact to the L3 coupling row or the Jordan defect.

It would be an error to infer that the defect must disappear when \(l_5\ne0\), or that it must persist because DPW found pathologies in related models.

X4 is appropriately framed as an open question. Persistence and disappearance should both be treated as legitimate outcomes.

## 7. Labels and limits — FIX

The labels are broadly honest:

- `EXACT-GEN` for the elimination and candidate-completeness result on the parametrised model.
- `EXACT-X` for agreement between two exact implementations of the stated model.
- No claims between sampled \(c\) values, at other couplings, or about causality.

I would tighten the description of `EXACT-X`: two implementations provide an independent computational check, but they are not independent validation of the underlying physical model or of the mathematical derivation used to define it.

There is also a parameter-definition gap. The scope fixes \(m^2\), \(b_1\), \(b_2\), and \(w\), but the displayed \(X_A\) contains \(m\), \(\lambda\), and \(c_1\). The pre-registration should specify their exact values and conventions, including the sign/branch chosen for \(m\). If some are already fixed elsewhere in the frozen model, identify the exact source and state that they are held fixed.

That matters because otherwise the purported one-parameter variation in \(c\) is not completely specified by the pre-registration itself.

## 8. Feasibility and stop rules — OK, with one addition

The pilot-first approach is sensible. The two-hour limit is a reasonable operational budget rule, and the ordering avoids spending time on the full grid before the parametrised model has passed regression.

The distinction between `NOT APPLICABLE`, `STRUCTURE CHANGED`, and `INCONCLUSIVE` is also correct. They are meaningful outcomes, not necessarily software failures.

One addition: distinguish a mathematically inconclusive result from an implementation or infrastructure error in the per-\(c\) status record. The existing STOP rules point in that direction; make sure the final record preserves the distinction between:

- `COMPLETE` — the registered analysis was completed;
- `INCONCLUSIVE` — the analysis could not settle the mathematical question;
- `NOT APPLICABLE` — the proposed analysis does not apply at that \(c\);
- `STRUCTURE CHANGED` — the required C26 structure does not hold;
- `ERROR` — the computation or implementation failed.

A two-hour timeout should not be converted into any kind of mathematical conclusion.

## 9. Prior work — FIX

The historical summary is broadly fair, but it needs careful wording and a more explicit literature qualification.

- **Velo–Zwanziger:** The account is fair. Their work identifies superluminal wave-front propagation in the minimally coupled spin-\(3/2\) system in an external electromagnetic potential. [DOI](https://doi.org/10.1103/PhysRev.186.1337?utm_source=chatgpt.com)
- **Deser–Pascalutsa–Waldron:** The summary is broadly consistent with their paper's treatment of non-minimal couplings, degrees of freedom, unitarity, and causality. Their conclusion that the models they examine retain acausality is relevant background, but it does not settle the specific Jordan-structure question posed by S3. [arXiv](https://arxiv.org/abs/hep-th/0003011?utm_source=chatgpt.com)
- **Porrati–Rahman:** The summary is fair as a description of their constant-background construction and its non-minimal couplings. It is appropriately separated from the linear-in-\(F\) S3 family. [APS Journals](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.80.025009?utm_source=chatgpt.com)

There is one important qualification about C19. The plan says C19 finds DPW's degree-of-freedom conditions hold identically in \(c\), and that \(l_5=0\) only at \(c=-1/3\). But it also says the normalisation map to DPW's conventions has not been checked.

Those statements need to be separated more clearly. Either:

- provide the exact map from the C19 parameters to DPW's \(l_i\) conventions; or
- describe the \(l_5\) result as a statement in **C19's own parametrisation**, and avoid presenting it as a verified identification with DPW's original parameter conventions.

That is particularly important because X4 uses the \(l_5\) result as background motivation.

### Does DPW make S3 pointless?

No. The questions are different. DPW's work on causality and critical field strengths does not directly answer whether this particular reduced symbol has a defective eigenvalue at the specified crossing on the specified curved background.

S3 is still worthwhile, provided its conclusions remain limited to that symbol and setup.

### Recent literature

The two recent references should be checked and described more precisely before the pre-registration is frozen.

The 2026 paper *Planck mass gravitinos in Einstein-Maxwell backgrounds* is real, but its focus is the consistency of charged massive spin-\(3/2\) fields when gravity and Einstein–Maxwell backgrounds are included. It is not, from the material I found, a direct answer to S3's fixed-background Jordan-classification question. [APS Journals](https://journals.aps.org/prd/abstract/10.1103/qpnl-91n5?utm_source=chatgpt.com)

I could not confidently identify the cited `arXiv:2512.10001` in this search. Verify its title, authors, and relevance before retaining it.

More broadly, this is not a comprehensive literature review of strong hyperbolicity or diagonalizability for Rarita–Schwinger systems. The plan admits that the search was short, which is good. I would keep that limitation explicit and avoid implying that the literature has been shown not to contain a related analysis.

## 10. Other reliability issues — FIX

Two final points:

1. **Specify the exact model input completely.** As noted above, the displayed formula contains \(m,\lambda,c_1\), while the fixed-input list gives only \(m^2,b_1,b_2,w\). Identify the exact values and conventions or point unambiguously to the frozen source of those values.

2. **Define what happens if the formal-adjoint check and divergence check disagree.** This should not silently become `NOT APPLICABLE` and then be treated as an ordinary scientific outcome. It should be reported as a failure of the proposed parametrisation or its derivation, investigated before proceeding. The model should not be classified at that \(c\) until the discrepancy is understood.

---

## Required changes before approval

1. Add an exact formal-adjoint verification for \(Y(c)\), in addition to the divergence identity.
2. Verify the basis map is invertible and the matrix relation holds exactly at every grid value.
3. Specify the complete fixed model inputs, including \(m\), \(\lambda\), and \(c_1\), or give precise references to their frozen definitions.
4. Clarify that the \(l_5\) statement is in C19's parametrisation unless the DPW normalisation map is established.
5. Make the per-\(c\) status distinctions explicit, and ensure a parametrisation/adjoint inconsistency is investigated rather than simply classified as `NOT APPLICABLE`.
6. Verify the recent literature references, especially `arXiv:2512.10001`, and keep the literature claim modest.

**Verdict: GO WITH FIXES.**

The experiment is worth doing. The grid and no-prediction policy are sound, and the plan has a strong exact-computation framework. I would not authorize implementation until the adjoint construction, complete parameter specification, and basis-map checks are explicitly included. This is a review of the supplied pre-registration text, not an inspection of the underlying frozen code or paper.
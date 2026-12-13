# Stage R results record v3: Perplexity literature check (verbatim reply as pasted by the owner)

- Checked: GEN43_P3_STAGE_R_RESULTS_RECORD_2026-12-04_0003.md (v3), sections 3.0–3.1 and 4. Received about 00:08 CT. Overall: CORRECTIONS NEEDED (six corrections, all applied in v4). Note: several source links in the reply point to a different paper than the claim they follow; verdicts taken as given.

---

**Overall: CORRECTIONS NEEDED.** Most theorem numbers and statements match the full texts. I found four wording or hypothesis errors, and several items could not be checked because the fetch cut off the text. Item 6 found nothing.

The fetches returned only part of some papers. They cut off before:
- Abalos–Reula 2020, §IV.B.1
- Abalos 2022, §4 onward
- Métivier, App. A (Prop. 5.1)

I tried the ar5iv HTML versions, which cut off at roughly the same places. Everything below is from the arXiv texts, and the version I read is v2 for Abalos–Reula 2020 and v1 for Abalos 2022 and Abalos–Reula–Hilditch.

## 1. Abalos–Reula 2020 (1811.05558)

| Claim | Verdict |
|---|---|
| §II "we set any lower order term to zero" | CORRECT. The text says strongly hyperbolic systems "are stable under lower order terms additions" and "for the same reason we set any lower order term to zero"  [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/2111.06295). |
| Def. 2, four equivalent forms | CORRECT. They are uniform diagonalisability, the resolvent bound, a Hermitian form H(k) uniformly bounded against a fixed H⁰, and uniformly bounded e^{itA}  [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/2111.06295). |
| Theorem 1 (angle criterion, proof in App. A) | CORRECT. Strongly hyperbolic ⇔ hyperbolic and all angles between Υ_L and Φ_R below a constant ϑ < π/2. The proof is in appendix A  [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/2111.06295). |
| Lemma 2 (§III C) | CORRECT. The three equivalent conditions are:<br>(i) a degree-0 reduction in k makes A(k) diagonalisable;<br>(ii) all Jordan blocks of the Kronecker form have size 1;<br>(iii) the perturbed singular values are O(ε⁰) or O(ε¹).<br>The text also says an m ≥ 2 Jordan block makes the system "intrinsically weakly hyperbolic"  [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/2111.06295). |
| Theorem 2 and eq. (10) | CORRECT. Hyperbolizer ⇔ hyperbolic + a uniform maximum angle between Φ_L and Φ_R. Eq. (10) is the lower bound on cos θ. §III E completes the proof  [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/2111.06295). |
| Reductions may depend on k and be pseudo-differential of degree 0 | CORRECT. The Introduction allows pseudo-differential reductions of degree zero. §II says "in general it will depend on the wave number vector k_a"  [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/2111.06295). |
| §IV.B.1 ADM: J₂(0) for b = 0, no hyperbolizer | CANNOT CHECK. The text stops in the proof of Lemma 2. The Introduction does list Klein–Gordon, ADM and BSSN as examples in §IV  [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/2111.06295). |

## 2. Abalos 2022 (2111.06295)

- **§4 "is not affected by them":** CANNOT CHECK. §4 is "Constant coefficient and Strong Hyperbolicity" in the contents, but both fetches stop in §3. [arxiv](https://arxiv.org/pdf/2111.06295.pdf)
- **Theorem 8 (§3):** CORRECT, with one addition.
  - It is the subsidiary-system theorem, with the identity (30) and the on-shell system (31). [arxiv](https://arxiv.org/pdf/2111.06295.pdf)
  - Its hypotheses are Condition 3, Geroch fields satisfying Condition 1, optional extra Geroch fields M satisfying Condition 5, and the integrability identities (25)–(26). [arxiv](https://arxiv.org/pdf/2111.06295.pdf)
  - Write "Conditions 1, 3, (5)", because Condition 5 is needed only when M-fields exist.
- **Lemmas 4, 6, 7 and Conditions 1, 3, 5:** CORRECT. [arxiv](https://arxiv.org/pdf/2111.06295.pdf)
- **Theorems 11 and 12:** CANNOT CHECK, because they lie beyond the cutoff.
- **Numbering warning:** the appendix introduction in v1 says its lemmas "are used in the proof of Theorem 5". No Theorem 5 exists in the numbering I saw, where the first main theorem is Theorem 8. Numbering may therefore differ between drafts and the published CQG version, so pin the version before citing 11 and 12. [arxiv](https://arxiv.org/pdf/2111.06295.pdf)

## 3. Abalos–Reula–Hilditch (2410.18286)

Every claim is CORRECT against v1: [arxiv](https://arxiv.org/pdf/2410.18286.pdf)
- There are no numbered theorems, only Conditions 1–3.
- Condition 1 requires that the pencil has kernel only at a finite set of real λᵢ and that singular values satisfy σ ≥ cᵢ|λ − λᵢ|. That is linear approach, as the record says.
- The extension is eq. (9) and the covariant choice is eq. (11).
- §4.1 says the matrix "is easy to check" to be pencil-similar to a diagonal one. The conclusions say "a complete proof will be given in a longer version".
- There is no obstruction result and no intertwining map. §4 argues from uniqueness: Z = 0 stays 0.
- J is kept and damping B is omitted.

The record cites Front. Phys. 12, 1517192 (2025). I read only the arXiv v1, so the "proof deferred" statement is unverified for the published version.

## 4. Métivier 2014 (1310.4760)

| Claim | Verdict |
|---|---|
| Lemma 1.1 | CORRECT. γ‖u‖ ≤ C‖(L+γA₀)u‖ for all u ∈ C₀^∞(Ω) gives |γ||u| ≤ C|(L₁ + iγA₀)u|. The coefficients are only assumed continuous and bounded  [wkbysh.sakura.ne](https://wkbysh.sakura.ne.jp/note1.pdf). |
| Prop. 1.3 | CORRECT. It gives a bounded microlocal symmetrizer and recovers Ivrii–Petkov. The proof goes through Theorem 4.10, which was cut off  [wkbysh.sakura.ne](https://wkbysh.sakura.ne.jp/note1.pdf). |
| Prop. 5.1 (equivalent forms) | CANNOT CHECK. It is in App. A §5.1, beyond the cutoff. Prop. 4.2 does say other equivalent forms follow from Prop. 5.1  [wkbysh.sakura.ne](https://wkbysh.sakura.ne.jp/note1.pdf). |
| Thm 1.5 (Lipschitz symmetrizer sufficient) | WRONG on the hypothesis. The coefficients must be in **W^{2,∞}**, not W^{1,∞}  [arxiv](https://arxiv.org/pdf/1811.05558.pdf). W^{1,∞} is the hypothesis of Thm 1.4, which needs a symmetrizer that is C^∞ in ξ. §2 opens with "at least W^{1,∞}", but Prop. 2.4 and Thm 1.5 need W^{2,∞}  [arxiv](https://arxiv.org/pdf/1811.05558.pdf). |
| Prop. 3.7–3.8 | WRONG in wording. Prop. 3.7 (a = 1) gives bounded symmetrizers and L² and C^∞ ill-posedness, so it supports "bounded is not sufficient". Prop. 3.8 (a = \|x\|^α, 0 < α < 1) concerns C^α Hölder symmetrizers with L² ill-posedness, so it shows Lipschitz is sharp  [wkbysh.sakura.ne](https://wkbysh.sakura.ne.jp/note1.pdf). |
| Def. 4.1 / Prop. 4.2 | CORRECT with a split. Def. 4.1(ii) defines strong hyperbolicity as: L + B is hyperbolic for all matrices B. Prop. 4.2 only characterises it, through the strip bound and the estimate (4.1)  [wkbysh.sakura.ne](https://wkbysh.sakura.ne.jp/note1.pdf). |

The Introduction also states the equivalent form "L + B₁ hyperbolic for all matrices B₁(t,x)". [wkbysh.sakura.ne](https://wkbysh.sakura.ne.jp/note1.pdf)

## 5. Abalos 2019 (1707.05011)

- **Theorem 1:** CORRECT. It covers the square case dim A = dim α. Strongly hyperbolic ⇔ condition 1 (hyperbolic at some ω, with Nω having no kernel) and condition 2 (singular values O(ε⁰) or O(ε¹)). [pmc.ncbi.nlm.nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC5256023/)
- **Theorem 2:** CORRECT. In the rectangular case the conditions are still necessary. [pmc.ncbi.nlm.nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC5256023/)
- **Theorem 5:** CORRECT as stated, but the scope matters. The statement is: a singular value of order O(ε^l) occurs ⇔ B⁻¹K has an l-Jordan block. It is proved in the "Square operators" subsection, for T = K − zB with B invertible. [pmc.ncbi.nlm.nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC5256023/)
- **Theorem 6:** CORRECT.
  - If a singular value of T is O(ε^l) with l ≥ 2, then hT has one of order m ≥ l.
  - Hence (hB)⁻¹hK is non-diagonalisable and there is no hyperbolizer.
  - It assumes h does not depend on z. [pmc.ncbi.nlm.nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC5256023/)
- **Theorem 7:** CORRECT. L^j_i = U^j_A (N^{Aa}_γ ω_a) W^γ_i must have no right kernel. It is necessary, and also sufficient in the square case, and it sits in §IV. [pmc.ncbi.nlm.nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC5256023/)

## Corrections for the record

1. **Métivier Thm 1.5:** change "W^{1,∞} suffices" to W^{2,∞}.
2. **R1.1 for Métivier:** cite Prop. 3.7 for "bounded is not sufficient". Cite Prop. 3.8 for "Hölder C^α is not sufficient".
3. **R1.3 and R1.6:** the pencil is rectangular, so do not use Abalos 2019 Theorem 5 for "pencil Jordan block ≥ 2 ⇒ singular value of order ≥ ε²". Use Abalos–Reula Lemma 2 (ii⇔iii), plus Theorem 6 where a reduction is involved. [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/2111.06295)
4. **Abalos 2022 Thm 8:** list Condition 5 as conditional.
5. **Rows 5(a) and 9:** the definitional support for 5(a) is Abalos–Reula Def. 2, which is verified. Drop Métivier Prop. 5.1 from row 5(a) until it is checked. Row 9 still needs Abalos 2022 §4 and Prop. 5.1, both unchecked.
6. **R1.1 for Abalos 2019:** the text I read does not state "lower-order term irrelevant". The analysis is algebraic on the principal symbol at each point, with J carried along. Say "principal-symbol analysis". [pmc.ncbi.nlm.nih](https://pmc.ncbi.nlm.nih.gov/articles/PMC5256023/)

## 6. A constrained, variable-coefficient L² necessity lemma

I found none. My searches returned only the following:
- Ivrii–Petkov and Métivier, which are unconstrained. [wkbysh.sakura.ne](https://wkbysh.sakura.ne.jp/note1.pdf)
- The frozen-coefficient necessary condition in the Sarbach–Tiglio review, also unconstrained. [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/1811.05558)
- The Abalos papers, which are algebraic or constant-coefficient. [ar5iv.labs.arxiv](https://ar5iv.labs.arxiv.org/html/2111.06295)

Abalos 2022 cites Hilditch–Richter (2016) as treating "a similar problem… with a different approach". I did not open it, so it is the one lead worth checking before the "not found" sentence is finalised. Keep the "not found in the sources read" wording. [arxiv](https://arxiv.org/pdf/2111.06295.pdf)
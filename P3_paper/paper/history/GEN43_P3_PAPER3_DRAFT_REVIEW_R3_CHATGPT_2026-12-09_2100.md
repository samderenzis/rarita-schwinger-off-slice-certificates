Worked for 44s

Round 3 review — Paper 3 draft v0.3

Verdict: ACCEPT WITH CHANGES

The draft is substantially improved. Eight of the nine round-2 corrections are MADE; one is PARTLY MADE. The main remaining issue is the explanation and attribution of B08 in §§2.3 and 4.1. I also found a stale version label that should be corrected before the text is accepted.

I reviewed the supplied draft, Paper 2 PDF, S1 sweep pre-registration and Stage R record v5. I did not reopen any research stage or perform new computations.

1. Round-2 correction checklist

Correction	Status	Review

(a) §3: correct λ² relation	MADE	The draft now gives λ² = w/(6m²), and correctly says it equals ½ only where w = 3m². It also correctly distinguishes the varying S1 grid from the witness and S2 points.
(b) Abstract: background family	MADE	The abstract now identifies the family \(\mathbb R_t \times S^2(1/b_1) \times S^2(1/b_2)\) and gives the frozen values. It no longer implies that the study concerns only the \(b_2=1/3\) background.
(c) §1.2: geometric multiplicity	MADE	The lower bound of four is attributed to the rank bound, not to the outer blocks alone. The distinction is now correctly stated.
(d) §§2.3 and 4.1: explain B08	PARTLY MADE	The draft supplies an explanation using H1 and H2, but its attribution of H2 to B08 conflicts with the supplied Paper 2, §2. Details below.
(e) Abstract: qualify the two-method statement	MADE	The +r and −r evidence routes are now distinguished. The abstract no longer implies that every reflected −r classification was independently established by the same two methods.
(f) Abstract and §7.3: scope non-semisimplicity	MADE	The wording now identifies the relevant light-cone crossing eigenvalue on the stated branch. This avoids implying a result about every possible non-semisimple eigenvalue of A.
(g) §7.3: add the −r formulation sentence	MADE	The added sentence is limited to the 41 R0-covered points, matching Stage R's stated coverage. It does not extend C7 to the five other points.
(h) §4.2: signed notation	MADE	The draft now uses \(A-\sigma r\), with \(\sigma=\pm1\), when referring to both branches.
(i) §1.5: distinguish literature checks from final bibliography check	MADE	The text correctly says the theorem-level statements were checked during Stage R while the final bibliography check remains pending.


2. §3 — the λ² correction

The correction is right.

The S1 pre-registration defines

\[
\mu=\sqrt{6}\lambda m,\qquad w=\mu^2.
\]

Consequently,

\[
\lambda^2=\frac{w}{6m^2}.
\]

The draft's explanation now follows the actual parameterisation:

- On the S1 grid, \(m^2\) is fixed and \(w\) varies, so \(\lambda^2\) varies.
- At the witness and the S2 points, \(w=3m^2\), giving \(\lambda^2=1/2\).

The wording in §3 is accurate for the 46 listed points. The correction is satisfactory.

3. §§2.3 and 4.1 — the B08 problem

This is the one substantive issue I would still require you to fix.

The supplied Paper 2, §2, “Objects from the certificates,” explicitly describes:

> (B08) rank(A − r) ≤ 8 where d₀ ≠ 0.



That is a bound on the full restricted matrix \(A-r\).

Paper 3 now describes H2 in §4.1 as:

> (H2) Rank bound (B08). rank(A₀₀ − r) ≤ 2 and rank(A₂₂ − r) ≤ 2 on the light cone.



Those are different statements. Paper 2 §2 does not identify B08 as the two outer-block rank bounds. It identifies B08 as the full-matrix rank bound.

The proposed argument itself is understandable:

1. H1 gives the block structure.
2. H2 gives the two outer-block rank bounds.
3. The middle block has at most four rows.
4. These yield the stated upper bound \(2+4+2=8\) for the full matrix.

But the provenance of H2 has not been established by the supplied Paper 2 text. The current wording makes it look as though Paper 2's B08 is the outer-block certificate, when Paper 2 explicitly presents B08 as the full-matrix bound.

Required correction

Separate the two claims and their sources:

- Cite Paper 2, §2, B08 directly for the established full-matrix inequality \(\operatorname{rank}(A-r)\leq8\).
- If the outer-block bounds are separately certified, cite their actual certificate source and identifier. Do not call them B08 unless the underlying certificate documentation clearly establishes that usage and resolves the discrepancy with Paper 2.
- If the outer-block bounds cannot be independently sourced from the supplied records, do not present them as a certified H2 on the strength of Paper 2 B08.

This matters because Lemma 0 and L3 rely on the outer-block hypotheses, not merely on the full-matrix rank bound. The current draft needs to make the evidence trail unambiguous.

My assessment: the full-matrix inequality is supported by Paper 2. The new explanation of how H2 is certified is not yet adequately supported by the supplied documentation.

4. §7.3 — C7 and Stage R

The new wording is appropriately restrained.

Stage R v5 permits the +r formulation statement at the 45 COMPLETE points and adds −r coverage at the 41 R0-covered points. The new sentence says exactly that: at those 41 points, R0 supplies the −r type from the +r type.

The draft also explicitly says C7 is not extended to the other five points. That is important: their later −r classifications through R0-C and Step D do not retroactively enlarge Stage R's formulation claim.

The Q3 wording is also improved. It now refers to the non-semisimplicity of the light-cone crossing eigenvalue on the specified branch, rather than leaving the relevant eigenvalue ambiguous.

I find no overstatement in the revised C7 coverage.

5. Other issues

Stale version label

The filename and review prompt identify this as v0.3, and the opening comment identifies it as the third draft. However, the title block still says:

> Draft v0.2, December 2026



Change that to Draft v0.3.

Stage 1 source for the planted coupling

The new §4.1 explanation of the planted coupling \(p\) points to the Stage 1 pre-registration and its family construction. That is a useful improvement in traceability. However, that pre-registration was not among the files supplied in this round, so I could not independently verify the exact construction \(u=(p,0,0,0)\) from the cited source. This is a source-verification limitation, not a finding that the statement is wrong.

Overall scope and limitations

The revised abstract, §7.3 and §10 continue to preserve the important limitations:

- 46 frozen points, not a continuous parameter region;
- simple crossings only for the main classification;
- the admissible ray-chart domain, excluding \(\tau=\pm1\);
- no claim about the full constraint pencil's Jordan structure;
- no claim about full PDE well-posedness or physical instability;
- AI-only review, with no human expert review.

I found no new broadening of those claims in this round.


---

6. Final assessment

ACCEPT WITH CHANGES.

The round-2 corrections have largely been implemented successfully:

- MADE: a, b, c, e, f, g, h, i
- PARTLY MADE: d
- NOT MADE: none

Before accepting the text, I recommend two edits:

1. Resolve the B08 attribution in §§2.3 and 4.1, separating Paper 2's full-matrix rank bound from the outer-block bounds used in Lemma 0.
2. Change the title-block version label from v0.2 to v0.3.

Once those are addressed, I would be comfortable with the draft moving to the planned Perplexity bibliography check and the owner's acceptance of the text. That would be acceptance of the write-up, not independent mathematical or human-expert validation of the research.
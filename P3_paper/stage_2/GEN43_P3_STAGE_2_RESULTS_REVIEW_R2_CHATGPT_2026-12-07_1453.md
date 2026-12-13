Worked for 1m 57s

Verdict: ACCEPT WITH CHANGES

The central result is plausibly established for the admissible open domain \(|\tau|<1\), and the revised record is substantially stronger than the calibration copy. In particular, the §4a approach gives a sound route to ruling out interior rank drops without needing every higher local Smith valuation.

I would not reject the open-domain classification on the evidence presented. I would, however, require a few corrections and certifications before treating the record as fully closed. The most important remaining issue is that the stated generic-rank certificates do not explicitly establish the independence of the kernel vectors used for their upper bounds.

1. Does CLASSIFIED follow from the tables?

Yes, subject to the certificate qualifications below.

The reported argument is:

1. L-1: Both routes produce the same crossing polynomial, with the two stated irreducible quadratics and \((\tau^2+1)^4\). The latter has no real roots. The four real \(\theta\)-values are therefore the four crossing lines in the relevant domain.
2. Multiplicity: On each line, the reported \(\partial_x\widehat Q(r)\) polynomial has no real zero in \([-1,1]\). Thus \(m_Q=1\) throughout the admissible interval.
3. Generic Jordan type: The reported generic rank sequence is \(12,8,7,7,\ldots\), which gives \(J_2\oplus3J_1\).
4. Exceptional ranks: The §4a audit identifies a superset of candidate real locations and reports direct residue-field ranks at every real candidate. Those ranks show no interior rank drop.
5. Agreement: E2 and N report the same results on all four lines.
6. Stored-point check: The 32 stored points agree with the line classification and direct pointwise checks.

That is a coherent exact-classification argument. The main caveat is that the report must make the generic-rank and candidate-prime certificates sufficiently explicit to support the word certified.

2. R2–R5 disposition

Item	Status	Assessment

R2 — C7 embedding/root wording	PARTLY	D-2-8 supplies a coherent exact interpretation, but the ratified preregistration still contains ambiguous notation.
R3 — false boundary claim	RESOLVED	The claims table no longer presents the registered \(5J_1\) chart result as the symbol's boundary type.
R4 — Smith-form certification	PARTLY	§4a resolves the important open-domain question, but does not by itself certify every reported global Smith invariant-factor exponent.
R5 — endpoint handling	RESOLVED as disclosure; not a registered endpoint classification	The record now correctly says the registered endpoint computation is invalid as a symbol classification and does not claim a boundary result.


R2 — C7

D-2-8 gives the exact reading:

> “the C7 matrix entry is \(\tau-(\theta-1)/2\) with \(\theta\) the root of \(\theta^2-3\) in \([-2,-1]\).”



That resolves the intended construction: the selected embedding has its zero outside \((-1,1)\), while the other norm root is extraneous and must be rejected.

The remaining weakness is documentary. The preregistration itself says that \(\sqrt3\) is the root in \([-2,-1]\), while also using a formula whose approximation depends on distinguishing the positive and negative roots. D-2-8 explains the intended meaning, but the original text remains ambiguous.

I would accept the record's clarification as the disposition, provided the exact expression in D-2-8 is the expression actually used by the C7 calibration code. I cannot verify that last point from the text alone.

R3 — boundary claim

Resolved. The revised claims table says:

> “Any Jordan type at \(\tau=\pm1\) … not claimed.”



That corrects the false statement in the calibration copy.

R4 — Smith certification

The important part of §4a is sound. If \(d_\rho\) is the greatest common divisor of all \(\rho\)-minors, then it divides each selected \(\rho\)-minor \(D_0,D_1\). Consequently, every prime that can cause a rank drop must occur among the candidate primes obtained from the common factors of their norms.

The procedure can therefore use the two selected minors to produce a complete candidate superset. It need not prove that every candidate is genuinely exceptional. Direct exact rank computation at every real candidate is sufficient to reject spurious candidates and establish that no real interior rank drop occurs.

That is the key point: for the open-domain classification, the residue-field rank checks can replace reliance on the higher local valuations.

There is, however, a distinction the record should preserve:

- §4a supports the claim that there are no interior exceptional rank drops.
- §4a does not, merely by those residue-field checks, certify every exponent in the complete global Smith forms reported in §4.

The record itself acknowledges that higher valuations at certain primes are certified through local elimination. The claims about the complete Smith forms should not be broader than the certificates actually supplied.

R5 — endpoints

The revised statement is correct:

> “The registered endpoint computation … is invalid as a classification of the symbol.”



The two chart-free diagnostics are reported as agreeing, but they are post-run diagnostics, not the registered endpoint procedure. The record appropriately avoids turning them into a registered boundary result.

One procedural qualification remains: preregistration §2 item 4 required endpoints to be classified by direct elimination. That part of the registered procedure was not successfully completed as a classification of the symbol. D-2-5 discloses this, and the endpoints are outside the admissible open domain, so it does not invalidate the main Stage 2 result.

3. Is the §4a argument sound?

Yes, for establishing \(E_k\cap(-1,1)=\varnothing\), provided the stated certificates are valid.

The logic is:

- The generic rank \(\rho_j\) is established.
- A rank drop at a real point would force the relevant determinantal divisor to vanish there.
- Since that divisor divides both selected minors, its prime factors must be represented in the common norm-factor candidate set.
- Direct exact elimination at every real candidate checks whether the rank actually drops.
- The reported ranks at the real candidates are either the generic rank or, at the endpoints, the separately identified chart-edge behaviour.

The reported \(\tau=0\) candidate is correctly treated as spurious if its residue-field rank equals \(\rho_j\). The same applies to the reported spurious \(\tau=\pm1\) candidates for powers \(j\ge2\).

This is a sound way to establish the open-domain result without relying on higher local valuations. It is important, though, that the report distinguish complete candidate coverage from complete global Smith-form certification.

4. Is the boundary now stated correctly?

Yes. It distinguishes three things that must not be conflated:

- the registered chart-based endpoint output;
- the post-run chart-free diagnostics;
- the actual registered classification status.

The record says the first is invalid as a symbol classification, the second gives a consistent diagnostic, and the third remains unclassified. That is appropriately cautious.

5. Is the owner re-run correctly reported?

The reporting is internally consistent, but I have not independently verified the digests.

The record distinguishes:

- raw file hashes, which can differ because machine data and timings differ;
- canonical reproduction digests, which remove timings and are intended to be machine- and line-ending-independent;
- the combined ALL digest.

It reports that all 29 reproduction digests, including ALL, match. That is the right distinction to make. It does not mean the raw file hashes were identical, nor does it establish independent mathematical verification.

I have not inspected the runner ZIP, output ZIP, owner run log, or digest files in this review, and have not recomputed any hashes. So I can say the record reports the re-run correctly and consistently; I cannot certify that the reported digest match actually occurred.

6. Required changes

R6 — Certify independence of the generic-rank kernel vectors

In §4, the generic-rank certificates are described as:

> “upper bound: \(n-\rho\) kernel vectors over \(K_k[\tau]\), each checked to satisfy \(Mv=0\) identically.”



Checking that each vector lies in the kernel is not enough by itself. The \(n-\rho\) vectors must also be linearly independent over \(K_k(\tau)\).

Required: State how their independence is certified for every relevant power, line, and route—for example, by exhibiting a nonzero \((n-\rho)\)-minor of the matrix whose columns are those vectors, or an equivalent exact certificate.

If that independence check is already present in the line files, cite the exact certificate locations in the record. Otherwise, add it.

This is the most important outstanding technical item.

R7 — Scope the Smith-form claims to what is actually certified

The record should distinguish:

- the exact proof that there are no interior exceptional ranks;
- the reported full Smith invariant factors and their exponents.

The first is supported by the §4a candidate-and-residue-rank method, assuming the certificates are complete. The second requires adequate certification of the local valuations.

Required: Clarify whether the full invariant-factor exponents in §4 have been independently certified. If not, describe them as reported computational output and limit the formal classification claim to the rank-drop conclusion actually established by §4a.

In particular, avoid allowing “Smith forms of all 12 powers” or “Smith = direct” to imply a stronger global Smith-form certification than the evidence supports.

R8 — Repair the incomplete claims-table row

In §12, the first claims-table entry is malformed:

> “At \(b_2=1\) on \(+r\), the real crossing set in | \(\tau\)”



It has no complete claim or status.

Required: Replace it with a complete row stating that the real crossing set in the admissible domain is exactly the four lines \(\theta=\theta_k\), and give its status and supporting section.

This is a documentary correction, but it matters because the claims table is supposed to be the concise record of what the run establishes.

R9 — Narrow the sphere-exchange claim to its actual chart scope

The preregistration explicitly says:

> “Points with \(\tau\in(-1,0)\) map outside the chart.”



The results record's claims table describes the exchange as a symmetry:

> “on the open chart”



That wording is broader than the chart self-map actually established. The exchange relation may hold as an operator intertwining relation, but the chart map \(\tau\mapsto(1-\tau)/(1+\tau)\) maps \((0,1)\) onto itself; it does not map all of \((-1,1)\) into \((-1,1)\).

Required: Reword the claims-table entry to distinguish the exact restricted-operator intertwining relation from the chart self-map and its L-4c consequence on \((0,1)\).

This does not affect the direct four-line classification.

Optional suggestions

- In §4a, state explicitly that \(D_0\) and \(D_1\) are both nonzero and that the norm-factor procedure includes every prime factor arising from the selected minors.
- Give the exact Sturm-count or equivalent certificate supporting the statement that the degree-six \(m_Q\) polynomial has no real zero in \([-1,1]\) on each line.
- In D-2-8, retain the exact \(\theta\)-based expression as the canonical description of C7, rather than relying on the symbol \(\sqrt3\) to carry an embedding choice.
- Keep the boundary diagnostic in the record, but continue to label it as diagnostic evidence rather than a registered boundary classification.

Bottom line

The revised record has addressed the major calibration failures and is now appropriately cautious about the boundary. The §4a argument is a legitimate way to establish the absence of interior exceptional points without relying on all higher local valuations.

I would accept the substantive open-domain classification once R6–R9 are addressed. This verdict is about the supplied record and its stated certificates; it is not an independent verification of the runner, output artifacts, or underlying mathematical model.
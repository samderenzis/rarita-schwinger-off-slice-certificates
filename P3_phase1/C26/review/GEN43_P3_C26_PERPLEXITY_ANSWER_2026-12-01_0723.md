CHECK OF CITATIONS (Dec 1, 2026)
Not all of the requested sources were checked. Items 1 (Horn & Johnson section) and 2 (Arnold, Seyranian-Mailybaev) are incomplete, as noted below.

1. JORDAN RANK FORMULA
Verdict: EXISTS AND SAYS THIS in secondary sources. The Horn & Johnson section is NOT verified.
- Higham: the number of Jordan blocks of size at least k for an eigenvalue is given by this formula. The eigenvalues and the ranks of (A-λI)^k determine the Jordan structure.
  https://nhigham.com/2022/02/28/what-is-the-jordan-canonical-form/
- Georgia Tech note: "nullity((A - λI)^j) - nullity((A - λI)^{j-1}) equals the number of blocks of size at least j x j corresponding to the eigenvalue λ."
  https://ecroot.math.gatech.edu/jordan.pdf
  (The rank form follows from rank-nullity.)
- Horn & Johnson, Matrix Analysis, 2nd ed., Cambridge UP. Jordan form is in Chapter 3, Section 3.1.
  I could NOT confirm the exact theorem or exercise for this statement.
  https://assets.cambridge.org/97805218/39402/frontmatter/9780521839402_frontmatter.pdf

2. COINCIDENT EIGENVALUES IN PARAMETER FAMILIES
- Moro, Burke, Overton: EXISTS BUT SAYS SOMETHING DIFFERENT from the claim.
  J. Moro, J. V. Burke, M. L. Overton, "On the Lidskii-Vishik-Lyusternik perturbation
  theory for eigenvalues of matrices with arbitrary Jordan structure",
  SIAM J. Matrix Anal. Appl. 18(4), 793-817 (1997).
  https://epubs.siam.org/doi/10.1137/S0895479895294666
  https://sites.math.washington.edu/~burke/papers/reprints/26-LVL-perturb.pdf
  It treats eigenvalue splitting under perturbation: the splitting of λ under a small
  perturbation of A of order ε is, generically, of order ε^{1/n}.
  The text I saw has no discussion of codimension of Jordan vs semisimple coincidence.
- Arnold (1971), "On matrices depending on parameters": NOT FOUND (I did not search for it).
- Seyranian & Mailybaev, Multiparameter Stability Theory with Mechanical
  Applications: NOT FOUND (I did not search for it).

3. ABALOS
Verdict: EXISTS AND SAYS THIS for the journal data. The arXiv v1 theorems are present but labelled differently.
- CONICET lists the paper in J. Hyperbolic Differ. Equ. (World Scientific).
  https://ri.conicet.gov.ar/handle/11336/158589
- Google Scholar gives 16(01), 193-221, 2019, and lists arXiv:1707.05011.
  https://scholar.google.com/citations?user=YBDVOyQAAAAJ&hl=en
- I did NOT open the DOI 10.1142/S0219891619500073.
- arXiv v1 has a different title: "A necessary condition for strong hyperbolicity
  of general first order systems".
  https://arxiv.org/pdf/1707.05011v1
- v1 does contain Theorems 6 and 7.
  Theorem 6 concerns reductions h of a rectangular operator. A reduction cannot
  yield a diagonalizable system if a singular value is O(ε^l) with l >= 2.
  Theorem 7 gives a necessary condition: the operator
  L^j_i(λ_k) := U^j_A (N^{Aa}_γ ω_a) W^γ_i(λ_k) "has no right kernel".
- v1 writes this operator as L^j_i, not "L_7". I found no matrix called L_7 in v1.

4. JORDAN STRUCTURE OF THE CHARGED MASSIVE RARITA-SCHWINGER SYMBOL
Verdict: NOT FOUND in independent literature.
- Closest published item: Deser & Waldron, "Massive spin 3/2 electrodynamics",
  which finds characteristic surfaces and causality bounds. It does not discuss
  Jordan structure in the text I saw.
  https://authors.library.caltech.edu/records/fz093-s2y79/files/PhysRevD.62.105031.pdf
- One hit is a GitHub repository, samderenzis/rarita-schwinger-well-posedness
  (dated 2026-11-21). It claims a Jordan-block obstruction for charged
  Pauli-coupled Rarita-Schwinger fields on R x S^2 x S^2. Its owner's handle matches
  your name, so I take it to be your own work. It is not an independent or
  peer-reviewed source.
  https://github.com/samderenzis/rarita-schwinger-well-posedness

5. KRAWCZYK-MEISSNER-NICOLAI-SIKORSKI
Verdict: EXISTS AND SAYS THIS, with a caveat about the title.
- Phys. Rev. D 114, 045013 (2026).
  Authors: Artur Krawczyk, Krzysztof A. Meissner, Hermann Nicolai, Bartlomiej Sikorski.
  https://journals.aps.org/prd/pdf/10.1103/qpnl-91n5
- The title is "Planck mass gravitinos in Einstein-Maxwell backgrounds", not a
  title about a supergravity Pauli term. nLab lists arXiv:2606.17139.
- It does treat the supergravity Pauli term: "the BPS and causality bounds
  coincide for the theory with supergravity nonminimal coupling".
  The paper is about charged massive spin-3/2 fields in Einstein-Maxwell
  backgrounds more generally.
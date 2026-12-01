(a) HORN & JOHNSON, MATRIX ANALYSIS, 2nd ed. (Cambridge UP, 2013)
Verdict: EXISTS. The EXACT THEOREM/PROBLEM NUMBER IS NOT FOUND.
- Bibliographic data confirmed: ISBN 978-0-521-83940-2 (hardback),
  978-0-521-54823-6 (paperback).
  Second edition first published 2013.
  https://www.cjhb.site/algebra/linear%20algebra/matrix/Matrix%20Analysis%20(2nd%20Edition)%20-%20Roger%20A.%20Horn,%20Charles%20R.%20Johnson.pdf
- The Preface to the Second Edition says: "Chapter 3 approaches the Jordan
  canonical form via the Weyr characteristic."
  This is the natural place for the rank-sequence statement.
- The table of contents puts it in Section 3.1, "The Jordan canonical form
  theorem" (pp. 164-175). Section 3.2 is "Consequences of the Jordan canonical
  form" (pp. 175-191).
- The source I could open contains only the front matter, the preface and the
  start of Chapter 0. I did NOT see the text of Section 3.1.
  I therefore cannot say which theorem, equation or problem states that
  rank(A - λI)^k determines the number of blocks of each size.
  I will not guess a number. Please check Section 3.1 (Weyr characteristic) in
  your copy.

(b) ARNOLD (1971)
Verdict: EXISTS AND SAYS THIS (codimension formulas given; the
specific double-eigenvalue comparison is not stated in the text I saw).
- Bibliographic data confirmed:
  V. I. Arnol'd, "On matrices depending on parameters",
  Russian Mathematical Surveys 26(2), 29-43 (April 1971).
  Translation of Uspekhi Mat. Nauk 26:2 (158), 101-114.
  DOI 10.1070/RM1971v026n02ABEH003827
  https://iopscience.iop.org/article/10.1070/RM1971v026n02ABEH003827
  https://www.mathnet.ru/eng/rm5187
  https://www.mathnet.ru/links/9bc9881bae2ce0e2ed9a8696dcd83d8f/rm5187_eng.pdf
  Reprinted as item 28 in Arnold's Collected Works (Springer), p. 255.
  The Collected Works entry gives the volume as "22". The journal data say 26.
- Abstract: a smooth family of matrices can be reduced to a normal form by a
  base depending smoothly on the parameters. The formulae are applied to
  bifurcation diagrams of families of matrices.
- Section 3.5, "Codimensions of orbits": the codimension of the orbit equals the
  dimension of the centralizer and the minimum dimension of a versal
  deformation. It is d = n1 + 3 n2 + 5 n3 + ..., summed over distinct
  eigenvalues. Here n1 >= n2 >= ... are the orders of the Jordan blocks for that
  eigenvalue.
- Section 5.5, "Codimensions of bundles": the codimension of a bundle is
  c = d - v, where d is the orbit codimension and v is the number of distinct
  eigenvalues.
- My own application of the formulas, not a statement quoted from Arnold:
    double eigenvalue, one Jordan block of size 2 (n1 = 2): d = 2, c = 1.
    double eigenvalue, semisimple (n1 = n2 = 1): d = 4, c = 3.
  So a non-semisimple double eigenvalue has lower codimension than a
  semisimple one, consistent with your example. I did not see Arnold state
  this comparison in words.
- I saw only extracts, not the full paper.

(c) SEYRANIAN & MAILYBAEV, MULTIPARAMETER STABILITY THEORY WITH
    MECHANICAL APPLICATIONS
Verdict: EXISTS (bibliographic data confirmed). The strong/weak
interaction content is EXISTS AND SAYS THIS only in the authors' related papers.
Chapter-level content of the book is NOT verified.
- Bibliographic data confirmed: A. P. Seyranian and A. A. Mailybaev,
  World Scientific, Singapore/New Jersey, 2003. Series on Stability, Vibration
  and Control of Systems, Series A. DOI 10.1142/5305. About 550 pages (per
  Google Scholar).
  https://openalex.org/works/W584731085
  http://mailybaev.imec.msu.ru/book.htm
- The authors' book page describes bifurcation theory, sensitivity analysis of
  stability characteristics, singularities of stability-domain boundaries, and
  nonconservative problems. It does not list eigenvalue coincidence explicitly in
  the text I saw.
- Related paper by the same authors: "Interaction of eigenvalues in
  multi-parameter problems", J. Sound Vib. 267 (2003) 1047-1064.
  http://mailybaev.imec.msu.ru/papers/SeyranianMailybaev2003.pdf
  It states: "Strong and weak interactions of eigenvalues ... are distinguished
  based on a Jordan form of the system matrix."
  Weak interaction is a double eigenvalue with two eigenvectors. Strong
  interaction is a Jordan block.
- Seyranian, Kirillov and Mailybaev, "Coupling of eigenvalues of complex
  matrices at diabolic and exceptional points", J. Phys. A 38 (2005) 1723-1740.
  It cites the book. It says a double complex eigenvalue with a Jordan chain of
  length 2 "has co-dimension 2" (real parameters).
  http://mailybaev.imec.msu.ru/papers/SeyranianEtAl2005.pdf
  It treats the diabolic point (two independent eigenvectors) and the
  exceptional point (a Jordan block).
- Mailybaev also has a paper on Newton's method for multiple eigenvalues with
  one Jordan block: Numer. Linear Algebra Appl. 13 (2006) 419-436,
  arXiv:math-ph/0502010.
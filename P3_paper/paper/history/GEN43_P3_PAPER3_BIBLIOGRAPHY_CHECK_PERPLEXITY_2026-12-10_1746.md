Of the seven references, five are real and match your draft with small fixes. [P1] and [P2] exist as rxiVerse listings, but I could not resolve any of the four Zenodo DOIs or the [P2] DOI. Statements 1, 2, 3 and 5 are fully supported. Statement 4 is supported for [AR20] and [A19], and only partly for [A22] and [ARH24]. Statement 6 is correct if narrowed. Two things need your attention: the [A19] journal title differs from the arXiv title, and your own Zenodo records disagree about what 10.5281/zenodo.24413648 is.

## Reference checks

**[AR20]** Exists: yes.
- Title: "On necessary and sufficient conditions for strong hyperbolicity in systems with constraints" (the PDF title). The arXiv abstract page showed a shorter title, "…for strong hyperbolicity". [arxiv](arxiv.org/abs/1811.05558)
- Authors: Fernando Abalos and Oscar Reula.
- Years: arXiv v1 was 13 Nov 2018 and v2 was 30 Dec 2019. The journal version is Class. Quantum Grav. 37 (2020), article 185012, published 12 Aug 2020. [arxiv](arxiv.org/abs/1811.05558)
- DOI: 10.1088/1361-6382/ab954c, listed as the related DOI on arXiv. I read this DOI from arXiv and INSPIRE, not from the resolver. [arxiv](arxiv.org/abs/1811.05558)
- Mismatch: none. Your draft key "2020" is right for the journal. Add the journal details.

**[A19]** Exists: yes.
- arXiv title: "A necessary condition for strong hyperbolicity of general first order systems", by Fernando Abalos. arXiv v1 was 17 Jul 2017. [worldscientific](https://www.worldscientific.com/doi/10.1142/S0219891619500073)
- Journal version: J. Hyperbolic Differ. Equ. 16 (2019), no. 1, pp. 193–221, DOI 10.1142/S0219891619500073. [scholar.google](https://scholar.google.com/citations?user=YBDVOyQAAAAJ&hl=en)
- Mismatch: the journal title differs from the arXiv title. World Scientific and Google Scholar list it as "A necessary condition ensuring the strong hyperbolicity of first-order systems". Cite the journal title if you cite the journal. [arxiv](arxiv.org/abs/2111.06295)
- The page range 193–221 comes from Google Scholar, not the publisher page.

**[A22]** Exists: yes.
- Title: "On constraint preservation and strong hyperbolicity", by J. Fernando Abalos alone. [iopscience.iop](https://iopscience.iop.org/issue/0264-9381/39/21)
- Years: arXiv v1 was 11 Nov 2021. The journal version is Class. Quantum Grav. 39 (2022), article 215004. [doi](https://doi.org/10.3389/fphy.2024.1517192)
- DOI: 10.1088/1361-6382/ac88af. [iopscience.iop](https://iopscience.iop.org/issue/0264-9381/39/21)
- Mismatch: none beyond the missing title and journal details.

**[ARH24]** Exists: yes.
- Title: "Hyperbolic extensions of constrained PDEs".
- Authors: Fernando Abalos, Oscar Reula and David Hilditch. [arxiv](arxiv.org/abs/2410.18286)
- Years: arXiv v1 was 23 Oct 2024. The journal article was received 25 Oct 2024, accepted 30 Dec 2024 and published 17 Feb 2025. [arxiv](arxiv.org/abs/2410.18286)
- Journal: Front. Phys. 12:1517192, DOI 10.3389/fphy.2024.1517192. [arxiv](arxiv.org/abs/2410.18286)
- Your volume question: yes, volume 12 is the 2024 volume, labelled "Volume 12 – 2024". The article was published in 2025, and Frontiers' own citation reads "(2025) Front. Phys. 12:1517192". Your "(2025)" is therefore correct and needs no change. [arxiv](arxiv.org/abs/2410.18286)

**[M14]** Exists: yes.
- Title: "L² well-posed Cauchy problems and symmetrizability of first order systems", by Guy Métivier. arXiv v1 was 17 Oct 2013. [numdam](https://www.numdam.org/item/10.5802/jep.3.pdf)
- Journal: Journal de l'École polytechnique – Mathématiques, vol. 1 (2014), pp. 39–70, DOI 10.5802/jep.3. [hal](https://hal.science/hal-00873785v2/document)
- The HAL record lists a different DOI string, 10.5427/jep.2014. I used the one printed on the journal article itself. [rxiverse](https://rxiverse.org/abs/2611.0051)
- Mismatch: none.

**[P1]** The rxiVerse listing exists.
- Title: "A Jordan-Block Obstruction to L² Well-Posedness for Charged Spin-3/2 Fields" (capitalised differently from your draft). Author: Sam DeRenzis. [github](https://github.com/samderenzis/rarita-schwinger-well-posedness)
- The page's own comment says "Version 2", but its submission history shows only [v1], dated 2026-11-21. I could not confirm a separate v2 entry. [github](https://github.com/samderenzis/rarita-schwinger-well-posedness)
- Zenodo: none of 10.5281/zenodo.24413647, 24413648 or 24446736 resolved when I fetched them. The following comes from your GitHub README: [rxiverse](https://rxiverse.org/abs/2612.0001)
  - 24413647 is the concept DOI, which always points to the latest version.
  - 24446736 is the current release, v1.0.11.
  - 24413648 is described as the record of release v1.0.0.
- Conflict: the rxiVerse comment calls 24413648 "GitHub release v1.0.9". The README and rxiVerse cannot both be right, so check which release 24413648 is. This matters if the paper cites it as the v2 archive. [github](https://github.com/samderenzis/rarita-schwinger-well-posedness)

**[P2]** The rxiVerse listing 2612.0001 exists, with title "The Charged Spin-3/2 Jordan-Block Obstruction off the Pauli Slice: Exact Points, Whole Curves and an Open Parameter Set" and author Sam DeRenzis. I saw this only in a search snippet, because the page fetch failed. I could not confirm "version 1.0". DOI 10.5281/zenodo.24703483 did not resolve for me, so it is unverified. [ejde.math.txstate](https://ejde.math.txstate.edu/Volumes/2019/130/taglialatela.pdf)

## Cited statements

1. **SUPPORTED.** [AR20, §II, Def. 1 and Def. 2, condition 1]. Def. 2 says the reduced system (3) is strongly hyperbolic if it is "hyperbolic and A is uniformly diagonalizable", with a bound |S||S⁻¹| ≤ C. Def. 1 defines "hyperbolic" as having only real eigenvalues. So the real-eigenvalue requirement enters through Def. 1, not through the wording of Def. 2 itself  [inspirehep](https://inspirehep.net/literature/1703582).
2. **SUPPORTED.** [AR20, §II]: "Since they are stable under lower order terms additions, in the analysis covariant derivatives can be exchanged for partial derivatives." It is asserted there and not proved. [inspirehep](https://inspirehep.net/literature/1703582)
3. **SUPPORTED.** [AR20, §II]: "we set any lower order term to zero". The introduction also says the paper is restricted to "linear, constant coefficient systems". [inspirehep](https://inspirehep.net/literature/1703582)
4. **Mixed.**
   - [AR20] is SUPPORTED. Section II introduces the reduction h, and Theorem 2 gives necessary and sufficient conditions for a hyperbolizer. Lemma 3 shows the extra constraint-propagation eigenvalues can be chosen freely. [inspirehep](https://inspirehep.net/literature/1703582)
   - [A19] is SUPPORTED, but it addresses existence of any hyperbolizer. Def. 2 is strong hyperbolicity via a reduction, and Theorem 2 gives a necessary condition for any reduction. It does not parametrise the family of reductions. [worldscientific](https://www.worldscientific.com/doi/10.1142/S0219891619500073)
   - [A22] is PARTLY SUPPORTED. I read only the abstract and listing. It treats quasilinear first-order systems and constraint preservation, deriving strongly hyperbolic constraint-evolution equations with free parameters. Dependence on the choice of reduction is not its stated topic. [iopscience.iop](https://iopscience.iop.org/issue/0264-9381/39/21)
   - [ARH24] is PARTLY SUPPORTED. Section 3 supports the point: the {π_i} are free "propagation speed of extra constraint modes". The main subject is extensions, though. [arxiv](arxiv.org/abs/2410.18286)
5. **SUPPORTED.** [M14, §1, eq. (1.1)] treats N×N first-order systems with coefficients A_j(t,x). Theorems 1.4 and 1.5 give L² well-posedness from microlocal symmetrizers. [hal](https://hal.science/hal-00873785v2/document)
6. **Correct if narrowed.** The statement is standard for systems whose characteristics have constant multiplicity, which is the setting where the cited results apply. I did not check it for variable multiplicity, and Métivier notes that variable multiplicities are the main difficulty for symmetrizers. Two references I read: [hal](https://hal.science/hal-00873785v2/document)
   - G. Taglialatela and J. Vaillant, "Necessary and sufficient conditions for hyperbolicity and weak hyperbolicity of systems with constant multiplicity, Part I", Electron. J. Differential Equations 2019, No. 130, pp. 1–54. I verified no DOI for it.
     - Its Theorem 1.7 says the generalised Levi conditions (L) are necessary for C^∞ well-posedness when coefficients are C^∞.
     - They are sufficient when coefficients are analytic, and partial satisfaction gives Gevrey existence and uniqueness. [afst.centre-mersenne](https://afst.centre-mersenne.org/item/AFST_2009_6_18_2_247_0/)
     - Proposition 3.9 gives a Gevrey index of p/(p−1) for a Jordan block of size p, when the first condition fails. [afst.centre-mersenne](https://afst.centre-mersenne.org/item/AFST_2009_6_18_2_247_0/)
   - M. D'Abbicco and G. Taglialatela, "Some results on the well-posedness for systems with time dependent coefficients", Ann. Fac. Sci. Toulouse Math. (6) 18 (2009), no. 2, pp. 247–284, DOI 10.5802/afst.1206. It gives sufficient conditions for C^∞ and Gevrey well-posedness for systems of size 2 or 3. I read only its abstract and bibliography, not the Levi content. [connectedpapers](https://www.connectedpapers.com/main/eb80d843575a4807a2162d65b62f879aafbf91c5)

## Summary table

| Key | Correct as written? | Corrected entry | Statement checks |
|---|---|---|---|
| AR20 | Partly: add journal details | F. Abalos, O. Reula, "On necessary and sufficient conditions for strong hyperbolicity in systems with constraints", Class. Quantum Grav. 37 (2020) 185012, doi:10.1088/1361-6382/ab954c; arXiv:1811.05558 | 1, 2, 3 supported; 4 supported |
| A19 | Partly: title and journal missing | F. Abalos, "A necessary condition ensuring the strong hyperbolicity of first-order systems", J. Hyperbolic Differ. Equ. 16 (2019) 193–221, doi:10.1142/S0219891619500073; arXiv:1707.05011 (arXiv title differs) | 4 supported (existence of reductions) |
| A22 | Partly: title and journal missing | J. F. Abalos, "On constraint preservation and strong hyperbolicity", Class. Quantum Grav. 39 (2022) 215004, doi:10.1088/1361-6382/ac88af; arXiv:2111.06295 | 4 partly supported |
| ARH24 | Yes, with title added | F. Abalos, O. Reula, D. Hilditch, "Hyperbolic extensions of constrained PDEs", Front. Phys. 12 (2025) 1517192, doi:10.3389/fphy.2024.1517192; arXiv:2410.18286. Volume 12 is the 2024 volume; published 17 Feb 2025 | 4 partly supported |
| M14 | Yes, with journal added | G. Métivier, "L² well-posed Cauchy problems and symmetrizability of first order systems", J. Éc. polytech. Math. 1 (2014) 39–70, doi:10.5802/jep.3; arXiv:1310.4760 | 5 supported |
| P1 | Listing yes; Zenodo unresolved | Title capitalisation as on rxiVerse. 24413647 is the concept DOI and 24446736 is v1.0.11, per your README. 24413648 is v1.0.0 per the README but v1.0.9 per rxiVerse; fix this | n/a |
| P2 | Listing yes; DOI unresolved | As written. DOI 24703483 and "version 1.0" unverified | n/a |
| Uncited sentence | Correct if narrowed | Add "for systems of constant multiplicity" and cite Taglialatela–Vaillant (EJDE 2019/130) and D'Abbicco–Taglialatela (doi:10.5802/afst.1206) | 6: standard |
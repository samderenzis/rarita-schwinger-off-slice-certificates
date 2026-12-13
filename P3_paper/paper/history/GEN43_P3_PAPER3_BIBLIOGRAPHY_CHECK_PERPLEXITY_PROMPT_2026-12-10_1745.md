# GEN43 Paper 3: Perplexity bibliography and citation check (prompt)

- For draft v0.5 (GEN43_P3_PAPER3_DRAFT_V0_5_2026-12-10_1745.md), References and §2.4, §7.
- Prepared by Claude on 2026-12-10 17:45 CT. Perplexity takes no files, so the prompt is one self-contained block.
- [P1] and [P2] internal citations (Prop. 3.2, Lemma 3.3, Prop. 5.1(a)(b), Prop. 5.2, Thm 4.4, Table 1; [P2] §2 B08/B09,
  §6 node) were checked by Claude against the papers' own sources (Paper 1 repo paper/main.pdf; certificates repo
  paper_persistence_note_v1_0/). All match. One precision point for v0.6: Appendix B attributes dim ker(P − r)^j = 4, 6, 6
  to [P1, §5, Prop. 5.2]; in [P1] that sequence is in §5, Table 1 (Prop. 5.2 gives the chain v, w).
- DOI point for v0.6: [P1] cites doi:10.5281/zenodo.24413648, the DOI Paper 1 prints, but that is release v1.0.0, which
  did not yet contain the paper. Paper 2 cites Paper 1's concept DOI 10.5281/zenodo.24413647; the paper-v2 release is
  v1.0.11, 10.5281/zenodo.24446736 (publication record 2026-12-03_0043). Owner to choose; Claude suggests the concept DOI,
  as Paper 2 does.

## Prompt

```
I am checking the bibliography of a mathematics paper before release. Please check each reference below against the real source (arXiv listing, journal page, DOI resolver). For each one, report: exists yes/no; exact title; full author list; year (arXiv first-version year and, if published, journal year); journal, volume, article number or pages; DOI; and any mismatch with what I wrote. Then check each CITED STATEMENT against the source text and say SUPPORTED / PARTLY SUPPORTED / NOT FOUND, quoting the location (section, definition or equation number). Do not guess: if you cannot read the source text, say so.

REFERENCES AS WRITTEN IN THE DRAFT
[AR20] F. Abalos, O. Reula, "On necessary and sufficient conditions for strong hyperbolicity in systems with constraints", arXiv:1811.05558. (Draft key says 2020: give the journal publication if there is one.)
[A19] F. Abalos, arXiv:1707.05011. (Title missing: supply it, and the journal version if any.)
[A22] F. Abalos, arXiv:2111.06295. (Title missing: supply it, and the journal version if any.)
[ARH24] F. Abalos, O. Reula, D. Hilditch, arXiv:2410.18286; Front. Phys. 12, 1517192 (2025). (Title missing. Check the volume and year: is volume 12 a 2024 volume?)
[M14] G. Métivier, "L² well-posed Cauchy problems and symmetrizability of first order systems", arXiv:1310.4760. (Give the journal version if any.)
[P1] S. DeRenzis, "A Jordan-block obstruction to L² well-posedness for charged spin-3/2 fields", version 2 (2026), rxiVerse 2611.0051; code and data on Zenodo. Check only that the rxiVerse listing exists with this title and author, and which Zenodo DOIs resolve: 10.5281/zenodo.24413647, 10.5281/zenodo.24413648, 10.5281/zenodo.24446736 (say which is the concept DOI and which version each one is).
[P2] S. DeRenzis, "The charged spin-3/2 Jordan-block obstruction off the Pauli slice: exact points, whole curves and an open parameter set", version 1.0 (2026), rxiVerse 2612.0001; certificates doi:10.5281/zenodo.24703483. Check only that the listing exists with this title and author, and that the DOI resolves.

CITED STATEMENTS TO CHECK
1. [AR20, Def. 2]: strong hyperbolicity is defined as uniform diagonalisability with real eigenvalues (for the constrained/reduced system as set up there).
2. [AR20, §II]: strong hyperbolicity is stable under lower-order additions.
3. [AR20] treats constant coefficients and sets lower-order terms to zero.
4. [AR20], [A19], [A22], [ARH24] analyse strong hyperbolicity of constrained first-order systems and how it depends on the choice of reduction (addition of constraints).
5. [M14] treats L² well-posedness and symmetrizers for square first-order systems with variable coefficients.
6. The draft also says, with no citation: "For systems with Jordan blocks, lower-order (Levi-type) conditions can decide C-infinity or Gevrey well-posedness." Is this a standard, correct statement? Give one or two standard references for it (author, title, year, journal, DOI) that you have actually checked.

Finish with a table: key | correct as written? | corrected entry in full | statement checks.
```

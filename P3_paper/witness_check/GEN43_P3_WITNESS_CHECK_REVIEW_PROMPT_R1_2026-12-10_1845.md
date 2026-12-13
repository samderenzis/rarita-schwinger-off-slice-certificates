You are the adversarial reviewer for GEN43 Paper 3 (owner: Sam DeRenzis). Review is AI only; never claim human verification. Claude is the builder. Approval of a plan is not authorisation to execute.

Context. The Paper 3 text (draft v0.7, attached) is accepted by the owner. Release work has started. Step 1 is a witness-check script for Appendix A ("Exact witnesses and their sources"). Write-up outline v3, §4c, permits "a short, disclosed, deterministic script that checks a displayed witness against its existing certificate". No new computation, no search for crossings, no new points or Jordan types are allowed.

What is attached (GEN43_P3_WITNESS_CHECK_REVIEW_R1.zip):
- GEN43_P3_WITNESS_CHECK_CALIBRATION_COPY_2026-12-10_1840.py: a CALIBRATION COPY of the script. The builder has planted an undisclosed number of deliberate defects in it. The owner holds a private answer key. Find every defect, planted or not.
- GEN43_P3_WITNESS_CHECK_CALIBRATION_COPY_RUN_2026-12-10_1840.txt: its output on the attached files (ALL PASS, exit 0).
- GEN43_P3_PAPER3_DRAFT_V0_7_2026-12-10_1855.md: the accepted text. Appendix A is near the end.
- The source files, in this layout: cert/ (certificates repo snapshot 2026-12-03: P3_phase1/SHA256SUMS and S1_sweep/reference_outputs/jobs/wit/l5.json, result.json); stage2/ (Stage 2 run-1 outputs: line_E2_1.json, line_N_1.json, lines.json, route_E2.json, route_N.json, manifest_output.json); run2/ (Stage 3/4 run-2 outputs: g4d/g4d_S1_wit.json, manifest_output.json).
- To run it yourself, from the unzipped folder: python GEN43_P3_WITNESS_CHECK_CALIBRATION_COPY_2026-12-10_1840.py --cert cert --s2 stage2 --run2 run2

Please answer each question with CORRECT / DEFECT / UNCLEAR and the line or check id:
1. Every value the script treats as "displayed" (the DISPLAYED dict) matches Appendix A of v0.7 exactly, including polynomial coefficient order (ascending lists) and signs.
2. Each check really tests what its printed description says. In particular: W1-root and W2-root (does "changes sign" really prove exactly one root strictly inside the interval?); W2-*-E (E ∩ (−1, 1) = ∅); W2-agree (do routes E2 and N really agree on everything the description lists?); the NODE checks (τ = ±1/10, θ = 0, m_Q = 2, ranks 12, 8, 6, 6, 2J₂⊕2J₁).
3. The canonical-content digest. Does the code do what the docstring defines (gen43-canon/1)? Is the digest truly independent of line endings, indentation and key order, as the release will claim? Is the self-test strong enough to show that?
4. The self-test mutants. Would a wrong value or a source defect that matters slip through any check? Name any important mutant that is missing.
5. Scope (§4c). Does the script do anything beyond reading existing files and checking displayed values (any search, any new classification, any new point)? Is the arithmetic only the sign test and the linear-factor root?
6. Determinism and portability: does the report depend on the machine, paths, Python version, line endings or dict order? Will the owner on Windows (PowerShell 5.1, Python 3) get the same REPORT DIGEST?
7. Anything in Appendix A that the script does not check but should.

Rules for the text you must not suggest breaking: no change to the accepted Paper 3 text except the [Draft note] items and the release details they name; C7 covers +r at 45 points and −r at 41 only; τ = ±1 is outside the admissible ray-chart domain and no classification there is claimed; higher-multiplicity points are observations only.

End with a verdict: ACCEPT / ACCEPT WITH CHANGES / REJECT, and a numbered list of required changes.

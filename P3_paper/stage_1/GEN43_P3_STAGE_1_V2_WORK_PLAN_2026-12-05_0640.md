# Stage 1 pre-registration: work plan for v2 (for the next session)

Status: v1 (2026-12-05_0635) reviewed by ChatGPT round 1: ACCEPT WITH CHANGES, 13 required amendments. Not authorised.
v2 must be written before anything runs. Work items, mapped to ChatGPT's list:

| Id | Work | Needs |
|---|---|---|
| R1 | Coverage table: which synthetic.py cases test which L3/L3b configuration (simple u≠0, u=0, the five m=2 cases, repeated factor); add missing direct tests | read c26/synthetic.py, c26/l3.py |
| R2 | Rung 3: exact full and restricted Jordan types, algebraic and geometric multiplicities, no extra chains at r | write out the adapted-coordinate matrices |
| R3 | Rung 3 run through BOTH restriction routes (E1 kernel basis, E2 kernel chart); exact checks rank L = 4, rank B = 12, L B = 0, P B = B T; compare with an independently built ker L basis | read e1.restricted, e2.matrices |
| R4 | Construction appendix: explicit A(θ,τ) entries (B07 pattern), g, u, d₀, r, domain, every crossing point and u = 0 point, expected type, for families 4a–4g; reconstructible by hand | design; verify each family by a separate exact script before v2 is reviewed (design check, not a pipeline run) |
| R5 | ctx_synth must not bypass derivations the model path performs (e.g. g from Q̂, d₀, r); document unavoidable bypasses and test them separately | read ctx_free.py, l5.build, points.py |
| R6 | Generator/checker dependency boundary: what l5gen computes, what l5check recomputes, shared routines, whether the checker independently verifies completeness (detects an absent candidate) | read l5.py, l5gen.py, l5check.py; if the checker cannot detect an absent candidate, add an independent completeness verifier (new file) and test it |
| R7 | Rung 4: separate SAFETY outcome (no false COMPLETE) from CAPABILITY outcome (expected classification achieved); 4b must be COMPLETE; decide whether 4c must be COMPLETE (if later stages rely on algebraic points, yes) | — |
| R8 | F6: require L B = 0, P B = B T, rank B = 12, rank L = 4 | — |
| R9 | F7: pick an exact matrix where floating-point rank provably differs; record what is replaced and how detected | design |
| R10 | F8: pre-run truth digest kept in an append-only run log (and printed to the owner's console) separate from the truth file | — |
| R11 | Planted-failure "acceptance" = the pipeline issuing an apparently valid result, even if a later audit script catches it | — |
| R12 | Manifest: OS, architecture, Python and library versions, all source and dependency hashes (whole frozen dependency set), input, truth and certificate hashes, construction parameters | — |
| R13 | Results record: expected vs actual, checker decision, explanation of every INCONCLUSIVE, per rung; error categories (timeout, exact-arithmetic failure, unresolved algebraic root, implementation error, budget) | — |
| opt | identically-zero u component; basis-independence check; severity classes; regression record; keep failed baseline | adopt where cheap |

Also add ChatGPT's PASS-limitation sentence to §7, and its "two failure classes" (wrong type vs missed candidate)
to rung 5, with F3 marked mandatory-critical.

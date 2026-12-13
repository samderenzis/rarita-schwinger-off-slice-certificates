Worked for 31s

GEN43 Paper 3 — Stage 0 Pre-registration v3

Round 3 review

Verdict: ACCEPT WITH CHANGES

V3 resolves the substance of R12–R14, and the two previously partial items, R7 and R11, now count as RESOLVED, with one qualification about the strength of the native-code assurance in §5. The changes are focused, and I found no accidental regression in the main mathematical checks or the previously accepted scope limitations.

I would not authorise execution quite yet. V3 introduces a separate identity, I3′, but §9 does not clearly budget for it. The audit wording also makes one claim about python-flint that the pre-registration does not establish.

1. Round-2 requirements

Requirement	Status	Assessment

R12 — Fixed \(C_1\) for I3 and Z3	RESOLVED	§6 now defines I3 against \(C_1(\xi)=\pi'\sum_a\xi_a\Gamma^0\Gamma^a\), constructed from Γ and ξ independently of P. §7 anchors Z3 to that same fixed expression.
R13 — Exhaustive sample fallback	RESOLVED	§5 specifies eight ordered candidates, retains the first three with \(d_0\ne0\), records the selected points, and makes fewer than three an INCOMPLETE result. There is no silent reduction or unregistered fallback.
R14 — Audit-hook scope and path handling	RESOLVED, with a qualification	§5 now explicitly says the hook audits Python-level events, is not an OS sandbox, canonicalises paths, and fails closed. That resolves the overstatement identified in R14. One claim about python-flint's file access still needs qualifying; see R16.
R7 — Z3 expected result	RESOLVED	The fixed \(C_1\) removes the ambiguity identified in round 2. The expected discrepancy in I3 is now tied to an independently specified reference, not a C fitted from mutated P.
R11 — N's blind boundary	RESOLVED, with a qualification	The document now accurately distinguishes an audited Python open event from technically impossible filesystem access. The limitation is explicit rather than hidden. The remaining qualification is about the assertion concerning the native extension.


R12 — I3 and Z3

The revised I3 wording is the right correction:

> “\(L P = C_1 L\), where \(C_1(\xi) := \pi'\sum_a \xi_a\Gamma^0\Gamma^a\) is built by N directly from its Γ matrices and ξ, independently of the P being tested.”



This makes the test independently anchored. It also properly separates the identity derived from Proposition 3.5 into I3′:

> “reported separately; not used by any must-detect mutant”



The revised Z3 explanation now states that I3 fails against the fixed \(C_1\), while I3′ is not part of that prediction. That resolves the logical ambiguity from round 2.

R13 — Sample points

The new rule is deterministic and complete:

> “the gate takes the candidates below in order and keeps the first three at which \(d_0\ne0\) (exact).”



And:

> “If fewer than three of the 8 candidates have \(d_0\ne0\) at a frozen point, the sample-point checks of G0-d and G0 at that point are INCOMPLETE.”



This is sufficient. The explicit statement that the final points are recorded for every frozen point is also useful. No additional fallback is needed because the document explicitly declares what happens if all eight candidates are insufficient.

R14 — Audit-hook scope

The revised language is materially more accurate:

> “The hook audits Python file-open events only. It is not an operating-system filesystem sandbox.”



And:

> “The record states ‘no forbidden Python open event was observed’. It does not say that access was technically impossible.”



This is the appropriate limitation. The design is now presented as an auditable process boundary, not as a security guarantee it cannot provide.

2. Did anything else break between v2 and v3?

I compared the v2 and v3 documents. Apart from the intended R12–R14 changes, the adopted optional suggestions, and the version/change-log updates, I found no accidental removal or alteration of the principal mathematical checks.

Area	Assessment

S9 independent background check	Preserved. The jet calculation and comparison of \(S^\rho_{\rm div}\) with \(S^\rho_{\rm form}\) remain.
G0 polynomial comparison	Preserved. Exact quotient division, kernel checks, and the restricted characteristic-polynomial comparison remain.
G0 failure branch	Preserved. N may still run diagnostically against E1 after G0 fails, but E2-dependent comparisons and AGREE remain prohibited.
I6 normalization	Preserved. The \(d_0^{11}\) denominator and comparison with the Stage 1 definition remain.
B07–B09 checks	Preserved. E2 chart checks and N's basis-invariant checks remain separate.
K2 and K9	Preserved. The corrected \(\pm101/198\) values and symbolic-\(\pi'\) characteristic-polynomial check remain distinct.
Z4–Z8	Preserved. The exact mutations and their expected outcomes remain.
Z5 scope	Preserved. It remains an evolution-path-only mutation, with S9 unmutated.
Manifests and stop rules	Preserved. Start/end environment-input manifests, output manifest, and stop conditions remain.
Scope limitations	Preserved. The document still disclaims full similarity, new Jordan classification, claims between frozen points, and human verification.


The four optional suggestions from round 2 are also incorporated correctly:

- K2 and K9 are reported separately.
- Selected sample points are recorded per frozen point.
- The three G0-d′ checks are reported separately.
- Algebraic and geometric multiplicity remain distinguished.

I found no new mathematical contradiction in those changes.

3. New required changes

R15 — Include I3′ in the execution budget

Section 9 — Error categories and budget

V3 adds I3′ as a separate general-mode identity:

> “Prop. 3.5's C: N derives the first-order part of \(\mathcal C\) from Prop. 3.5's formula, checks \(L P = C L\) with it, and checks \(C=C_1\).”



But §9 still says:

> “2 hours, applied to each of S9, F, \(L P = C L\) and K5–K9 separately.”



That wording does not make clear whether the new I3′ calculation has its own time allowance or is included in the I3 allowance. The two checks now have different provenance and should be separately accountable.

Required change: Name the two identities explicitly in §9:

- I3: \(L P=C_1L\), with the fixed \(C_1\);
- I3′: the Proposition 3.5-derived \(C\), including the comparison \(C=C_1\).

Specify whether they share a two-hour budget or have separate two-hour budgets. Do not leave the scope implicit.

R16 — Qualify the python-flint native-file-access assertion

Section 5, item 1 — Blind boundary

V3 says:

> “the only native extension N loads is python-flint, which reads no data files.”



The first part is a claim about the planned imports. The second is a categorical claim about the extension's runtime behaviour. The pre-registration does not provide evidence for that claim, and the Python audit hook explicitly cannot observe every possible native-code filesystem access.

The new caveat is good, but this sentence partly reintroduces the certainty the caveat is intended to avoid.

Required change: Either provide a specific, independently checked basis for the claim that the loaded python-flint components do not read data files, or qualify it as an implementation assumption that the Python audit hook cannot verify. Do not present it as something established by the hook.

This does not require an OS-level sandbox. The existing limitation is acceptable as long as the remaining assertion is accurately labelled.

4. Optional suggestions

These are not required for authorisation.

1. Clarify audit-event logging. §5 lists open, os.listdir, os.scandir and import events. It would help to say how import events without a resolved filename, and directory operations that do not identify a file, are represented in the log.

2. Record the sample-point selection reason. The final three points are recorded, which is sufficient. Recording why each earlier candidate was rejected (\(d_0=0\)) would make the audit trail easier to reproduce.

3. Keep I3 and I3′ separate in the results table. V3 already does this in §6. Preserve that distinction in the eventual results record, including separate outcomes and timing.

5. Final assessment

V3 is a substantial improvement and resolves the two most important outstanding round-2 issues:

- Z3 now tests against a fixed, independently constructed \(C_1\).
- The sample-point fallback is deterministic, exhaustive within its declared candidate set, and cannot silently reduce the checks.
- The blind-boundary language now accurately describes what the Python audit hook can and cannot establish.

Final verdict: ACCEPT WITH CHANGES — R15 and R16 only.

After those two changes, I would be prepared to give an ACCEPT, subject to the document's existing requirement that the owner ratify D-0-1 and explicitly give the go-ahead. No execution is authorised by this review.
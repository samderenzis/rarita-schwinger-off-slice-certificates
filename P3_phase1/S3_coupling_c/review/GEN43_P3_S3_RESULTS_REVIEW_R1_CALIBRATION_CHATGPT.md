## Referee assessment

I reviewed the results record against v9. There are several substantive problems. The most important is that the record appears to classify the empty divergence-operator solution space as NOT APPLICABLE without resolving a separate pre-registered STOP condition.

### 1. Errors and internal inconsistencies

**1. The first residual has the wrong zero.**

The record says:

> “The first non-zero residual … is \(r(c)=-4i\sqrt3+12i\sqrt3c=12i\sqrt3(c-1/3)\).”

It then says:

> “Of these, 26 are non-zero, and every one vanishes only at \(c=-1/3\).”

Those statements contradict each other. The displayed residual vanishes at \(c=+1/3\), not \(-1/3\). It also says \(r(-1/3)=0\), which is false for the displayed expression. This is not a harmless wording issue: the residual is central to the symbolic-solve argument. The expression, its claimed specialisation, and the claimed common zero must be reconciled. Pasted text.txt

**2. The certificate condition is misstated.**

The record says:

> “each certificate has \(y\cdot M=0\) exactly and \(y\cdot b(c)=0\)”

But v9 requires \(y\cdot M=0\) and **\(y\cdot b\ne0\)**. The table lists nonzero values for every new grid point, and the following paragraph correctly says that only \(y\cdot b(c)\ne0\) carries meaning. The sentence saying zero is therefore a direct contradiction and must be corrected. Pasted text.txt Pasted text (2).txt

**3. The report does not adequately resolve check 2(b) at the grid values.**

The record says:

> “Check 2(b) for symbolic \(c\) is not evaluable, because the derived space is empty.”

But v9 §2.2 item 5 requires checks 2(b) and 2(c) at **every grid value**, in addition to the symbolic derivation. The results record does not clearly report the per-grid 2(b) outcome. This matters because v9 explicitly says that if 2(b) fails—the proposed \(Y(c)\) is not the derived one—the response is STOP, not NOT APPLICABLE. Pasted text.txt Pasted text (2).txt

### 2. Outcome handling

**Not fully demonstrated, and potentially non-compliant with v9.**

The report claims the four required conditions passed:

- **(i) Symbolic/direct comparison:** it says the symbolic solve is valid and empty at each new grid value, and the direct solve is also empty.
- **(ii) Direct exact solve:** it says the direct solve in \(K\) decides.
- **(iii) Certificate:** it supplies certificate values and says the independent checker re-verified them.
- **(iv) Implementation-error exclusion:** it reports the \(-1/3\) regression and all P-M1–P-M8 planted bugs caught.

That is the right overall structure. However, the certificate narrative contains the \(y\cdot b=0\) error, and the record does not sufficiently establish the required per-grid 2(b) outcome.

There is also a checker-coverage question. The record describes rebuilding coefficients using test functions at two chart points. V9 requires the checker to rebuild \(M\) and \(b\) from \(X(c)\) itself. If those two points are merely a numerical or pointwise substitute for rebuilding the exact coefficient system, that would not establish the required independent check. The record needs to make clear that the checker reconstructs the exact system, not just that two evaluations agree. Pasted text.txt Pasted text (2).txt

### 3. Interpretation I-1

**I do not accept it as currently justified under v9.**

The distinction is important:

- It is reasonable to say that equality with a derived operator is not mathematically testable when the derived solution space is empty.
- But v9 does not simply say “not evaluable means no outcome.” It explicitly says that if 2(b) fails, the run must STOP and be investigated.
- V9 §2.2 item 5 also requires 2(b) to be evaluated at each grid value.

So I-1 may be a sensible interpretation of what the mathematics permits, but it is not clearly authorised by the registered procedure. The report cannot silently turn a required STOP into “not evaluable.” This needs either a documented, owner-approved preregistration amendment or a STOP and review before the NOT APPLICABLE classification is accepted. Pasted text (2).txt

### 4. Scope

**The C19 observation is labelled appropriately; the all-\(c\) claim is not a registered result.**

- **Obstruction proportional to \(c+1/3\):** The record labels this “EXACT, as an observation outside the registered claim scope” and acknowledges that v9 §6 limits registered statements to the eight new grid values. That disclosure is good. However, the claim still needs the residual-sign inconsistency fixed before it can be trusted. V9 §6 and §8 do not register claims between grid values or an analytic all-\(c\) result.
- **C19’s \(l_5\):** The record labels the matching factor as an observation and explicitly says no link between C19’s \(l_5\) and the divergence identity is derived. That is appropriately cautious. The shared factor is an observation, not evidence that the two results imply one another. Pasted text.txt Pasted text (2).txt

The structure information at NOT APPLICABLE values is also properly described as informational, with the C26 method not applied. It must not be used to imply a Jordan classification.

### 5. Disclosures

**The disclosures are helpful, but not all can be fully assessed from the supplied files.**

- **Two builder STOPs:** Acceptable as disclosures. The record explains the command-line mistakes, their correction, and that a clean final run was performed. The STOPs should remain in the audit trail; they should not be represented as successful checks.
- **I-3, order of work:** The disclosure is candid, but it identifies a departure from the planned order. V9 specified the symbolic derivation and regression before the feasibility pilot and grid. Computing solvability at \(c=0,-1,1\) during development is therefore a relevant out-of-order exploratory computation. Disclosing it is necessary, but does not by itself make the deviation compliant. It should be explicitly acknowledged as a deviation from the registered sequence.
- **D-S3-1 to D-S3-6:** I cannot fully assess their acceptability because the actual `DEVIATIONS_S3.md` contents were not included in the supplied files. The results record references them, but references are not a substitute for reviewing the deviation log. D-S3-5 is particularly relevant because the chart rewrite underpins the coefficient system; D-S3-6 concerns the out-of-scope structure reporting.

### 6. Next steps (§8)

**Yes, with a qualification.**

It is fair to say that S3, as registered, did not answer its Jordan-structure question at the eight new values: they are reported NOT APPLICABLE, and the \(-1/3\) row is regression only. The record correctly says X4 was not evaluated.

It is also fair to say that a meaningful continuation may need a different family in which the divergence/constraint identity survives as the coupling varies.

But the conclusion should be phrased narrowly: **the Jordan question cannot be answered by the registered C26 procedure at the new values when the required frozen-form divergence operator is absent.** That does not prove that no Jordan question can be asked in this family by another method, nor that no suitable operator exists outside the frozen ansatz.

---

**Verdict: REJECT** — the residual algebra is internally contradictory, the certificate condition is misstated, and the handling of check 2(b) appears to bypass a pre-registered STOP. Correct the algebra, establish the exact certificate/checker conditions, resolve 2(b) under the registered rules, and provide the deviation log before accepting the NOT APPLICABLE outcomes.
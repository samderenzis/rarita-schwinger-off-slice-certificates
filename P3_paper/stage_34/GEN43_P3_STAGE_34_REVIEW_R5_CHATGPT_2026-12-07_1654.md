# Stage 3/4 preregistration — Round 5 review

## Verdict: ACCEPT WITH CHANGES

Version 5 addresses the previous round's concerns substantially. In particular, regenerating the L5 evidence and running the independent checker is a meaningful improvement over relying on a stored pass flag.

However, some of the new verification links are not yet sufficiently precise. I would not issue ACCEPT until the items below are addressed.

## 1. R13–R16 disposition

| Item | Status | Reason |
|---|---|---|
| **R13 — Exact settlement vocabulary** | **RESOLVED** | The four complete strings are specified, with full-string equality and no prefix matching. This removes the ambiguity in v4. |
| **R14 — Certificate verification** | **PARTLY** | Regenerating all 45 jobs, requiring matching L5/evidence/generation-audit digests, and running the fresh independent checker is a substantial improvement. The checker’s seven verification responsibilities are also described. However, the regenerated `result.json` is not required to match the original, even though original result fields are used in G4-a and G4-c. |
| **R15 — E1 exclusions** | **PARTLY** | Removing the free-standing \(d_0=0\) alternative and requiring checker-certified settlement is an improvement. The factor-matching rule is still potentially non-unique because it uses an abbreviated factor prefix, degree, and root intervals. |
| **R16 — Exact rational settlement arithmetic** | **PARTLY** | The field representation, irreducibility check, Sturm isolation, and exact arithmetic are now specified. The remaining issue is explicitly connecting the selected algebraic root to the particular candidate crossing being settled. |

### R13 — RESOLVED

The four complete `settled_by` strings are now unambiguous. Full-string equality is the right rule.

### R14 — PARTLY

The re-run approach is appropriate. It is stronger than simply trusting the original `l5check_pass` field.

The remaining concern is that G4-f requires matching:

- `l5_digest`;
- `evidence_digest`;
- `gen_audit_digest`.

But it does not require the regenerated `result.json` to match the original `result.json`, or require all relevant fields in the regenerated result to match the pinned result.

That matters because G4-a and G4-c rely on original `result.json` fields, including `generation_lines` and `l5_candidates_E1`.

**Required change:** either require a matching digest for the regenerated `result.json`, or explicitly compare every result field used by G4-a, G4-c, and G3 against the original. The regenerated result must be bound to the evidence being independently checked.

The checker description is otherwise a good improvement. In particular, item (3) connects the factorisation to candidate settlements, while items (4) and (5) describe the elimination and exclusion certificates. The limitation that the \(G_j\) originate from one engine is also appropriately disclosed.

### R15 — PARTLY

The revised approach correctly removes the earlier loose \(d_0=0\) alternative.

However, the matching rule in G4-e uses:

- equal factor degree;
- a matching abbreviated leading-coefficient prefix;
- identical real-root interval lists.

That may identify the intended factor, but the preregistration does not establish that this combination is unique.

**Required change:** require exactly one matching `factor_full` entry for each candidate. If zero or multiple entries match, the candidate must be INCONCLUSIVE. Preferably, use a full canonical factor representation rather than relying on an abbreviated prefix.

### R16 — PARTLY

The exact arithmetic specification is a significant improvement.

The use of \( \mathbb{Q}[\theta]/(p)(i) \), irreducibility checking, Sturm isolation, and exact rational coefficients is appropriate. The explanation that field conjugation preserves rank is also reasonable.

The remaining question is whether the isolated root is demonstrably the root associated with the particular candidate crossing.

**Required change:** explicitly verify the algebraic relation connecting the selected root of \(p\), its isolating interval, the recorded \(\tau\), and the candidate factor. A root-isolation check alone establishes that an interval contains one root; it does not independently establish that the root is the one belonging to the candidate being settled.

---

## 2. New issues

### R17 — Rational candidates need a two-way reconciliation

**Location:** §1, G4-c and G4-d.

G4-d says that for every rational-\(\tau\) candidate, every entry of `rational_candidates` at that \(\tau\) is reclassified.

That wording does not explicitly require every rational-\(\tau\) candidate to have a corresponding `rational_candidates` entry. In principle, the iteration could find no matching entry and perform no independent reclassification.

**Required change:**

Require a two-way reconciliation:

1. Every `rational tau` candidate must match at least one `rational_candidates` entry at the exact same \(\tau\) and with the corresponding factor.
2. Every relevant `rational_candidates` entry must map back to an authoritative candidate.
3. Every matched entry must undergo the exact rank-sequence reclassification.

Missing or ambiguous matches must produce INCONCLUSIVE.

### R18 — Regeneration must reproduce the complete relevant job result

**Location:** §1, G4-f.

This overlaps with R14 but is worth making an explicit acceptance condition.

The re-run uses recorded arguments \(w,\mu,\text{key},\text{seed}\), and the S2 point argument. It then compares three digests. The preregistration should establish that these are the complete arguments and configuration needed to reproduce the original job, rather than merely the arguments currently known to the builder.

**Required change:** record the complete effective command, all relevant configuration, and the frozen runner/environment identity. Require the regenerated result to match the original result for every field used by the reuse gate.

This makes the reproduction claim auditable rather than dependent on an informal assertion that the listed arguments are sufficient.

### R19 — G4-e must reject ambiguous factor matches

**Location:** §1, G4-e.

Even with the factor-degree, prefix, and interval-list conditions, the text does not explicitly reject a candidate that matches multiple `mQ_ge2` entries.

**Required change:** require exactly one matching settled entry. Zero or multiple matches must produce INCONCLUSIVE.

This is related to R15, but it is a distinct runtime acceptance condition.

---

## 3. What is now in good shape

Several aspects of v5 are notably stronger:

- The R13 settlement vocabulary is now exact.
- G4-f no longer relies only on old pass flags; it regenerates evidence and checks digests.
- The checker’s mathematical responsibilities are described rather than merely named.
- The limits of the independent checker are disclosed, including the fact that the \(G_j\) originate from one engine.
- The rational settlement check now specifies exact arithmetic and root isolation.
- The budget is internally consistent: 990 minutes, or 16 hours 30 minutes, within the 17-hour limit.
- The timeout policy remains explicit and does not turn an unresolved calculation into a success.
- The R0-C proof and the distinction between the general N proof and frozen-point E1 corroboration remain appropriately stated.
- The fallback still honestly records PARTLY COMPLETE rather than claiming the plan's full two-branch finish line.

## 4. Final decision

**ACCEPT WITH CHANGES.**

Required before ACCEPT:

1. **R14:** Bind the regenerated `result.json` to the original result and all fields used by the reuse gate.
2. **R15/R19:** Require unique, unambiguous factor matches for E1 exclusions.
3. **R16:** Explicitly link the isolated algebraic root to the recorded candidate crossing.
4. **R17:** Require two-way reconciliation of rational candidates and rational-candidate records.
5. **R18:** Specify complete job reproduction inputs and configuration.

These are targeted changes, not a request to redesign the stage.

**Execution status remains NOT AUTHORISED.** This was a textual AI-only review. Nothing has been run; I have not checked hashes, executed the 45 jobs, inspected the actual certificates, or reproduced the mathematical computations. Even a later ACCEPT would not replace the owner's separate go-ahead.
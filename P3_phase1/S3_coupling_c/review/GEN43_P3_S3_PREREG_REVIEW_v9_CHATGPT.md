1. Status of the two v8 fixes

1. DONE. Every direct solve is now explicitly performed using exact arithmetic in \(K=\mathbb Q(i,\sqrt3,m)\), with \(c\) specialised to its exact rational grid value. The symbolic/direct comparison uses the same field.
2. DONE. The generic field notation has been replaced by \(K(c)\).

The additional ansatz-scope clarification is also DONE. It now clearly says the derivation tests for a constant-matrix divergence operator of the frozen form, not every possible coordinate-dependent operator. It also states that the identities hold throughout the coordinate patch, rather than merely at selected coordinate values.
2. New problems in v9?
No new substantive mathematical or procedural problem identified.
One tiny editorial inconsistency remains in §2.1: the sentence saying “\(K\) is defined in the next bullet” appears after the exact-field bullet has already defined \(K\). Change that to “defined above,” or remove the parenthetical. This does not affect the mathematics or the registered checks.
Verdict: GO.
Review based on the v9 text pasted here, not an independent inspection of the attachment, repository, or code. Nothing has been computed, and this approval does not authorise running S3.

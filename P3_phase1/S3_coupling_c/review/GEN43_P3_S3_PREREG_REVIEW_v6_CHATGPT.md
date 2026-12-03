1. Previous fix: DONE
V6 resolves the v5 issue. It now distinguishes ordinary specialisation from exceptional values:

* If no relevant symbolic denominator, pivot, or leading coefficient vanishes, the symbolic and direct exact solves must agree.
* If one does vanish, the symbolic result is marked non-specialisable, and the direct exact-rational solve decides.
* A rank drop can therefore produce legitimate additional solutions without being incorrectly classified as an error.

That is the correction I requested.
2. New problem?
One small clarification remains:
The agreement rule says “the same solution, or both empty.” But §2.1 allows the symbolic solve to produce a family of solutions. In that case, agreement should mean that the symbolic and direct solves produce the same solution space—not necessarily the same individual solution.
Also, make clear that the symbolic/direct comparison applies to every grid value, not only when the route is already being considered for a no-solution classification. Otherwise, a disagreement when the symbolic solve finds solutions but the direct solve finds none is not explicitly covered by the stated procedure.
Verdict: GO WITH FIXES

1. Clarify that solution families are compared as exact solution spaces, and that symbolic/direct consistency is checked at every grid value, regardless of whether either solve reports no solution.

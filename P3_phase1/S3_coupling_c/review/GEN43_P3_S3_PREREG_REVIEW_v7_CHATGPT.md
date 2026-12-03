1. Previous fix: DONE
Section 2.1(2)(d) addresses the v6 clarification correctly.

* It compares the entire exact affine solution spaces, not just one selected solution.
* It performs the comparison at every grid value, regardless of whether either solve reports a solution.
* When all symbolic pivots, denominators, and leading coefficients remain nonzero, any disagreement is an ERROR—including solutions on one side and none on the other.
* When any of those quantities vanishes, the symbolic result is explicitly non-specialisable, and the direct exact solve decides.

The equality checks are mathematically appropriate: matching dimensions, a valid particular solution, and mutual inclusion of the null spaces establish equality of the affine spaces.
2. New problems?
I see no new substantive problem introduced by v7.
One small implementation clarification would improve reproducibility: specify the common exact coefficient field used to compare the symbolic and direct solution spaces, and ensure the recorded pivot/denominator list includes the augmented system and all expressions needed to construct the particular solution and null-space basis.
That is a precision improvement, not a reason to hold up the registration.
Verdict: GO

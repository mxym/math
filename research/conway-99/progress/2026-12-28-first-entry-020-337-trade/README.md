# First rank-38 entry: at least 113 actual 020 axes if 337 is absent

Zhang, Yongxian

Suppose the rank is 38, true 018 is present and true 026 is absent. Let B be the number of actual **positive-charge** 337 fields and L the number of **unoriented** neutral norm-20 axes, including both sorts of shore. Then
~~~
B + 22 L >= 2395.
If L=0, B>=2430. If B=0, L>=113.
~~~
The second and third assertions are sharper than the linear price alone. In particular the whole subcase B=L=0 is impossible, whether or not any positive-charge 121, true 125, 228 or 230 occurs. Nothing says that absence of 337 alone is impossible. This is not the older raw-026-absent result: when true 026 is absent, the raw 026 count can still be positive, and we do not set g=G121 to zero.

## Why the quadratic stock is valid for every L

Let Q count the actual (20,20,32) four-018 boxes from the [original whole-rank 221-coordinate atlas](../2026-12-24-rank38-global-small-shelf-prices/README.md). The two distinct unoriented 020 axes of each such box identify at most one actual box (the two-axis uniqueness used in that proof). Thus Q<=L(L-1)/2, with no rank-specific cap imposed on the numeric value of L. All these axes are genuine signed-unit: a neutral squared norm 20 with a coordinate of absolute value 2 would give a charge-one field below its cost floor 21 by the single-site shift.

The three exact linear vector identities in the verifier have the form
~~~
B + lambda L - r = [sum of unconditional nonnegative prices + zero identities]
                      + nu ((c-1)L/2 - Q),       nu>0.
~~~
Here “unconditional” refers to this entire entry. The numerical tangent label c is not a hypothesis L<=c. Add nu L(L-c)/2 to both sides: the last term becomes nu (L(L-1)/2-Q), now an actual nonnegative count for every graph. This gives a genuine quadratic necessary bound
~~~
B + (lambda-c nu/2)L + (nu/2)L^2 >= r.
~~~
The other two physical bounds added to the source are [D^2<=148D and g+8D<=2772](https://github.com/mxym/math/commit/2e8bc2cf316767a2278493cbd16e06a319577b24), valid with 018 present. The b6 zero and b3<=T are respectively the unrestricted ordinary 016 pair-angle exclusion and the genuine-026 receipt (the same sources as in that star package). No cap on the 020 split multiplicity and no positive-121 absence is priced. The original projector, shelf and box price definitions are from the SHA-checked [whole-rank three-stock bank](../2026-12-26-rank38-three-stock-whole-rank/check.py).

The three receipts use (c,lambda)=(23,100),(124,20),(124,24). Their exact r,nu, row counts and all 221 residuals are checked using integer fractions only. Taking the maximum of the three inequalities and B>=0, then rounding **after** substituting the integer L, gives B>=2430 at L=0, strictly positive B at every L=0,...,112, and B+22L>=2395 for L=0,...,108. For L>=109 the last bound is automatic. These three receipts need not be added as separate disjoint physical populations.

Reproduce with the Python standard library: run python3 -IB verify.py in the repository directory; or pass the original atlas ZIP, base verifier, and stock verifier as the three positional paths documented by the preceding star package. The verifier authenticates the inherited data, verifies the nonnegative multipliers and every coordinate exactly, and exhausts the final integer range.

Independent full cold replay by the maintainer: all three complete 221-coordinate identities passed (144/111/143 nonzero rows), exact integer scan confirms L=0 implies B≥2430, B=0 implies L≥113 and B+22L≥2395. Exit 0.

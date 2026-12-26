# At radial price 170 both endpoint support sizes disappear

Zhang, Yongxian

On the selected rank-42 determinant-49, no-Fano N333=412, (M,S)=(0,1) face (with the [previous short-shell and frame assumptions](../2026-12-26-rank42-price156-excluded/)), let C=Σ c_(φ_x·φ_x), c=(0,8,16,10,18,12,6), and u count sites of nonzero plane residue. We show
```
 C=170 ⇒ 21≤u≤27.
```
This concerns **all graphs at this radial price**, even if some actual columns cost more and the physical price E>170. It does not exclude any of the seven middle support sizes under this hypothesis, the entire price, or the graph. The previous physical support theorem gives u≥20 and the minimum six per nonzero row gives u≤28.

The checker treats both endpoint sizes completely. As in the [price-156 proof](https://github.com/mxym/math/commit/1b0c07f6f256d866e063ad2b587a865c6b1ff456), group un-oriented residue rows into the 24 antipodal pairs, in six norm circles of four pairs. Enumerate each six-mass partition of u with weighted sum 170 and trace congruent to two; require the two families of four-direction unsigned scalar histograms as before. No antipodal pair can contain more than u−16 points since its perpendicular scalar projection has weight at least 16. Within each norm shell generate **all** bounded allocations to its four named pairs. In one shell only, keep orbit representatives under the 16 signed rotations and reflections of the orthonormal chart; retain every orientation in every other shell. This cannot lose an orbit of the joint table. Join the two halves on the two missing Gram congruences (equal diagonals and zero mixed moment) and test all eight direction histograms separately on the resulting whole table. Quotient once more by the orthogonal chart group. For u=20/28 this gives 128/6 unsigned orbits respectively.

Assign each row in an antipodal pair to either sign in every possible count; require the sum vector zero and the published weight-16/17 oriented histograms. The initial number of signed assignments is 522/576. The independently replayed, strict scalar exclusions at weights 18–22 leave 14/20 assignments, or 6/10 full signed orbits. Apply the prior two-dimensional neighbor equations on **all** their row profiles. For u=20 the six have strict integral prices. For u=28 eight have ordinary prices, one has an empty augmented true-lift profile domain, and one has a strict augmented integral price. Neither a floating-point solver nor an inferred graph automorphism enters these checks.

Run `python -I -B verify.py` with the neighboring published price-156 directory in the same checkout (or pass its directory as the single argument). The earlier scalar-domain certificates are replayed before use; only the two genuine new endpoint price tables are supplied here. Requires NumPy.

Independent complete cold replay: PASS, 1,105 prior scalar prices rechecked; u20: 522→14→6, u28: 576→20→10. Both endpoint sizes excluded.

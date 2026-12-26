# A saturated five-016 square gives every 121 receipt a shared six-label residual; opposite zero payments can require native 339s

Zhang, Yongxian

Scope: on the rank-38 fourth entry's exact-eight +230 support, consider an actual square Q carrying five true 016 lines of which precisely five pairs have aligned product two. The assertions below concern every such square, if there is one. They do not assert that the pencils exist or exclude an entry.

**Physical inputs.** Orient the five fields consistently on Q and write them as v_i. The [five-pencil identity](https://github.com/mxym/math/commit/903e44b5dddc3ea3dc7505807f485e5eb2433188) is sum v_i = (3I-A)s, where s is +1 on one diagonal and -1 on the other. Each product-two pair owns two dark sites, one of each sign; a single v_i has exactly four dark sites and each dark site has at most two owners. Since all twenty dark incidences are accounted for, every source has precisely two product-two partners. The simple angle-two graph is thus a 5-cycle. Number the fields cyclically, so their products are 16 on the diagonal, 2 on cyclic neighbors, 4 otherwise.

For a naturally oriented true 121 f using this square, set epsilon_f=+1 if its positive diagonal agrees with the global v orientation, and -1 otherwise. The actual ordered five numbers a_i=epsilon_f f·v_i belong to the four previously proved [permutation spectra](https://github.com/mxym/math/commit/78aff023): A=(7,7,7,7,0), B=(7,7,7,5,2), C=(7,7,7,4,3), D=(7,7,5,5,4). Do not reverse f itself: it always has charge +1. Write c_i=epsilon_f a_i mod 7 for its five actual projections against the fixed v orientations. Thus their sum is zero over F7, including when the positive diagonal is reversed.

**One plane for the whole pencil.** In the centered rank-38 six-dimensional nonsplit discriminant space over F7, the determinant is a square (see the [rank-38 finite geometry](../2026-12-24-rank38-polar-odd-cover.md) and [square determinant normalization](../2026-12-21-rank38-fano-119/README.md)). Use the ordinary centered product: if raw fields have charges q,r, their centered representatives are f+(q/9)1,h+(r/9)1, with product f·h-11qr/9. The centered point station has zero discriminant class: its pairing with a centered charge-q field is 7(f_x+q/9). Consequently sum of the five v classes is zero. The Gram G of the first four is
```
16  2  4  4
 2 16  2  4
 4  2 16  2
 4  4  2 16
```
It has determinant 53136 = 6 mod 7 and inverse
```
1 0 4 1
0 0 3 4
4 3 0 0
1 4 0 1
```
over F7. These four classes span a nondegenerate subspace. Its two-dimensional orthogonal complement has determinant in the class of 6 (because the total determinant is square), and its negative is square, so it is hyperbolic. Fix one common coordinate system in that plane, with norm xy and product (xy'+x'y)/2.

Use c,d for the first four of the five projections in formulas; the fifth is minus their sum. The squared norm left in the plane is n(c)=5-c^t G^{-1}c, since 21-11/9 is 5 mod 7. Ordered permutations of the four physical spectra give the following complete count by residual norm (sign reversal does not change the norm):
```
A: 5 of norm 5
B: 10 of norm 1, 10 of norm 5
C: 10 of norm 3, 10 of norm 5
D: 10 of norm 1, 5 of norm 2, 5 of norm 3, 10 of norm 4.
```
In particular the tail is never isotropic. Every physical receipt has a single label u in F7* in that common frame: its tail is (u,n(c)/u). For all pairs with projections c,d and labels u,w, put r=w/u:
```
f·h = 2 + c^t G^{-1} d + (n(c)r+n(d)/r)/2   (mod 7).
```
This holds simultaneously across arbitrary many actual receipts, whether their positive diagonals agree or not. Ratios of labels telescope on every cycle; they are not independent choices for each pair.

**Actual integer angles for the four-seven type.** Every type A has all five projections zero. Index the six labels by powers of the primitive element 3. At cyclic label distances 0,1,2,3 the formula gives ordinary-product residues 0,1,3,4. For opposite positive diagonals the [nonpositive product bound](https://github.com/mxym/math/commit/974f35d37ab02ed195ca1dc9e60c7a638a6d991c) applies. Their product is at least -8: outside the dark region only the four square roots contribute (-4 total), and inside the region each original field has only two positive sites, so there are at most four opposite-sign contacts. Product -7 is impossible, since f+h would have charge two and squared norm 28, [necessarily a genuine 228](https://github.com/mxym/math/commit/1f3afbe584908fc5f84e2191c09770fc3b5ebb56), absent on +230. Hence the *exact* ordinary products at those distances in the opposite-diagonal A/A case are respectively 0,-6,-4,-3. If the positive diagonals agree only the congruence is claimed.

**A zero payment in the original class.** For any two opposite-diagonal receipts with product zero on Q, the previously proved [double output](https://github.com/mxym/math/commit/3e2e1d1b4d088efdfb35de87fabef1d36ff0009d) consists of two distinct actual signed-unit 339s, both with three independent positive sites. In the notation there, their classes are h-f and f-h since all the point station terms vanish in the discriminant group. Accordingly both outputs are original-native iff the classes of f,h coincide.

Among these zero-product pairs on our pencil the latter condition is equivalent simply to c=d. The forward implication follows by projection. Conversely if c=d and the product is zero, the centered product of f,h equals the squared norm 5 of either class, because both residues are -2 mod 7. The two tail norms then equal the same nonzero n; the product formula gives r+1/r=2, forcing r=1. The equality c=d for opposite diagonals compares one raw aligned spectrum with the negative of the other mod 7. It is possible only for A/A (arbitrary positions of the exceptional 0s), B/B with the 2 and 5 positions swapped, or C/C with the 3 and 4 positions swapped. D never matches. These are necessary signature tests, not existence assertions.

Let Nmatch,0 count these matched-projection opposite zero pairs across all actual five-product-two saturated physical squares. The [gate inverse theorem](https://github.com/mxym/math/commit/3e2e1d1b4d088efdfb35de87fabef1d36ff0009d) may therefore be restricted to native independent-positive outputs:
```
Nmatch,0 <= sum_native (j(G)+b(G)) <= 6 I339_orig,
I339_orig = 98406 a1023.
```
The gate functions and directed orientation are unchanged. Restricting the source set cannot increase the maximum inverse multiplicity. The canonical independent-triple raw coordinate is the same as in the [ordinary inventory audit](https://github.com/mxym/math/commit/e23de03d0d01b04755053a29b607dd6e9a3e06ab), but for original-native fields one uses the C row at 1023 alone rather than 344W-343C. The 98,406 independent triples each count the field with its three positive sites once, not three! times. Unmatched zero pairs on these pencils require nonnative outputs instead, so have the corresponding disjoint inventory bound 6(I339-I339_orig). No absolute bound is claimed for the number of these exceptional pencils.


Run `python3 -I -B verify.py`. Independent finite arithmetic replay confirmed 75 ordered spectra, nonzero tails, and exact matched-label criterion.

# Binary Sidon sets in dimension 12 with a prime-order affine symmetry, p ≥ 5

**Theorem.** For each indicated prime p, the following is the maximum size among Sidon subsets of F₂¹² invariant under some affine transformation of order p. Fixed points of the transformation are allowed; for the last three primes all points of the invariant set must be fixed.

| p | 5 | 7 | 11 | 13 | 17 | 23 | 31 | 73 | 89 | 127 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ordₚ(2) | 4 | 3 | 10 | 12 | 8 | 11 | 5 | 9 | 11 | 7 |
| maximum | 66 | 64 | 58 | 66 | 23 | 48 | 34 | 4 | 2 | 7 |

The p=5 entry is the [previous order-five theorem](https://github.com/mxym/math/blob/55d1461a624c8d9fd92570548688275724401d4b/research/theory-2026-12-12/sidon12-all-affine-order5/README.md). The other entries are proved below. At p=13 the 65-point moving core is unique up to affine equivalence: it is the order-65 subgroup of F₄₀₉₆*, with only its center addable. This is a classification for the given symmetry, not a claim of a new 66-point construction.

**Corollary.** Every binary Sidon set in dimension 12 with at least 67 points has affine stabilizer of order 2ᵃ3ᵇ for some a,b≥0. This follows by Cauchy's theorem. It does not assert that such stabilizers are trivial, nor that a Sidon set of size 67 exists or is impossible.

## Why the table is exhaustive

A binary Sidon set has pairwise distinct sums of unordered pairs of distinct points. An affine change preserves this property. For an affine transformation T of odd prime order p, the sum of x, Tx, …, Tᵖ⁻¹x is fixed, because an affine map commutes with odd sums. Translate a fixed point to zero. The resulting linear action is semisimple since Xᵖ−1 has no repeated roots. The nontrivial binary irreducible factors have common degree d = ordₚ(2): Frobenius acts on the nonidentity p-th roots by doubling exponents. The primes in the table are exactly the prime divisors ≥5 of the numbers 2ⁱ−1 for 1≤i≤12. Conversely a field module of dimension d with an element of order p and a fixed complement realizes such an action.

Write the fixed dimension as 12−b, with b a positive multiple of d. In a moving orbit the fixed label h ∈ F₂^(12−b) is constant. Two orbits having the same projection onto the moving space are impossible: their internal pair sums would coincide. We use repeatedly the bound C(n,2) ≤ 2ᵏ−1 for n Sidon points in an affine k-flat, since pair sums lie in its direction space.

## Orders 11, 13 and 23

Here b=d. Even when the generator can have several different minimal polynomials, its cyclic group on the moving space is equivalent to multiplication by the unique order-p subgroup of F_(2ᵈ)*. Indeed the irreducible module is a one-dimensional vector space over that field. Identifying it with a chosen field chart is binary-linear; all choices of primitive p-th root generate the same subgroup there. As only invariance under the group matters, no choice is missed. In particular p=13 has just one nontrivial binary irreducible factor; p=23 has two but the same subgroup after the identification.

When there is any moving orbit, translate its label to zero and multiply all moving coordinates by the reciprocal of one of its representatives. The orbit now contains the field element 1. These operations are invertible affine maps of the ambient space. The verifier then searches **every** choice of remaining moving orbits with all labels. It uses the polynomial encoded by 1033, 4179 or 2053 for p=11,13 or 23 respectively, with bit i the coefficient of Xⁱ. The program verifies that powers of X exhaust the nonzero residues, hence the charts are fields.

* For p=11 there are at most three fixed points in dimension two. Six moving orbits are excluded; five plus three fixed points are realized.
* For p=23 there are at most two fixed points in dimension one. Three moving orbits are excluded; two plus both fixed points are realized.
* For p=13 the fixed space is zero-dimensional. With the marked orbit through 1, precisely **one** five-orbit selection passes. The verifier expands its 65 actual points and checks x⁶⁵=1 for every one. Thus it is literally the full order-65 subgroup in this field chart. The preceding field identification and multiplication are the actual linear equivalence after the initial translation; the mere number of marked leaves would not suffice to identify the model. The verifier marks all triple sums, with repetitions allowed so existing points are marked too. Exactly zero is unmarked. This is precisely the test for an individual point to be addable; all 66 points including zero pass the pair test. In particular no sixth orbit is possible, even without imposing symmetry on the additional points.

## Order 7

The two nontrivial irreducible factors correspond to the exponent classes {1,2,4} and {3,5,6} modulo 7. Over F₈ with primitive element t satisfying t³=t+1, choose the action as multiplication by t on one block and t⁻¹ on the other. The two blocks are independent and have sizes r,s in F₈-coordinates, with 1≤r+s≤4. Inverting the generator swaps the roles, so take r≤s. This keeps both inequivalent constituent types, not just a choice of the total moving dimension.

Any moving orbit with a zero component in either block would consist of the seven nonzero vectors of a binary three-space, translated by its fixed label. This already violates pair counting. Thus if r=0 there are only fixed points (at most 32 by pair counting in dimension at most nine). For (r,s)=(1,1), each moving orbit uses 21 different zero-label pair sums among 63 available, so at most three orbits and at most eleven fixed points occur. In each other case normalize the moving orbits by the following actual changes of basis.

* **(1,3).** Each moving orbit has a unique representative (1,y). For ten orbits the y's must span F₈³: otherwise all 70 points lie in binary dimension at most nine. Normalize three independent y's to the coordinate basis and exclude ten orbits.
* **(2,2).** Ten moving orbits require a pair whose first components are independent over F₈ and whose second components are also independent. Neither projected family can lie on a single ray by the same dimension-nine count. Choose two having different first rays; if their second rays agree, a third with another second ray has different first ray from at least one of those two. Choose independent bases in the two blocks sending the selected pair to the two diagonal coordinate pairs. The verifier excludes ten orbits in this chart and realizes nine with the fixed point, size 64.
* **(1,2).** There are three binary fixed dimensions, with at most four fixed points. Nine moving orbits would require two independent y's in the representatives (1,y); otherwise the 63 points lie in a binary space of dimension at most nine, including the fixed space. Normalize to the two coordinate vectors. Translate the first label to zero and use an invertible binary map on the fixed factor to make the second 0 or 1, according as the labels were equal or distinct. Both cases exclude nine moving orbits. Hence the size is at most 8·7+4=60 here.

The maps on the moving blocks are F₈-linear and commute with the action. These charts need only cover one marking of each possible solution, not distinguish inequivalent markings. The code packs successive F₈ coordinates into successive three-bit blocks, low block first, then packs the fixed label above the moving coordinates.

## Orders 17 and 31

For p=17 there are eight moving dimensions and four fixed. Two moving orbits would require 272 zero-label sums among just 255. A size-six Sidon set in the fixed space and one orbit (the seventeenth roots of unity in F₂₅₆, with label zero) jointly attain 23. The six-point maximum follows by pair counting.

For p=31, b is five or ten. A vector lying in one isotypic block has its orbit in a single F₃₂-ray, impossible for 31 Sidon points. This handles one block or two copies of the same irreducible factor, with at most seven fixed dimensions and hence at most 16 fixed points. Otherwise choose the generator on F₃₂² to act by (x,y) ↦ (t x,tᵉ y), after taking a suitable power of the generator and choosing field identifications. Here t is primitive and e is one of 3,5,7,11,15, the five nonidentity exponent classes up to doubling after the first exponent is normalized to 1. All six exponent classes together are checked to cover the 30 nonzero exponents.

Both moving coordinates have to be nonzero. Normalize one moving orbit to {(x,xᵉ): x≠0} with label 0 by rescaling each component and translating the fixed label. A second orbit with the same label would put 62 points in dimension ten, impossible. Otherwise move its label to 1 in the fixed binary plane. Its moving projection has form {(x,bxᵉ): x≠0} with b nonzero. The verifier tests all 5·31 choices directly; none is Sidon. One orbit with three fixed points is verified for every e. Thus 34 is exact.

## Orders 73, 89 and 127

Their moving dimensions are respectively 9, 11 and 7. Just one moving orbit would give more unordered pairs than nonzero vectors in the moving space, so every point is fixed. The remaining dimensions are 3, 1 and 5, with maxima 4, 2 and 7. The first two follow from pair counting. In dimension five, eight points would span the full affine space by the dimension-four count; normalize six to zero and the five coordinate vectors. Each additional vector must have weight at least four (a smaller new vector would be a sum of three of the six). Two such vectors would differ in at most two positions, already a pair sum. Seven are realized by adjoining the all-ones vector. All three lower-bound witnesses are checked.

## Exact search and reproduction

In a moving orbit all internal unordered pairs split into (p−1)/2 cycles under simultaneous action, represented by a chosen element and its j-th transform, 1≤j≤(p−1)/2. A pair of distinct moving projections gives p cross cycles, represented by fixing the first element and cycling the second. Every sum in these lists has nonzero moving component; consequently each cycle of pairs yields a full cycle of p distinct sums. The code retains the fixed-label XOR on the sum orbit ID, inserting each label separately and rejecting any repetition, even within a single list. This is an exact test for physical pair collisions.

The mask of occupied sums at a node is augmented by the candidate's mask of new sums within itself and against the prefix. When selecting one candidate, a later candidate must have disjoint new sums; all cross sums of the two are then inserted into the latter candidate's mask, checking for collisions against the occupied mask and both candidates. Identical moving projections are rejected. Candidates are explored in increasing list order, with only a remaining-cardinality cut. The marked anchors are imposed before the list is built. Positive examples are expanded into their physical points and checked by literal pair sums.

```sh
sha256sum -c SHA256SUMS
g++ -std=c++17 -O3 primes.cpp -o primes
./primes
```

Keep assertions enabled. In the [transcript](VERIFICATION.txt), the nodes start at the anchor depth and end at the target depth. Only p=13 permits a nonzero terminal count. The final COMPLETE line and zero exit are required. The input hash and return status are recorded by the runner.

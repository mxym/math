# Binary Sidon sets with an order-five symmetry and a unique fixed point

**Result (dimension 12).** Let an affine transformation of order five of the binary space have exactly one fixed point in the ambient space. Among its invariant Sidon sets the exact maximum size is **66**. More sharply, after translating the fixed point to zero, if three points of the projective support are collinear in PG(2,16), the exact maximum is **56**. The fixed point need not belong to the set. This does not cover larger fixed spaces or improve the unrestricted bound.

## Reduction to a collinear triple

A Sidon set has all its unordered pairs of distinct elements giving different sums. Translate the unique fixed point to zero. Translation preserves pair sums in characteristic two and conjugates the action to a linear one with no nonzero fixed vector. Since the order of 2 modulo 5 is 4 and the characteristic is not 5, the minimal polynomial is the irreducible fifth cyclotomic polynomial. Thus the space is a three-dimensional vector space over F₁₆; the action is multiplication by a primitive fifth root of unity. Conversely every such linear action has exactly the indicated fixed point.

Write F₁₆ = F₂[ρ] with ρ⁴ = ρ + 1, and take λ = ρ³. All primitive fifth roots generate the same subgroup. Write O(v) = {λⁱv : 0 ≤ i < 5} for v ≠ 0. The three possible orbits on each projective ray are represented by the phases 1, ρ, ρ². At most one can occur: two would give 45 pair sums in just 15 nonzero vectors. Thus a set with k support rays has size 5k or 5k+1.

The [previous arc-support theorem](https://github.com/mxym/math/blob/556fa605c4f72951ff026a9b399bb79a161c2ee7/research/theory-2026-12-12/sidon12-order5-arc-support/README.md) proves the exact maximum 66 when there is no collinear triple, with the known norm-circle construction and its center as the witness. In brief, every arc with ≥14 support rays extends to a hyperoval by Segre's theorem, and the two possible hyperoval types have exact lift maxima of 9 and 10 orbits. The previous package supplies the literature inputs and lift verifications. This note settles the complementary case without any arc or hyperoval classification in its search.

If a collinear support had size **at least 57 in actual binary points**, it would have at least twelve five-orbits, whether or not zero belongs. Keep a designated collinear triple and nine other orbits, dropping zero. This gives a Sidon subset of size 60. We will exclude exactly this target; we are not assuming a 57-point invariant subset exists.

An invertible F₁₆-linear map can send three distinct collinear rays to those of e₁, e₂, e₁+e₂, by rescaling the two independent vectors in the relation for the third. A common scalar puts the first orbit at O(e₁). Test

    O(e₁), O(ρᵃe₂), O(ρᵇ(e₁+e₂)),  a,b ∈ {0,1,2}.

Of the nine phase pairs precisely (0,0), (1,2), (2,1) pass the literal 15-point pair-sum test. The linear change fixing e₁ and interchanging e₂ and e₁+e₂ interchanges the last two. We keep both remaining types, **including (0,0)**, which would be illegal if we had imposed membership of zero. For each type a literal check of all 51 nonzero orbits in the binary 8-flat z=0 shows that none can be added as a fourth orbit there. Hence all nine further orbits are exterior.

## Exhaustion of the exterior orbits

Write coordinates as (p,z) with p ∈ F₁₆². Every orbit outside that plane has a unique representative (p,ρʲ) with j=0,1,2 and one of 256 values for p. The largest phase has size m≥3. Scaling just z can send a selected member of a largest phase to z=1 and makes that phase the leading one. A shear (p,z) ↦ (p+uz,z) then sends that member to (0,1). These transformations preserve the anchor plane pointwise and commute with the order-five action.

The verifier enumerates every leading-phase bank of size m containing (0,1), **without isomorphism pruning**. A separate run through the m=8 level gives no such bank, ruling out m≥8 by heredity. For m=3,…,7 every bank receives all allowable extensions from the 512 other candidates, using each at most once in increasing order and requiring each other phase size to be ≤m. No ordering between the two other phase counts is assumed. The only cardinality cuts are the number of candidates left and its refinement by the two remaining phase capacities.

Sums are compressed by the order-five action, not by projective ray. Within an orbit there are ten pairs accounting for two whole sum orbits. Between different orbits O(x), O(y), the five labels of x+λⁱy account for all 25 cross pairs by simultaneous scaling; repetitions count. The verifier checks the expanded multiset directly against all literal sums for all 819 internal tables and all 334,971 cross tables.

At each search node, a mask contains the occupied sum orbits. Every candidate carries a disjoint mask of its additional sums with the selection and within itself. To add a candidate q and retain a later candidate r, the additional masks must be disjoint. Insert all five q,r cross labels into the additional mask of r, rejecting a repeat or a hit on the occupied mask or the additional mask of q. This is exactly the invariant for the enlarged selection. It rejects only literal pair collisions and covers the whole search by induction. A 12-orbit node would abort the run.

| Anchor (a,b) | Leading banks m=3,4,5,6,7,8 | Completion-search nodes | Hits at 12 orbits |
|---|---|---:|---:|
| (0,0) | 5730, 55440, 97050, 11220, 0, 0 | 91,735,616 | 0 |
| (1,2) | 5595, 50700, 70950, 8370, 420, 0 | 104,116,674 | 0 |

These are 305,475 rooted banks in total. They are not equivalence-class counts. Both exhaustive runs terminated at m=8. See [the transcripts](VERIFICATION.txt).

## Attainment

Represent F₁₆ elements by four binary polynomial coefficients in order of increasing degree starting with the least significant bit. Pack (x,y,z) as x+16y+256z. The collinear optimum is zero together with the eleven orbits of the following decimal representatives:

    1, 32, 68, 256, 274, 295, 517, 583, 1068, 1169, 1194

The first three representatives are e₁, ρe₂, ρ²(e₁+e₂). The verifier tests all 1,540 actual pairs of the 56 points, including those with zero. Removing zero attains 55 if zero is forbidden. Combined with the previous arc-support theorem this proves the claimed overall optimum for the specified symmetry, not a classification of all its optimizers.

## Reproduction

Use a C++17 compiler with 64-bit unsigned long long. Keep assertions enabled.

```sh
sha256sum -c SHA256SUMS
g++ -std=c++17 -O3 verify.cpp -o verify
./verify 1
./verify 2
```

Both commands must return exit zero with their own COMPLETE line. The input hash and native return status in the transcript are recorded by the runner; the program prints the CHECK, per-m, and COMPLETE lines. The independent arc-support result is needed only for the combined 66 statement.

## Scope and references

Related background: Czerwinski and Pott, [*Sidon sets, sum-free sets and linear codes*](https://doi.org/10.3934/amc.2023054) and [*On large Sidon sets*](https://arxiv.org/abs/2411.12911). These cover general bounds and constructions. We make no priority claim for the 66-point construction or for any result in the cited arc-support package. The contribution here is the complete collinear-support search and its 56-point optimum.

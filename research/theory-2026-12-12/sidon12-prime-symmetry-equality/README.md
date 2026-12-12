# The norm circle is forced at size 65 or 66 under any prime symmetry of order at least five

**Theorem.** Let S be a binary Sidon subset of F₂¹² with at least 65 points. If the order of its affine stabilizer has a prime divisor p≥5, then, up to affine equivalence, S is precisely one of

* N = {x ∈ F₄₀₉₆ : x⁶⁵ = 1}, of size 65;
* N ∪ {0}, of size 66.

Both examples have the indicated symmetry, by multiplication in N. The statement does not classify arbitrary sets of these sizes. It does not determine whether a larger set with no such symmetry exists.

**Completion statement.** A 65-point Sidon core made up of thirteen moving five-orbits for a one-fixed-point affine order-five action has just one addable point, its center. This does not assume symmetry of any proposed additional points. In particular such a core cannot occur inside a Sidon set of size ≥67 even if the larger set has trivial stabilizer.

## Reduction to thirteen rays

A binary Sidon set has all sums of unordered pairs of distinct points different. Cauchy's group theorem supplies an affine symmetry of order p. The [prime-order table](https://github.com/mxym/math/blob/acd0e5c1317994b2c3e2aaccc2008fa11fcd8a1d/research/theory-2026-12-12/sidon12-prime-order-symmetries/README.md) leaves only p=5 or 13 at size ≥65 and proves the conclusion for 13. At p=5, the [positive-dimensional fixed cases](https://github.com/mxym/math/blob/55d1461a624c8d9fd92570548688275724401d4b/research/theory-2026-12-12/sidon12-all-affine-order5/README.md) have maxima 64 and 23. Thus only the action with one fixed point remains.

Translate that point to zero. Since the fifth cyclotomic factor is irreducible over F₂, the action is scalar multiplication by a primitive fifth root on F₁₆³. Each moving orbit has five points on one projective ray. Two orbits cannot occupy the same ray, since ten points there would require 45 nonzero pair sums among 15 available. Choose thirteen moving orbits, discarding zero if present. By the [collinear-support exclusion](https://github.com/mxym/math/blob/cce623c3c2bea7732f84c5f0b3b18d7336006950/research/theory-2026-12-12/sidon12-fixedfree-order5-exact66/README.md), a collinear triple of support rays allows at most 56 points. Hence we have a 13-arc in PG(2,16), i.e. thirteen distinct rays with no three collinear.

We now enumerate **all** projective 13-arcs and test **all** their scalar lifts. In particular, no assumption of completeness or of an order-13 symmetry of the rays enters the search.

## A self-contained arc enumeration

Use F₁₆ = F₂[ρ] with ρ⁴=ρ+1. The integer representing a field element stores its four coefficients in increasing degree from the low bit. Every ordered four points of an arc form a projective frame; there is a unique projective linear map sending that frame to

    e₁, e₂, e₃, (1,1,1).

Indeed the first three representatives form a basis and the fourth has three nonzero coordinates, which determine the relative basis scalings. Each other point, normalized as (1,x,y), has x,y nonzero, distinct and different from 1, by avoiding lines through pairs of frame points. There are 14·13=182 possibilities. Order them by the integer code 16x+y. Points chosen in increasing order are tested via nonzero determinants against every pair already chosen.

To compare a configuration with the charts from **all** its ordered frames, pick ordered basis rays i,j,k and, for every other ray v, form

    X(v) = det(i,k,v)/det(j,k,v),
    Y(v) = det(i,j,v)/det(j,k,v).

These are the second and third coordinates relative to the first by Cramer's rule in characteristic two. For a fourth frame ray s the image of each further ray v has normalized pair (X(v)/X(s), Y(v)/Y(s)). The verifier discards a configuration if any such chart has a lexicographically smaller sorted code list. This uses PGL, not an extra quotient by field automorphisms.

**Why prefix pruning is safe.** In a least chart, retain the frame and any initial segment of the sorted extras. If that prefix had a smaller chart, apply its frame change to the entire arc. Reinserting the other transformed extras can only decrease or preserve each of the first entries of the sorted transformed list. Comparison with the original prefix would make the entire chart strictly smaller, a contradiction. Thus a least chart always survives every prefix test. Conversely the list in a least chart uniquely determines the normalized set, and the canonical comparisons cover every ordered frame.

The projective counts at sizes 4 through 13 are

    1, 4, 61, 454, 2633, 6014, 4899, 1171, 587, 260.

At size 13 the verifier checks extension by any extra point, including earlier points in the order. Exactly one class has no extension; the other 259 are incomplete. This agrees with Al-Seraji and Al-Ogali, [*Classification of Arcs in Finite Projective Plane of Order Sixteen*](https://doi.org/10.23851/mjs.v29i1.184), 2018, Theorem 3.13.1. Their count is a cross-check, not an input or a claim of novelty here. The arc count alone does not answer the lift question.

## Exhausting actual orbit lifts

Each projectivity used above lifts to an invertible F₁₆-linear map, hence a binary-linear map preserving the family of possible moving orbits. On each chosen ray represented by v the three possible orbits are the five vectors

    ρ^(j+3k) v,   0 ≤ k < 5,   j ∈ {0,1,2}.

A common scalar sets j=0 on the first ray. For each of the 260 arc classes the recursion tries all three phases on every subsequent ray and rejects only a repeated **literal binary pair sum**, not a collision of projective rays. It adds the five points one by one, checking against all previous points of the partial set including the new orbit. No test involving zero is used to prune.

Exactly one normalized 65-point lift survives. Its projective chart has the nine extra codes

    35, 50, 74, 93, 127, 151, 168, 203, 236.

Its orbit representatives, packed as x+16y+256z, are

    1, 16, 1024, 546, 1602, 2244, 2625, 2466, 3953, 3876, 2209, 1458, 3058.

## Explicit identification and completion

Represent F₄₀₉₆ by the polynomial X¹²+X⁶+X⁴+X+1 (binary integer 4179). The program verifies that the powers of X exhaust the nonzero residues. Embed F₁₆ by sending ρ to the field element encoded by 1970; the polynomial relation, addition and multiplication tables are checked. Writing ι for this embedding, the binary-linear map

    (x,y,z) ↦ ι(x) + 323·ι(y) + 3722·ι(z)

uses multiplication in this larger field, with coefficients given in the same binary encoding. The verifier checks all 4,096 images for bijectivity and checks the image of the 65 literal points against the full set of solutions of x⁶⁵=1. Thus the model is identified by an actual invertible map, not by counting survivors.

Finally, mark the triple sums of the 65 points, allowing repeated arguments so that existing points are marked too. Outside the set an unmarked point is addable exactly when no repeated pair sum results. The only unmarked point is zero, and a fresh pair test on all 66 points verifies 2,145 distinct nonzero sums. This proves the completion claim and finishes the classification.

## Reproduce

```sh
sha256sum -c SHA256SUMS
g++ -std=c++17 -O3 verify.cpp -o verify
./verify
```

Keep assertions enabled. The [transcript](VERIFICATION.txt) includes the hash and exit status recorded by the runner. The terminal line must be

    COMPLETE checked_arcs=260 complete_arcs=1 normalized_Sidon_lifts=1

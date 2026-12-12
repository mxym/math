# The largest 4-general set in PG(5,4) has size 21

**Theorem.** A set of points in PG(5,4) with every four linearly independent (no four coplanar) has at most 21 points, and 21 is attainable.

This settles the dimension-five instance identified by Lu, Yang, Fu and Song in [*The climb problem for 4-general sets in PG(n,4)*, p. 4](https://arxiv.org/pdf/2610.03272#page=4). We give an exhaustive finite proof. It is not a search in a neighborhood of a particular 21-set. No external catalogue or optimization solver is required.

Two consequences:

* The maximum length of a quaternary **linear** code of redundancy six and minimum distance at least five is 21. In particular the best minimum distances at [22,16] and [23,17] are both **four**.
* In the binary space of dimension twelve, the maximum Sidon size for an affine order-three action with exactly one ambient fixed point is **63**. This last statement does not concern other order-three actions or bound arbitrary binary Sidon sets.

## 1. Translation into columns and binary triples

Write F₄={0,1,w,w²} with w²=w+1. Points are one-dimensional subspaces, represented by nonzero columns modulo nonzero scalar factors. A parity-check matrix with six rows and rank six defines a code of redundancy six. Its kernel has minimum distance at least five if and only if every collection of at most four columns is linearly independent: a word of smaller nonzero weight is precisely such a dependence. No projectivity assumption on a code is needed; distance five already excludes zero and proportional columns. Any longer example would still have 22 columns with the stated independence after deleting other columns, whether or not the remaining matrix has full rank.

A binary Sidon set means that the sums of unordered pairs of distinct points are all different. An equivalent test for the independence property is to replace each chosen ray by its three nonzero vectors and test the resulting union in the additive binary space. Indeed:

* A dependence on four different rays immediately gives four distinct vectors with zero sum. A dependence on three permits one of the three nonzero summands to be replaced by the other two vectors of its own ray, giving a zero sum of four distinct vectors as well.
* Conversely a zero sum of four distinct vectors would furnish a dependence on the rays by collecting coefficients. They cannot all vanish: each nonempty group of summands on a ray has size at most three, and sums to zero only when it has size three.

Equivalently, record each selected ray and the three further rays on the line through every pair of selected rays. These labels must all be distinct. In fact the internal pairs of one triple give its three nonzero vectors as sums, and the nine pairs between two triples give once each the nine vectors on the three further rays of their common line. Thus the labels are an exact compression of literal binary pair sums.

## 2. Positive controls

The 21-point geometric construction is due to Francesco Pavese, [*On 4-general sets in finite projective spaces*, §4.2](https://doi.org/10.1007/s10801-025-01383-w), specialized to d=3. Here is a direct check in the coordinates F₆₄² over F₄. Take the 63 vectors (x,x⁻²) with x nonzero. Since λ⁻²=λ for λ∈F₄*, these give 21 complete triples. For a pair with distinct first entries x,y the sum determines s=x+y≠0 and s²/(xy)², hence xy because squaring is bijective. The two roots of the corresponding quadratic determine the unordered pair. Thus the vectors are binary Sidon and their rays are 4-general by Section 1.

For a separately reproducible 21-point witness the verifier uses the columns of 1,X,…,X²⁰ reduced modulo

    X⁶ + w²X⁵ + X⁴ + w²X² + X + w².

This uses the constacyclic construction listed in [CodeTables for length 21 and dimension 15 over F₄](https://www.codetables.de/BKLC/BKLC.php?q=4&n=21&k=15). Encode each coordinate by two bits (w=2, w²=3), the constant coordinate first in the low bits. The packed columns are

    1 4 16 64 256 1024 3383 4082 1254 3759 402 1608 1047
    3435 3714 294 1176 3927 1650 1279 3787

The verifier checks rank six, every four-column rank, and separately all 1,953 physical pair sums of the 63 binary points. We do not claim this lower bound as new.

For lengths 22 and 23 take respectively the first 22 and first 23 of the 32 columns

    (1,a,b,a²,b²,c),    a,b ∈ F₄, c ∈ {0,1},

ordered by the integer a+4b+16c in the chosen encoding. The verifier tests rank six and the independence of every triple; the columns indexed 0,1,16,17 sum to zero. This supplies explicit distance-four examples. For the upper bounds, the proof below rules out the independence property at length 22, and deletion handles all greater lengths. The corresponding table entries for [length 22](https://www.codetables.de/BKLC/BKLC.php?q=4&n=22&k=16) and [length 23](https://www.codetables.de/BKLC/BKLC.php?q=4&n=23&k=17) are references, not inputs.

## 3. Why a five-circuit and a large section suffice

Suppose there are 22 four-independent columns. A **five-circuit** is a dependent set of five; all its proper subsets are independent. If there is no five-circuit, the kernel has distance at least six and dimension at least 16. Puncture a coordinate. The resulting 21-symbol code still has at least 4¹⁶ words and distance at least five, so the radius-two Hamming balls must be disjoint. But a ball has

    1 + 3·21 + 9·C(21,2) = 1,954 > 4⁵,

a contradiction in length 21. This does not assume rank six.

A five-circuit spans a projective three-space. After rescaling its columns it has the form e₁,e₂,e₃,e₄,e₁+e₂+e₃+e₄ there. No sixth column can lie in the span: a zero coordinate would give a dependence with three axes, and two equal coordinates would give a dependence with the all-ones vector and two axes. Four distinct nonzero entries are impossible over F₄.

The quotient by this four-dimensional vector span has dimension two. Its five projective points give exactly five hyperplanes through the span, partitioning the 17 remaining points. Consequently some actual hyperplane contains at least

    5 + ceil(17/5) = 9

of the chosen points. We consider its entire intersection H, not a subset presumed maximal or a completed section. The proof covers every possible size m=|H|≥9.

## 4. Exact section atlas

Make the hyperplane the first five coordinates, the circuit the first four coordinate axes and their sum, and one point outside the circuit in H the fifth axis. This choice is an invertible change of basis. Every further point of H has unique representative (v,1) in those five coordinates, with v∈F₄⁴. In packed indices the marked start is therefore

    1, 4, 16, 64, 85, 256,

and additions come in increasing order from 257 through 511. At each step the verifier inserts the newly chosen point and the three further labels on each new secant, rejecting repetitions. All branches are extended even after reaching size nine, and reaching size twelve fails the proof.

| Section size m | Marked sections | Representatives used | Outside points required |
|---:|---:|---:|---:|
| 9 | 39,720 | 4 | 13 |
| 10 | 42,660 | 4 | 12 |
| 11 | 2,160 | 1 | 11 |
| 12 | 0 | 0 | – |

For reproducibility the nine representatives appear as CHART lines in the [transcript](VERIFICATION.txt). Here is why the reduction is valid.

Whenever a marked section has not yet been covered, keep it as a seed. In that seed consider every dependent five-subset and each choice of a sixth point outside it. For the first four vectors of the circuit, the coefficients expressing the fifth are all nonzero. Rescale the four vectors by these coefficients and append the sixth as a basis vector. Explicit enumeration of the 1,024 basis combinations constructs and checks the inverse map. The verifier then maps the circuit to the standard circuit in all 120 orders, lets the sixth basis vector have each nonzero scale on the fifth axis and optionally applies field conjugation. Each is an invertible semilinear map; each extends to the six-dimensional space by the same field automorphism on the last coordinate. Store the normalized images of the entire seed, not just invariants. Suppression from the extension search requires an actual image match. The direct marked-section traversal continues independently of this reduction. Completeness of the computed automorphism groups is not needed.

## 5. Outside points and the pair pivot

Normalize every outside point as (x,1), x∈F₄⁵. The hyperplane is the set of points with last coordinate zero. A shear x ↦ x+t in the affine chart fixes that hyperplane pointwise. A common nonzero scalar on the first five coordinates fixes its projective points as well.

For each representative let D be the occupied labels in the hyperplane: H and its secants, with

    |D| = m + 3·C(m,2).

For two outside points x,y the projective direction of x+y must avoid D. The verifier partitions the remaining directions by the explicit semilinear maps from the previous step taking the representative to itself. Their actions are checked for nonsingularity and compatibility with the field action on all 1,024 vectors. The program checks disjoint covering of the allowed directions, preservation of class indices under every map used, and a map from each direction to the first of its class. Classes are ordered by decreasing size, breaking ties by their sorted ray IDs; any fixed order would do.

In a prospective solution choose a pair whose direction has the least class index among **all** outside pairs. Map the direction to the representative of its class, translate the first point to zero, and scale the second to the chosen representative vector. This puts the pair at 0,t. All other pair directions still have class index at least the index of t. Testing one such pair per class with this lower cut is therefore exhaustive. Both the pair with zero and every subsequent pair are checked against the cut.

## 6. Exact exterior extension

The first 341 labels correspond to rays of the five-dimensional hyperplane; the last 1,024 are the affine points, with label 341+x for the packed vector x. For a proposed x insert its own label and, for each h in H, the three labels of x+λh for λ∈F₄*. For an outside pair x,y, set δ=x+y. Its three extra labels are precisely

    the direction of δ,     341 + pack(x+wδ),     341 + pack(y+wδ).

Here addition inside vectors is bitwise XOR, whereas the 341 label offset uses integer addition. These are all other points of the projective line, by taking the affine parameters w and w² and the point at infinity.

The search keeps a mask of occupied labels. Each available candidate carries the mask of additional labels it would bring to the current set. After choosing q, a later candidate r remains possible only when the two extra masks are disjoint. Insert their three cross labels into r's mask, checking against the occupied labels, q's mask, and all entries already in r's mask. This is precisely the mask invariant for the new selection. Therefore every rejection other than the justified direction cut and insufficient remaining cardinality is an actual collision. Increasing list order covers every subset of the required size.

The exhaustive runs of the nine charts reach no target. This excludes 22 points. Together with Section 2 this proves the theorem and the exact coding consequences.

## 7. Binary order-three symmetry

An affine order-three map fixes x+Tx+T²x for every x; translate a fixed point to zero. When that fixed point is unique in the ambient space, the only constituent is X²+X+1, and the action becomes scalar multiplication by w on F₄⁶. A nonzero orbit is a complete triple on one ray. The fixed point cannot be adjoined to even one such orbit: two of the triple sum to its third, which is also the sum of that third with zero. Thus a nontrivial invariant Sidon set is a union of triples without zero. Section 1 proves the equivalence in both directions. The exact maximum is consequently 3·21=63, and Section 2 supplies an attaining set.

## 8. Reproduction

Use a C++17 compiler with 64-bit unsigned integers, without disabling assertions.

```sh
sha256sum -c SHA256SUMS
g++ -O3 -std=c++17 verify.cpp -o verify
./verify
```

Optional: a single integer argument 0 through 8 runs one specified extension chart after rebuilding the common atlas. The full run must show nine DONE lines with zero final entries, then

    COMPLETE charts=9 length=22 hits=0

The archived transcript includes the source hash and return status from the runner. The runner calls the same entry point with selector −1, equivalent to the full no-argument invocation.

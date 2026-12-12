# Odd parts at positive polar rank eight: a zero scalar or a line of flat labels is necessary

Author: Zhang, Yongxian.

**Theorem.** Let S be a Sidon set of 76 points in V=F₂¹², meeting each affine hyperplane in at most 45 points, with g=∑S≠0. Write H=g⊥, k(v)=#{s∈S:v·s=1}, W=76−2k and q=k/2 modulo two on H. Assume polar rank eight, mean sign +1/16 for q, and **odd** sizes of the eight parts indexed by the polar radical R. With the quadratic labels defined in §1, one of the following is necessary:

1. Some nonzero label vanishes on Ω.
2. Three distinct flat labels sum to zero in R.

Thus this excludes the case **without a zero scalar and without a line of flat labels**. No exclusion of either remaining branch is asserted. The even-part cases of ranks one and two, polar rank ten, and a general reduction of the upper bound 76 are not addressed.

The last step is a small spectral equality certificate. The first-stage inverse leaves 384 chart rows, not Sidon examples. In each of the eight center choices on each row, a particular nine-term projected list must simultaneously saturate eighteen character inequalities. Its permitted columns then form only eighteen groups on a 72-point support. All choices of columns, including multiplicities up to the point where they are excluded, are tested.

## Reproduction

Run in the unpacked directory:

    sha256sum -c SHA256SUMS
    python3 -BS check.py
    mkdir replay && cd replay
    g++ -O3 -std=c++17 -DWRITE_CASES ../search.cpp -o search
    ./search > search.log
    cmp witnesses.txt ../witnesses.txt
    g++ -O3 -std=c++17 ../screen.cpp -o screen
    ./screen > screen.log
    cmp coverage.tsv ../coverage.tsv
    cmp search.log ../search.log
    cmp screen.log ../screen.log

Use assertions. The two C++ programs require no solver. The Python check independently reconstructs every normalization and offset-to-test assignment, checks the local coefficient ranges, and verifies all 72-point equality supports and character-group sizes from the intermediate rows. The actual multiset and lift enumeration is in screen.cpp. The supplied log and exit files record normal completion.

## 1. Odd lists and the two alternatives

Write H=X⊕R, with dim X=8 and dim R=3. Then q(y,u)=Q(y) since the nonzero bias implies q vanishes on R. Let B be the polar matrix of Q, and Ω={y:Q(y)=1} of size 120. Let h=⌊k/4⌋ modulo two; on Ω×R it is the indicator of W=0, since the possible values there are 0,±8. Away from the principal frequency on Q=0 the magnitudes are 4 and 12.

For any a∈R the change in k under translation by a is N−2b, with N=k(a) a multiple of four and b the number of selected ones on that section. The change is divisible by four, hence b is even. Consequently Dₐh=N/4+binom(b,2) modulo two is quadratic. All monomials involving u in h have degree at most three. The u₁u₂u₃ coefficient is one: at y∈Ω, the number of nonzero W in the fiber has the parity of each part size, by inverting W on R and using the magnitudes eight. Thus the number of zeros too is odd. The three quadratic coefficients in u are affine in y, so there is a unique affine selector r such that

    h(y,u) = 1_{u=r(y)} + L(y)·(u+r(y)) + c(y)                    (1)

over F₂, where L has quadratic components. Indeed the coefficient of uⱼuₖ in the point indicator is 1+rᵢ(y) for the remaining coordinate i. This representation is valid on all of X×R.

A label is a nonzero a∈R and its scalar is pₐ=a·L on Ω. Call the label **flat** if its scalar is the restriction of the indicator of an affine flat of codimension two in X. A zero scalar means zero everywhere on Ω. These definitions do not prescribe which quadratic lift is used. In fact every quadratic vanishing on Ω is 0 or 1+Q as a whole function. For such a quadratic P, the sum of sign biases β(P)+β(P+1+Q) must be 15/16, where β(P) is the mean of (−1)^P on X. If neither is constant, the sum is at most 5/8: their polar ranks sum to at least eight, and rank i gives bias 0 or ±2^(−i/2). This proves the claim. Hence the only lifts are p and p+1+Q, and flatness is equivalent to one of them having bias +1/2. Such a function is the indicator of an affine codimension-two flat by passage to its two-dimensional polar quotient. These definitions are independent of translations of S (on H such a translation changes h only by a multiple of 1+q), and changing the complement of R merely shifts u by a linear function of y in (1).

Assume neither alternative of the theorem. Let f=1_{L≠0} on Ω, M=∑f. The minimum possible fiber weight of h is one when f=0 and three when f=1. Let T be the set of positions where the larger weight is chosen, i.e. seven or five respectively. Define t(y)=1 on T∩supp f, 3 on T∖supp f, and 0 elsewhere. Then, with Z_y the zero count in the fiber and Z=∑Z_y,

    Z_y=1+2f(y)+2t(y),    Z=120+2M+2∑t,    1_{h(y,r(y))=0}=f(y)+1_T(y) mod 2 on Ω.

Let U(y)=(1,y)(1,y)ᵀ in augmented column notation and J=diag(0,B⁻¹). The [affine selector identity, §1](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/README.md) applies to every affine selector, with no parity assumption in its proof: the selected Walsh transform is that of a signed integral list. It gives Gram J for the selected zeros. The same holds for their complement in Ω, since the augmented moments of Ω vanish in F₂ by degree. Thus

    ∑_{y∈T} U(y) = J + ∑_{f(y)=1} U(y) =: K.                       (2)

## 2. Budgets and affine chart coverage

Project unordered sums of two distinct elements of S to H*. At the label (Bx,0) write m(x) for their count; it is at most two by Sidon. Set e=m(0)≤1. Let D be the sum of 2−m(x) over nonzero x with Q(x)=0. Let j count the seven nonprincipal radical frequencies having magnitude twelve. We use the energy calculation of [the constant-sum proof, §3](https://github.com/mxym/math/blob/4fab4e5cc987adf46ee0cef304775aa3f4e96316/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-constant-sum-excluded/README.md), before its even-fiber specialization:

    ∑m=330+8j,    Z=240−4D−28e−16j.

For clarity, inversion of W² on R gives the first identity. Averaging (1−(−1)^q)(64−W²) on H gives Z=2∑m(x)(−1)^Q(x)−180−32e, since the normalized inverse of (−1)^q is (−1)^Q(x)/16 at (Bx,0) and zero elsewhere. The positive nonzero mass is 270−D, proving the second identity. In particular

    rank K ≤ |T| ≤ ∑t = 60−M−2D−14e−8j.                             (3)

In the case e=0 used below, D is even. Here are details. Split the projection of S into eight lists Cᵢ, i∈R*, writing a point's projected coordinates as (Bx,i) and its entry in Cᵢ as x. The eight list sums dᵢ in these coordinates form an affine function of i: each component is orthogonal to the constant and the three linear functions of i by the total projected sum and the zero cross block of the polar matrix on R. The four-dimensional space of affine functions on three bits is self-dual. Translating each list by dᵢ makes every sum zero because lengths are odd. This operation comes from a single translation and a shear on the projected space, preserving all within-list differences, hence m. The shear just shifts u by a linear form with values in R, and the translation does not change q on H. In these new coordinates the sum of xxᵀ over all entries of the lists is B⁻¹, by the polar formula for q. Thus ∑Q(x) over these entries is zero in F₂: linear terms vanish, and the quadratic part contracts to four modulo two (take a symplectic basis). In each list the sum of Q(x+x′) over unordered pairs equals the sum of Q(x) on the list, by odd length and zero list sum. Hence ∑m(x)Q(x)=0 modulo two. With e=0 and ∑m even, D is even.

### The flat labels

The seven scalar weights wₐ on Ω sum to 4M. For the two lifts p,p+1+Q of any scalar,

    wₐ=60−64(β(p)+β(p+1+Q)).

A nonzero scalar has weight at least 24. A flat has weight at most 40; a nonflat has weight at least 36. All weights are multiples of four. A nonflat of weight 36 has lifts of ranks four and six with positive biases 1/4 and 1/8 respectively. Indeed the ranks sum to at least eight. If the sum is exactly eight and both biases are nonzero, the two quotients are independent by their complementary radicals and the biases multiply to β(1+Q)=−1/16. The remaining possibilities follow from the quadratic sign formula, exactly as in §1 of the constant-sum proof, except that either orientation of a flat is now allowed.

There must be a flat since 7·36>240. The flat labels form a sum-free set in the seven nonzero labels by hypothesis, so there are at most four (translate by one member). Four would sum to zero: their translate by a member would be the complement, closed under addition since sums of flat labels are in the complement. The four affine flat indicators then sum as functions either to zero or to 1+Q. The latter is impossible: reaching rank eight would force eight independent normals and hence the product bias (+1/2)⁴ rather than −1/16. In the former case any two flat indicators have intersection at most 16. Identical indicators would give a zero scalar at the sum label. An intersection of size 32 would give an indicator difference of weight 64 on X, itself a quadratic of bias +1/2, hence a third flat on their line. These are the only larger affine intersection sizes. The six intersections therefore total at most 96, but even multiplicity would require at least 4·64/2=128. Thus the number k of flat labels is 1, 2 or 3, and they are linearly independent. In particular

    54 ≤ M ≤ 60,     e=j=0.

### Enumeration of the three scalar supports

Use exactly the trace coverage of [§§2 and 4 of the constant-sum proof](https://github.com/mxym/math/blob/4fab4e5cc987adf46ee0cef304775aa3f4e96316/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-constant-sum-excluded/README.md). Only the following inputs matter: the number k and independence of the flat labels, their weight bounds, the nonflat weight gaps and the rank-four lift at a nonflat 36. No choice between p and p+1+Q is used on Ω. The three component traces are retained individually.

* k=3: take three flats ordered by nondecreasing weight. All pair sums and their total must have weight at least 36.
* k=2: choose two ordered flats and one outside label of weight 36. Indeed the union size n of the flat traces satisfies 2n≥24+24+36=84. The four outside weights total at most 240−2n≤156, so at least one is 36, all are at most 48 and n≤48. Use the rank-four lift for the chosen outside label.
* k=1: M=60, the flat has weight 24, all six other labels have weight 36. Take two independent nonflat labels modulo the flat label, using their rank-four lifts. Their traces meet each other in 18 points, the flat trace in 12 each, and their joint intersection with the flat has size six, by inclusion-exclusion.

For reference the enumeration works on the chart Q₀(x)=x₀x₁+x₂x₃+x₄x₅+x₆x₇. Every symplectic change of basis admits an affine correction preserving Q₀. The routine rec extends an ordered tuple of normals by all its span elements and one outside representative per vector of polar products, with all phases tried. The pointwise stabilizer is transitive on the corresponding outside choices by extension of an isometry of symplectic subspaces, and the affine correction fixes phases at fixed normals. For a first rank-four lift of weight 36 its four-dimensional sign expansion, combined with Q₀, has bias −1/2 and a zero plane. This gives the two anchor choices of plane type in §4.1 of that proof. The second lift at k=1 is **not** independently normalized: all 200,787 four-spaces in reduced row echelon form and all 35 coefficient planes are used as in §4.2 there. The affine Gram test (2) is invariant under this change of chart by augmented congruence, which also fixes J.

## 3. Corrections and the physical inverse

The first-stage counts in search.log are:

| k | After the support conditions | After rank K≤60−M | Cost- and Gram-compatible T | Origins tested | Surviving rows |
|---|---:|---:|---:|---:|---:|
|1|155,724|384|384|52,224|384|
|2|365,013|0|0|0|0|
|3|32,595|414|378|51,408|0|

The only cases passing the rank test have (M,rank K)=(60,0),(54,4),(55,3), a checked property. Therefore **D=0** by (3) and the evenness of D. For M=60 no correction is possible. In the other two cases the columns (1,y), y∈T, have Gram K in the sense that the column matrix C satisfies CCᵀ=K. Their span contains im K and has dimension at most (|T|+rank K)/2 by the rank inequality for a product. It thus extends im K by at most one dimension. The routine inscore tries that span itself and each single coset extension in nine-space, requiring a point outside im K in the extension case. Within the candidate span it tries all subsets of Ω of total cost exactly 60−M, costing one on f and three off f. This keeps all and only the T satisfying (2) and that cost.

Write A(x,y)=(−1)^B(x,y) on Ω×Ω, and m₋ for the restriction of m to Ω. In true linear coordinates, the sum of a character on Ω is 128δ₀(x)−8(−1)^Q(x), whence A has row sums eight and A²=128I−8A. As D=e=0, m is two on Q=0 except for m(0)=0. For y∈Ω the average of W(y,u)² over u equals both 64−8Z_y and 76+2∑ₓm(x)(−1)^B(x,y). The known Q=0 contribution to the latter character sum is −18. Thus A m₋=12−4Z_y=8−8(f+t), giving the test

    16m₋ = 16 − (A+8I)(f+t) ∈ {0,16,32} pointwise.               (4)

The mask in each input to inv is in affine chart order. The unknown origin o runs over all 136 points with Q₀(o)=0. A chart point v has true linear coordinate x=v+o, and Q(x)=Q₀(x+o); in particular **Q(x) need not equal Q₀(x)**. The physical label is (Bx,0). The kernel in (4) on two chart points i,v is (−1)^B(i+o,v+o). The ordinary Walsh transform of the chart vector at the paired-bit swap of i+o, multiplied by (−1)^B(i,o), gives the required sum. The independent screen uses direct characters in true linear coordinates.

The file witnesses.txt records every surviving occurrence in order, with columns k, M, o, three component traces of L, and the indicator of T. Every bit string uses the 120 chart points Q₀=1 in increasing bit-mask order. In particular, no assertion about orbit counts is needed.

## 4. Simultaneous centering and the nine-term list

Return to the simultaneous centering of §2, so dᵢ=0 for every odd-length list. Throughout this step the lists retain their original multiplicities. In fact m(0)=e=0 forbids any duplicate within an individual list, but the projected counts on coarser groups below may still have multiplicities.

Use the pairing B and denote the Walsh sum on the list of length nᵢ by

    Vᵢ(y)=∑_{x∈Cᵢ}(−1)^B(x,y) = (1/8)∑_{u∈R}(−1)^(i·u) W(y,u).

Then Vᵢ(y)≡nᵢ modulo four at every y by dᵢ=0. On Ω, W/8 is zero or ±1. Hence

    (nᵢ−n₀)/2 ≡ (Vᵢ(y)−V₀(y))/2 ≡ i·r(y) mod 2.

Indeed the XOR of the nonzero-W labels equals that of the zeros, which is r(y) by (1); the affine part there contributes zero XOR. Therefore r(y) is constant on Ω and, being affine, on all X. Write r for that common value. This use of a single simultaneous shear does not change L on Ω.

A translation on the part labels changes h by (1+Q)(v·u) for some v∈R*, and thus changes L by (1+Q)v. It keeps the XORs of all lists zero, merely permuting them, and permits **L(0)=0**. The three traces of L on Ω then have unique quadratic extensions with that normalization by §1. This is what decode solves for after changing to true linear coordinates. Neither the origin in X nor the centered lists are subsequently changed.

As h(0,0)=0 and j=0, the seven nonprincipal W(0,u) are

    4 (2·[1_{u=r}+1_{r=0} modulo two]−1).

Indeed for Q=0 and |W|=4 the positive sign corresponds to h=1. Invert these seven values together with 76. For r=0 the sizes are 13 at i=0 and nine otherwise. For r≠0 the sizes are seven at i=0 and 10−(−1)^(i·r+1) otherwise. In either case a **nonzero** index i has length nine exactly when

    i·r = [r≠0] over F₂.                                         (5)

For y≠0 with Q(y)=0 let j_y count the magnitudes twelve among W(y,u). Averaging the squares along R gives

    16j_y=60+2∑ₓm(x)(−1)^B(x,y).                                  (6)

In particular j_y is determined by the intermediate row alone. For such y let H_y⊆R be the j_y high positions. Since h=1 corresponds to W=4 or −12, equation (1) gives, up to a single overall sign,

    Vᵢ(y) = ±(1/2)∑ᵤ (−1)^((i+L(y))·u) (1−2·1_{u=r}) (1−4·1_{u∈H_y}).

With nᵢ=9 the sign is restricted by Vᵢ≡1 modulo four. The following are necessary for **any** r satisfying (5):

| j_y | Condition | Permitted Vᵢ(y) |
|---:|---|---|
|5|L(y)=i|−7, −3|
|6|L(y)=i|5, 9|
|6|L(y)≠i|−7, −3, 1|

For L=i the unsigned expression before the overall sign is 3−2j_y+4·1_{r∈H_y}. For L≠i and j_y=6, use the two places outside H_y: the expression is three times a sign plus twice a sum of two signs. The table also has a direct independent check in check.py.

## 5. An exact equality, with all offsets covered

For an index satisfying (5) put

    Sᵢ={y≠0: Q(y)=0, j_y=5, L(y)=i},      Aᵢ(x)=∑_{y∈Sᵢ}(−1)^B(x,y).

The screen uses an index only when |Sᵢ|=18. For each index used it checks min Aᵢ=−6 with 72 minimizers. Now

    −54 = 9·(−6) ≤ ∑_{x∈Cᵢ} Aᵢ(x) = ∑_{y∈Sᵢ} Vᵢ(y) ≤ 18·(−3) = −54.

The sums are on the **same centered list**, and every repeated entry would be counted. Hence every column comes from those 72 minimizers, and all eighteen values Vᵢ(y) are −3. In particular each y sees precisely three +1 columns.

The 72 points give eighteen distinct binary column patterns ([B(x,y)=0]) indexed by y∈Sᵢ, with four points per pattern. The screen enumerates **multisets** of nine patterns summing to three in every coordinate. It splits sorted index sequences after the fourth position and matches complementary sums; one base-16 digit per coordinate suffices because no sum can exceed nine. The 18 digits fit in an unsigned 128-bit word, and a negative complementary key wraps to a value larger than any possible first sum, never to a valid one. All 56 matching multisets per index are then lifted by choosing actual points in each group. Within each equal-pattern block choose increasing physical points, valid because duplicates are forbidden by e=0. Every newly formed pair difference z must respect the joint capacity m(z). The ninth point must be the XOR of the first eight, since the list sum is zero. These checks leave 1,344 lists per index. The two j_y=6 rows of the table exclude **every one**.

The 3,072 assignments in coverage.tsv use the 1-based row of witnesses.txt and r=0,…,7. The algorithm tries i=1,…,7 in order, skipping indices with no still-uncovered eligible offsets or with |Sᵢ|≠18. Each test index is shared only among eligible offsets of the **same row and same i**. Such a group has identical physical capacities m, the same uniquely normalized L and the same j_y, the same list size nine, the same zero-XOR requirement, and the identical coefficient table above. No dependence on r is left in any of these tests. The program asserts coverage of all eight offsets separately per row. The independent script derives every list length from the radical Walsh values and compares the assignments row by row.

| First-stage rows | Offset assignments | Distinct tests executed | Pattern multisets | Capacity- and XOR-compatible lifts | Surviving lists |
|---:|---:|---:|---:|---:|---:|
|384|3,072|1,152|64,512|1,548,288|0|

The last three totals count each test once, not once per offset and not up to geometric equivalence. This finishes only the stated conditional exclusion.


See the [independent replay](INDEPENDENT-REPLAY.txt) and [reproduction archive](sidon12-size76-rank-eight-odd-flat-line-or-zero-20261212.zip), SHA-256 `1b5b5c6a59d6a1a2947af7bec208cee6b284f363ed00938aa5cc6f1270b82ffe`.

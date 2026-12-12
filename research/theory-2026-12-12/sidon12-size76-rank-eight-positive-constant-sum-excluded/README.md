# Positive-bias rank eight: the fiber-sum map cannot be constant for even parts

Author: Zhang, Yongxian.

**Theorem.** Let S be a Sidon set of size 76 in V=F₂¹², meeting every affine hyperplane in at most 45 points. Suppose g=∑S≠0. On H=g⊥ let k(v) count the ones on S, W(v)=76−2k(v), and q(v)=k(v)/2 modulo two. Suppose q has polar rank eight and mean sign +1/16. Write H=X × R with R the three-dimensional polar radical. Assume all eight parts of S labelled by their values on R have even sizes.

Then the affine extension of

    ℓ(y)=∑_{u∈R: W(y,u)=0} u,      q(y,0)=1,

is nonconstant. In conjunction with the [surjective and missing-zero exclusions](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/README.md), its image is therefore a linear subspace of dimension one or two. Neither case, odd part sizes nor polar rank ten is excluded here. No general upper bound change is asserted.

## Reproduction

    sha256sum -c SHA256SUMS
    g++ -O3 -std=c++17 search.cpp -o search
    ./search
    python3 -BS check.py cases.txt

Compile with `-DWRITE_CASES` to regenerate the intermediate file in a **fresh** directory. Its lines are: the branch number k, the support size M and 120 bits of the support in increasing chart-coordinate order on Q=1. The supplied `cases.txt` contains all occurrences, not just distinct bit strings. Assertions must be enabled. The C++ search uses exact integer operations. The Python cross-check starts with these supports and independently replays the origin tests and the complete six-deficit enumeration in chart coordinates, without using the C++ transform.

## 1. A cover by three quadratic functions

Write q(y,u)=Q(y), nonsingular on X, since q vanishes on R by the nonzero mean sign. Put Ω={Q=1}, |Ω|=120. Use h=⌊k/4⌋ modulo two with the single translation of [the derivative lemma, Section 1](https://github.com/mxym/math/blob/7aae22b26ec13745da3603406c295d2aeafb5b6f/research/theory-2026-12-12/sidon12-size76-rank-eight-zero-bias-excluded/README.md). Only the single-direction hypotheses there are used: for each nonzero a in R we have q(a)=0 and the calibrated a·x=1 section has sum zero, with complement sum g. The translation preserves the parity of the part sizes and the zero labels of W.

If ℓ is constant it is identically zero by [the necessary-zero argument](https://github.com/mxym/math/blob/884a0938ecac809b6d3c787e07be918a11b6b964/research/theory-2026-12-12/sidon12-size76-rank-eight-positive-even-parts/necessary-zero.md). By that same argument h is the indicator of W=0 on Ω×R; its cubic coefficient in u vanishes, the quadratic coefficients are the components of ℓ, and its u-linear coefficients are quadratic in y. Thus

    h(y,u)=G(y)·u+c(y).

Put p_a=a·G for a∈R. For a≠0 the derivative lemma applied to D_a h=p_a gives, for β(p)=mean (−1)^p,

    p_a ≠ 0,    p_a ≠ 1+Q  as functions,     β(p_a) ≠ 1/2.       (1)

Write f for the indicator of G≠0 on Ω, M for its support size, and b for the indicator on Ω of weight-eight fibers of h, with size b₀. The fiber weights are Z_y=4f(y)+8b(y), with the supports disjoint. Each nonzero G has four nonzero scalar evaluations. Thus, writing w_a for the weight of p_a on Ω, we have

    ∑_{a≠0} w_a=4M,            Z=∑_{Ω} Z_y=4M+8b₀ ≤ 240.

The final bound is recalled more precisely in Section 3.

### Flats versus the other labels

For any of the seven nonzero labels write p=p_a and F_a=p_a+1+Q. Then

    w_a=60−64(β(p_a)+β(F_a)).                                    (2)

Call a label **flat** if β(F_a)=1/2. In this case F_a is the indicator of an affine flat of codimension two in X: the polar rank is two and nonzero bias makes the quadratic constant on radical cosets. The indicator F_a agrees with p_a on Ω.

Here are all the weight implications needed:

* Every w_a is at least 24. A flat has w_a≤40.
* A nonflat has w_a≥36, and if w_a>36 then w_a≥40.
* For a **nonflat** of weight 36, the two quadratics p_a,F_a have ranks four and six, with biases +1/4 and +1/8 in the corresponding order of ranks.

Indeed at rank i the bias belongs to {0,±2^(−i/2)}. The ranks i,j sum to at least eight. At equality if both biases are nonzero they must multiply to β(1+Q)=−1/16, since the radical quotient maps onto the product of the two individual quotients and both functions descend to their respective quotients. Concretely the two radicals have zero intersection by nonsingularity of Q, giving this product decomposition by dimension. Apply (1); if a positive 1/2 occurs it must be that of F_a. These facts in (2) give the statements directly, also checked in `check.py`. The weight is a multiple of four. We do not identify flat labels merely by a strict weight threshold.

Let k be the number of flat labels (here k is not the evaluation-weight function). If k=0 then ∑w_a≥7·36>240. Three flat labels cannot sum to zero since their indicators would sum to 1+Q, of polar rank eight rather than at most six. Thus the flat labels are sum-free, of size at most four by translation by any one of them.

If there are four, translating them by one of their elements gives their complement, a subgroup: a sum of two elements of the translate is a sum of two flat labels and hence belongs to the complement. The four labels therefore sum to zero. The four indicators would have even total multiplicity pointwise on X. But no two of the flats can intersect in more than 16 points. Equality of the flats would make the corresponding difference p_{a+a′} identically zero. An intersection of size 32 would make that difference an indicator of weight 64 on X, with bias +1/2 in violation of (1). This accounts for all larger affine intersection sizes. So the six pairwise intersections total at most 96, whereas even multiplicity v implies binom(v,2)≥v/2 and would require at least 4·64/2=128. Hence

    k∈{1,2,3},        54≤M≤60,          0≤60−M≤6.              (3)

The lower bound uses 4M≥3·24+4·36. In particular all flat labels in any one branch are linearly independent.

## 2. Reduction of the three branches

On Ω the support of f is the union of the supports of any three scalar functions p_a corresponding to a basis of labels. Each may be replaced by F_a, which is equal there.

* **k=3.** Choose the three flat labels as basis, ordering by nondecreasing weight. All pair sums and the triple sum are nonflat and have weight at least 36.
* **k=2.** Use the two flat labels, of weights w₁≤w₂, and one label outside their span. Write n for the size of the union of their traces on Ω. Then 2n=w₁+w₂+w₁₂≥84. The four weights outside the span sum to 4M−2n≤156. As they are all nonflat at least one is 36, and none exceeds 48. Also n≤48 since the four add to at least 144. Pick a label of weight 36 outside the span, and take the rank-four member P of its two functions.
* **k=1.** Necessarily M=60, the flat weight is 24, and all six other weights are 36, by equality in 4M≥24+6·36. Choose a basis of the flat label and two other labels. Use the rank-four choices P,P′ for the latter. Denote the flat trace by T. Then on Ω,

      |P∩T|=|P′∩T|=12,       |P∩P′|=18,       |P∩P′∩T|=6.

  The first three values follow from pair sums of weight 36; the last follows from the union of size 60.

The three cases are mutually exclusive for a genuine candidate by the definition of k. The finite tests can safely enlarge each case by checking only these necessary conditions, so the enumeration counts need not be disjoint as abstract supports.

## 3. The physical inverse with positive-site deficits

For the moment use **linear coordinates**, so Q(0)=0 and B denotes its nonsingular polar matrix. Let m count unordered sums of distinct points projected to H*. Each count is at most two by Sidon. Index the labels annihilating R by (Bx,0), x∈X; write m_X(x) for the corresponding counts and e=m_X(0)≤1. The sign of the inverse transform of (−1)^q on this support is (−1)^Q(x), by completing the square and using positive bias.

Define j as the number of nonzero radical frequencies with |W|=12. There are seven nonprincipal radical magnitudes, all 4 or 12. On the **nonzero** x with Q(x)=0 put d(x)=2−m_X(x), and put d=0 elsewhere. Write D=∑d. Then

    ∑ m_X = 330+8j,           Z=240−4D−28e−16j.

For clarity, inverting W² on R gives the first quantity as ((76²+7·16+128j)/8−76)/2. The normalized inverse of W² on H is 76δ₀+2m; the inverse of (−1)^q equals (−1)^Q(x)/16 at the labels indexed by x and vanishes elsewhere. Thus averaging (1−(−1)^q)(64−W²), which equals 128 on zeros and zero elsewhere on H, gives

    Z=2∑_x m_X(x)(−1)^Q(x)−180−32e.

There are 135 nonzero x with Q(x)=0, of total mass 270−D. Substitution gives the second identity. By (3), e=0 and

    D+4j+2b₀=60−M=:D₀≤6.                                       (4)

Index A by Ω on **both** sides, A_{x,y}=(−1)^B(x,y), and m₋(x)=m_X(x) on Ω. For any function u on X write û(x)=∑_y(−1)^B(x,y)u(y). We extend f and b by zero off Ω. The basic sum is

    ∑_{y∈Ω}(−1)^B(x,y)=128δ₀(x)−8(−1)^Q(x).

Consequently A has row sums eight and A²=128I−8A, the latter by putting x+x′ into the basic sum. If Q(v)=0, the character (−1)^B(v,y) restricted to Ω is an eigenvector of A with eigenvalue +8: for x∈Ω the basic sum at x+v is 8(−1)^B(x,v). In particular A d̂=8 d̂ on Ω.

For x∈Ω, averaging W(x,u)² over u gives 76+2 m̂_X(x)=64−8Z_x. The complementary labels at Q=0 contribute 2(−8−1)−d̂(x) to m̂_X(x), since zero has no pairs. It follows that

    A m₋ = 12−4Z_x+d̂(x).

Applying (A+8I)/128, using Z_x=4f(x)+8b(x) and the character eigenvalue above, gives the pointwise condition

    8m₋(x) = 12 − (Af)(x) −8 f(x) + ŝ(x) −16 b(x) ∈ {0,8,16},
    s=d−2b.                                                       (5)

Here ŝ is the transform on all 256 points, evaluated at x∈Ω. In particular |ŝ|≤D₀. Write V₀(x)=12−(Af)(x)−8f(x). We must have

* V₀(x)≥−D₀ and V₀(x)≤32+D₀;
* V₀(x)>16+D₀ forces b(x)=1, so also f(x)=0;
* there are at most D₀/2 forced locations.

These are the *intervals* test, not a substitute for the full pointwise check (5).

### 3.1. The modulo-eight rank budget

Let U(y)=(1,y)(1,y)ᵀ denote the augmented outer product, with (1,y) written as a column. Work with integer values in the next two displays. By (5), for every x∈Ω,

    0 ≡ 12+ŝ(x)−(Af)(x)
      = 72−2M−4j−4b₀+2L(x)      (mod 8),
    L(x)=∑_y (f(y)−s(y)) [B(x,y)=1].

Indeed ∑s=D−2b₀=60−M−4j−4b₀. Reducing modulo four gives L(x)≡M modulo two on Ω. But L modulo two is linear, and no nonconstant affine form vanishes on Ω by the character sum above. Hence **M is even**, and L is even on all of X. In particular the binary sums of the f and d lists agree.

Thus p(x)=L(x)/2 modulo two is defined everywhere. It is quadratic, since

    L(x+x′)−L(x)−L(x′)=−2∑_y(f(y)−s(y))B(x,y)B(x′,y),

where on the right the values are lifted as zero or one. This gives a bilinear polarization for p, with p(0)=0. Dividing the modulo-eight congruence by four now gives p=ε on Ω, where ε=M/2+j+b₀ modulo two.

In fact p=εQ on the entire space. To see this, a quadratic r vanishing on Ω has β(r)−β(r+Q)=15/16. If neither exponent were constant their absolute biases would sum to at most 5/8 by the rank sum at least eight. Thus r is either zero or 1+Q. Apply this to r=p+εQ, which vanishes at zero too. Equating the polar forms and using the even lengths of f and d as well as their equal point sums gives over F₂

    ∑_y d(y) U(y) = ∑_y f(y) U(y) + ε J₊ =: K,
    J₊ = diag(0,B⁻¹),          rank K ≤ D₀−4j−2b₀.              (6)

For the lower right block, conjugating the sum of yyᵀ by B gives the polar matrix of p, namely εB; this accounts for the inverse. In `check` the ranks of the two possible matrices K are tested for every feasible integer j,b₀. The relation (6) also holds in affine coordinates: both sides transform by the same augmented congruence, and translations leave J₊ unchanged.

## 4. Affine charts and the finite coverage

Use the standard chart Q(x)=x₀x₁+x₂x₃+x₄x₅+x₆x₇. This is possible by choosing a symplectic basis and removing the linear part by translation; then the constant must be zero by positive bias. Below, the same letter Q means the standard chart expression when used on chart coordinates. An affine isometry of this chart can have **any** symplectic linear part T. Indeed Q(Tx)+Q(x) is linear, so choose t with B(Tx,t) equal to it. Then Q(Tx+t)=Q(x)+Q(t), forcing Q(t)=0 by the bias. In particular an affine isometry acts on the normals n of functions B(n,x)+c by the corresponding symplectic transformation, with an induced phase change. We always try all remaining flat phases.

A tuple of normal vectors can be extended one vector at a time as follows: take every vector in its span, and among vectors outside its span take one for each pattern of polar products against the tuple. This is exhaustive up to the pointwise stabilizer of the tuple. In fact two outside vectors with the same pattern define an isometry between the two enlarged spans fixing the old span. To extend this isometry to the whole symplectic space, split off symplectic pairs in the span, then pair its remaining radical basis vectors with outside partners in the nonsingular complement, and complete by symplectic pairs. To keep a fixed radical basis, choose one partner at a time pairing to one with its designated vector and zero with the remaining ones, possible by nonsingularity and independence. Carry this out on both sides and match the bases. The corresponding affine isometry fixes each previous normal but a phase could in principle change. Here if T fixes n, then B(Tn,t)=Q(Tn)+Q(n)=0, so its phase is unchanged as well.

Each ordered pair of linearly independent normals with both phases describes a flat. The recursion `rec` uses the extension rule for these pairs, allowing dependence between **different** pairs. At each pair completion all four phases are tried. For k=3 we start with the empty tuple, take three pairs and apply the ordering and weight tests of Section 2.

### 4.1. The rank-four anchor for k=1,2

Let Q₄(v)=v₀v₁+v₂v₃. A rank-four positive P of the prescribed weight 36 can be written

    P(x)=Q₄( (B(n_i,x))_{i=0}³ + c )

with four independent normals. Indeed it descends to the rank-four quotient by its nonzero bias; choose a symplectic basis there, complete the square and use its positive sign. For N u=∑u_i n_i and the standard binary dot product with c, expanding the four-bit quadratic sign gives

    β(P+Q)=(1/64)∑_{u∈F₂⁴} (−1)^(Q₄(u)+Q(Nu)+c·u) = −1/8.      (7)

The factor is (1/4)(1/16) from the two normalized sign transforms; Q₄ is its own dual. The exponent on the right therefore has bias −1/2 and vanishes at zero. Its zero set is a linear plane K₀ of dimension two, and the exponent equals the indicator of the complement of K₀.

Under precomposition of N by a symplectic change of its four columns, Q₄ changes by a linear form, absorbed into the phase c. Equivalently in the sign expansion of P make that same substitution on u and absorb the linear change there. Thus K₀ need only run over a symplectic plane and a totally isotropic plane, represented by ⟨e₀,e₁⟩ and ⟨e₀,e₂⟩. This uses the same basis extension argument in four dimensions.

For either choice, the polar products of the n_i are determined by Q₄+1_{u∉K₀}. The procedure `anchor` chooses an independent realization by successive extension, and obtains c from (7) evaluated at the four unit vectors. No degree of freedom is lost: any two realizations of the same polar products are related by a symplectic transformation of the eight-space. Its affine correction adjusts c exactly as prescribed, since the difference in Q-values of corresponding normals is the change of phase. For k=2, `rec` then adds two flat pairs; for k=1, it adds one.

### 4.2. The second rank-four choice when k=1

The second form P′ is not put in an independent canonical position. In the same chart, `all4` takes all 200,787 four-dimensional subspaces of the normal space via binary reduced row echelon form. For each basis N so obtained, try **all** 35 planes K₀ in the coefficient space. With an arbitrary basis, the phase in the four-bit sign expansion of P′ need no longer be Q₄ plus a linear function. But (7) shows it has to be

    q′(u)=Q(Nu)+1_{u∉K₀}.

Indeed the sign expansion of a rank-four positive quadratic has coefficients of magnitude 1/4 on its four-dimensional normal space including zero, and the exponent at zero is zero; changing the basis just substitutes the same invertible linear map in this expansion. The bias calculation therefore still forces the zero plane for the combined exponent. The code checks all sixteen values of the transform of (−1)^q′, retaining it only if they are all ±4. Their signs give the truth table of P′ on the four pairings with the basis normals. This gives 3,084,480 possibilities before the intersection tests with the 189 anchored first-form and flat choices. No quotienting of that joint test is used.

## 5. Recovering the physical coordinates and checking all deficits

The unknown origin in the standard affine chart is one of the 136 chart points o with Q(o)=0. We try all of them for each rank-compatible support. For the avoidance of ambiguity:

* A chart label i has linear coordinates x=i+o after using the symplectic linear part of the chart change as the basis change. The true quadratic value on this linear x is **Q(x+o)**, not generally Q(x). Thus Ω in linear coordinates is the translate of the chart negative set by o.
* A projected pair label corresponds to Bx. An allowed deficit in linear coordinates requires x≠0 and Q(x+o)=0. In the chart this is simply a point p with Q(p)=0, p≠o.

For each such origin and negative chart point i, `inscore` calculates the transform Af at the true row i+o from the unnormalized 256-point chart transform at B(i+o), multiplying by (−1)^B(i+o,o). It then performs the intervals test of Section 3.

The following are verified properties of **all** surviving origin tests, by assertions, not assumed pruning: k=3, M=54, the first row of ∑fU is zero, and both ∑fU and ∑fU+J₊ have rank four. Thus whichever ε arises, the d list has even length, zero sum and second moment of rank four by (6). As in the usual even-weight row bound, this requires at least six entries: the dot product on the even-weight subspace of even length D has rank D−2. By (4), D=6, b₀=j=0, ε=1. Hence a forced location of b makes the candidate impossible.

No repeated entries in the d list are possible now: cancelling a repeated pair leaves the same moment in length four. The six distinct entries have affine direction space exactly the four-dimensional image of the lower block of K in (6). In fact translating one entry to zero leaves the second moment unchanged, and since the five others sum to zero they span at most four dimensions. Their span contains the image of the moment matrix and therefore has dimension four.

The procedure `last` uses all 16 cosets of this image space in **linear** coordinates. It takes only nonzero points x with Q(x+o)=0 and chooses the largest five of the six indices in the coset's local ordering; the XOR determines the smallest, whose presence earlier in the list is checked. It requires the exact matrix K, then tests (5) on the rows i+o for **every** i with Q(i)=1, stopping each attempted certificate at its first failure.

The independent Python test uses **chart coordinates throughout**. For negative points i,i′ the sign in the matrix A is (−1)^Q(i+i′+o), whereas between a negative i and a positive p it is **−(−1)^Q(i+p+o)**. Indeed B(i+o,p+o)=Q(i+p+o)+Q(i)+Q(p)+Q(o). This test builds the matrices by direct sign evaluation, obtains the same surviving ranks, and takes all six-element combinations of positive chart points in the affine cosets. It tests their augmented moments directly in the chart and rejects a set containing o. The same matrix K works here because the six-element sum is zero and the length even. Each remaining positive-site correction is checked in (5) with the mixed sign above.

**Coordinate check.** A preliminary implementation was replaced because its final deficit filter did not use the translated quadratic after changing origin. No output of that version is used here. The two calculations in this package use the explicit conventions above, in different coordinates, with exactly the same intermediate support file.

## 6. Counts

| k | terminal phase trials | triples entering the union check | weight-eligible triples | supports after (6) | origin tests | pass intervals | unforced |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 11,472 | 155,724 | 155,724 | 2,880 | 391,680 | 0 | 0 |
| 2 | 265,403,320 | 27,855,195 | 365,013 | 108 | 14,688 | 0 | 0 |
| 3 | 4,413,396 | 1,989,068 | 32,595 | 2,196 | 298,656 | 12,672 | 1,440 |

Terminal phase trials count the four phase values at each final pair of normal vectors reached, before filtering that pair. For k=1, 189 first-form and flat choices from this step are then combined with the 3,084,480 second forms described in Section 4.2. The 155,724 actual entries in the next column are after the three intersection counts there. For k=2,3 the entries are after the individual and pairwise filters. Weight-eligible triples additionally pass M≤60 and the nonflat lower bound on the triple sum. Counts are with multiplicity and do not purport to count inequivalent Sidon sets.

At the 1,440 final origins, C++ tests 222,048 zero-sum six-sets, of which **7,344** have the required second matrix. Not one passes the inverse condition. Python independently finds the same 7,344 compatible six-sets with multiplicity and zero survivors. This excludes the final branch and proves the theorem.

See the [independent replay](INDEPENDENT-REPLAY.txt). The [reproduction archive](sidon12-size76-rank-eight-positive-constant-sum-excluded-20261212.zip) has SHA-256 `06a61fa7036ab32c16957d1820ff73477298f712cdef5b83e40ec7a4a46b33e8`.

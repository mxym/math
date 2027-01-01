# The last orthogonal dimension excludes 43 ordinary axes at rank 42

Zhang, Yongxian

**Result.** A hypothetical SRG(99,14,1,2) of Seidel rank 42 over F₇ has at most **42** distinct unoriented ordinary 016 axes. There is no assumption on which other fields occur. This is an upper bound on their number, not an exclusion of the rank or a claim of attainment.

Use the [four-bucket Gram calculation](../2027-01-02-rank42-ordinary-forty-three/) and the [primitive lattice determinant](../2026-12-22-point-gram-square-minors/). Put Q=27I−9A+J for adjacency A. The integral lattice L in the real −4 eigenspace has rank 44 and determinant 9·7⁴²; P=Q/63 is the orthogonal projector onto that eigenspace. We work with an arbitrary **selection of 43** axes, not requiring that they be the full family.

## 1. Four populations

Use the orientations from the four-bucket calculation. Write V for the 99 by 43 matrix of ordinary fields, U for the 43 by 4 matrix of bucket membership, n for the four sizes, and N=diag(n). Thus
~~~
G=VᵀV=14I+2U C Uᵀ,        C = [1  0  2  2]
                               [0  1  2 −2]
                               [2  2  1  0]
                               [2 −2  0  1].
~~~
The size of a bucket is at most [31](../2026-12-26-rank42-joint-016-schur-frames/). Order each of the two perpendicular pairs by decreasing population and order those pairs lexicographically, largest first. Swapping either pair is allowed: after the swap, reversing signs of suitable whole buckets restores the displayed cross block. Interchanging the two pairs just transposes that block.

Let B=7I+CN, D=det B, R=adj(B) C. Each principal minor of B is the corresponding minor of 7I+√N C√N by the rectangular determinant identity, including empty buckets. The latter matrix must be positive semidefinite by restriction to bucket-constant vectors, with a dummy 7 on each empty bucket. The verifier generates all nonnegative ordered sizes totaling 43 and bounded by 31 and keeps every case with nonnegative principal minors. There are 32; it checks **D>0** for every one. Therefore the chosen fields are independent. Direct multiplication and the determinant identity give
~~~
det G = 16·14³⁹ D,      G⁻¹ = (I−U R Uᵀ/D)/14.
~~~
R is a symmetric integer matrix, also checked by BR=DC and symmetry. The gap between 43 and 44 is now essential.

## 2. Possible types of individual vertices

Write the row at x of V as vₓᵀ, its four signed sums as sₓ=Uᵀvₓ, and the number of nonzero entries as mₓ=vₓᵀvₓ. Since the entries are 0,1,−1, a bucket i contributes a count between |sᵢ| and nᵢ, of the same parity as sᵢ. Enumerate the resulting ranges with step two. The remaining projector

    H = P − V G⁻¹ Vᵀ

has rank one. Put zₓ=126 D Hₓₓ. Since Pₓₓ=4/9,

    zₓ = D (56−9mₓ) + 9 sₓᵀ R sₓ.

This nonnegative integer must be 49 times a square. Indeed adjoin the integral vector Qeₓ in L to the chosen 43 columns. Its squared residual is 63² Hₓₓ. The bordered Gram determinant is

    det G · 63² Hₓₓ = 144·7²·14³⁸ zₓ = 9·7⁴² kₓ²

for an integer kₓ, the lattice index if independent, zero otherwise. Thus 2⁴² zₓ=49 kₓ², giving the assertion by coprimality. This is the only place where we use a full-dimensional index, not an index of 43 columns in dimension 44.

Choose a real column t with ttᵀ=126 D H. Its entries are integral by the diagonal test. Include **both** signs of every nonzero square root independently when generating vertex types (s,m,t); no orientation of the residual line is assumed. A repeated type is allowed.

## 3. Compatibility without knowing the graph

For **any** two sites, including the same site, 2Qₓᵧ is 2 modulo 9. From the full projector identity,

    tₓtᵧ = 2 D Qₓᵧ − 9 D vₓᵀvᵧ + 9 sₓᵀ R sᵧ.

Thus two types can coexist only if

    tₓtᵧ − 9 sₓᵀ R sᵧ ≡ 2D  (mod 9D).

Keep every pair satisfying this test. There is no need to choose adjacency, individual supports or signs within the buckets. All the distinct types used by a graph must form a clique.

## 4. Exact moments and finite contradiction

Write S=VU, so row x of S is sₓᵀ. Any population on 99 vertices satisfies
~~~
Σ mₓ = 43·16,        Σ sₓ = 0,         Σ tₓ = 0,
SᵀS = 14 N + 2 N C N,       Sᵀt = 0,       tᵀt = 126 D.
~~~
Here both spaces are perpendicular to the constant vector, and the last two identities follow from the remaining orthogonal projector. For one vertex take the column consisting of 1, m, the nonempty-bucket coordinates of s in order followed by t, and all their quadratic products in upper-triangular row order. The target column is exactly the preceding totals, starting with 99.

The small file prices.json contains sparse signed integer row combinations, indexed from zero. Each combination has strictly negative value on the target. Mark the types on which it has nonnegative value. Any clique contained in those types is impossible, even with unbounded nonnegative real multiplicities. To check coverage, start with all types. When no price covers the entire current set, choose a type v with fewest neighbors in the set. A possible clique either omits v or lies in its closed neighborhood. Visit both subsets and require strict reduction. An empty set cannot provide 99 vertices. A clique without a price is an error, not a discarded branch.

**Reproduction.** Run `python3 -IB verify.py` in this directory with Python 3.10 or later. The checker needs only the standard library. It generates sizes, station types and the compatibility test independently of the price search. It uses integer principal minors, divisibility, square roots, exact row prices and an exhaustive cover. The original price search used a numerical linear program as a proposal generator only; no numerical condition or reported solver status is used in the proof.

Cold run: 32 cases, 15 nonempty type lists, 2,454 types in total, 155 distinct nonnegative cover sets counted across cases, and 4,727 nonempty subsets visited. A separate maximal-clique check gave 346 maximal nonempty cliques; the verifier does not depend on that count.


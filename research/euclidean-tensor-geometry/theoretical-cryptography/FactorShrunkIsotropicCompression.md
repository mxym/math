# Maximum-deficiency compression for common isotropy and hidden cubic fibres

The [joint quadratic-fibre estimator](./FactorJointQuadraticFibres.md) can use known fibres, or find them when a nonsingular reference form is available on a prescribed search space. Here is a different deterministic recognition route. It identifies an isotropic part from a noncommutative-rank certificate, moves a largest possible isotropic subspace into a smaller quotient without dimension loss, and exactly recovers the split for an explicit family even when no contraction is nonsingular. The quantum application is a restricted explicit phase overlap, not P=BQP.

## 1. A compression theorem

Let M be an explicitly represented matrix space, viewed as forms on V×V over a fixed finite field, stable under transpose. All isotropy statements concern every form of M. For U≤V use M U to mean the span in V* of all images, and put
```
f(U) = dim U − dim M U,
Δ = max_U f(U),
U^# = Ann(M U) ⊆ V.
```
Obtain one maximizer U by a constructive noncommutative-rank algorithm; in this model Δ is the noncommutative corank. Define
```
A = U ∩ U^#,
B = A^# .
```
Then A is isotropic, A⊆B, and is itself maximum-deficiency. There is a well-defined quotient form space M_bar on B/A, which has **no positive-deficiency subspace**. The exact optimum common isotropic dimension satisfies
```
α(M) = dim A + α(M_bar).
```
Here α denotes the largest dimension, not just inclusion-maximality.

For the proof, f is supermodular: M(U+W)=M U+M W, whereas M(U∩W)⊆M U∩M W, and subspace dimensions are modular. Thus intersections and sums of its maximizers also maximize f. Transpose stability gives M U^#⊆Ann(U), so f(U^#)≥f(U). For a maximizing U equality holds, M U^#=Ann(U), and (U^#)^#=U. Hence A maximizes f. It is isotropic because A lies in both U and U^#: the latter annihilates all fibre images of the former. In fact B=U+U^# by taking the sharp of this sum and then using involutivity on maximizers.

Now let X be **any** common isotropic subspace. Reposition it to
```
X' = (X ∩ B) + A.
```
This is common isotropic because B annihilates all M A and the forms are transpose-stable. The dimension lost on intersecting with B is the rank of the pairing of X with M A. But X kills M(X∩A), so
```
dim X − dim(X∩B) ≤ dim M A − dim M(X∩A)
                  ≤ dim A − dim(X∩A).
```
The second inequality is exactly f(A)≥f(X∩A). Thus adjoining A compensates for the whole loss. This proves the equality for α: the moved space contains A and lies in B, and any quotient isotropic space lifts by preimage to one of that kind.

If Y≤B/A and W is its preimage in B, common images on the quotient are obtained by restricting M W to B. They annihilate A, so give covectors on B/A; their kernel on restriction is M A, because Ann(B)=M A and M A⊆M W. Hence f_bar(Y)=f(W)−Δ≤0. The residual dimension is
```
r = dim(B/A) = dim V − 2 dim A + Δ .
```

For fixed finite field size p, this gives a uniform bound p^O(r²) poly(L) to find an **exact** maximum common isotropic subspace, by enumerating only subspaces in the residual space and lifting. In particular r=O(√log L) gives bit polynomial time; r is the dimension of the actual returned compression, not a claim about the best possible shrunk certificate. Constructive maximum-deficiency certificates over small finite fields are provided by [Ivanyos–Qiao–Subrahmanyam, Theorem 7 and Corollary 8](https://opus.lib.uts.edu.au/bitstream/10453/130876/3/OCC-133909_pub.pdf). The remaining operations are finite-field elimination. If r is even and the binary symmetric quotient has a supplied nonsingular form, the preceding half-space theorem tests saturation of the natural upper bound α(M)≤(dim V+Δ)/2 in deterministic polynomial time: by the equality above this is equivalent to an isotropic half-space in the quotient. The upper bound follows directly from M X⊆Ann(X) on any isotropic X.

Having no shrunk subspace by itself is not a solution of the general maximum problem. For example, extend a graph G on n vertices with at least one edge by a disjoint n-clique and the perfect matching joining each old vertex to its own clique mate. Its independence number is α(G)+1: an independent set uses at most one clique vertex, and any maximum old independent set omits at least one mate so can be extended by one. The elementary alternating edge-matrix space of this graph has a supplied nonsingular form, the sum on the perfect matching. Its isotropic optimum equals the graph independence number. The latter correspondence is [Qiao, Theorem 3](https://opus.lib.uts.edu.au/rest/bitstreams/693c5a35-57e6-4a1a-b514-d5fccde0f7b6/retrieve), or directly follows by taking an echelon basis of an isotropic space: two pivot positions joined by an edge give a nonzero pairing, and coordinate independent sets give the converse construction. Thus maximum isotropy stays NP-hard on this full-rank family, even though testing **exactly half** with a supplied form, when it is an upper bound, is a different polynomial-time question.

## 2. Exact recovery of a family with neither an anchor nor a global radical

Work now over F₂. Let Y have dimension s≥4, let X=Λ²Y* with dimension t=s(s−1)/2, and put V=X⊕Y. In any bases write the cubic exponent
```
P(x,y) = 4 Σ_(i<j) x_ij y_i y_j + Q(x) + h(y)  (mod 8),
```
where Q is Clifford (additive degree at most two) and h is any weighted cubic. The mixed part of T_P vanishes except on one X and two Y arguments, where it evaluates the corresponding alternating form. The remaining Y³ tensor of h is unrestricted. All contractions are singular because they have zero restriction to X×X and t>s. But the **common** radical of the whole matrix space is zero. A vector with nonzero Y projection pairs nontrivially against some X argument and some independent Y argument; a nonzero pure X vector pairs against two Y arguments on which its alternating form is nonzero.

The contraction space M nonetheless has **unique** maximizing shrunk subspace X, with Δ=t−s. Indeed M X=Y*, so f(X)=t−s and X^#=X. To prove uniqueness, let U≤V, put U_X=U∩X, k=dim proj_Y U, and l=dim M U_X. M U_X lies in Y*. Each x∈U_X is an alternating form on Y whose image is contained in this l-dimensional covector space. It vanishes whenever one argument is in its annihilator, so it descends to an alternating form on a quotient of dimension l. Consequently dim U_X≤binom(l,2).

The projection of M U to X* has dimension
```
dim (Y ∧ proj_Y U) = k s − k(k+1)/2 .
```
In fact the X* component of a contraction on a pair of vectors depends only on their Y components and is precisely the wedge of those two Y components under X*≅Λ²Y. Since M U_X lies in the kernel of this projection,
```
f(U) ≤ [binom(l,2)−l] + k [(k+3)/2 − s].
```
For 0≤l≤s and s≥4 the first bracket is at most binom(s,2)−s, uniquely attained at l=s. For k≥1 the second bracketed term is strictly negative since k≤s and s≥4. To attain t−s one therefore needs k=0,l=s and dim U_X=t, hence U=X. Thus the polynomial noncommutative-rank algorithm itself gives the **actual** cubic fibre X, even after any unknown invertible change of coordinates in the explicit coefficients. No common line or nonsingular member of the starting contraction space is used. The compression quotient is zero in this family. Thus X is also the unique largest common two-slot isotropic subspace.

This example is distinct from the [random planted independent-space recovery](https://arxiv.org/html/2609.39918v1): here the guarantee is worst-case over all presentations of a sharply specified tensor and uses the stronger two-slot condition T_P(V,X,X)=0, rather than only T_P(X,X,X)=0. It says nothing about recovery of arbitrary low-degree or random planted instances.

## 3. An anchor-free joint-overlap example

For two phases built from the family, take corresponding latent bases in the two sides of the Hadamard pairing. They may be written in unknown dual coordinate systems related by inverse transpose, so their latent binary dot pairing is standard. Set on the two X blocks
```
Q_P(x) = 2 Σ_(i=1)^t x_i,
Q_F(u) = 2 Σ_(i=s+1)^t u_i .
```
Their true individual quadratic ranks are t and t−s. The joint quadratic in X×X' has a two-by-two block [[1,1],[1,0]] on each of the s coordinates where the second side has no diagonal, and [[1,1],[1,1]] on each remaining coordinate. Thus its rank is 2s+(t−s)=t+s=n and the normalization factor of the joint estimator is 1. After the hidden coordinate changes, recovered subspaces are the same intrinsic X and X' and the joint form has the same rank; no recovery of the unknown individual latent bases is necessary. One can compute that rank directly and run the deterministic additive algorithm.

The global cubic null codimension of each single phase is exactly s−1, even with arbitrary h. If U has T_P(U,U,U)=0 and its Y projection has dimension j, then U∩X consists of alternating forms vanishing on that j-space times itself. Thus dim U≤t+j−binom(j,2)≤t+1. Equality is achieved by X together with a nonzero Y line on which T_h(y,y,y)=0. Such a line exists: the diagonal map of this binary tensor is linear, because T_h(a,a,b)=T_h(a,b,b) (both come from −2Δ_aΔ_b h), so the repeated mixed coefficients cancel on the diagonal. Here s≥4. Its analytic density is also explicit. Write D₀ for the number of nonzero y∈Y with T_h(y,y,y)=0, which is either 2^s−1 or 2^(s−1)−1 by the preceding linearity. Two first arguments can have zero contraction only if their Y projections have zero wedge. When both are zero there is no further restriction. When exactly one is a nonzero a, the other X component must satisfy x(a,·)=0, a probability 2^(−(s−1)) because evaluation of alternating forms at a surjects onto Ann(a). When both are the same nonzero a, their X sum has to evaluate to T_h(a,a,·), possible with the same probability precisely if T_h(a,a,a)=0. Hence μ(T_P)=2^(−2s)[1+2^(−(s−1))(2(2^s−1)+D₀)]. The restriction of the combined phase to the first side alone has this tensor, so its own global null codimension is at least s−1 and its density at most this exponentially small value in s. These are distinctions between certificates, not claims that all such individual instances are hard or that this algorithm follows from solving P versus BQP.

Run `python3 verify_factor_shrunk_isotropic_compression.py` in normal mode. The verifier exhaustively checks small symmetric-space compressions and sampled exact hidden evaluation tensors; it is not an implementation of the cited noncommutative-rank routine.

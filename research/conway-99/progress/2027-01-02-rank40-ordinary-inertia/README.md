# Station rank 40: at most 98 ordinary axes

Zhang, Yongxian

Let D be the number of ordinary neutral norm-16 axes of a putative SRG(99,14,1,2). At station 7-rank 40, on any palette, **D ≤ 98**. No local star or edge enumeration is required. In particular this does not use a local rank-38 bound or the absence of an ordinary light contact.

The [ordinary angle theorem](../2026-12-28-all-rank-016-product-three-excluded/) gives 0,1,2,4 as the possible absolute products of distinct axes. At rank 40 the residue classes of neutral fields have their actual products modulo seven in a nonsplit realisation over F₇ of dimension four, hence a model with diagonal (1,1,1,3); see the [discriminant calculation](../../unpublished-neighbor-sieve/rooted-rank32.md) and its [application to ordinary axes](../2027-01-02-rank40-ordinary-22/). A norm-16 axis maps to a norm-two vector, in particular not zero. Choose one of ±v on each norm-two line; the orientations of all original axes may be chosen accordingly. There are 175 available lines. Form a symmetric matrix K on them by applying
~~~
φ(0,1,2,3,4,5,6) = (0,1,2,−4,4,−2,−1)
~~~
to each product modulo seven. Its diagonal is two. Every off-diagonal product of distinct actual axes, including axes with coincident residues, is uniquely recovered by φ. The diagonal of the real Gram is 16 instead.

The verifier constructs all 175 lines and checks the exact integer identities
~~~
K(K+21I)(K²−28K−1372I) = 0,
(B−84I)(B+21I)(B−28I)(B+196I) = 0,   B = K∘K − 6J.
~~~
Here ∘ is entrywise multiplication and J is all ones. Changing a chosen orientation conjugates K by a diagonal sign matrix and does not affect B. The two irrational eigenvalues 14±28√2 have equal multiplicity by rationality of the characteristic polynomial. From tr K=350 and tr K²=198450 their multiplicities are 50 each, the eigenvalue −21 has multiplicity 50, and the eigenvalue zero has multiplicity 25. Thus K+14I is nonsingular with positive index 75 and negative index 100. Choosing one axis on each of the r occupied residue lines gives a positive semidefinite principal submatrix of K+14I. In a form of signature (75,100), a nonnegative subspace injects into its positive eigenspace, so r≤75.

Within a residue line of multiplicity a, the oriented real Gram is 14I+2J. Its a−1 independent differences span a positive-definite space orthogonal to every other bucket, including every axis from a singleton bucket; the latter assertion uses the uniqueness of the lifted off-diagonal products. Thus these difference spaces cost D−r dimensions in the 44-dimensional real eigenvalue −4 space. If s residue lines are singletons then s≥max(0,2r−D). Their real Gram G has trace 16s. Let c be their indicator on the 175 lines. Since B has largest eigenvalue at most 84 by the displayed identity,
~~~
tr G² = 252s + cᵀ(K∘K)c ≤336s+6s² .
~~~
Cauchy–Schwarz on the eigenvalues gives rank G ≥ ceil(256s/(336+6s)). This bound is increasing in s. Therefore
~~~
D−r+ceil[256 max(0,2r−D)/(336+6 max(0,2r−D))] ≤44,   r≤75 .
~~~
Testing 1≤r≤75, r≤D≤r+44 gives D≤98. The zero-axis case is immediate. Run `python3 -IB verify.py` (standard library; no stored table or floating-point input).

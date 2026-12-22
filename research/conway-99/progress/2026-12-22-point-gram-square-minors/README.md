# Full-rank Gram minors and a rank-independent completion test

Zhang, Yongxian.

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2), and use the integer Gram matrix Q = 27I − 9A + J. Let r be the rank of its Seidel matrix J−I−2A over F7. All conclusions through formula (1) below hold even if r is odd. At every even r (in particular 36, 38, 40, or 42), **every nonzero 44-by-44 principal determinant of Q is a perfect integer square**. More precisely, there is a nonnegative integer k_I for each set I of 44 indices with
```
                     det Q[I,I] = 3^86 · 7^(44−r) · k_I² .          (1)
```
No rank-38 eigenspace, marking family, or symmetry assumption is used; only the parameter identities and the stated parity of r in the square conclusion.

The square class is already implicit in the [earlier marked-lattice realization](../../maximal-marked-lattice/README.md): the original graph-generated rank-44 lattice has determinant \(7^{44-r}\), and the point marks are congruent modulo three there. In a full set of 44 point columns, subtracting the first from the other 43 produces a factor \(3^{86}\) in the Gram determinant. The proof below gives the same normalization directly from the primitive integral point eigenspace and Smith factors; the completion screens and explicit checks are the applications here.

The SRG identity is A²=12I−A+2J. The eigenvalues are 14 (the all-one vector), 3 (multiplicity 54), and −4 (multiplicity 44), by trace and dimension. Directly Q²=63Q and Q is positive semidefinite of rank 44. Put V = im_Q Q over the rationals (the −4 eigenspace), L=V∩Z^99, P=Q/63, the orthogonal projector onto V for the standard inner product. The lattice L is primitive in Z^99. Every integer functional on L extends to Z^99 (take a basis completing a primitive lattice basis). By unimodularity of Z^99, that extension is inner product with an ambient integral vector z, whose restriction is inner product with Pz. Conversely Pz pairs integrally with L. Thus P Z^99=L*, the dual lattice for the standard inner product, and Q Z^99=63 L*⊂L. The quotient L/(Q Z^99) is killed by 63 since 63L⊂63L*. Its elementary divisors are exactly the 44 nonzero Smith factors of Q (L is the saturation of Q Z^99).

Writing d(L) for the determinant of the Gram matrix of an integral basis of L, the covolume/index identities for a lattice and its dual give [L:Q Z^99] = 63^44/d(L). The Smith factors all divide 63. Modulo 7 the matrix Q is exactly J−I−2A, so exactly r of the 44 factors are units and 44−r have 7-adic valuation one. Modulo 9, Q equals J: its first Smith factor is a 3-adic unit and all other 43 factors are divisible by 9 (eliminate at a unit pivot over Z/9; the remaining matrix is zero). They cannot be divisible by 27 since they divide 63. Thus d(L)=3²·7^r, with no other prime factors.

Now the columns P e_i, i∈I, are 44 vectors in L* whose full-dimensional Gram determinant, when independent, is k_I²/d(L), where k_I is their index in L*. Their Gram matrix is P[I,I]=Q[I,I]/63. Multiplication by 63^44 yields (1), also valid with k_I=0 in the singular case. In particular at even r a nonzero minor has integer square root divisible by 3^43·7^((44−r)/2).

**Use for completion.** Given an induced template whose real Q Gram rank is 43, choose any 43-index positive principal pivot I, put G=Q[I,I]. Each remaining vertex with a possible 0/1-neighborhood on the pivot gives a column c (entries 1 or −8) with Schur height h=28−cᵀG⁻¹c. Necessary consequences are h≥0 and
```
                   det G · h = 3^86 · 7^(44−r) · k² .              (2)
```
It is not sufficient for a column to obey these conditions. If all already specified sites lie in the pivot span, the remaining columns' heights sum to exactly 63: representing Q by column vectors in its 44-dimensional Gram space yields a frame with frame operator 63I (equivalently Q²=63Q); the transverse complement has dimension one. Zero heights are allowed. Within a candidate upper rank 42 one can uniformly insist on a square whose root is divisible by 3^43·7, without choosing a smaller r. A linear or modulus-7 rank test alone does not impose this real integral square condition.

## Reproducible 45-site examples

Run `python3 verify.py` (standard library only). The six explicit near-zero decks are for the rooted negative component template `[3,1,2]` of the [three-component no-026 catalog](https://github.com/mxym/math/commit/b36c2a0801c3bbda9663648c1aa53d39324f3215). A deck here is a specified **partial** adjacency matrix, not a graph construction; the examples are not an exhaustive rank-40/42 catalog.

The two positive sites are nonadjacent and each has ten negative neighbors and four near-zero neighbors. The two four-site near-zero decks are disjoint. Thus a completion would need 54 far-zero sites. The eigenvector row at any far-zero site forces exactly six negative neighbors. Codegree two with each positive site then determines the required contact count to each four-site deck. The program enumerates all six-negative subsets and near-zero contacts obeying these restrictions and the residual codegree budgets. These are necessary conditions, not sufficient ones. Two distinct far-zero vertices cannot give the same mask, since six common negative neighbors already exceed their codegree. Each deck has real Gram rank 43, certified by a positive principal pivot and the two exact near-deck column relations. The program evaluates the Schur heights with integer arithmetic after checking the inverse and applies (2), using just the common square-root divisor for even r≤42.

| Deck | Rank over F7 | Geometric masks | Nonnegative height | Passing the square test and divisor | Sum of their heights |
|---|---:|---:|---:|---:|---:|
| 0 | 38 | 68,363 | 646 | 5 | 7,634,268 / 811,573 |
| 1 | 42 | 68,642 | 617 | 0 | 0 |
| 2 | 42 | 73,124 | 929 | 0 | 0 |
| 3 | 42 | 61,469 | 338 | 0 | 0 |
| 4 | 42 | 64,520 | 479 | 0 | 0 |
| 5 | 42 | 63,116 | 785 | 0 | 0 |

All six examples fail completion at even r≤42: even the total height over *all* eligible masks is less than the required 63. This does not close the three-component branch at rank 40 or rank 42. For related work on a different projector, see the [triangle-line lattice discriminant analysis](https://github.com/YesterdaysLemon/conway-99-research/blob/main/agents/2026-07-24-wave28-glue-discriminant.md).

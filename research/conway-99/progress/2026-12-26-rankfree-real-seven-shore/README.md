# Seven positive sites characterize the actual Fano roots in the whole real negative eigenspace

Zhang, Yongxian

Let `A` be the adjacency of a strongly regular graph with parameters `(99,14,1,2)`. For **every nonzero real** vector `v` with `Av=−4v`, not just integer or signed-unit vectors,

* there are at least seven strictly positive and seven strictly negative sites;
* if either count is exactly seven, both are seven and `v` is a scalar multiple of the signed indicator of an actual induced Fano-complement incidence graph.

In particular without a Fano every nonzero vector in the **whole 44-dimensional real eigenspace** has at least eight sites of each sign. A total support of fifteen is impossible at every rank. The result is a one-sided statement: the other sign is not bounded above, the amplitudes can be arbitrary, and no symmetry, rank or short-shell assumptions are needed. It strengthens the [known description of integral squared norm 14](../../short-support-packing/README.md) in a different direction. It does not exclude a whole rank or the graph.

## A positive exact defect identity

Let the positive and negative sites be `P,N`, with sizes `p,n`, and write their positive amplitudes as `a,b`. Since the nonprincipal eigenvector sums to zero, normalize each amplitude vector to sum one. Write `U,V` for the induced adjacencies on the respective shores, `B` for the 0/1 adjacency from P to N, and `e_j` for the column sums of B. The graph equation gives
```
 B b = 4a+U a,          Bᵀa = 4b+V b.
```
In particular every `e_j≥1`. For distinct i,k in P let
```
 D_ik = 2−U_ik−(BBᵀ)_ik ≥ 0.
```
It counts their actual common neighbors not in N. Then
```
 2p−14 = 5 Σ_i (U a)_i + Σ_j (e_j−1)(V b)_j + Σ_(i≠k) D_ik a_k.       (1)
```
Indeed, summing `BBᵀa=16a+4Ua+B Vb` over P gives the right-hand underlying total `16+4Σ(Ua)+Σ e_j(Vb)_j`. Summing from the individual Gram entries instead gives `Σ_i deg_N(i) a_i+2(p−1)−Σ(Ua)−Σ D_ik a_k`, where `Σ_i deg_N(i)a_i=4+Σ(Vb)`. Equating yields (1). Its right side is nonnegative. Interchanging the signs gives the same inequality for n.

## The one-shore equality does not allow any additional sites of the opposite sign

Suppose p=7. Equality in (1) implies: P is independent; each two P vertices have their two common neighbors in N; and every N vertex with two or more P neighbors has no N neighbor. Regard the P neighborhoods of N vertices as blocks; any two different blocks intersect in at most two points. Each pair of P vertices belongs to exactly two distinct blocks.

Fix i in P and let d_i count the blocks of size at least two through i. For each of the other six P vertices, its two common blocks with i determine an unordered pair of those d_i blocks. These six block pairs are distinct, or two blocks would have three common members. Thus d_i≥4. For every nonsingleton block j the second eigen-equation becomes `4 b_j=Σ_(k∈j) a_k`. At i, the first equation, with the remaining singleton blocks kept explicitly, gives
```
 16 a_i = d_i a_i + 2(1−a_i) + 4 Σ_{singleton j={i}} b_j .
```
Since `a_i>0`, this says `(18−d_i)a_i≥2`, whence `a_i≥1/7`. Seven positive numbers summing to one must all equal 1/7; consequently every `d_i=4` and there are no singleton blocks. In particular both shores are independent.

In any block j, fix i∈j. For every other member k∈j exactly one of the three remaining blocks through i also contains k; it cannot serve another member of j by the two-point intersection bound. Hence every block has size at most four. The blocks have 28 total memberships, and their ordered pair counts sum to `7·6·2=84`. Since `e(e−1)≤3e` for each size 1≤e≤4 and `84=3·28`, every block has size four. There are precisely seven blocks, and every negative magnitude is `b_j=1/7`. The complements of the blocks are triples containing every pair once: this is the unique seven-point Fano plane.

Conversely, an induced pair of independent shores whose cross incidence is the complementary Fano design supports the actual signed eigenvector. Its Rayleigh quotient is −4, the least eigenvalue of the whole graph, hence equality makes the zero extension an eigenvector on all 99 sites. This also shows what is forced at the unobserved vertices.

## Consequences for actual graph inventory and geometry

1. For distinct signed-unit neutral fields q,p with, respectively, s,t positive entries and the same numbers negative, denote their four nonzero overlap counts by `a=(++), b=(+−), c=(−+), d=(−−)`. In q−p the two sign counts are `s+t−a−d−b` and `s+t−a−d−c`. Unless the difference is a scalar Fano root,
   ```
    a+d+max(b,c) ≤ s+t−8.
   ```
   When q−p has both an absolute unit and an absolute double, the Fano exception is automatically impossible. This test sees sign-cell populations lost by the ordinary dot product. It does not assign an unproved total capacity to such contacts.
2. In the usual real Euclidean embedding `p_i=E_3 e_i` from the +3 spectral projector, every subset of at most six sites is the exact vertex set of an exposed face. A seven-set fails this property **if and only if** it is one of the two shores of an actual Fano. Thus without a Fano the 54-dimensional convex hull is 7-neighborly. To see this, the affine dependences `Σ α_i p_i=0, Σα_i=0` are precisely the real −4 eigenspace. Given a subset S, take the augmented columns `(1,p_i)` modulo the span of the columns in S. A functional strictly positive on every outside column (and zero on S) exists exactly when no nonnegative nonzero combination of these outside columns is zero in the quotient, by strict separation of their finite convex hull from zero. Such a combination extends to an affine dependence with all its negative support contained in S. For |S|≤7 our theorem identifies every such obstruction. For a Fano shore the two opposite barycenters coincide.

Run `python3 -I -B verify.py` for an exact small check of the equality inventory, the uniqueness of the complement-triples system under relabeling, the signed overlap counts, and the endpoint arithmetic. The defect identity and global coverage are analytic; no search over possible graphs is assumed.

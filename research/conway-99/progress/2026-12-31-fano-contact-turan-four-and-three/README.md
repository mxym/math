# A four-part Turán bound for physical Fano contacts

Zhang, Yongxian

**Theorem.** In any hypothetical Conway graph at station 7-rank 38, select n distinct unoriented genuine Fano axes. Let mᵢ count their unordered pairs of absolute product i. Write τ(n,b) for the sum of binomial(size,2) over b parts of n as equal as possible. Then
~~~
m₁ + m₂ ≥ τ(n,4)     for every n ≥ 8,
m₁ + m₂ ≥ 2          for n = 7.
~~~
There is no palette assumption. The previous [six-clique theorem](../2026-12-31-fano-monochromatic-four-cap-six/) gives τ(n,6). For example n=12 now requires at least twelve non-four contacts instead of six. This is a bound on **all subsets** and hence also on the full inventory. It does not exclude a clique of size five or six. A [further finite test](stronger.md) improves this bound for every n≥14.

Use the [physical angle list](../2026-12-24-no-orthogonal-fano/): absolute products on distinct lines are 1, 2 and 4. Join the pairs with absolute product four in a graph G. We count missing edges. The sign of a triangle means the product of its three edge signs.

## Coherence from short differences

It suffices to use the all-rank [unique six-contact over a 020](../2026-12-31-fano018-six-unique/). An edge lies on at most one negative triangle. Indeed orient its endpoints f,g to product −4. For any negative triangle there is a unique orientation h of its third line giving both products −4. Now b=f+g+h has squared norm 18 and is genuine: a double would translate at that station to charge-one cost at most 13, below the minimum 21. We have h·b=6 and h−b=−f−g of norm 20. Two third lines would give two different Fano/018 pairs on this same short line.

In particular every clique of size at least four can be signed to give all products +4. Otherwise take a negative triangle and a fourth vertex in the clique. The product of the four triangle signs is positive, so another negative triangle on these four vertices shares an edge with the first. Once all triangles are positive, orienting at one vertex gives the claim. This argument needs no stronger negative-triangle exclusion.

## Two finite projection tests

The real integral neutral vectors have their products modulo seven represented in the [six-dimensional nondegenerate residual form of square determinant](../2026-12-20-rank38-337-seven-common-pair.md). In particular Fano vectors are isotropic (14=0 modulo seven). Distinct Fano lines have nonzero product even modulo seven. On an aligned clique of size b the Gram over this field is
~~~
H_b = 3I+4J,    det(H_b)=3^(b−1)(3+4b),
H_b^(-1) = 5I − 4/[3(3+4b)] J
~~~
when invertible, with J the all-ones matrix. The determinants at b=5,6,7 are 1,2,3 respectively, so seven is impossible. Any further vertex that is adjacent to at least three clique vertices can be oriented so all its contacts of magnitude four with the clique are positive, by clique coherence.

**Six-clique.** For an outside vertex with at least four hits, take its product column p in that orientation. It is represented completely on the six-clique, hence pᵀH₆⁻¹p=0. Testing the multisets from −2,−1,1,2,4 leaves only (−1,2,4,4,4,4) for four or more hits. Thus every outside vertex costs at least **two** missing edges to the clique. In the equality case it costs one of each type.

**Five-clique in a six-clique-free graph.** Outside vertices have at most four hits. Call one with four hits a satellite. Its slot is the one missed vertex, and its exceptional product is d. The orthogonal complement of the five-clique has dimension one and square determinant, so fix a unit vector there, the same for every satellite. Write r for the residual coefficient on it. For p with four entries 4 and one d, the condition pᵀH₅⁻¹p+r²=0 leaves
~~~
(d,r) = (−1,0), (2,−3), (2,3).
~~~
Between satellites the product is pᵀH₅⁻¹q+rs. For the same slot, identical types give zero, impossible. Distinct types give 3 or 4, both representing an absolute-four edge. With the four common neighbors this would give a six-clique. Thus there is at most **one satellite per slot**.

For different slots the cross table in the displayed type order is
~~~
1  3  3
3  1  4
3  4  1
~~~
The residue 3 would mean a negative four-edge between two vertices positively adjacent to three common clique vertices. This contradicts coherence. The only possible edges therefore go between the two opposite nonzero residual types. In particular the at most five satellites induce a bipartite graph, with at least τ(t,2) missing edges if there are t of them.

## Count by removing cliques

First restrict to graphs containing no six-clique. We prove by induction a lower bound b(n) on missing edges: zero through n=5, one at six, two at seven, and τ(n,4) from eight on. If there is no five-clique, Turán's theorem gives τ(n,4). Otherwise remove a five-clique leaving r=n−5 vertices. The cost across the cut is at least 2r−t, and the remaining graph has at least both b(r) and τ(t,2) missing edges. For r=0,…,7 the minimum of
~~~
2r−t + max(b(r), τ(t,2)),   0≤t≤min(5,r),
~~~
is respectively 0,1,2,4,6,8,10,12, enough in each case. For r≥8 the increment τ(r+5,4)−τ(r,4)=r+1+floor(r/4) is at most 2r−5. This proves the first induction.

For arbitrary graphs let B(n) be the asserted bound, taken as zero through six. If no six-clique exists we are done. Otherwise remove one leaving r=n−6 vertices. By induction the total is at least 2r+B(r). For r=0,…,7 these lower bounds are 0,2,4,6,8,10,12,16, each sufficient. Thereafter the increment τ(r+6,4)−τ(r,4)=r+2+floor(r/4)+floor((r+1)/4) is at most 2r. This proves the theorem, without assuming that a five- or six-clique actually occurs.

**Replay.** Run `python3 -IB verify.py`. This checks the finite projections, residual table and small induction cases by standard-library integer arithmetic. The two symbolic increment inequalities handle all larger sizes.

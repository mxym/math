# Every genuine 125 supplies at least two isolated-negative square incidences

Zhang, Yongxian

At **every rank**, any true signed-unit charge-one, square-25 field supplies at least two occurrences of an *isolated negative endpoint on an actual signed square*: the opposite positive vertices have both common neighbors negative, and at the counted negative vertex its entire closed-neighborhood signature is one negative center, the two positives, and twelve zeros. A square with both negative endpoints isolated is counted twice; we do not claim two distinct squares. In particular the whole no-230 fourth branch, where [true U125≥15,029](https://github.com/mxym/math/commit/ca8bf175352b16cb7b3adcfba91dc1f124f3280b), forces ≥30,058 such incidences. This does not give their upper bound.

## Keeping the actual witnesses

Use the [positive-shore reconstruction and witness budget](https://github.com/mxym/math/commit/cc258a4f876ac10a7714dcfbf5b8183433e0068c). Write P,N for the seven positives and 18 negatives, a=e(P)∈{0,1,2}, e(N)=a+3, s for the number of nonisolated vertices of N, η=2e(N)−s, and h=Σ_N binom(d_N,2). Every negative sees 2+d_N positives. Each of the 18−s isolated negatives therefore supplies one positive pair. At most a of these incidences lie on a positive edge since each edge has a unique cap. Among the others, any incidence not on a genuine signed square needs the second common neighbor of its positive pair outside N. These failed positive pairs are distinct: two negatives seeing the same nonedge already make a square. The outside budget over the whole field is 12−5a−h. Therefore the number C of isolated-negative square incidences satisfies
```
C ≥ 2a+η+h.
```
If a>0, or if the negative graph is not a matching (some degree ≥2, whence η≥1 and h≥1), this implies C≥2. The only remaining case is a=0 and N contains three disjoint edges and twelve isolated points.

## Three matching edges cannot hide every clean incidence

The six nonisolated negatives each see a triple on the seven positive points; the triples are distinct since no two vertices have three common neighbors. For each positive pair let d be the number of these six triples containing that pair; d≤2. There are 18 pair occurrences. If o pairs have d=1, the number of unused pairs is 12−o/2. The twelve isolated vertices yield twelve pair occurrences. Any occurrence not on a signed square must be the *only* negative witness of an unused pair. Hence C≥o/2. The parity edges with d=1 form an even-degree graph (they are the symmetric difference of triangle boundaries), and o is even. If C≤1 this forces o=0; a simple even graph cannot have two edges.

Enumerating all six distinct positive triples whose pair counts are all 0 or 2 yields 210 labeled lists. All are the triangular bipyramid: two apices u,v, three base sites i,j,k, and the six triples consisting of one apex and a base pair. Two further positive points a,b occur in no dirty triple. The exact checker obtains this without graph-completion search; equivalently choose the two unused points, then the two apices among the five, giving 210. It enumerates all triples and compares the actual two sets of labeled systems.

In this template nine pairs of dirty negatives share two positives already. Their graph edges must pair the six triples by a perfect matching of the other six pairs: only different apices and different base pairs can meet. This is a derangement of three indices, with two choices. Each chosen dirty edge has exactly one positive common neighbor (its unique cap). Of the fifteen dirty-negative pairs, the only ones admitting an additional common neighbor are the three pairs of the other derangement. These three form a matching and each already has one positive common neighbor, hence can have at most one further common neighbor. Consequently every point outside the 25 signed sites sees at most one dirty vertex, except at most three such points each seeing two. This conclusion does not depend on how the isolated vertices choose their positive pairs.

Now take the unused positive a. Its 14 neighbors comprise six isolated negatives and eight exterior zeros; it misses every dirty negative. For each of the six dirty negatives it needs two common neighbors, neither inside the 25 signed sites (a's signed neighbors are isolated within N). Thus its eight exterior neighbors must provide 12 incidences to dirty negatives. They provide at most 8+3=11. Contradiction. This eliminates o=0 entirely, even beyond C≤1.

## Scope of a clean anchor

In particular all the proven 125 fields must occur with at least one completely pinned negative star and the opposite true square. At fixed such square with positive diagonal A,C and a counted isolated negative root p, two fields f,g give actual neutral fields f−g and w=f+g−D_A−D_C with squared norms summing to 78 (D here denotes the individual station vectors). In N(p), w has −1 on A,C, +1 on the two respective triangle caps in the link matching and zero elsewhere. Thus (w,p) determines the whole signed square, not an unconstrained four-point guess. Neither this observation nor C≥2 proves a uniform cap on the number of clean fields on a given square.

Reproduce with `node verify.cjs`. No LP solver is necessary.
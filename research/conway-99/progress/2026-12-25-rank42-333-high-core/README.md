# High intersections of actual equitable 333 marks: an 18-point core has at most two extensions, a 17-point core at most five

Zhang, Yongxian

**Scope.** Assume the selected rank-42 determinant-49 three-type face of the [333 distance and signed residue theorem](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd): the real charge-three marks are 33-sets of induced degree two and exterior degree six, the stated full intersection spectrum holds, and raw charge-one cost 21 is absent (minimum at least 23). Neither N=412 nor the no-Fano hypothesis is needed beyond those inputs. This is not an exclusion of that face or a rank-free distance assertion.

Every fixed set of 18 vertices is contained in **at most two** distinct marks. Every fixed set of 17 vertices is contained in **at most five** distinct marks. If five contain such a K then the number of edges induced by K is at most one, and the three remaining total pair profiles satisfy the restrictions below. These are upper bounds, not claims that any of the remaining profiles can be realized.

## Eighteen common sites cannot occur three times

In the signed chart of the distance theorem the eight actual labels u satisfy u·u=5 modulo seven, and the true overlap of two distinct marks with labels u,v is congruent to 4+3u·v modulo seven. The maximum is 20. Therefore if three have common intersection of size at least 17 then each pair overlap is in 17…20 and is fixed by the two labels. The checker enumerates all triples, allowing repeated **labels** for distinct marks. At a common intersection of 18 or more the possibilities for the three pair overlaps are exactly (18,18,19), (18,20,20), (19,19,19), (19,20,20) before the whole-graph check.

Use the eight genuine intersection cells in the order of the [equilateral certificate](https://github.com/mxym/math/commit/2f95f3152676a111c89362929cb0641a00c5d04c). With s_i denoting the overlap of the two marks other than i, the sizes are t, Σs−t, then 33−s_j−s_k+t at each single cell and s_i−t at each double cell. At a vertex enumerate its eight neighbour counts h, summing to 14, each at most the number of available vertices in that cell, with exactly 2 or 6 in each mark. Every member of the three double cells and common cell is in a mark, so each such neighbour count is ≤6; enumerating these four counts in 0…6 fixes the others. For each candidate (s,t) the edge reciprocity and A²=12I−A+2J equations give the row formulas in the equilateral certificate. To combine rows use only permutations of the three set labels preserving s; this requires no graph automorphisms.

The nine exact Farkas rows in dual.jsonl are nonnegative at every genuine neighbour histogram but have strictly negative prescribed totals. They exclude every candidate for t≥18 and all t=17 profiles other than (19,19,19), (19,20,20), (18,20,20). Thus no three different marks can contain the same 18 vertices; in particular any pair core of size 18,19 or 20 uniquely identifies that pair. For a common 17-set K of any family of marks, every outside vertex now belongs to at most two marks of the family.

## A short field excludes six marks through 17 sites

Let m marks contain K, |K|=17, and put r=Σ(⅓·1−1_T), B=Σ_{i<j}(|T_i∩T_j|−17), e the internal edges of K. The signed label graph in which dot products force overlap 20 is bipartite: the two sides are the two pairs of perpendicular projective axes; equivalently enumerate the eight labels and two-colour their edges, as in the checker. An actual mark graph at overlap 20 inherits this colouring. All other overlaps are at most 19. Hence B≤2·binom(m,2)+floor(m²/4).

The actual station sum D_K=3·1_K−A1_K is an integral field of charge 17. It has square 935−14e: each of the 17 station fields has square 23, and each distinct pair has product 2, diminished by 7 on graph edges. One has
```
Σ D_K = −187;         r·1=0;
r²=6m²+16m+2B;        r·D_K=7r·1_K=−238m/3.
```
Here r is a −4 eigenvector and equals −2m/3 on the 17 common vertices. At m=6, B≤39. The genuine integer field r+D_K+2·1 has folded charge −1, since r is integral of charge zero and adding 2·1 subtracts 18 from the charge. Its raw square is r²−369−14e≤21. This contradicts the native charge-one minimum of 23 (use negation). A larger family contains six, proving the cap of five.

## The five-mark case is highly restricted

The −4 projector (3I−A+J/9)/7 gives ‖P₋1_K‖²=(748−18e)/63. Hence Cauchy on r yields
```
(6m²+16m+2B)(748−18e) ≥ 8092 m² .
```
Enumerate five signed labels allowing repetitions; each triple must have one of the three t=17 profiles above. Cauchy at e=0 removes all other survivors but B=24,25,26; Cauchy at e=2 rules out that value and all larger e for each profile. Finally 3r+2D_K+4·1 is a true integer field of folded charge −2 and raw square 18B−358−56e. At B=24,e=1 it would have norm squared 18, smaller even than its absolute coordinate sum 22; consequently e=0 in that profile. No fivefold core is asserted to exist.

Replay: `python3 -I -B verify.py` (standard library). It regenerates the complete signed residue type domain, every local integer histogram, each Farkas row evaluation, the actual residue bipartition and the five-label bounds.

# A necessary collision test for every connected, seven-unit triangle wing at rank 38

Zhang, Yongxian · 2026-12-20. Research progress. This does not exclude such a wing or assume that every wing is seven-unit.

Fix a triangle T with connected cubic 36-site wing W and 60 remaining vertices F. Assume 7 does not divide the spanning-tree number of W, and that the whole marking form M=3I−A+J/9 has rank 38 over F7. Split off the 39-site near markings. Their principal rank is 36 by the [triangle-wing rank identity](https://github.com/YesterdaysLemon/conway-99-research/blob/main/attempts/wave40-edge-type-coupling/README.md), 1+rank_F7(3I−W). The connected Laplacian has a cofactor equal to the spanning-tree count, so it has rank 35 in this branch. Moreover the three kernel vectors obtained by applying A+4I to the three triangle vertices are independent, supported on the 39 near sites, and vanish in the full marking space since M(A+4I)=0. Thus the actual near span is nondegenerate of dimension 36, not merely a principal matrix with that rank. The complement is a nonsingular plane. For any far word x (six wing contacts), all pairings with the near span are known. Fix any 36-row nonsingular near submatrix and use its inverse to obtain its projected near Gram g(x,z); let r_x denote the remaining vector in the plane.

**Collision counts.** The 60 vectors r_x occupy at most 49 boxes, so at least 11 unordered pairs satisfy r_x=r_y. Modulo sign there are at most 25 boxes, forcing at least 45 pairs with r_x=±r_y and at least ten unordered triples in common sign classes. Modulo nonzero scalar there are eight projective lines plus the separate zero box, so at least 171 pairs have r_x=c r_y for some c≠0. These lower bounds are obtained by balancing 60 objects among the respective numbers of boxes, minimizing the sum of binomial(n_i,2). If the zero box can independently be shown empty, the corresponding pair bounds become 12,48,196. In particular these are multiplicities of unordered pairs, not counts of chart orbits. A residual norm first splits boxes: in the anisotropic plane zero has capacity 1 and each nonzero norm has 8 vectors; in the split plane norm zero has 13 and each nonzero norm has 6. In the split plane the nonzero isotropic vectors on the two isotropic lines are not to be merged into the origin.

**Test for a proposed proportional pair.** Suppose x≠y, r_x=c r_y with c∈F7*, and let e=[x~y]. Put k=|contacts(x)∩contacts(y)|, and let h(z)=g(x,z)−c g(y,z). Then each z other than x,y falls into one of four cells, according to a=[x~z], b=[y~z]:
```
(a,b)   actual number of far z      h(z) mod 7
 0,0           44+e−k                4(1−c)
 1,0            6+k                  4(1−c)−1
 0,1            6+k                  4(1−c)+c
 1,1            2−e−k                4(1−c)−1+c
```
Also h(x)=−c(4−e), h(y)=4−e. The equalities follow because the residual contribution to the difference of the two rows is zero. All vertices of F have degree 8 in F; precisely 2−e−k common neighbors remain in F, and exclusion of the two endpoints subtracts the mutual edge from each degree if e=1. This accounts for all 58 other vertices. In particular k≤2−e. For c=1 the signed residues are 0 at 46−2k sites, ±1 each at 6+k sites, ±2 nowhere, and ±3 once each at the two endpoints (signs exchange with adjacency). For c=−1 exactly one of +3 and −3 occurs twice, both endpoints, and neither ±2 occurs. Use the four-cell table rather than dividing by a cell size if two residue values coincide. The two scalar tests on the diagonal are −g(x,x)=c²(−g(y,y)) and 4−e−g(x,y)=c(−g(y,y)).

**Local exact marginal strengthening.** Write B for far-by-wing 0/1 contact incidence, H for the actual far adjacency, and W also for wing adjacency. The SRG block identity is BᵗH=2J−(I+W)Bᵗ. Choose an ordinary integer representative t of c. For any candidate selection, the integer function d(z)=−[x~z]+t[y~z] must satisfy
```
Bᵗd = 2(t−1)1 + (I+W)(contacts(x)−t contacts(y)).
```
When c is not ±1, the four listed residues at other sites are all distinct; hence both unknown 0/1 adjacency rows to x and y are determined on each candidate word by its h(z) or that candidate is impossible. Their two individual integer marginals can be checked as well. For c=±1, d(z) itself remains determined even when individual adjacencies are ambiguous. The plane orientation never has to be guessed for this pair test.

This provides necessary single-word and pair/triple rejection rules to combine with the 60-word integral contact chart. No claimed existence of a repeated particular pair and no global ruling-out is implicit. Cases with a disconnected wing or a spanning-tree count divisible by seven require their own rank and radical analysis.
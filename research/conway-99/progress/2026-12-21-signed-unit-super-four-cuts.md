# Small signed fields and all independent-shore fields have only trivial four-vertex cuts

Zhang, Yongxian

Let G be an SRG(99,14,1,2). A nonzero signed-unit neutral field f has entries in {−1,0,1} and satisfies Af=−4f. Its positive and negative shores have the same size r. Write H for its induced support. Every separating set of four vertices in H isolates a vertex of H if either (i) r≤13, with no restriction on edges inside the shores, or (ii) the two shores are independent, with no restriction on r. Thus all actual 018 and 026 fields satisfy the conclusion, even when their signs contain edges. There are no rank, symmetry or absent-shell assumptions.

We use the [four-opposite-neighbors connectivity and nontrivial-edge-cut theorem](2026-12-21-opposite-color-four-connectivity.md): H is four-connected and any edge cut with at least three vertices on both sides has at least eight edges. Each vertex has four more opposite-sign than same-sign neighbors. We also use the elementary four-set bound: on ≤5, 6, or 7 vertices there are respectively at most 1, 3, or 7 distinct four-sets with pairwise intersections at most two. On fewer than four there is none. Opposite-neighbor sets chosen at distinct sites obey that bound.

Suppose deleting K of size four leaves more than one component and no singleton. Each component C contains both signs: a vertex in a monochromatic component would need all four vertices of K to be of the other sign and adjacent to it, so any two such vertices would share four neighbors. Let (p,n) denote C's positive and negative sizes, and write (i,4−i) for the sign counts on K, negating f to take i≤2. Choosing four opposite neighbors at each site gives two families of sizes p and n on n+4−i and p+i ground points. The resulting lower bounds are
```
           i=0: p≥6, n≥3;   i=1: p≥6, n≥4;   i=2: p≥5, n≥5.
```
For i=0, p≥4 because all opposite neighbors of a negative are in C. If n≤2 then p≤3 by the six-point bound. If p≤5 then n≤1 by the five-point bound, already impossible. For i=1, p≤5 would force n≤3, hence p≤3, hence n≤1, which leaves at most four negative sites and forces p≤1, impossible. In turn n≤3 would force p≤3. For i=2, p≤4 gives n≤3, then p≤1, leaving no four neighbors for a negative; interchange the signs for n. These bounds in particular give |C|≥9.

**Independent shores, any r.** H is 4-regular, so at most 16 edges leave K. Each component sends at least eight edges to K; hence there are precisely two components, each sending eight. Its average internal degree is 4−8/|C|>3 since |C|≥9. Both anticomplete components would have spectral radius greater than 3, contrary to the upper Rayleigh bound 3 on zero-sum vectors.

**Small shores.** The color budgets already rule out all r≤11. If r=12, i=1 is impossible. For i=0 both components must have p=6, which permits n≤3 for each, not enough to accommodate 12−4=8 negatives. Thus i=2 and the components each have shape (5,5).

For any set W write E(W)=e_opp(W)+e_same(W) and β(W)=e_opp(W)−e_same(W). Write q=−β(K). Summing the signed degree equation (opposite minus same equals four) on K gives net opposite-minus-same cut 16+2q. For a decomposition H−K=C⊔D, summing on the remaining vertices yields
```
        β(C)+β(D)=2(|C|+|D|)−8−q .                         (1)
```
Also, if m=|C| and n=|D|, the zero-sum vector n·1_C−m·1_D gives
```
        2[n² E(C)+m² E(D)] ≤ 3mn(m+n).                     (2)
```

At r=12 the two ten-vertex blocks have β(C)+β(D)=32−q≥30 since i=2 implies q≤2. Inequality (2) gives E(C)+E(D)≤30. Equality requires no same-color edge inside either block and the test vector to attain eigenvalue +3. Each block is therefore 3-regular bipartite with 5+5 sites. Index the five positive rows of its cross matrix by their two missing negative columns. These pairs are distinct, since a repetition gives three common neighbors. Each column is missed twice, so the five missing pairs form a simple 2-regular graph on five vertices, a 5-cycle. Rows with consecutive missing pairs already have two common negative neighbors inside the block. Each row still needs a neighbor among the two negative roots. Choosing one for each row would give a proper two-coloring around the odd cycle, a contradiction.

**The norm-26 case.** Put r=13; the bounds above leave precisely two components. If i=0, their positive counts are 6 and 7; a component with six positives permits at most three negatives. With n≥3 and nine negatives in all, the shapes are therefore (6,3),(7,6). Every negative requires its four opposite neighbors inside the component, so the internal edge counts are at least 12 and 24. Inequality (2) fails: 2(13²·12+9²·24)=7944>7722=3·9·13·22.

For i=1 or 2 the root value q is at most 2. This is immediate at i=2. At i=1 the three negative roots do not form a triangle: this is part of the unit-026 shore theorem, or can be seen directly by adding D1_T for such a triangle T, D=3I−A. The resulting charge-three field would have norm 26+39−42=23, less than the absolute coordinate sum 33. Here A²=12I−A+2J gives ||D1_T||²=39, and f·D1_T=7∑_T f=−21.

At i=1, the two positive counts must be 6,6, and the negative counts are 4,6 or 5,5. At i=2 each color splits 5,6. Thus block sizes are either 11+11 or 10+12; in the second case the larger D is always (6,6). Since (1) gives β(C)+β(D)=36−q≥34, the equal-size case violates (2), which would require their total edge count at most 33.

A (6,6) block has at most 22 opposite-color edges: each of the 15 row pairs has at most two column witnesses, whereas 23 edges would require at least 5·binom(4,2)+binom(3,2)=33 witnesses by the most balanced degree sequence. Thus β(D)≤22. In the 10+12 case inequality (2) says 144E(C)+100E(D)≤3960. If q≤1 then β(C)≥35−22=13 and E(C)+E(D)≥35, which gives at least 3500+44·13>3960. If q=2 and E(C)≥13 then it gives at least 3400+44·13=3972>3960. It remains to rule out E(C)≤12 when q=2.

For i=2 the small block is (5,5). Its two negative roots are adjacent because q=2 forces both same-color root edges and no opposite-color root edge. Its five positives therefore send at most 5+1 contacts to these two roots; each needs at least four opposite neighbors, forcing at least 14 internal opposite-color edges.

For i=1 it is (6,4). Each of the four negatives needs at least three positive neighbors in C, so E(C)≤12 forces exactly three at each and forces each negative to see the unique positive root. Each of the six positives in C then sees at most two of these negatives by common-neighbor counting with that root, and hence exactly two. Each must therefore meet at least two of the three negative roots. But q=2 forces exactly two edges between the three negative roots and no opposite-color root edges. The three pairs of negative roots have at most 1+1+2=4 common-neighbor slots in total, insufficient for the six positives. This proves the theorem.

The conclusion describes cuts, not existence: it does not exclude a support merely because it has a degree-four vertex whose four neighbors isolate it.
There is in fact exactly one singleton and exactly one other component after such a deletion. A singleton must be adjacent to all four roots, all of the opposite color. Two such singletons would share all four neighbors, impossible. For independent shores, at most 12 edges out of K remain after servicing the singleton, whereas two nonsingleton components would need at least 16. For r≤13, reverse signs so K is negative. The remaining positives number at most 12, and each nonsingleton component needs at least six of them. Two would require r=13 and exactly six positives per component. On these six positives at most three negatives per component could choose their four neighbors, not enough for the nine negatives outside K. The other component is nonempty because K is a separating set.

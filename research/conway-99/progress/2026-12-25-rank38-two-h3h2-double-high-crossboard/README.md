# Three slots for each nonadjacent double-high, double-root board share the same 37 budget; an injective cross-axis rectangle graph

Zhang, Yongxian

Continue on the rank-38 seven-mark face. Let A count actual adjacent H3–H2 source pairs of the [37-per-022 theorem](https://github.com/mxym/math/commit/4ab154f2c77fb692832e106b4e1165782e6d009f). The new class B consists of genuine radius-eleven co-positive 337 pairs having two nonadjacent height-three high sites x,t **each adjacent to both original positive roots**. Their two positive roots are the two common neighbors p,q of x,t, and x,t are the common neighbors of p,q. For a single physical unoriented axis f let A_f be its first class and D_f the number of *occupied* unordered (f,P,{x,t}) boards of the second. Write m_j for the number of actual source pairs at board j (the second class total is the sum of the m_j, not D). Then
```
D_f ≤ 9,       A_f + 3D_f ≤ 37  (per actual 022);
A + 3Σ_f D_f ≤ 14,208          (whole seven-mark face).
```
No bound of three on m_j is asserted. Regardless of all those multiplicities, **at least 195 actual short 337 pairs** are outside the union of both source classes. More usefully the proof gives a joint incidence inequality on the actual other short sources, with no tariff for formal residue coincidences. This does not cover double highs which see only one original root at one or both high sites, or the full radius-eleven population.

## Shared real common-neighbor budget

In the new class the receiver w=d−d_x−d_t has charge two and squared norm 32 by the [double-high theorem](https://github.com/mxym/math/commit/63c030961cee827741bcb4488bebd64d46ebd895). At each p,q its value is h−1, so both root heights are ≤2 and are ≥1 here. No other site can be a positive double of d (there are already two). A height-four site that is an old negative is impossible; one that is an old zero would be a third positive double. Thus this f, just like an axis supporting A, has no height four. The signed shores of f are independent on the seven-mark face.

As in the 37 theorem, let H be the number of all height-three sites, n=11−H the number of blind sites, and z_x the blind degree for each of the H sites. Every z_x≥1 since the eight exterior neighbors of a height-three site have height sum seven. The number of A-sources centered there is at most b(z_x) where b at z=0…8 is (0,0,4,7,10,2,0,0,0). Each pair x,t giving a D board consumes **both** of its actual common-neighbor incidences in the nonblind exterior set (the real p,q). There is only one board for this unordered pair, since P is determined. These two incidences per board are disjoint from incidences counted in the blind set and the two signed shores. Consequently
```
Σ binom(z_x,2) ≤ 2 binom(n,2),
2D_f + beta(Σ z_x,n) + 2 beta(3H,11) ≤ 2 binom(H,2).
```
For beta the balanced binomial sum, the second line counts incidences keyed by an **unordered high pair and one actual common neighbor**; the same root appearing on multiple high pairs is neither collapsed nor charged twice to the same slot. Using the exact per-high A budgets, the upper bounds on A_f at D_f=0,1,...,9 are 37,34,31,26,20,20,16,12,8,4, respectively. These upper bounds are not claims that those counts are achieved. In particular A_f+3D_f≤37, and [L022≤384](https://github.com/mxym/math/commit/40bc60b5e833cac51d49154baa84c1cc9ac98b4f) gives the total.

## Reverse charge into other physical short pairs, with no cross-f collision

At any occupied B board, fix an orientation of its physical f. Two distinct sources give four actual 337 fields b,b+f,c,c+f, with the same positive P. Their other difference g=c−b is a genuine signed neutral line with disjoint support from f. By the [root-rectangle theorem](https://github.com/mxym/math/tree/main/research/conway-99/progress/2026-12-21-same-positive-337-low-contact-single-use), its half-width is at most 25−11=14. It is nonzero and gives two physical short sources, the g-edges {b,c} and {b+f,c+f}. Neither belongs to either A or B. Indeed at each of the two hats x,t, all original fields are negative and see both old positives. Each has four negative neighbors, three in the currently selected f-shore. So identically f-oriented starts have just one other negative neighbor of each hat; switching between those starts can give g-height at most one there. On the same original P, an A source must have its height-three high at one of these two hats, and a B source at both. No assumption that g's other old sites are nonblind is needed to place these edges in the full short-pair inventory.

The unordered pair of g-edges uniquely determines the charged rectangle **across all** initial f, all P and all source boards. Its two genuine edges have the same physical g and same P. Choose an orientation of g; in each edge take the uniquely determined initial 337 which is negative on the positive g-shore. The difference between the two recovered starts determines the physical unoriented f. The two f-edges are then the two aligned crosses; reversing g exchanges them, not the rectangle. The two hats are already determined by the recovered P. Thus the inverse is injective on the unordered pairs of distinct occupants of every B board; individual g-edges themselves need not be unique to a rectangle.

Form the simple graph with vertices the N actual short source pairs outside A and B, adjacent when their unordered pair receives such a rectangle. It has exactly Σ_j binom(m_j,2) edges. This graph contains no clique of size six: on a clique all vertices have the same g,P, hence can be identically oriented. Their initial 337s have ordinary square 37, and each pair of them differs by an actual 022, giving ordinary product 26. In the [original six-dimensional rank-38 residue space of square determinant](https://github.com/mxym/math/commit/5065c5800267bbfb8f4c91047ba75bc6056f60ea), the Gram for the scaling 9u·v−11a(u)a(v) has diagonal 234 and off-diagonal 135 (charge three). On six vectors this is 99I+135J, nonsingular modulo seven with determinant 6, a nonsquare. A full-rank Gram in a six-dimensional space of square determinant cannot have this square class. Consequently by Turán's bound
```
Σ_j binom(m_j,2) ≤ binom(N,2)−beta(N,5).
```
The right side may be sharpened to a sum of the five-part Turán bounds separately on the actual (P,g) vertex groups. In particular no multiplication by the number of possible second directions is being made.

Finally binom(m,2)−5(m−3)=(m−5)(m−6)/2≥0 for every integer m. As the [all-short demand](https://github.com/mxym/math/commit/370028d0a0198c81d44cec4abd8ad7a69cfeb109) is at least 17,441 physical short pairs, the two proved joint prices imply
```
5(3,233−N) ≤ 5Σ_j(m_j−3) ≤ Σ_j binom(m_j,2) ≤ binom(N,2)−beta(N,5).
```
At N=194 the left side is 15,195, but the right is 15,054; smaller N only worsens this strict conflict. Therefore N≥195. The equation does not imply an absolute upper bound for all m_j. Run `python3 -I -B verify.py` for the complete finite histogram, determinant and integer checks; the inverse and the exclusion of a six-clique are physical/theoretical.

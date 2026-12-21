# No exchange-12 pair with both common negatives and no shared private zero

Zhang, Yongxian

**Theorem.** In any candidate SRG(99,14,1,2), take two genuine 337s with one positive pair p,q and exchange twelve. If both common neighbors of p,q are negative in both fields, then some private neighbor is zero in both fields. Equivalently the two private omission pairs cannot both be disjoint (A=0). This holds without a rank or negative-triangle assumption, and in particular applies to every exchange-twelve pair when unit026 is absent. It does not rule out the exchange when A≥1.

## The necessary hand shape is independent of negative triangles

The positive roots p,q of a 337 are nonadjacent: if adjacent, subtracting their two station vectors gives norm21 charge one with adjacent negative roots, impossible for a genuine 121. The two common neighbors C are nonadjacent and their two shared roots are already their two common neighbors. Each c∈C has one private mate in each deck, from the triangles through the roots. These four private mates are called special. A special has one neighbor in the private-site union Y; an ordinary private vertex has three. For a hypothetical A=0 both fields choose eight per private deck, the common-private set W has size eight, and the singly negative private set J has size sixteen. The common far negative set T has size thirteen, with four exclusive far negatives on each side. Denote their far union by U.

The usual companion G=b+b′−d_p−d_q of charge four is nonpositive, with −2 on T, −1 on P∪W∪U, and zero elsewhere. Its adjacency sum at each double is zero, so T is independent and anticomplete to every simple negative of G. Write S,R for the two exclusive negative shores of the inputs and m for their equal internal edge count. Each shore of the neutral norm24 difference is a matching (norm24 on any same-sign triangle or three-vertex path gives, after a station shift, the impossible charge-three costs 21 or 35 with two surviving positive endpoints, as detailed in the [earlier A0 proof](../2026-12-21-theta0-r12-A0/README.md)). Counting exterior heights for f=b−b′ gives
```
Σ h=120−4m,    Σ binom(h,2)=60−9m,    exterior size 75.
```
Indeed own-shore degrees are zero or one, and opposite-shore degrees equal four plus own degrees; count all edges and pair witnesses of either sign. Hence the sum of (h−1)(h−2)/2 is 15−5m. Both roots have height four when A=0, using six units of this budget, so m≤1.

For completeness the A0 hand identity in the [low-overlap hand analysis](../2026-12-21-337-low-overlap-r12/README.md) uses no triangle assumptions. Let c_W,c_T denote the C-to-W and C-to-T incidences, e_W the edges within W, and split the total 2m of exclusive own-shore edges as m_Y (both private), m_M (mixed), m_F (both far). Counting the old negative-degree-three rows of J gives
```
48=(4|T|−2c_T)+(24−2c_W−2e_W)+(4−c_W)+2m_Y+m_M.
```
The common negative graph C∪W∪T has e_W+c_W+c_T edges, equal to 37−2r+m by subtraction from either old negative shore (each has 45 edges and the two exclusive shores have the same contact sum to the roots). Eliminating terms yields c_W=6+m_Y−m_F. As c_W≤4 and m≤1, necessarily m=1, m_F=2, m_Y=m_M=0, c_W=4. Thus each exclusive sign has one edge, entirely far, and all four C mates are in W. In particular a triangle of a root and two zeros of one field is impossible: its two private sites would both be negatives in the opposite field's exclusive shore, an own edge in Y. These conclusions use neither θ=0 nor cleanliness against positive-zero-zero triangles; only the original common negatives and A0 were assumed.

## Exact certificate allowing negative triangles

Use the same fifteen colors as the [earlier A0 proof](../2026-12-21-theta0-r12-A0/README.md) (in order p,q,C, then 00,01,10,11 membership words in each of the p-private, q-private, and far places). Their populations are 1,1,2,0,4,4,4,0,4,4,4,50,4,4,13. The generator includes all rooted eigen-equation degree margins and all allowable mate pairings of each neighborhood. It enforces the hand-derived prohibitions: C does not meet singles J, doubles T do not meet simple negatives or T, and no within-exclusive-sign edge involves a private site. The unconditional [negative-triangle theorem](../2026-12-20-337-negative-triangles.md) states that each negative triangle sees each positive root exactly once and that the negative triangles of each individual field are vertex-disjoint. Thus the checker allows both fields to have negative triangles, requires those root-contact counts on each permitted negative triangle, and allows at most one such triangle per center for each marking separately. It uses neither the anticompleteness result requiring no026 nor any population inequality involving negative triangles.

The exact count, edge and triangle consistency, and undirected pair-witness rows are identical to the earlier A0 proof (actual center star generation and wedge diagonal factor are repeated below). The total far triangles is 85, so the observation row has RHS 255; two exclusive internal degree sums agree, and the internal sum on one sign shore is exactly two (m=1). The integer certificate below is entirely equalities: each of the 15,500 admissible local star columns has score ≤0, whereas their required graph-wide sum is **+189**. Run `python3 verify.py` (standard library) to verify these claims, without calling a solver.


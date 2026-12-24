# Three same-positive Fano exchanges per labelled 121, with a charge to true 026 when a label repeats

Zhang, Yongxian

No rank, absence, or triangle assumption. All counts below are physical. Let H count actual same-positive r=7 pairs of 337 fields, B count true 337 fields, G121 count true positive-charge 121 fields, and N026 count oriented true neutral-unit 026 fields. Then
```
H ≤ min(floor(B/2),18G121,6G121+30N026).
```
The first term is the global same-positive Fano matching (998773d7). Unlike the earlier fixed-label theorem 4b98843e, the other two prices allow 026. They do not imply whole-graph nonexistence.

Fix the unique common 121 lift f of an exchange. If P={a,i} is the common old positive pair, a is one of the main positive edge endpoints of f, i one of its three isolated positives, and Z is the complementary positive triple, containing the other main endpoint z. There are six such labels P. For the associated Fano line F, write U_F for its 14 signed support stations, and I_F for its 15 blind stations. Z lies in I_F; all 26 sites of V_F=U_F ∪ (I_F minus Z) are f-zero. All of these are nonadjacent to Z since I_F is independent and anticomplete to U_F. At a fixed f the unoriented line determines both 337 endpoints by subtracting the two Hoffman indicators, and hence the entire exchange and its P.

For two different exchanges with exactly the same f,P, the preceding six-seat argument (4b98843e) implies *all four* cross Hoffman intersections are at least five. By the rank-free six-table classification (a72f90bc), and the already known rank-free bound |I_F∩I_G|≤5 (2026-12-20-norm14-all-intersect-orthogonal-ten.md), the only possible table is 7,7,9,9, with
```
|I_F∩I_G|=5, |U_F∩U_G|=4, |I_F∩U_G|=|I_G∩U_F|=2.
```
The 7,9,9,14 table would require six common blind sites; equivalently true Hoffman 22-sets cannot have intersection 14. Consequently |V_F∩V_G|=5−3+4+2+2=10.

**The three pools for fixed f,P.** A zero of f sees 0, 1 or 2 positive neighbors. The only three zeros seeing two are the exceptional zeros associated to the three pairs of isolated positives: the positive-edge endpoint's pair codegrees are all used up by the independent 16 negatives, while each pair of isolated positives has one negative common neighbor. No zero can see three positives (the near-neighbor lemma in 2026-12-20-cost21-six-exceptional-dark-witnesses.md). The two main positives each have six zero neighbors, the three isolated ones eight, for 36 incidences. Thus of the 78 zero sites, 3 see two, 30 see exactly one, and 45 see none. A site in V_F avoids Z, so it either is among the six zeros seeing only i, among the six seeing only a, or among the 45 seeing no positive. There is no exceptional zero on both a and i. The elementary Fano decomposition gives exactly one neighbor on each signed shore and three blind neighbors at every visible point. Both a and i are visible. Of their three blind neighbors, i has none in Z and a has exactly its main mate z in Z. Consequently U_F occupies (2,2,10) seats in the three pools in the order i,a,neither; I_F minus Z occupies (3,2,7). The unsigned footprint V_F occupies (5,4,17).

If four such exchanges existed, their six pairwise intersection sizes would sum to 60. The 20 incidences in the first six-site pool already cost at least 4*binom(3,2)+2*binom(4,2)=24 pair-intersections, the 16 incidences in the second six-site pool at least 2*binom(2,2)+4*binom(3,2)=14, and the 68 in the 45-site pool at least 23. These three disjoint pools alone cost 61>60. Therefore the multiplicity m(f,P) is at most three. Summing gives 18G121.

**Pricing the additional sources via actual 026.** For a fixed pair of distinct Fano lines F,G occurring at some common (f,P), let W=I_F∩I_G and D=(I_F∪U_F)∩(I_G∪U_G). The true sizes are 5 and 13. Every z in W is nonadjacent to every site of D other than itself. The principal positive z in Z is one of W. Its mate a has at least two neighbors in D besides z: the V footprints of F and G each occupy four of the same six private a-neighbor seats, with intersection at least two. For a fixed z the sum, over all neighbors a of z, of their neighbor counts in D minus {z} is 2*12=24 by μ=2. So at most 12 candidates for a for each z. At a fixed physical principal edge az there are at most two 121 reflection directions. Their dark six-cycles are vertex-disjoint; the two reflected fields of a single direction have disjoint triples of isolated positives, and triples of different directions are likewise disjoint (the all-rank two-direction theorem and the six-exceptional-dark-witnesses description). Each eligible f must use two isolated positives from the four sites W minus {z}. There are therefore at most two eligible f for az, hence at most 5*12*2=120 per fixed F,G. The choice P is already determined by f and F.

The two entries 9 of the physical cross table yield two *distinct* true unoriented norm-26 differences. Indeed the rank-independent unique endpoint-pair theorem for nonzero differences of Hoffman indicators (unpublished-neighbor-sieve/shared-norm-18/global-coclique-sidon.md) recovers each unordered endpoint pair; every endpoint has at most one Fano partner (marked-coset-shells/README.md). Thus a given **actual unoriented** 026 can pay at most one distinct line pair F,G, and each qualifying pair consumes two. There are at most N026/4 such pairs. Counting repeated (f,P) exchanges therefore yields
```
Σ_(f,P) binom(m(f,P),2) ≤ 120 N026/4 = 30 N026.
```
Using m≤1+binom(m,2) and at most six labels per f proves the other asserted price. None of the conditional payments is added to a different matching or interpreted as a count of all repeated four-neighbor slots.

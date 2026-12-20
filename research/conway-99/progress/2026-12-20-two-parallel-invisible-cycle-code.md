# A common invisible undirected cycle code for the two parallel six-grid roots

Zhang, Yongxian · 2026-12-20

This strengthens the [common-cycle-kernel note](./2026-12-20-two-parallel-common-cycle-kernel.md). Keep its notation: X,Y are the two five-prism high groups; Z is the third wing, the triangular expansion of a cubic edge-coloured multigraph G on ten vertices; c counts its components and a counts components whose orders are divisible by four. Let B be the 60 by 30 high–low incidence, C the ordinary cubic adjacency on the 30 half-edges of G, and H the 30 by 30 indicator of equal physical hue. On integer entries
```
B^t B = 12 I + 2 J − C − C² − H.
```
This is the low-low block of the SRG equation; two low sites meet a home-grid vertex exactly when their physical colours agree, including on the diagonal. Every high vertex meets five low sites, one or two per physical colour: one its own colour and two of each other. Every low site meets one vertex from each of the ten high prisms.

## Linear code, no hidden quotient

There is a binary linear subspace L of **actual undirected cycle subsets** of G, with dimension at least (3+c−a)/2 and trivial intersection with the 2-dimensional plane of physical two-colour factors. For every b in L, in each high prism i, the six counts d_x(b) of low contacts lying over selected edges all have the same parity alpha_i(b). The alpha_i are linear forms on L. In each of the two wings the five forms sum to zero. To see this, lift any basis of the common-cycle-kernel quotient. Its parity on a site of hue h in prism i was alpha_i+beta_h with beta shared by both wings. Adding the union of two physical matchings to a cycle adds their hue indicator to the high-site parities, since the high site sees one low contact of its own hue and two of each other. The three nonzero even-weight physical three-bit functions exhaust the nonzero possibilities modulo the constant function. Thus choose a physical two-factor (possibly empty) for each lift killing its relative hue function; span these corrected lifts. They stay independent modulo the factor plane. The colour-free specialization of the full idempotency identity in the common-cycle-kernel note forces even total alpha in each wing. Thus rho(b)=number of ones among the ten prism alphas is at most 8, and is even.

For this code the length here means m=number of selected contracted edges in b, not its half-edge support size 2m. Write m_h for the counts in the three physical colours. At each contracted vertex at most two edges can occur, and even degree forces 0 or 2, so exactly m contracted vertices are active. Let e_v be the active indicator. Write b_z for the indicator of a selected half-edge. Over the integers, (Cb)_(v,h)=2e_v: the other two sites at v contribute 2e_v−b_z and its matched station contributes b_z. Hence, for z=(v,h) with mate at w, the station sum, the first two moments and the pair count are, exactly,
```
sum_{high x adjacent z} d_x = (B^t B b)_z
     = 12 b_z − 6 e_v − 2 e_w + 4m − 2 m_h ;
sum_x d_x = 20m ;
sum_x d_x² = 8m + 8m² − 4 Σ_h m_h² ;
sum_x binom(d_x,2) = 4m² − 6m − 2 Σ_h m_h² .
```
For example b^t C b=4m, and b^t C²b=12m. For a single high prism, sum of the six d_x is exactly 2m. If all entries are even, its contribution to the pair count is m modulo 4: write d=2q and 2q²−q ≡q modulo 4. If all are odd, its contribution is 3m−1 modulo 4: write d=2q+1 and 2q²+q ≡3q, with sum q=m−3. The total pair count above is 0 modulo 4, since Σ m_h² ≡m modulo 2. The two residues therefore imply
```
rho(b) ≡ 2m  (mod 4).
```
In particular the ten-bit words alpha(b) form a self-orthogonal binary code: polarize the congruence for b,b' and their symmetric difference. No injectivity of alpha is asserted.

## Minimum nonzero cycle weight at least five

A selected station z has ten high neighbours, one per high prism; among their d_x exactly rho are odd. All even entries are at least 2 (they contain z), odd entries at least 1. At an unselected station the sum is at least rho. Thus selected z has station sum at least 20−rho, unselected at least rho. G has no loops. A 2-edge cycle is a double edge of distinct colours: the station sum at its selected site equals 10, impossible since rho≤8. A 3-edge cycle is a triangle with all three colours. Its selected station has sum 14, forcing rho≥6. The three active vertices have three unselected half-edges, at least one leading to an inactive vertex by parity; there the unselected site's sum is 4, contradiction. For m=4, each m_h≤2 and Σ m_h²≥6. The pair count is at most 28. In an even prism the six counts sum to 8, so their pair count is at least 4; in an odd prism it is at least 3. Summing over ten gives at least 40−rho≥32, contradiction.

## Exact shape of every weight-five word

Since a colour is a matching on the five active vertices, its size is at most 2. The counts are (2,2,1), up to colour permutation. The total pair count is 52. In an even prism six entries summing to 10 require at least 5 pairs (equality precisely at 2,2,2,2,2,0); an odd prism requires at least 6 (equality at 3,3,1,1,1,1). Hence 52≥50+rho, and rho≡2 modulo 4 forces rho=2 exactly. The two odd prisms are in the same wing, and every prism attains its respective minimum. At one of the eight selected stations of a doubled hue, its station sum equals 20. The eight even high neighbours there have d=2, and among the two odd neighbours, one has d=3 and the other d=1. At each of the two selected stations of the singleton hue, both odd neighbours have d=3, since the required sum is 22. Equivalently the eight even prisms induce eight perfect matchings of the ten selected stations (through their five two-site contacts); across the two odd prisms four triples occur, each containing exactly one singleton-hue station.

**Clarification about the triples.** The two ends z,z' of a selected edge are adjacent low stations, but their third, common neighbour is the unique home-grid point of their equal physical hue, so their high common-neighbour count is zero. Equivalently (B^t B)_(z,z')=2−1−0−1=0 since they have no low common neighbour. Thus no triple can use both singleton-hue stations. Each of the four triples uses one and the eight nonsingleton stations occur once among them. Within either odd prism the two triples are disjoint because a low station meets that prism once.

This is a necessary condition on the full pair of high wings, not an elimination of any of the 69 candidate third-wing colour models by itself.

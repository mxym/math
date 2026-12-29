# The two zero caps of a 230 positive pair: a square involution and actual short receipts

Zhang, Yongxian

For charge-positive genuine 230s let r(Y,Z)=30−Y·Z and Q be the count of (field, unordered nonadjacent positive pair, specified common zero cap). Write H00 for the count of (field, unordered positive pair) for which **both** actual common neighbors are zero. Thus H00 counts field records, not squares, and contributes 2H00 to Q. Write Mk for the size of any maximal matching of distinct 230s which share at least one positive station and have r≤k; no mother is used twice. The following are physical inequalities:
```
all ranks:  H00 ≤ 8316 + 12 M17.
rank 38:    Q ≤ 74844 + 12 M17,        Q ≤ 41580 + 12 M18.
```
The first line has no absence assumptions. If no common-positive pair has r≤17, any physical square in either direction has at most two of its specified records, and the two-record case gives an actual 020, 022 or 024 containing that alternating square. The last two lines use the six-dimensional square-determinant quotient, not a formal bound on all 036s. In original coordinates Q=8316·344 a2643. These lines alone do not exclude either no-127 support.

## The reflected square (rank-free)

For a positive pair p,q with both caps zero, p,q are nonadjacent, because every positive edge has a negative cap. Their two common neighbors u,v are nonadjacent since otherwise an edge would have ≥2 common neighbors. S={p,q,u,v} is an induced square. Put D_S=Σ d_x over its four sites. It has charge 4, squared norm 60, and D_S·Y=7Σ_S Y+16=30. Hence Y*=D_S−Y has charge 2 and norm 30 and by [all-230 purity](../2026-12-28-230-disjoint-tricolour-bridge/isolated_stock.md) is a genuine 230, without any palette restriction. D_S is 1 on S, so Y* reverses the positive and zero diagonals. This is an involution; a record has exactly one reflection.

An outside site cannot see two opposite vertices since their two common neighbors already lie on S. Each of the four square edges has a distinct outside cap. The other 40 sites touching S touch exactly one of its vertices (10 in each group); 51 outside sites are blind to S. D_S takes respective values −2,−1,0 there. Purity of both fields forces all four caps to be negative in both; on the 40 single contacts their values are complementary in {−1,0}; on the 51 blind sites they are negatives of one another. All positive sites beyond the two on S are in the blind class. Thus each Y has exactly **two positive and two negative** blind sites, the latter being the extra positives of Y*.

Keep only reflection orbits at S such that both members belong to a family with no common-positive pair at r≤17. Orient each orbit Y_i positive at p,q. For different i,j, r_ij≥18 and the two cross half-distances are 30−r_ij. Indeed the difference Y_i−Y_j* is Y_i+Y_j−D_S and its norm is 60−2r_ij. It is nonzero: on S it is +1 on p,q and −1 on u,v. A neutral integral field of cost ≤24 is unit: a double or larger would shift at its site to charge-one cost ≤19, below 21. At a blind site two Y_i,Y_j of the same nonzero sign would give a double in the cross difference. Opposite signs give a common positive of Y_i,Y_j* or Y_i*,Y_j at half-distance ≤12, also impossible. Consequently the four-site blind supports of the oriented Y_i are mutually disjoint.

The distance on the binary 40-tip words of two Y_i is 2(r_ij−4), since their disjoint blind supports contribute 8 to their squared distance and their diagonal and caps coincide. For three orbits this is ≥28 for each of three pairs, while each binary coordinate contributes at most two to the sum of the three distances: 84>80. Therefore ≤2 orbits remain on a square; two orbits mean two records **per diagonal, four in total**.

For two orbits the true unit ε=Y_i+Y_j−D_S has its alternating signs on S, vanishes at the four caps, and has eight nonzero blind sites. On each of the four groups of ten single contacts, their signed sum in ε must be −2 (at a positive root) or +2 (at a negative root): apply Aε=−4ε and subtract the two opposite-sign square neighbors. Thus ε²≥4+8+8=20; being even and ≤24 it is actually 20, 22 or 24. More precisely the sum of the four roots' internal same-sign degrees in ε is (ε²−20)/2. Selecting the record at the other diagonal only negates ε. This is a real short field, not one new axis globally per square.

There are 99·84/4=2079 physical induced squares: each of the 4158 unordered nonedges is the diagonal of just one. Every removed 230 is in at most three square reflection orbits because its single-field Q≤6−3e and each orbit consumes both caps, where e is its actual positive-edge count; see the cited [single-field degree census](../2026-12-28-230-disjoint-tricolour-bridge/isolated_stock.md). Delete the 2M17 matched mothers. At each square discard every orbit with either endpoint deleted, namely at most 6M17 orbits across the graph, or 12M17 oriented records. The remaining reflection orbits satisfy the upper bound of four records on each square. This proves the first inequality. Without this extra discard, the unmatched family need not be closed under reflection.

## A single specified zero cap, including the other cap's two possible signs

Fix an induced physically labelled p−x−q, with p,q positive and x zero in every member of a family. Besides the second p,q cap s, let a,b be the unique triangle caps of px and qx. These three vertices are distinct; s is nonadjacent to x, since both p and q are common neighbors. The site s cannot be positive (the positive shore is a matching). If a were positive the positive pa edge would have the zero cap x; similarly b cannot be positive. After the 3 roots and these 3 special sites, there are respectively 11,11,10 neighbors exclusive to p,q,x and 61 sites touching none of these roots.

For m mothers let c,u,v be the respective counts negative at s,a,b. With C_n(z) the balanced minimum sum of n integral squares with sum z, the square of their sum is at least
```
2m²+c²+u²+v²+C11(8m−c−u)+C11(8m−c−v)
               +C10(6m−u−v)+C61(2m+c+u+v).
```
This uses the signed neighbor sums −8,−8,−4 at p,q,x and total mass −22 per field. At minimum half-distance d, its square equals (30−d)m²+dm−2Σ_{i<j}(r_ij−d). At d=19,m=6, integer minimization gives zero excess, hence all 15 pairs would have radius 19. In the [rank-38 finite Gram quotient](../2026-12-29-230-two-positive-short-pairs/README.md) the six centered fields have diagonal 1, common off-diagonal 3. Its determinant (−2)^5·16 is 6 mod 7, a nonsquare, impossible in the six-dimensional square-determinant space.

At d=18,m=10, the total excess is at most five. Start from the ten-by-ten finite matrix with diagonal 1 and off-diagonal 4. Each integral unit of excess subtracts one from both entries of an unordered off-diagonal pair. The verifier enumerates all such weighted graphs up to five units, modulo just first-appearance labels and identical resulting graphs. Its parents always allow every unordered edge between used vertices, every old/new edge, and a new/new edge, including repeated edges. Following any ordered insertion sequence, label new vertices in order of first appearance: thus no pattern is missed. In all 1680 matrices the rank exceeds six. By taking subsets, the fixed path caps are 5 at d=19 and 9 at d=18. The 8316 physical unordered-end paths are counted once each. Deleting any matched 230 removes ≤6 such records, proving the two stated Q tariffs. The family retained here does not require reflection closure.

## Relation to the genuine 036 double histogram

Use the [signed 036 switch](../2026-12-28-genuine230-disjoint/raw036_hist.md). For a genuine Y and a nonadjacent positive pair p,q the signed field d_p+d_q−Y has exactly two positive doubles and its number of negative doubles is the sum of (i) the number of these endpoints matched within the four-positive graph and (ii) the number of their common zero caps. This is a bijection into the indicated signed slice. Let V1,V2 count the 230s with one and two positive edges; let s=N22 be the signed two-positive/two-negative double cell. With both endpoints isolated, its records are exactly H00. With one endpoint matched, a record uses a zero cap and belongs to a one-edge 230, contributing at most 3V1 by the per-field Q bound. With both matched the field has two positive edges, for which Q=0, and there are precisely four such nonedge pairs per field. Hence
```
       H00+4V2 ≤ s ≤ H00+3V1+4V2,
       s ≤ 8316+12M17+3V1+4V2.
```
This is not an assertion that the unknown signed histogram cell s is a single original-221 coordinate or that H00=Q/2.

Reproduce with Python standard library: `python3 -IB verify.py`.

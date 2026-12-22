# Tighter short-side packets for native 337 rectangles: at most five and three

**Zhang, Yongxian.** On the rank-38 terminal-six palette the previous oriented carrier packet maxima 6 (a true 020 short side) and 5 (a true 022 short side) improve to **5 and 3** respectively, independently of T_native and of the total 022 stock. Counting real rectangles, this means 2R10≤4Y10 and 2R11≤2Y11. With the [long-diagonal composition](https://github.com/mxym/math/commit/906c85b0b5bf0c289e8d6728f89130f1517593bf) the [four lowest exhaustive deficit ceilings](../2026-12-22-337-first-four-nonnative/README.md) imply these unconditional requirements:

| True 337s B | nonnative co-positive pairs of radius ≤20, at least |
|---:|---:|
| 99,381 | 30,596 |
| 99,382 | 30,005 |
| 99,383 | 28,820 |
| 99,384 | 28,229 |

These are demands, not a further exclusion at those numbers.

### Actual seats in the packet

Fix an oriented short signed line f of exchange radius s=10 or 11, a common positive root pair P={p,q}, and the original signed residue of a starting 337. Let b_i,b_i+f be m different physical pairs with these three data. All b_i have the same signs on the two f-shores (start negative on the +1 shore and zero on the −1 shore). Therefore b_i−b_j is native and disjoint from f. For i≠j its exchange radius is a multiple of seven and ≥10, but ≤25−s since the genuine co-positive pair b_i,b_j+f has combined radius. Thus all b_i−b_j have exchange radius 14. Each unordered pair of such realizations makes an actual rectangle. The packet framework and old 6/5 caps are [proved in the previous physical bound](../2026-12-22-337-nonnative-low-deficit/README.md).

Besides p,q and their two common negative hats, there are two private 12-decks, each with exactly four zeros, and 71 far seats, of which seventeen are negative. Let a,b denote f's one-shore heights at p,q; denote a+b by H. Outside the changing support, define the **defect block** of a starting field to be its private zero seats together with its far negative seats. These are actual labelled graph vertices. In the two private decks it chooses 4-a,4-b out of 12-2a,12-2b; in the far deck it chooses 17-s+H out of 71-2s+2H. Thus its block has size 25-s, on 95-2s available seats. Between two starts the Hamming distance is 28, all carried by these seats; changing zero/negative convention in the private decks does not change Hamming distance. Each pair of blocks consequently intersects in exactly 11-s sites.

* s=10, m=6: six 15-subsets on 75, pairwise overlap one. Their union size is ≥90-15=75 by elementary inclusion-exclusion; equality forces every seat used and none used by more than two blocks (occupancy k≥3 makes k-binom(k,2)<1). There is exactly one double seat per pair. In a private deck with height a the number of doubles is 6(4-a)-(12-2a)=12-4a, and the number of singles 2a. In the far deck the double and single counts are 4H-9 and 60-2H, respectively. Thus 0≤a≤b≤3, H≥3, exactly six height cases.
* s=11, m=4: four disjoint 14-subsets. Each private deck forces 4(4-a)≤12-2a, hence a,b≥2. Together with the four-private-zero cap, 2≤a≤b≤4, exactly six height cases. The used sizes in these three residual decks are 4(4-a), 4(4-b), 4(6+H), respectively, and the unused sizes follow by subtraction. A larger packet would contain four starts, so it is excluded too.

### The fifteen-cell projection

Use cells p,q,hats; in each of the private p, private q and far decks split four ways: f-positive, f-negative, and the two defect multiplicities (once/twice at s=10, once/never at s=11). Their sizes are now known exactly. Two integer fields are constant on these cells. The first is f, with Af=-4f. The second is L=Σ b_i+3f at radius 10 (charge 18) or L=Σ b_i+2f at radius 11 (charge 12); it satisfies AL=-4L-2·charge(L). At s=10 its labels are 6,6,-6 on roots/hats; -3 on all changing seats; -5,-4 on private single/doubles and -1,-2 on far single/doubles. At s=11 they are 4,4,-4 on roots/hats; -2 on changing seats; -3,-4 on private used/unused and -1,0 on far used/unused. These values follow by summing the starts, not from any assumed symmetry between them.

For every nonroot site with p/q contacts ε_p,ε_q and h hat neighbors, its private-p and private-q neighbor totals are 2-ε_p-h and 2-ε_q-h by common-neighbor counts with the roots. Hats are nonadjacent because they already share both roots. Enumerate all nonnegative memberships satisfying those private totals, the degree 14, available class sizes excluding the site itself, and the two displayed eigenfield equations. The roots' profiles are prescribed. No additional within-shore independence, budget cutoff, bipartite mask-filter or link matching is required by the verifier.

With class sizes n_j and a profile d of a site in class i, sum population, edge reciprocity and the two-walk identity over the hypothetical sites:
```
 Σ[i=j]=n_j,    Σ([i=j]d_k−[i=k]d_j)=0,
 Σ(d_j(d_k−[j=k])+[i=j]d_k)=2n_j(n_k−[j=k]).
```
The last identity uses A²=12I−A+2J. In each of the twelve cases an integer row combination is nonnegative on *every* allowed local profile but has a strictly negative required sum. Replay `python3 verify.py` (standard library only); `rays.json` contains all integer multipliers. The larger relaxed model is deliberate: no independence of the 6 or 4 assigned fields beyond the physical input/derived cell counts is assumed.

### Prices

From the nonnative short-exchange proof write D_t=Σ(t−radius), Z≤1612Δ, and Y_s for the actual nonnative count at radius s. The improved long credit gives 2R10≤2Y24, 2R11≤m_25Y25 with m_25≤7, or ≤1 if G022/2=1. Each realized rectangle has two short sides; the new packet maximum minus one bounds partner multiplicity. Combining the two prices exactly as in the long-diagonal note, the coefficients at s=10 and s=11 are bounded by 14 and 95/7 at t=20, and by 19 and 111/7 at t=21. Thus the maximum coefficients are **14 and 19** respectively, already using just the unconditional m_25≤7. Hence D_t ≤ (t−14)Z + C_t Σ_(r<t)Y_r. Use the cited deck lower D20≥ceil((95B−1462·4158)/3), D21≥ceil((167B−2359·4158)/3); the four deficit ceilings are 149,150,152,153. At the separate B≥99381,Δ≤100 controls, at least **10,967** nonnative pairs have radius ≤19 and **59,697** have radius ≤20, without a G022 restriction. Also imposing G335=3 leaves at least **10,473** in the unpriced ≤18/remaining-r19 subtypes (subtract exactly 3·2304 from D20 before division by 14). Do not treat these extra hypotheses as universal.

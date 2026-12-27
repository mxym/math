# Source-size thresholds for absolutely private neutral repeat fields

Zhang, Yongxian

In the actual [seven-family neutral overlap ledger](https://github.com/mxym/math/commit/2900cb0c7d79141d4cf06030150cd7bd20434ce2), consider a rooted ticket (W,p) from two true signed-unit neutral sources f,g of squared sizes a,b in {16,18,20,22,24,26}. A 337 is **not** one of these sources. Write s=a+b and c=||W||². Absolutely private means that this W has **no other issuing root anywhere in the full graph**, not just within the stated subfamily. At the same root W determines the four occupied neighbors and hence the designated founder and its mate.

Let the pair be nonadjacency-only when at least one size is 16 or 18, or when neither size is 26. Then
```
nonadjacency-only pair:   c ≥ 2s−39  => W is absolutely private;
arbitrary pair:           c ≥ 2s−33  => W is absolutely private.
```
More precisely the first test still applies if the actual two source shores have no place whose two negative internal degrees sum to three. The graph can have any number of other 026s, and no size restriction is placed on an alleged competing root.

Indeed u=f−g satisfies ||u||²=2s−c−5, since W=(3I−A)e_p−f−g and ||f+g||²=c+5. For a nonneighboring second issuing root, the [five-station bound](https://github.com/mxym/math/commit/55eff22c4ee964dd21b9504859bd8c73d5f4c5d6) needs ||u||²≥36. For an adjacent second root q the [local two-root bound](https://github.com/mxym/math/commit/761df68b8cfd39bc2a172b4b6bcb49d578abf1e6) needs ||u||²≥30; moreover q is a negative site of both f,g, and their internal negative degrees there sum to three. The 016,018 shores are independent, 020,022,024 shores are matchings, and a true 026 shore has maximum degree two. This rules out every adjacent second root in the nonadjacency-only types. Cost c is odd, norms u² even. The displayed cutoffs give respectively u²≤34 or ≤28.

**Every ticket involving a 016 is absolutely private, against the entire full ledger.** This includes a 016 paired with a true 026 even if 026 path centers are present elsewhere. Indeed s≤42 and a rooted ticket always has c≥45. The same unconditional conclusion holds for *every* pair with s≤42: these types are nonadjacency-only, since types capable of adjacent roots have s≥20+26=46. In particular every 018 paired with ≤024 and every 020 paired with ≤022 is private. With a 016-first founder rule, every extra in each actual 016-occupied slot thus creates a new, absolutely private W; there are 16D different such slots for D physical unoriented 016s by the known no-shared-016-slot theorem. Nothing says all those slots have extras.

The following exhaustive first-private cutoffs are clipped at the physical rooted minimum 45; a cutoff above the maximum of a given pair type merely makes no assertion there. For increasing (a,b), the rows give b starting at a.
```
a=16: 45 45 45 45 45 45
a=18:    45 45 45 45 49
a=20:       45 45 49 59
a=22:          49 53 63
a=24:             57 67
a=26:                71
```
The first remaining non-private candidates in a nonadjacency-only pair at s=44 occur only at c=45,47; at s=46 only 45,47,49,51; at s=48 only 45,…,55. These are **not** existence claims at lower c.

## A single nested source ledger and a real first-use requirement

Choose in every slot one minimum-size source as the founder (fixed tie ordering). This is a separate admissible ledger; it gives the identical total RN = total eligible neutral records minus occupied neutral slots. It need not give the same W, H, R_c, or difference multiplicities as a ledger prioritizing 026 ahead of 020/022/024. In particular the [026 founder-refund prices](https://github.com/mxym/math/commit/4eaf12f9afc1d4d69b0f5907372c8deeea91748c) must **not** be added or applied to this choice of tickets without a new proof.

For K≤24 let P_K be actual eligible directed source records of size ≤K, O_K the actual slots they occupy (including each such slot only once). Exactly P_K−O_K tickets have extra size ≤K, and **both** their source sizes are ≤K. Hence:
* Every one of P20−O20 tickets is absolutely private, with c≤4·20−19=61 by the minimum neutral norm 14. This counts actual first-use fields, not size-20 source occurrences. In fact for all c≥45 every ticket whose two sizes sum to at most 42 is absolutely private.
* For K=22 every such ticket with c≥49 is absolutely private, irrespective of any higher-cost receipts elsewhere; its c≤69. For K=24 replace 49,69 by 57,77.
* For any K=20,22,24, let L_K be the number of those tickets at c below max(45,4K−39), let H_phys[c1,c2] count actual full-ledger first-use W in the stated range. Then P_K−O_K≤L_K+H_phys[max(45,4K−39),4K−19]. No graph-rank or absence assumption is hidden. In particular P20−O20≤H_phys[45,61]. For a completely physical charge-one upper one may replace H_phys by the full sum of the actual charge-one shell populations, or use the published [charge-three/four ticket envelopes](https://github.com/mxym/math/commit/7db931ce74bd2e1a120bc4089f923abb3c5b5cb1). Windows overlap; do not sum them.

One can use the same W only once in the aggregate by defining J as the **union** of the tickets passing either size criterion in the displayed table. If H is the total number of actually issued W and RN all rooted tickets for the chosen ledger, then RN≤4H−3J: J tickets have each used every root of their W; every remaining W has at most four issuing roots by the [rank-free four-root theorem](https://github.com/mxym/math/commit/0edfc4a599a4bd412efa31153597403b863e20e9). The upper per-W cap uses no founder-priority ordering. Conversely the preceding inequalities require populations; they do not by themselves exclude a rank-38 branch or substitute a count of all raw folded cosets.
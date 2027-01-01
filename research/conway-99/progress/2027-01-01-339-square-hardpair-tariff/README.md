# Exact zero-codegrees of four positive sites strengthen the 339 square-transfer tariff

**Zhang, Yongxian.** For the [three-square transfers](../2027-01-01-339-three-square-236-bank/README.md), each fixed genuine 236 pays at most **two marked squares if its positive shore is independent, and one if there is one positive edge**. No restriction on rank or palette. The former independent-positive 339 high-split population H therefore obeys
```
 3H ≤ 2K₀+K₁.
```
Here Kₑ is the stock of original-native genuine 236s with e positive edges. For I′ as in the preceding paper, the independent-positive contribution to the physical hexagon-pair count is at most **2I′+2min(I′,⌊(2K₀+K₁)/3⌋)**. The literal and one-edge 339 terms are unchanged. This replaces, rather than adds to, the previous bank. Neither a positive lower bound for H nor a whole-palette contradiction is assumed.

**Recover two more physical squares from a mark.** Fix a 236 Z and one marked negative square E. Retain the seven positive labels a,b,c,d,e,f,g of the preceding theorem. Let B={a,c}, C={b,d} denote its two hard positive pairs. Each of B,C has two common Z-zero neighbors, using all of its common-neighbor capacity. The pair and its two common zeros form an induced square (the positives are nonadjacent and the two zeros cannot be adjacent with two common neighbors). Write Q_B,Q_C for these squares. Each of their zero witnesses has **exactly** that pair as its positive neighbors. Indeed the four private positives a,b,c,d give the earlier four-row table, while the three positive edge caps e,f,g see no roots of the original twelve-component beyond their two corners of E.

These are precisely the two other squares of the original twelve-component K, not merely extra four-cycles: in its eight high colorings, the two zeros seeing a,c join them in one physical square, and likewise for b,d. The two pairs of hard witnesses are joined by a perfect matching (each has one cubic neighbor left, no edge within either pair, and none to E). The uniquely repeated original positive color r is Z-zero and sees exactly c,d among the four privates. The other two original positives are Z-negative. With D=3I−Adjacency and D_X=D1_X,
```
 2Z = D_(Q_B) + D_(Q_C) − D_E,    G = −1−Z−D_E.
```
Both identities are physical station identities, from G=−1−D_K/2.

Build a graph whose vertices are the hard positive pairs occurring at this Z, and whose edges BC are its marks. The graph is **simple**: given B,C, the two squares Q_B,Q_C and D_E are fixed. The image D_E uniquely determines an induced square E among all squares: a difference of two distinct square indicators in ker D would be a +3 eigenvector; a private positive site has at most two neighbors in its own square, contradicting the eigenvector equation there. Finally Z,E recover G and its component uniquely.

**Exact pair ledger.** If a Z-zero station x is not one of the four hard witnesses of a mark BC, it is outside Q_B,Q_C,E. Thus
```
 d_E(x)=d_(Q_B)(x)+d_(Q_C)(x),      G(x)=−1+d_E(x).
```
If it sees two of the four private positives it must be the *unique* Z-zero original positive r. Consequently the six pairs among a,b,c,d have the following exact numbers of Z-zero common neighbors, not just lower bounds:
```
 ac:2, bd:2, cd:1, ab:0, ad:0, bc:0.
```
The four hard witnesses and r themselves have precisely these incidences on the privates. For any other hard pair A outside this marked edge, choose one of its two distinct zero witnesses which is not r. It is not a witness of B,C as its exact positive neighborhood is A. It sees all A∩(B∪C) among the privates. It also sees one hard witness of B if AB is marked, and similarly for C, by the between-witness matching. These contributions are distinct. Since it is not r its d_E is at most one. Necessarily, simultaneously at every edge,
```
 |A∩(B∪C)| + [AB marked] + [AC marked] ≤ 1.
```
In particular the hard-pair graph is triangle-free.

**Global residual wedge budget at this single field.** Write t for its positive edge count (0 or 1), m for its number of selected marks. There are 29 negative stations and 56+2t positive-negative incidences (the positive degrees to negatives are eight plus the internal positive degrees). The marked negative squares are disjoint, each taking four sites and ten incidences. Their 8m wedges count unordered pairs of positive neighbors of their corners. The remaining 29−4m negatives have (56+2t−10m) incidences; since binom(k,2)≥k−1, their wedges contribute at least 27+2t−6m. All positive pairs together have 42−t common-neighbor slots. Thus zero-centered wedges on positive pairs number at most **15−3t−2m**. If U is the set of distinct hard pairs and V the set of distinct soft cd pairs, the required zero wedges are at least 2|U|+|V minus U|. This permits all re-use across marks.

**Exhaustion on seven names, independent of any numerical program.** Enumerate all permutations of their names; a signature records the eight negative-wedge pairs, the two hard pairs and the soft pair. Exactly 2520 distinct types result. Equal signatures always agree on their hard edge, soft pair and unique possible positive edge eg (checked). Normalize the first mark and sort the remaining signature types with repetition. First discard any collection for which required negative wedges (added) and required zero wedges (maximum per pair) exceed two at any pair; in the one-edge case require the same eg in all signatures. Then apply, in order: total residual wedge budget, simplicity, agreement of all exact six-pair ledgers, and the last displayed hard-vertex inequality. Counts at these five stages:
```
 marks   positive edges     stages
   2          0             412 → 412 → 388 → 86 → 50
   2          1              48 → 24  → 16  →  8 →  0
   3          0             532 → 164 → 25  →  4 →  0
   3          1               6 →  0  →  0  →  0 →  0
```
These stage counts refer to normalized projected signatures, **not graphs**. Existence of two marks at an independent-positive 236 is not proved. Run `python3 -IB verify.py` (standard library); no LP or external input.

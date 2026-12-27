# Every clean seventeen-fold 016 edge costs at least eight equal original residue pairs

Zhang, Yongxian

Under rank 38, no true 026 and no true 125, write Zpair for the number of all pairs of distinct unoriented genuine 016s on the same **original projective residue** (not the raw 333 coordinate). Let O count opposite sites over all nonunit acute angular-two pairs, as in [the ordinary tangent payment](https://github.com/mxym/math/commit/6c3acdd270da6ef10f8a7e4524b25a3791544b80). Then the whole inventory satisfies
```
32 D <= 11088 + floor(Zpair/8) + floor(5 O/2).
```
In particular the first correction is at most 55 in the entire no-018/no-026 fourth entry, or 46 if there is no native 123, by the [original collision bound](../2026-12-26-native-016-global-collision/README.md). This is a physical inventory bound, not a completed rank-38 exclusion. Combine only with independently proved, applicable integer prices for O or U.

## Fixed-edge residue graph

Use the [clean-edge bound 17 and its labeled fivefold bases](https://github.com/mxym/math/commit/0363107955d9ab4b3e88c1ce638bfdd7a7d5d174). In a clean 17-family on edge (a,p), the triples on the twelve tips at a have 51 incidences, so at least one tip q occurs five times. Fix the five corresponding anchors B_i={q,x_i,y_i}, where the ten private labels are disjoint and the one other label is the mate of q. The remaining 12 source triples avoid q, share no pair with any other triple, and have the same F7 assignment constraints as in the preceding certificate. In particular, if the product of two residues is not four then their triples cannot intersect. Repeated oriented residues have product two and cannot intersect. In the presentations (l,z), l has entries 0,2,4 corresponding to the five anchor products; z denotes the single residual F7 coordinate, not Zpair.

The possible residues of the remaining triples consist of the five basis residues plus fifty others, after testing all 85 admissible triples of the two matching shapes. Connect *distinct* residues if their product lies in {0,2,4}. All five anchors are compatible with all the candidate residues, so enumerate maximal cliques on the fifty others, restoring the five anchors to each reported size. There are exactly 225 maximal cliques for either anchor shape:
```
size:    7    8    9    10    14
number: 15  160   20    20    10
```
The finite checker constructs all residues and triples itself, uses exact seven-arithmetic and pivoted exhaustive Bron–Kerbosch, and checks the structural assertions for *every* size-ten and size-fourteen clique below.

If the 17 fields make at most seven equal-residue pairs, there are at least ten distinct residues (since C(m,2)>=m-1 in each bucket). If there are exactly ten, all multiplicities are at most two, otherwise the total would exceed seven. It remains to refute the two larger families under that assumption.

**Ambient clique of size ten.** All ten residues, including all five nonanchor types, must be used. The checker finds two different anchor indices s,t and three different nonanchor types A,C,D that all have products different from four with both basis residues s,t; moreover A has product different from four with both C and D. Their three physical triples avoid the two private labels of each of the two anchors, as well as q. Thus they are on at most seven labels. The triple of A is disjoint from those of C and D. The latter two three-sets would have to fit on the four remaining labels, forcing intersection at least two, forbidden for physically different triples.

**Ambient clique of size fourteen.** The checker identifies a central anchor s such that all nine nonanchor types have non-four product with it, and one special nonanchor type B with non-four product with every other nonanchor. The other eight types split into four pairs of types indexed by the four i different from s. In each such pair the two types have non-four product with one another and with anchor i. Thus all nonanchor triples use only nine labels (avoid q and the two private s-tips).

If B occurs, every source of the other eight types avoids its three labels, hence uses at most six available labels. On six labels any collection of pairwise-at-most-once triples has at most four triples: each vertex occurs at most floor(5/2)=2 times. Thus there are at most four such physical sources, not just four types. There would be at most ten distinct residues (five anchors, B, at most four more); to achieve the required ten all multiplicities must be at most two. The five anchor classes and B then account for at most 12 fields, and the other types for at most four more. This is too few.

So B is absent and there are at least five distinct nonanchor types. The central anchor cannot be repeated: an extra triple with that residue also uses only the nine labels (it avoids its anchor triple), and all actual nonanchor triples would have to avoid those extra three labels. As before at most four could fit. Consequently the single central source accounts for one, and the four classes `{anchor i, its pair of types}` account for all sixteen remaining physical sources. Inside a class all triples are mutually disjoint because every within-class product is non-four (including repeats). Hence each class contains exactly four triples partitioning all twelve labels. Its anchor triple has neither of the two private s-tips. The other triples must cover both of those tips, but cannot cover them in one triple: their pair was already used by the central anchor. Since nonanchor types avoid both s-tips, these two triples are both additional copies of the same original basis residue i. Thus each of the four noncentral basis residues occurs at least three times, giving at least 4*C(3,2)=12 equal-residue pairs, a contradiction. This proves the claimed eight-pair minimum for all groups.

## From the local tax to the global stock

On each edge delete at most one source for each nonunit angular-two pair using that edge, until a clean family remains. A clean family has at most seventeen fields. Each edge left with seventeen spends at least eight physical equal-original-residue pairs: orient from p to a; they must have ordinary product two and are clean, hence their entire intersection consists just of their two agreeing sites on that edge. They cannot be charged to another edge. The number of such edges is therefore at most floor(Zpair/8), including if the global stock has unrelated pairs. Clean incidences over all 693 edges are at most 693*16+floor(Zpair/8). The [previous edge-deletion count](https://github.com/mxym/math/commit/0363107955d9ab4b3e88c1ce638bfdd7a7d5d174) costs at most floor(5O/2) incidences. As each physical field uses 32 edges, summing gives the theorem. The local 17 witness in the previous paper spends 16 actual identical-residue pairs; it neither establishes attainability of eight nor realizes an SRG.

Run `node verify.js`.
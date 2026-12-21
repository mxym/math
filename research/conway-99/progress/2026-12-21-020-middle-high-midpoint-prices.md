# Middle and high products of 020s: midpoint prices 3, 3, 5, 2

Zhang, Yongxian

Use the last-six-type shell absences (no genuine 018, 024, 026, 121, 228, or 230). The local statements require no rank and no simultaneous maximal-extension eligibility. At a physical 020 seed (p,T), two independent oriented fields f,f' share a positive p and the four negative neighbors T. For physical product q in {9,10,12,13}, form
\[
                  z=f+f'+D_T,\qquad D_T=\sum_{t\in T}d_t .
\]
It has charge four and squared norm 44+2q. At p it is −2, on T it is +1, on the four link mates of T it is −1, and on the other six neighbors of p it is zero. Thus these outputs are raw462, raw464, raw468, raw470, respectively. The maximum number of actual unordered *rooted* field pairs producing one physical z is respectively **3, 3, 5, 2**. The cap five is just a necessary incidence bound.

## Fixed root and general bound

For fixed z and a proposed root p, T is exactly the set of positive neighbors of p, and f+f'=z−D_T. Two different unordered pairs with this sum would have disjoint endpoints. The two cross products with either endpoint of the other pair would add to 20+q>26, while the published palette at a physical seed is {5,6,9,10,12,13}. Hence any root gives at most one source.

Write a for the number of +1 sites of z, and b for the number of its negative doubles. The defect identity Σ_x z_x(z_x+1)/2=q gives a+b≤q. The number r of source roots is at most b. Each T uses four +1 sites, and the T sets of two different roots can intersect in at most two (they are common neighbors of those roots). With a≤5 there is at most one root. With a=6 the complements of these four-sets are disjoint two-sets, so at most three roots. For q=9,10, having four or more roots would force a≤6, a contradiction. At q=12, six or more roots would likewise force a≤6. These give the bounds 3,3,5.

## At product 13 each true Fano axis can supply at most one root per output

At q=13 the signed unit difference r=f−f' is a true Fano. Fix one orientation of this axis, writing f first in the corresponding order. The exact Fano split input gives signed shores G+,G− of size seven. On G+, let A_i be the four Fano sites positive in the first field of source i, with the other three sites negative in its second field. On G−, B_i is the analogous four-site positive set in the second field. Every off-support point seeing the Fano support has exactly one neighbor on each signed Fano shore; call their identities its two labels. Each T_i sits among these height-one sites, with labels in A_i×B_i. Indeed it is common negative in both fields, and its labels outside these sets would give a same-negative adjacency in one of them. Similarly any common positive height-one site has labels outside A_i×B_i on **both** shores (in A_i-complement × B_i-complement), by positive independence. These are also the label rules in the published 28-split computation.

Fix z and this oriented Fano axis. On either Fano shore the selected four labels have z_s=1−d_{T_i}(s), with d_{T_i}(s) at most two because its root is Fano-blind and nonadjacent to s. The other three labels have z_s=−1 and no T_i contacts. The selected labels therefore consist of three types:
- c fixed z=+1 labels, not used by T_i;
- u fixed z=0 labels, used once by T_i;
- d selected z=−1 labels, used twice by T_i (other z=−1 labels are unselected).

For each shore c+u+d=4 and u+2d=4, so d=c≤2 and u=4−2c. The quantities c and u and their label sets are fixed by the physical midpoint z separately on each shore.

Suppose two distinct roots i,j on this same axis yield the same output. A site y in T_i minus T_j is an H1 site of that same Fano axis, z_y=+1, and the source j's sum there is
\[
                      f_j(y)+f'_j(y)=1+d_{T_j}(y).
\]
Because this is off Fano-support the two summands agree, hence both are +1. Its two G-labels belong to A_i minus A_j and B_i minus B_j respectively, by the negative and positive label rules. The same holds for the other one-sided difference. The two T sets share at most two sites, so either one-sided difference has at least two sites.

If T_i and T_j meet, a common T site uses a label selected in both sources on each shore. For c=1 at most one selected double label can change; for c=2 the common T site must use a shared selected double label (there are no z=0 labels), so again at most one selected label can change. For c=0 nothing changes. Thus on each shore there is at most one possible label for all one-sided T sites. Two such sites would have three common neighbors: their two identical Fano labels and the physical root p_i, which is off Fano-support. Contradiction.

If T_i and T_j are disjoint, their four one-sided sites require at least two selected double labels on each shore, by the two-contact capacity per label. Consequently on each shore c=2. There are then four +1 sites of z in the Fano support and eight further +1 sites in the two T sets, so a≥12. Together with the two double roots this violates a+b≤13. This rules out two roots on one Fano axis.

Finally in the stated face the absence of 024 and 230 implies all distinct physical Fano axes are mutually orthogonal, and the physical theorem excludes three such axes. There are at most two, and each occurs at most once above. Hence the graph-wide midpoint price at q=13 is two.

## Consequence for the 500 height-four-free rooted pairs

Let K_q be the number of physical midpoints in the corresponding output shell satisfying the indicated local profile (or simply the entire raw shell population for a weaker price). With the proved price one at q=5,6, the count of at least 500 rooted pairs with both 020s height-four-free on the last rank-38 face implies the necessary inequality
\[
         K_5+K_6+3K_9+3K_{10}+5K_{12}+2K_{13}\ \ge\ 500.
\]
This inequality neither identifies an occupied angle for a particular root nor declares any shell inventory sharp.

Sources for the exact product palette and Fano split geometry: [closed-star products](2026-12-21-rank38-020-triple-closed-star/README.md) and [physical Fano split geometry](2026-12-21-020-fano-parallel-components/README.md) (the “One axis edge” paragraph and the H1 labels therein). The cap of at most two mutually orthogonal physical Fano axes in the stated absences follows from [orthogonal physical Fano axes](../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md).


The published parallel-components proof also shows that a product-13 field pair sharing any seed has exactly three common physical seed roots. Consequently, if there are K_13 candidate raw470 midpoints, the number of **unrooted** product-13 pairs having any shared seed is at most floor(2K_13/3), globally and also in the height-four-free subclass. Three different roots do not give three different unrooted pairs.

## Alternative price by the unshifted neutral sum

In the same missing-type branch, physical products 9, 10, 12, 13 give neutral differences of norms 22, 20, 16, 14 respectively. These differences are unit and their sign shores are independent (for 20 and 22 use the absence of 228 and 230, respectively, by the two-station edge move). Let U=f+f′ be their **unshifted, neutral** sum, of squared norm 40+2q=58,60,64,66 respectively. The odd-coordinate set of U is exactly the support of the unit difference. Its support graph is bipartite, 4-regular, and connected: a connected component with m points per side uses 6m same-side common-neighbor incidences, so 6m≤2·C(m,2) gives m≥7. Since the whole signed shore has at most eleven points, there cannot be two components. Its bipartition uniquely recovers the signed difference up to reversal, and (U±difference)/2 thus recovers the unordered pair. This decodes no seed and uses the unit-difference hypothesis; it does not apply to the generally nonunit low-angle differences at 5 and 6.

If the pair has m common positives and n common negatives, m+n=q because there is no opposite-sign overlap. A shared seed root is one of the m positives and its four negative neighbors belong to the n common negatives. For two distinct shared roots their four-neighbor sets intersect in at most two. When n≤5 this allows at most one shared root; when n=6 their two-element complements in the common negative shore must be pairwise disjoint, so at most three shared roots. When n≥7 use the bound of m=q−n. Consequently the numbers of shared physical roots are at most 3,3,5,3 for q=9,10,12,13, respectively (the last is the exact physical three-root theorem).

Let L_q count physical candidate **neutral sums** of norm 40+2q satisfying the preceding decodable profile; the entire raw neutral shell count would be a weaker upper bound. In the 500-pair inequality one may therefore replace the last four terms by 3 min(K_9,L_9), 3 min(K_10,L_10), 5 min(K_12,L_12), and min(2K_13,3L_13), respectively. K_q counts the charge-four station midpoints, not the neutral sums. These are two independent ways of pricing the same rooted sources.

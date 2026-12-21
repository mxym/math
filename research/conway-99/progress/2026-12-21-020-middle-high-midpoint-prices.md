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

### Norm-64 neutral sums: at most four roots, not five

Suppose a product-12 pair has five common seed roots U. In the preceding notation n must be at least seven and m at least five, so n=7 and m=5. Thus all its common positives are precisely the five roots U. The unit difference F=f−f′ has norm 16. A common negative y has F-height 4−d_U(y): its neighbors in the positive F shore can only be first-field private positives, since the other contribution would be second-field private negatives (excluded by that field's independent negative shore). The analogous count holds in the negative shore of F. If d_U(y)=4, then y is F-blind and neighbors four F-blind roots, contrary to the norm-16 blind forest's maximum degree three. Height in norm 16 is at most two, so the seven degrees into U are six threes and one two, from their sum 20.

These seven common negatives use nineteen common-neighbor slots across the ten pairs of U, out of total twenty. Only the single degree-two site among them is F-height two. Each of the other seven F-height-two sites has at most one U contact, apart from at most one extra contact charged to the one unused pair slot. Thus the total number of H2 incidences out of U is at most 2+7+1=10. But each F-blind root x has d_{H2}(x)=2+d_Z(x), where Z is the eleven-site blind forest. Hence all five roots are isolated in Z. The other six vertices would carry all of the forest's at least five edges, forcing a six-vertex tree (or exceeding the forest bound), whereas every component of the norm-16 blind forest has size at most four. See [the zero-star forest theorem](../unpublished-neighbor-sieve/n16-zero-star-forest.md) for these height and forest facts. This contradiction makes the neutral sum price for q=12 **four**, replacing the previous term by min(5K_12,4L_12).


### Norm-64 neutral sums: the sign-symmetric price is two

Continue with a true norm-16 difference at physical product 12. In the bipartite common-support graph on the m common positives and n common negatives, each vertex has degree 4 minus its F-height, by the same independent-shore count used for common negatives above. The blind vertices of either sign are exactly the shared seed roots for that orientation. We now bound the **sum of root counts over the two simultaneous sign reversals** by four. Take m≤n after simultaneous reversal. If m≤3, the larger shore has no root, so this is immediate. If m=4, n=8, the larger shore has at most one root since two four-neighborhoods in a four-set cannot have intersection at most two. If all four smaller-shore vertices were roots, the eight common negatives would all have degree two, by the total of 16 edges, and hence would exhaust the F-height-two set. Each of the four independent blind roots would then have d_{H2}=4 and d_Z=2, contributing eight distinct edges to a blind forest with at most six. Thus this case has at most four roots.

For m=n=6, each shore has at most three roots by complementary two-set disjointness. If three roots occur on one shore, their negative-neighbor complements partition the other six, so every opposite root sees exactly two of these three. Two such opposite blind roots would induce either a four-cycle (if they chose the same pair) or a five-vertex path (if they chose different pairs) with the three blind roots, violating the small-component forest theorem. Thus the combined count is at most four.

The only remaining possibility for five roots is m=5,n=7, with four positive roots U and one blind common negative w (the earlier bounds give at most four roots on the five-side and at most one on the seven-side). Let v be the only common positive not in U. Its F-height is not one: if it were, of the three first-field private negatives only one would see v, and none can see U. Each of the other two private negatives would thus need four neighbors among the five first-field private positives, sharing at least three in the opposite F-supported shore, impossible. So v has F-height two and has exactly two common negative neighbors.

The common negatives' degrees into U are at most three: degree four would make the negative F-blind (its full common-positive degree cannot exceed four), with four blind neighbors, contrary to the maximum degree three of the blind forest. The degrees into U are at least one because the full common-positive degree is at least two and only v can add an edge, and their sum is 16. If the counts of degrees one, two, three are a,b,c, then a+b+c=7, a+2b+3c=16 and b+3c≤12 (the pair capacity of the four roots). Thus a=c−2, b=9−2c and c is two or three, yielding precisely (3,3,2,2,2,2,2) and (3,3,3,2,2,2,1). In the latter, the degree-one negative must neighbor v to reach full degree at least two; it is then itself F-height two, contrary to the independence of the norm-16 height-two set. In the first degree list, w uses one degree-three slot and is adjacent to v (its full degree is four). Hence at least four of the degree-two negatives miss v and are F-height two. None can neighbor w, being on its same original negative shore. But d_Z(w)=3 (its three neighbors in U and the blind forest maximum degree) gives d_{H2}(w)=5, so only three of all eight F-height-two sites can miss w. Contradiction.

Therefore a simultaneous sign pair of neutral sums U and −U decodes at most four rooted sources in total. For a **sign-symmetric** candidate neutral-sum inventory L_12 (in particular the full oriented neutral064 inventory, or the both-sources-height-four-free restriction, which is sign-symmetric since reversing both signs leaves heights unchanged), the rooted price is at most 2L_12. It replaces the q=12 term by min(5K_12,2L_12). This does not bound a single oriented pair by two roots. The independence of norm-16 H2 used here is the rank-free theorem [the height-two independence theorem](2026-12-20-independent-height-two/README.md).

### A height-four difference in the q=10 neutral-sum stock

For clarity restrict now to the subclass in which both reconstructed source 020s have no height-four site. If their q=10 difference F of norm 20 has a height-four vertex v, then v sees every blind site of F (the six exterior neighbors of a height-four root are all blind, and the height count gives six total). In particular v sees all common seed roots. It cannot be a common positive, by independence. If it is a common negative, all its eight F-support neighbors are first- or second-source private positives; they already use the two fields' four positive-neighbor quotas, leaving no room for a common seed root. Otherwise v is zero in both inputs. If there were at least three shared roots, it would see at least three common positives, and since both inputs have no height-four site it would see exactly three positives in each, all common. The eight F-support neighbors then are all first- or second-input private negatives, providing four negative neighbors in either input, contrary to its equal positive and negative height there. Thus there are at most two shared seed roots in this case. For this restricted source subclass one may price the neutral sum by 2L_10^(H4 difference)+3L_10^(no H4 difference), instead of 3L_10. This does not assert that every q=10 difference has H4.

## Final sign-symmetric inventory table

Here each L inventory is oriented and is symmetric under sign reversal, including any retained source restriction. Short differences, H4 of a difference, and the condition that both decoded sources have no height-four site are all sign-invariant. For a simultaneous sign reversal of an unordered pair, roots for the reversed orientation are the common negative roots of the original orientation. The geometric caps therefore apply to the *total* over a pair of opposed neutral sums U,−U, not to one oriented sum alone.

- At q=9 the common support size is nine. If the smaller shore has size at most three, the larger shore has no root and the combined number is at most three. Otherwise the sizes are four and five; on either side at most one common root can have four common neighbors, since two four-sets in a ground set of at most five intersect in at least three. Thus the combined number is at most three.
- At q=10 the only case allowing a combined number above three is shore sizes four and six. On the four-side there are at most three roots (their complements are disjoint pairs in the six-side); on the six-side at most one root (all would have the same four neighbors). Thus the combined bound is four. For two height-four-free sources whose decoded difference has H4, the preceding two-roots-per-orientation proof lowers the case four plus six to at most three combined. The other sizes already give at most three.
- At q=12 the preceding norm-16 forest argument gives at most four combined.
- At q=13 the physical Fano split has six common positives, of which exactly three are Fano-blind and are the three common seed roots, and seven common negatives, all Fano-height one. So the reversed orientation has no shared seed, and the combined number is exactly three when a source occurs.

For the height-four-free source pool H_q with total at least 500, put `M_10 = (3/2) L_10^(H4 difference) + 2 L_10^(no H4 difference)`. A safe alternative without the split is M_10=2 L_10. The upper terms in the necessary inequality are:

| q | Upper allowance for H_q |
|---|---|
| 5 | K_5 |
| 6 | K_6 |
| 9 | min(3 K_9, (3/2) L_9) |
| 10 | min(3 K_10, M_10) |
| 12 | min(5 K_12, 2 L_12) |
| 13 | min(2 K_13, (3/2) L_13) |

The sum of the six allowances must be at least 500. Here K is a physical charge-four output inventory after the station shift, while L is an oriented sign-symmetric physical neutral sum inventory before the station shift. Any sharper independent low-product inventory and the shared-cost budgets from the [separate 468/470 allocation](2026-12-21-020-shared-inventories-468-470.md) can also be imposed on H_5,H_6,H_12,H_13; they should not be interpreted as additional distinct source populations.

# A genuine 020 has at most two blind squares

Zhang, Yongxian

This is a rank-free theorem about an SRG(99,14,1,2), with no palette or symmetry assumption. A site is *blind* to a neutral signed-unit field if it is outside both shores and adjacent to neither. No 014, 016 or 018 has a blind four-cycle. A 020 with a blind four-cycle has independent shores and **at most two such physical four-cycles in the whole graph**. Every triangular edge cap of such a cycle has height two or three, and not all four have height three.

Write s for the size of either shore, e for its internal edge count (the same on either shore), and k_i for a signed vertex's same-shore degree. Its opposite-shore degree is 4+k_i. Write J=Σ_i binom(k_i,2) on both shores. For an outside vertex, h is the common number of neighbours on either shore. Put w=max(0,h−1) and δ=binom(w,2). Counting degrees and same-shore common neighbours gives

    Σ_outside h = 10s−4e;
    Σ_outside binom(h,2) = s(s−7)−9e−J;
    Σ_outside w = s(s−7)−9e−J−Σ_outside δ.

Indeed all positive pairs have 2−[edge] common neighbours. Internal witnesses contribute the positive-shore wedges and the negative-shore sum of binom(4+k_i,2)=6+4k_i+binom(k_i,2). The third equality uses binom(h,2)=w+δ.

Suppose Q is a blind square. There are four distinct edge hats, each adjacent to the two consecutive roots at its edge. No other outside site sees two roots of Q: the two common neighbours of opposite roots are already on Q, and adjacent roots have a unique common neighbour. Write k for the number of incidences from Q to blind sites outside Q. The four roots receive, in total, eight incidences from blind sites on Q. At a blind root x, all fourteen neighbours are outside the shores and Σ_(v~x)h(v)=2s by the common-neighbour count between x and the positive shore. The identity h=1+w−1[h=0] now gives

    sum over roots x of Σ_(v~x) w(v) = 8s−48+k.

The same sum counts every outside weight once, less weights on vertices outside the shores with no Q-neighbour, plus a second weight on each hat. (The four Q roots themselves are blind and have weight zero.) Thus, with 'far' meaning outside both shores and with no neighbour in Q,

    k + Σ_far w + Σ_nonhat,outside δ + Σ_hats(1−w+δ) + 9e+J = s²−15s+52.

Every term on the left is nonnegative: for an integer w≥0 the hat expression is (w−1)(w−2)/2. The right sides for s=7,8,9,10 are −4,−4,−2,2. This proves the first three impossibilities; at s=10 it forces e=0, k≤2 and Σ_far w≤2.

With e=0, the total number of blind vertices is 9−Σδ. Every blind square has at most two edges leaving it **within this blind graph**. Two distinct induced four-cycles cannot share three vertices (the endpoints of a shared length-two path already determine their two common neighbours), or share just both ends of a diagonal. If two meet at one vertex or one edge, each uses up both leaving edges in the other. Their union is a full component of the blind graph, respectively a figure eight on seven vertices or a theta graph on six with branch lengths 1,3,3. It contains exactly these two four-cycles; any new edge between the two portions would have violated the boundary-two condition. The blind graph has at most nine vertices. It therefore cannot support three blind squares, meeting or otherwise.

**Heights of the four hats.** For e=0 extend h by zero on the support and put u=1_supp. Then Au=4u+2h and Ah=20·1−4u−5h, from A²=12I−A+2J. In particular 0≤h≤4 outside. A blind hat would contribute two to k and one extra to its own hat term, exceeding the budget two. If a hat has h=4, Σδ≥3 and the whole blind set has at most six points. Its eight signed neighbours and its two root neighbours leave four other neighbours; since Ah=0 these are four blind sites **outside** Q, impossible.

If a hat has h=1, its budget expenditure is one. It already sees two blind roots and two signed neighbours, leaving ten neutral sites on which h must sum to 15. A hat has either two private-wing neighbours and no hat neighbour, or one hat neighbour and no wing neighbour. Indeed summing its common-neighbour counts with the four roots gives 2 n_hat+n_wing=2. In the former case each of the two wing neighbours contributes w≤1+δ; all remaining neutral neighbours are far, and the total of all far w plus nonhat δ is at most one. Thus the ten sites have total h≤10+3. In the latter case the other hat has w≤3, all other neighbours are far and Σ_far w≤1, so the sum is at most 14. Both contradict 15. Thus each hat has h=2 or 3. If all four have h=3, then at most five blind points exist. Each hat already sees two blind roots and six signed neighbours; its other six neutral neighbours have total h=5 and therefore must include another blind site. All four hats must see the same unique fifth blind point. It cannot be a private-wing point (it would see at most two hats by the same root codegrees). It is far, and being adjacent to all four hats it sees no private-wing neighbours. Its other ten neighbours are neither signed nor blind, so Ah≥12+10>20 there, impossible.

Consequently a set of genuine 020 lines can support at most twice as many marked blind squares, even counting incidences separately for each line. This is not an upper bound for squares blind to other, larger fields.

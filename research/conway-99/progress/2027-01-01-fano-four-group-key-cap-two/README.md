# A four-group key can be used by at most two Fano axes

Zhang, Yongxian

**Theorem.** At any vertex of a hypothetical SRG(99,14,1,2), among the genuine unoriented Fano axes through that vertex, at most two select any prescribed four of the seven matched neighbour groups. This holds at **every station rank**, with no assumption about the palette or the total number of axes. It strengthens the [earlier conditional result](../2026-12-24-fano-three-same-four-groups/README.md), which required at least ten axes through the point. It does not forbid two axes on the same key.

The proof compares the two kinds of unused pairs in the second neighbourhood. No extension search is needed.

## Setup and inputs

Orient all selected axes positively at the common vertex p. The fourteen neighbours of p, called tips, form seven mate pairs. The other 84 vertices are labelled bijectively by the unordered pairs of nonmate tips, the two neighbours they have among the tips. Indeed a nonmate pair has exactly one common neighbour other than p, and a mate pair has none.

Use the [rooted Fano description](../2026-12-24-fano-site13.md). For each axis i the tips on its support form a set S_i of four negatives in four distinct mate pairs. The six other positives P_i are precisely the labels on two tips of S_i. The three far negatives R_i are a perfect matching on the six tips in the unused groups. An exterior site either sees precisely one positive and one negative of the axis, or is in its independent blind set W_i, seeing neither.

Here are the rank-free pair inputs. Use the [physical intersection list](../2026-12-20-norm14-all-intersect-orthogonal-ten.md), the [orthogonal exclusion](../2026-12-24-no-orthogonal-fano/README.md), the [angle-two edge theorem](../2026-12-26-all-rank-fano-light-edge/README.md), and the [exclusion of the cheap square](../2026-12-31-fano-four-no-cheap-edge/README.md). Two axes through p meet only at p, on an edge through p, or on a square through p. Respectively their tip intersections have size 0, 1 or 2. In the edge and square cases one positive and one negative of each axis are blind to the other, by the [endpoint table](../2026-12-30-fano-anypair-native/README.md). In the edge case the two blind sets meet in exactly two. In either case no negative tip is blind, since it sees p. The sets of far negatives are disjoint.

Suppose three distinct axes select the same four groups. Write U for the eight tips in these groups and X for the remaining six. The one-point intersection is impossible by the [common-mate bound](../2027-01-01-red-fano-pair-125-one-edge/README.md); only its short, counting-only exclusion of four common groups is needed.

In each of the four groups the three choices give either one or three agreeing pairs. Thus the sum of the three pairwise tip-intersection sizes is four or six. In the latter case all three intersections have size two. The [rank-free part of the four-contact triangle theorem](../2026-12-31-fano-four-contact-triangle-free/README.md) would make their three squares identical. Then two groups have unanimous choices, giving a sum at least eight. This is impossible. The only case left has intersection sizes **2,1,1**. Call the square pair A,B and the other axis C. Write q for the remote positive shared by A and B; its label is the two tips of their intersection. Neither of those tips is in S_C since no group is unanimous.

## Balancing the two kinds of unused pairs

Among the twelve nonmate pairs inside X, nine are used by R_A, R_B, R_C. Call the three remaining vertices Z. These are exterior to all three axes. For each i let e_i count edges from R_i to Z, and let a_i count edges from R_i to unused labels inside U (labels not in any P).

For any u in R_i, the twelve remote neighbours of u have **sixteen** tip incidences in U: for each of the eight tips t in U the pair u,t is nonadjacent, and both common neighbours are remote since u's label and its mates lie in X. Four remote neighbours of u are its home positives in P_i. They use eight of these sixteen incidences. No other neighbour of u can have a tip of S_i in its label: it would see two negatives of i, namely u and that tip, although it is exterior to i. Consequently the remaining eight neighbours have eight incidences in U. Among them, the number of labels internal to U equals the number internal to X. Sum this equality over the three u in R_i, counting edges.

* The X side counts **4 + e_i**. For each of the other two axes j, exactly one member of R_i is blind to j. The other two each see a negative of j, necessarily far since the labels of R_i use only X.
* These same two members each see a positive of j other than p. Thus there are two positive incidences per other axis, before correcting for home and repeated positives. Vertex q has two neighbours in R_A and two in R_B, since in either axis it sees four negatives including the two tips of its label. For i=A or B, the two incidences to the square partner are therefore **already home**. For i=C, q must be counted only once when it is met. Set m equal to the number of edges from R_C to q.

This gives precisely

    4 + e_A = 2 + a_A,    4 + e_B = 2 + a_B,    4 + e_C = 4 − m + a_C.

An unused U label hit from R_i must be a pair from U minus S_i. These are four tips, in different groups. For i=A there are six pairs, of which one is in P_B and three in P_C. These four are distinct. Thus a_A ≤ 2, since an exterior vertex sees at most one negative of A. Likewise a_B ≤ 2. For C the corresponding two triples of positive labels overlap in q, leaving just one unused pair, so a_C ≤ 1. Consequently

    e_A = e_B = 0,                 e_C + m ≤ 1.

## The contradiction

All three vertices of Z are blind to A and B, since they see neither negative tips nor far negatives of either. Exactly 3−e_C of them are blind to C, as each sees at most one far negative of C. But |W_A ∩ W_C| = |W_B ∩ W_C| = 2. Hence e_C = 1 and m = 0. The two members of Z blind to C already exhaust W_B ∩ W_C.

Now q is exterior to C, misses its negative tips, and by m=0 misses its far negatives. Thus q is blind to C. Let y be the unique member of R_A blind to C. Since W_C is independent, y misses q. But q sees two of the three members of R_A and is on B, so the unique member of R_A blind to B is exactly the one missing q. This puts y in W_B ∩ W_C outside Z, a contradiction.

**Reproduction.** The proof above uses only the linked structural results and counting. Run `python3 -IB verify.py` for an optional independent check using actual labelled tip sets and the remaining incidence choices, with no input files or numerical solver.


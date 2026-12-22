# Three inverse cocliques for a real (5,69) image: the five-double class has price two

Zhang, Yongxian

Assume the rank-38 terminal six support and G014=0, as in [the preceding three-inverse theorem](../2026-12-22-favorable569-three-inverses.md). Set w=b−1_C for a true (3,37) field b and a Hoffman 22-coclique with b(C)=−5. Put p=|C∩b⁺| (0,1,2); w has 5+p copies of −2 and 2−p positive units, so p is intrinsic to w. Any two different inverse cocliques intersect in 11; no four can exist, and for any inverses C_i,C_j the field w+1_{C_i}+1_{C_j} is a true (1,27).

**Claim.** If p=0 there are at most two inverse cocliques. If p=2 and there are three, their seven common points have no blind exterior vertex. This is not an exclusion of three inverses in either of the other positive types. In particular, writing A_p for the number of input flags of type p, the number of distinct outputs is at least ceil(A_0/2)+ceil(A_1/3)+ceil(A_2/3). No assumption on the number of negative triangles of b.

## Three unweighted blocks (rank independent)

For C_1,C_2,C_3 pairwise meeting in 11, T is their seven-point triple intersection (e90f917f). D_i consists of those in both OTHER cocliques but not C_i, size four. S_i belongs only to C_i, size seven. Z denotes the remaining 59. Each of the D_i vertices sees exactly four S_i and no other marked group. For any pair of the 22-sets, an exterior vertex sees two or three of their eleven common points: its contacts with either exclusive, eleven-point wing are one or two, as follows directly from the (11,11) balanced difference. Indeed the two wings have 4-regular cross incidence; on the 77 remaining sites the one-wing contacts have sum 110 and binomial moment 44, and the eleven common points are blind. Equality forces only 1,2 on the other 66 sites.

Write h=d_T(z), a_i=d_{T∪D_i}(z) for z∈Z. Then a_i∈{2,3}, h≤3 and d_{S_i}=4+h−a_j−a_k. Each S_i site has 2 or 3 neighbors in D_i: apply the preceding pair statement to the pair of other cocliques, noting S_i cannot see T. Let n_j count sites in Z with h=j. All T neighbors belong to Z; the degree sum is 98 and the binomial moment 42, so n_0+n_3=3. Pairs in the four D_i vertices have 12 common-neighbor slots. S_i already takes at least 11 (16 incidences on 7 stations), hence n_0≤1 since each blind Z point sees 2 in D_i.

In fact each D_i,S_i incidence graph is unique up to permutations. Set u_i=#h=1 sites double-touching D_i and v_i=the number of h=2 sites touching D_i. Then 2n_0+n_1+u_i+v_i=40 and n_1+u_i+2v_i=56 (respectively D_i to Z edges, T×D_i common-neighbor slots). When n_0=0: (n_0,n_1,n_2,n_3)=(0,23,33,3), u_i=1 for every i, the three such sites distinct. When n_0=1: the numbers are (1,20,36,2), u_i=0 and the unique blind site sees two in all three D_i. In both cases S_i consumes exactly 11 slots. The four neighborhoods in S_i are four 4-subsets: five pairs intersect in 2, one pair in 1. This last pair covers all seven sites; the other two sets each choose two from each of the disjoint private three-sets, and their two choices differ on either side. This determines the unlabelled incidence.

## Exact physical columns

The common −2 set of size 5+p is in T. A site in two or more cocliques cannot have w=0: the sum with the two indicators is a true (1,27) so cannot have +2. Each block has precisely p zeros of w, all in its single-only group, because each positive of b in that block is such a zero. All w=+1 are exterior, since w+1_C is unit at each inverse.

Population table, omitted zero-size cells removed:

|membership|w=−2|w=−1|w=0|w=1|
|---|---:|---:|---:|---:|
|T|5+p|2−p|0|0|
|each D_i|0|4|0|0|
|each S_i|0|7−p|p|0|
|Z|0|12+p|45|2−p|

Enumerate every possible neighbor-count column of a single root of a specified cell. Each neighborhood totals 14; it avoids shared memberships, and has exactly four neighbors in each coclique missing its root. Impose the h,a_i, S_i restrictions proved above. Split the resulting eight membership counts among the cells of each membership, without the root itself, and impose ∑_y∼x w(y)=−10−4w(x). For each b_i=w+1_Ci, its two positive sites are nonadjacent. Under no unit026 their two common neighbors are negative (the terminal clean positive-pair theorem). Therefore a positive root has no positive neighbor and any nonnegative root has at most one positive neighbor for that b_i. These are the only local signed tests.

Across the columns, impose each cell's population, n_0, and balance of edges between cells A,B. For distinct cells impose sum_x d_A(x)d_B(x)+e(A,B)=2|A||B|. For one cell impose sum_x binom(d_A(x),2)+e(A)=2binom(|A|,2), where e(A) is half its degree sum inside A. These are the SRG common-neighbor equations with adjacent pairs charged just once. Every physical realization gives nonnegative multiplicities satisfying all the rows.

Run `python3 verify.py` (standard library, no inputs). The integer multipliers have nonnegative total in every column, strictly negative on the required right sides. For (p,n_0)=(0,0),(0,1),(2,1), the numbers of columns are 185,191,175 and the right sides −8356,−9025,−7420. All arithmetic in the check is exact. The remaining three second-moment ledgers even admit nonnegative integer multiplicities in numerical scouting; they are not constructions, nor are they asserted to be impossible.

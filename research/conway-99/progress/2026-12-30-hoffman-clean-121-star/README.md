# Cleaning Fano differences from a highly occupied 121 star

Zhang, Yongxian

Suppose a strongly regular (99,14,1,2) graph has no genuine 024. A fixed unoriented genuine Fano field pays at most **42** actual unordered pairs of 121 fields on distinct positive edges sharing a vertex, when the payment is their signed difference. At each possible center at most one such pair is paid by this field. This is an all-rank bound; no independent set is needed in its first assertion.

For the rank-38 nonempty native Hoffman case of the [first-branch dichotomy](../2026-12-30-first-native-hoffman-dichotomy/README.md) one may choose locally, at each exterior center q, a subfamily of occupied edges such that **no two fields on distinct selected edges differ by a Fano**, including both true reflections on every selected edge. If h and l denote the numbers of selected crossing and exterior edges, then
~~~
sum over q of (2h+l) >= 1076−44F >=1032,    sum h >=153−2F.
~~~
Here F is the number of genuine unoriented Fanos; F≤1 in this region. At least seven exterior centers have cleaned weight at least 14. If F=0, at least fifteen have this weight. Thus at least one of the three full occupancy targets (h,l)=(2,10), (3,at least 8), (4,at least 6) is necessary **with no Fano difference between any of its selected root-edge fields**. Neither this inventory nor any partial enumeration of those targets excludes the whole native case.

## Forty-two possible copies

By the no-024 edge theorem quoted in the dichotomy, each occupied physical edge qp has precisely the reflected pair Y,Y'=d_q+d_p−Y of genuine 121 fields; d_x=(3I−A)e_x. Let Y on qp and Z on qr pay the Fano f=Y−Z; p≠r. Both have value +1 at q, so f(q)=0. At p the value of Z cannot be +1, since its positive shore has only the edge qr and p is adjacent to q. It cannot be −1 since f is unit. Thus f(p)=+1, and likewise f(r)=−1. The Fano has independent shores of seven, four-regular across. Each pair on a shore shares exactly two vertices on the opposite shore: there are 7 binom(4,2)=2 binom(7,2) pair occurrences and mu=2. Hence a Fano-zero site sees at most one vertex of either shore. The two endpoints p,r are therefore determined by the oriented f and the center. If p were adjacent to r it would be the cap of qr, negative in Z (the unique common neighbor of the positive edge of a 121 is negative), which has just been excluded. Hence pr is one of 7·(7−4)=21 physical nonedges between opposite shores. Each gives exactly two possible common centers; this is an upper bound, not a claim that either pays.

Even for the same two root edges, two choices giving the same oriented difference cannot be double-counted. Sharing either field would recover the other; changing both replaces them by their reflections. Subtracting the two representations gives 2Y−d_q−d_p=2Z−d_q−d_r. Reducing modulo two says that the closed neighborhoods of p and r coincide (impossible already because p,r are nonadjacent). Reversing f only exchanges the two roles.

## The local deletions and their cost

Fix the unique native 22-coclique C in the dichotomy region: rank 38, genuine 018, absent ordinary 016 and genuine 020/024/026/226. If both arms qp,qr cross into C at an exterior q, then p and r are on opposite Fano shores in C. Nativity gives f(C) divisible by seven; since both signs occur, there are equally many C sites of each sign. This must be exactly one each: two Fano positives have just one common nonneighbor on the opposite shore (each sees four, with two neighbors shared), whereas C is independent. Thus there are at most two exterior centers of a crossing-crossing payment per Fano, since their p,r are fixed. The same bound in particular applies to two high 121s at a common exterior endpoint having dot product 14.

Locally at each exterior center discard one physical edge from each paying edge-pair; take an exterior-exterior arm whenever available. Discard its pair of reflected fields at that center. Different exterior centers need not make compatible deletions at the ends of an edge: no global edge subset is asserted. There are at most 42F payments in total and at most 2F that force a crossing deletion, and a repeated deletion need not be charged twice. Each exterior arm loses one unit of weight, and each crossing arm two.

The published dichotomy gives g≥1076 actual oriented charge-one cost-21 fields, exactly two fields per occupied edge, and ≥153 occupied crossing edges. Untrimmed, each crossing contributes weight two at its sole exterior center and each exterior edge contributes one at each exterior end, so total weight equals g. Distinct true Fano directions cannot be orthogonal by the [all-rank proof](../2026-12-24-no-orthogonal-fano/README.md); their only other absolute products 1,2,4 give genuine 026,024,020 by the [six-pair table](https://github.com/mxym/math/commit/5309c0cd665f686d59258d4491bca275d3978b79) and the neutral station minimum. Hence F≤1 here. With h≤4,l≤10, at most six centers of weight >13 could contribute at most 6·18+71·13=1031. At F=0, fourteen such centers could contribute at most 1071. The three target ranges follow immediately.

Run `python3 -IB verify.py` for the seven-point pair arithmetic, orientation parity and integer bounds. No solver or additional data are needed.

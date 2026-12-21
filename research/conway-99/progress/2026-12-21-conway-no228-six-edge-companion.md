# No 228 removes the singleton six-edge companion layouts of a 337

Zhang, Yongxian

Write D=3I−A_graph, d_x=D e_x and D_W=D1_W. Use the integer-field charge convention (A_graph+4I)v=−2a·1; the coordinate sum is −11a. For every such field, v·d_x=7v(x)+2a, and D²=7D+2J.

## A rank-independent six-edge cut

Assume unit 026 is absent in the graph (or in a fixed maximal extension). Let b be a genuine 337 in the same scope, with positive pair P and two common negatives C. Its companion g=b−D_P has charge one, norm 35, and positives precisely the ten sites K=C∪L∪R, with L,R its private zero decks. Use the established K path forest and six-edge cap in [the colored forest classification](2026-12-20-conway-337-colored-paths/README.md).

Put v=2g−D_K−1. It has charge 1. Indeed, before subtracting 1, the sum is +88 and the charge −8. With e=e(K),
```
D_K²=410−14e,       g·D_K=90,
v²=4·35+(410−14e)−4·90+99−2·88=113−14e.
```
On K, v(x)=d_K(x)−2. For e=6, v²=29. At any isolated x of K, v(x)=−2, so w=v+d_x has charge two and norm 29+23+2(−14+2)=28. This w is genuine unit 228: a positive coordinate ≥2 could be reduced by subtracting its station vector to charge one and norm at most 15, below the charge-one floor 21; a negative coordinate ≤−2 could be increased by adding its station vector to charge three and norm at most 31, below the signed-sum floor 33. Thus, when unit 228 is also absent, no six-edge K has an isolated site. This does not assume rank 38 or θ=0. The constructions use station vectors and constants, so are valid in the stated fixed-extension scope.

There are four components on ten sites at e=6. With no isolates and at most one four-path, their orders are 4,2,2,2 or 3,3,2,2. Compare by zero-based index with `typelist()` in the public [verifier](2026-12-20-conway-337-colored-paths/verify.py) and its [certificates](2026-12-20-conway-337-colored-paths/certificates.json) (colors 0=C, 1=L, 2=R). The 15 newly excluded lists are:
```
109  0 | 01 | 1212 | 212
110  0 | 012 | 12 | 1212
111  0 | 012 | 121 | 212
113  0 | 102 | 12 | 1212
114  0 | 102 | 121 | 212
118  01 | 012 | 1212 | 2
123  01 | 021 | 1212 | 2
129  01 | 102 | 1212 | 2
133  012 | 012 | 1 | 212
135  012 | 012 | 121 | 2
137  012 | 021 | 1 | 212
139  012 | 0212 | 1 | 12
140  012 | 1 | 102 | 212
143  012 | 102 | 121 | 2
148  1 | 102 | 102 | 212
```
Of the 42 initial six-edge lists, 14 are already excluded by the public integer certificates. The 13 not excluded here are 116,117,120,121,122,125,128,131,134,138,142,146,150. They are necessary candidates only. Tests adding the absence of shorter affine shells and the elementary v-mask restrictions to a fractional version of the existing outer-mask sieve did not exclude these 13; this is not a feasibility claim for a graph.

## A separate common-private-zero restriction for two marks

Let b,b′ be actual 337s on the same positive pair P, with common root-neighbors negative in both. Write r=|Neg(b)\\Neg(b′)|. Set H=b+b′−D_P. Then H has charge four, norm 94−2r, and its positives are exactly the A shared private zeros. Their shared far-negative count is F=25−r−A≥0. If W consists of k shared private zeros and induces e edges, its marked output is
```
charge(H−D_W)=4−k,
||H−D_W||² = 94−2r+2k²−9k−14e,
```
using H·D_W=15k and D_W²=21k+2k²−14e.

* A shared private-zero edge forces genuine 230, 228 or 226 at r=20,21,22 respectively. For charge two and t≤30, a positive double would reduce to charge one norm ≤17; a negative double increases to charge three norm ≤33, with equality at t30 giving an impossible positive value +1 on an all-negative-unit charge-three field. At r23 the output is universally impossible charge-two norm24. At r≥24, F≥0 leaves A≤1. Thus under the three absences any pair sharing an edge has r≤19.
* A shared private-zero three-path has output charge one and norm 57−2r, excluding r≥19. At r16 it has norm25 and is genuine if unit016 is absent: a positive double would reduce to neutral norm≤16 (norm16 itself is necessarily unit), and a negative double would increase to charge two norm≤24; at t24 use the standard universal gap. Therefore r16 forces 125 under no016.
* Under no026 use the known path forest: four shared private zeros inducing a tree form an actual common L/R four-path component W in both K graphs. Here A≥4 and F≥0 give r≤21. Its output is neutral of norm48−2r, which excludes r≥18 by the neutral floor. At r17 the output would be a true Fano 014. The companion transport gives c=D_W+D_P−b′. Indeed P∪W has six sites and seven edges, so D_(P∪W) has squared norm 100 and scalar product 50 with b′. Hence c has charge three and squared norm 37, and is genuine by the [short-shell classification](../unpublished-neighbor-sieve/short-shell-moments.md). The two W endpoints each have c-value +1, so they are its positive pair. In b−c the old roots p,q are positive, and their two common neighbors C have value zero, since no member of C touches the W component and both b,b′ take −1 there. This contradicts the Fano requirement that both common neighbors of any same-sign pair lie in the opposite shore.
* Under the remaining five-support absences (016,018,026,125,226,228,230 absent), a shared L/R four-path leaves only r∈{7,10,12,14}. Indeed r8,9,13 are forbidden for the original signed-unit differences; r15,16 are forbidden for the cross difference b−c of norm18 or 16. At r11 the cross norm is 26, and it is signed-unit because the old roots are zero in c, the new positive endpoints are zero in b, and all other sites are nonpositive in both. At r14 it has norm20 whose two sign shores are independent under no228 (a same-sign edge shift gives a genuine 228). A shared private zero outside W would have value +1 in b−c (it misses W) and is adjacent to one old positive root, contradicting independence. Thus in the r14 case exactly the four W sites are shared private zeros.

These are conditional shape exclusions and transfers. No argument here shows a 22-member same-positive fiber must contain either a shared private edge or a shared four-path.

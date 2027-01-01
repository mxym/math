# Empty far labels subtract two even on a single ordinary tip

Zhang, Yongxian

Consider a hypothetical station-rank-38 SRG(99,14,1,2), with no exclusions on genuine fields. Fix a station c and orient its m ordinary 016 lines positively at c. Each has four negative neighbors of c. At a neighbor i of c let a_i count lines containing i, let t be its mate in the perfect matching on N(c), and let p_i be the number of these lines external at i with height two. Write Q_i for the number of *physically empty* stations amongst the twelve neighbors of i outside {c,t}. Empty means on no ordinary line anywhere, not merely absent from the m lines under consideration. Write l_y for the number of those m lines negative at a far station y. Then
~~~
Σ_{y in N(i) outside {c,t}} l_y = m − a_i + p_i − a_t ≤ 24 − 2Q_i.
~~~
Indeed, a line containing i is negative there and has no negative neighbor of i. Every other line sees c positively at i, so exterior height is one or two and equals the number of negative neighbors. The mate accounts for a_t of these negative contacts and c for none. Each remaining neighbor is a nonneighbor of c and hence has l_y≤2 by the [all-palette no-opposite-triple theorem](../2027-01-01-ordinary-no-opposite-triple/README.md), or zero if empty. This proof applies to active as well as unused tips. Each far vertex is counted on the two tips through which it sees c, so Σ Q_i is twice the number of empty stations at distance two from c. This sum is not the number of ordered empty corners.

A related bound is useful even if no station is empty. At c let H be the graph of s distinct full pairs of active tips and P the sum of binom(n,2) over its edge loads. Two through lines share 0, 1 or 2 of their four negative tips. When they share two, this marks one full tip pair and conversely. The number of pairs sharing no tip is therefore
~~~
B0 = binom(m,2) − Σ_i binom(a_i,2) + P.
~~~
Every y with l_y=2 consumes a different such pair. Indeed, a common negative tip in addition to y would force their two common positive neighbors on both ordinary lines, by the [same-shore theorem](../2026-12-28-rank38-ordinary-016-cap142/README.md). Neither is c since c does not see y. This gives three common positives, impossible for distinct ordinary lines by the same result. The identical argument forbids a single pair of lines from supplying two distinct far negatives. Thus at most B0 distinct far labels can double. More locally, for any set A of far labels,
~~~
Σ_{y in A} l_y ≤ |A outside the empty stations| + B0.
~~~
The second term may be restricted to unordered pairs of disjoint through blocks both avoiding the two tips of at least one nonempty label in A. Through blocks containing a tip adjacent to y cannot take y negatively. This is an injection into actual disjoint **through-block pairs**, not an assertion that every such pair has a second common site.

## Twelve tips, twenty-three lines

In the [12/5/23 theorem](../2027-01-01-ordinary-23-star-exact-37/README.md), s=37, the two unused tips i,j are nonmates, and p_i=p_j=11. Denote their distinct active mates u,v. There is exactly one far station d not sharing a positive line with c: it is the second common neighbor of i,j, whose two common neighbors with c are both unused. If a remote station is empty then it must be this d. It follows that Q_i=Q_j=1 and both a_u and a_v are at least twelve. There cannot be any single half missing c on the (i,j) square: that would require its middle d to belong to an ordinary line. In particular the case z=3,I=6 on two unused tips is impossible here. It would use the pair three times, twice on opposite shores and at least once on the same shore. The latter would require d on that line. If d is not known empty one still has **l_d ≥ 12−a_u and l_d ≥ 12−a_v**: remove the other eleven far labels from the negative mass at each tip, at cost at most 22.

There is also an integral collision charge. Let b_t be the number of private occurrences at an active tip and c_t its degree in H. Counting the full pairs at the tip gives Σ n = 3a_t−b_t. For the two unpaired tips c_u+b_u≤11, c_v+b_v≤11, and b_u,b_v≥1: all eleven available positive labels to i are occupied, including its label through the other active mate v, and similarly with i,j reversed. On the latter label a through line marking the extra positive must use its selected *private* endpoint at u, since j is unused. Hence the excess above three on full edges incident to u and v, counted twice on uv if full, is at least
~~~
3(a_u+a_v)−66+2(b_u+b_v).
~~~
Here Σ n=115 over 37 full pairs. Set R=P−123. Then Σ(n−3)=4 and Σ (n−3)(n−4)/2=R. The positive excess Σ max(0,n−3) is 4+Σ max(0,3−n). Every low edge pays at least its deficit from R. The sole possible edge of load five is uv: in any n blocks sharing an edge all 2n remaining tips are distinct and omit the two active mates, if present. Thus with the extra copy of the uv edge the positive excess is at most 5+R: a load-four edge can add only one, while a load-five already spends one unit of R itself and can then add two. The lower bound above gives
~~~
P ≥ 123 + 3(a_u+a_v)−71+2(b_u+b_v).
~~~
In particular if d is empty then P≥128. If both tips are merely unused, this formula remains valid but does not on its own improve the general minimum. All finite verifications here are elementary integer checks; run python3 -IB verify.py.

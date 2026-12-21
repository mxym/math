# Complete negative-double census of the raw 040 shell

Zhang, Yongxian

Work in an SRG(99,14,1,2), either on the whole graph or within any one fixed maximal marked extension and its eligible fields. Assume absence of genuine 026 and 121 in the chosen scope. No rank or negative-triangle hypothesis is needed. Let \(B,U135,U234\) count genuine signed-unit oriented 337, 135, and 234 fields in that scope. Let \(f\) range over the **literal oriented neutral norm-40 vectors**; either sign is an allowed separately counted vector, but every row below tests only its **negative** doubles. Do not add the corresponding rows for positive doubles as though they were disjoint.

Write \(D^-_2\) for the number of \(f\) with two \(-2\) entries. Among fields with just one \(-2\) entry \(x\), write \(D^-_{1,k}\) for the number with \(k\) neighbors of \(x\) having value \(-1\). The exact populations are
\[
\begin{array}{rl}
D^-_2&=15U234+20B,\\
D^-_{1,0}&=12U135,\\
D^-_{1,1}&=36U234+56B,\\
D^-_{1,2}&=2B .
\end{array}
\]
There are no further negative-double classes. The first row splits into \(15U234\) genuine-234 reflections, \(12B\) middle-root PZZ paths, and \(8B\) near-zero companion marks. The \(56B\) branch of \(D^-_{1,1}\) splits into \(48B\) endpoint-root PZZ paths and \(8B\) PNZ halos.

## Short-shell classification and coordinate rules

Put \(d_x=(3I-A)e_x\), \(D_X=\sum_{x\in X}d_x\). The shift \(f+d_x\) raises charge by one, \(f\cdot d_x=7f(x)+2a\) at charge \(a\), and \(\|d_x\|^2=23\). At distinct sites \(d_x\cdot d_y=2-7[x\sim y]\), so two-site station norms are 36 on edges and 50 on nonedges. All shifts used here, and sign reversal, preserve fixed-extension eligibility.

A raw040 has no entry of magnitude three or larger: after orientation, a coordinate \(-3\) shifts to a true121 of norm 21, which is absent, and a coordinate at most \(-4\) shifts to charge one and norm at most seven, below the signed-sum floor 11. Two negative doubles are nonadjacent because adding their edge stations would give charge two and norm 20 below 22. Three would therefore be independent, and adding their three stations would give charge three and norm \(40+81-84=37\) with three positive sites, impossible in a true337. This proves the same result as the [previous raw040 double lemma](2026-12-21-337-negative-hexagon-exits.md).

The [raw135 double-profile theorem, including its raw234 classification](2026-12-20-conway-135-double-profile/README.md) applies with \(U=V=E=J=0\), since the old zero-common-root flag \(J\) forces 026. Thus every raw135 has no positive doubles, and its negative-double profile is zero, one, or two. The two-double fields are precisely \(b-d_p-d_q\) for true337s with roots \(p,q\), with the marked roots read as the two doubles. Raw234s are either true234 or exactly \(b-d_p\) for a true337 and one marked positive \(p\); the unique negative double of this nonunit field is \(p\). Its five positive singles are the other root \(q\) and the four old zero neighbors of \(p\). These are independent: their deck is independent by no PZZ triangles, and \(q\) misses it by no026. The six positives of a true234 are independent as well: subtracting the stations of a positive edge would give neutral cost \(34+36-2(14+8)=26\), whose unit class is excluded and whose nonunit class shifts to the absent true121, by that same census.

## Two negative doubles

From the two nonadjacent doubles \(r,s\), add \(d_r+d_s\). It gives raw234 because \(40+50-56=34\), with both marked sites positive. Conversely, take any unordered positive pair of a raw234. In a true234 the pair is independent and its subtraction produces precisely the two marked negative doubles. In a nonunit \(b-d_p\), the same construction works: at least one of the two marked positives is an old zero neighbor of \(p\), so the single old negative double disappears. All other exterior sites only increase. Both stations are read from the two new doubles; these are genuine bijections. The populations are \(\binom62 U234=15U234\) and \(2\binom52 B=20B\), where the factor two is the choice of the old root of the 337. More explicitly, the nonunit preimages give \(2\binom42 B=12B\) when both selected sites are old zeros, and \(2\cdot4B=8B\) when the other old positive is selected.

In the true234 and two-old-zero branches no negative double has a negative-single neighbor, since all ordinary negative sites neighboring a mark were raised. In the branch containing the other old positive, just one such edge occurs: the original double \(p\) becomes a single \(-1\) adjacent to the selected old zero and misses the selected old positive. This fact will be used in the local census.

## The unique negative double

If \(x\) is the unique double, add \(d_x\) to obtain raw135 of norm \(40+23-28=35\), positive at \(x\). Exactly the original \(-1\) neighbors of \(x\) become negative doubles of this new field; all other possible doubles clear or are absent by the raw135 classification. Thus \(k\le2\).

* If \(k=0\) the new field is genuine135. Conversely subtracting any of its twelve positives makes precisely this profile, and that pivot is uniquely read. This gives \(12U135\).
* If \(k=2\) the new field is \(b-d_p-d_q\). Its positives are the two old common negatives and the eight old zero neighbors of the roots. The pivot must be adjacent to both \(p,q\) (to clear both doubles), so it is one of the two common negatives. Each produces this profile. These two negative-single neighbors in \(f\) are exactly the old nonadjacent roots \(p,q\).
* If \(k=1\) read the unique \(-1\) neighbor \(y\) of \(x\). The shift \(h=f+d_x+d_y\) has charge two and norm \(40+36-42=34\), values \(h(x)=0,h(y)=1\). Conversely mark a positive \(y\) and an adjacent zero \(x\) of a raw234 and subtract their stations, requiring that the resulting field have exactly the designated single double and one negative-single neighbor there. For true234 every such pair works. The positive shore is independent, so each \(y\) has eight negative and six zero neighbors. There are \(36U234\) pairs. For \(h=b-d_p\), if \(y=q\) is the other old root, removing both shifts requires \(x\sim p\) to clear the original double. Then \(x\) is a common old negative, \(p\) becomes a negative single adjacent to \(x\), and the result has two negative-single neighbors, not one. In the remaining case \(y\) is one of the four old zeros adjacent to \(p\). Its row in \(h\) sums to \(-8\), with one neighbor \(p\) at \(-2\) and no positive neighbors. Thus it has six ordinary negative and seven zero neighbors. Every zero neighbor \(x\) works: \(p\) clears since it sees \(y\), and if it remains \(-1\) then it misses \(x\). It follows that only \(y\) is a negative-single neighbor of the designated double \(x\). The seven choices consist of the old PNZ cap at \(py\) (old negative, raised to zero) and the six old zero neighbors of \(y\), all missing \(p\). The latter fact uses the independent old \(p\)-zero deck; the count six uses \(d_{N(b)}(y)=7\) and \(d_{P(b)}(y)=1\). This gives \(2\cdot4\cdot7 B=56B\) with the asserted split.

## Narrow atom counts and the orientation bound

The following equalities count a physical edge with its two distinct labels once; an induced path with identical end labels is counted with unordered ends, while distinct end labels orient it uniquely. One can convert an ordered-end atlas by multiplying by two for an identical-end path.
\[
\begin{array}{rcl}
\text{negative-double coordinate flags}&=&12U135+66U234+98B,\\
\text{nonadjacent pairs of negative doubles}&=&15U234+20B,\\
\text{adjacent }(-2,-1)\text{ edges}&=&36U234+68B,\\
(-1,-2,-1)\text{ induced paths, center }-2&=&2B,\\
(-2,0,-2)\text{ induced paths, center }0&=&12B,\\
(-2,-1,-2)\text{ induced paths, center }-1&=&0,\\
(-2,-1,-1)\text{ induced paths, center }-1&=&48B .
\end{array}
\]
The first four use the preceding profiles and the indicated neighbor counts. No negative single can see two negative doubles since the joint two-station inverse would have a coordinate \(-3\) in raw234. For the two PZZ identities, any marked path of either \((-2,0,-2)\) or \((-2,-1,-1)\) has sign sum \(-4\). Adding its three stations gives charge three and norm \(40+53-56=37\), hence a genuine 337. In the first case the shifted center is positive, its two ends zero. In the second case the farther \(-1\) end becomes positive \(p\), the center becomes zero \(u\), and the \(-2\) end becomes zero \(v\); they form \(p-u-v\). The bijections above count these marks exactly. In particular no extra assumption that the inverse is unit is needed.

The literal number with at least one negative double is
\[
                       12U135+51U234+78B .
\]
It is disjoint from the negative-single triangle group: adding the triangle stations would give true337 but leave the old negative double at most \(-2\) outside the triangle. Thus if \(T_-\) is the number of oriented raw040 vectors with a negative-single triangle, then
\[
 G040\ge T_-+12U135+51U234+78B .
\]
For all triangle-free 337s \(T_-=31B\) by the [exact one-triangle transfer](2026-12-21-theta0-unused-prism-face-raw040-58B.md); the displayed bound then becomes \(109B+12U135+51U234\). In general the [far-zero triangle result](2026-12-20-337-far-zero-star.md) gives \(T_-\ge8B\), yielding \(86B+12U135+51U234\). These are necessary graph-wide or fixed-extension census bounds in the stated scopes, not an exclusion or a tight upper bound on the full oriented shell.

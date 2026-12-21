# The exact two-inverse stock of the native N12 transport

Zhang, Yongxian

Work on the rank-38 last-six face \(\{016,020,125,127,226,337\}\). A field of charge \(a\) obeys \((A+4I)f=-2a\mathbf1\), has coordinate sum \(-11a\), and has squared norm equal to its cost. Write \(H\) for the number of actual original-native Hoffman 22-cocliques (native does not mean merely admissible in some extension). Any two distinct native blocks meet in one or eight, as in the [fixed-block angle calculation](2026-12-21-hoffman-fixed-native-n12-general-extra/README.md).

For a native block \(C\), let \(M_C\) count the genuine 337s \(b\) with \(C\) avoiding the two positives and containing twelve negatives. The image is \(f=b+1_C\), a genuine unit135. Let \(F\) count distinct such images over all blocks, and \(D\) count those having two inverse blocks. The [native two-inverse theorem](2026-12-21-native-hoffman-337-to-135-fives.md) gives at most two, so \(F=\sum_C M_C-D\).

## An exact stock of 55-sets

Let \(S\) range over the actual subsets with \(-1_S\) a charge-five, cost-55 field. (Equivalently the complement is the negative support of a genuine 444; necessarily \(|S|=55\), and its induced degree is six.) Call a native \(C\) high for \(S\) if \(|S\cap C|=20\), and write \(m(S)\) for the number of high blocks. Then:

\[
 D=\sum_S\binom{m(S)}2,\qquad
 \sum_S m(S)=\sum_C A_C,
\]
where \(A_C\) is the actual fixed-block angular population \(G337(C:s=-2)\), or equivalently the genuine 337s with both positives and **no negatives** in \(C\).

To see the second identity, \(b_C=1_C-1_S\) has charge three and cost \(55+22-2\cdot20=37\). It is a true unit337, with the asserted \(C\)-profile. Conversely \(S\) is exactly the negative support of \(b_C-1_C\), which is then a pure negative unit field of cost 55. The fixed-block angular convention is \(s=(-b(C)-12)/7\) on 337, so \(s=-2\) means \(b(C)=2\), exactly this profile.

For two high blocks \(C,D\), form \(f=1_C+1_D-1_S\), a charge-one field of cost \(19+2|C\cap D|\). Intersection one would give a genuine 121, absent. Intersection eight gives cost 35. If a common point \(x\) were outside \(S\), \(f_x=2\). Then \(f-d_x\) would be neutral of cost \(35+23-2(14+2)=26\), also absent in raw form: a neutral cost-26 field with any \(+2\) can subtract the station there to give charge \(-1\), cost 21, and the \(-2\) case is symmetric. Higher magnitudes are impossible at cost 26, since such a station shift would have negative squared norm. Thus both blocks meet in eight entirely in \(S\). It follows coordinatewise that \(f\) is unit; its two inverse 337s are \(f-1_C=b_D\) and \(f-1_D=b_C\), each of N12 type on the opposite block.

Conversely, if a unit135 \(f\) has two inverse blocks \(C,D\), it is positive at all eight of their shared points and at two private points on each side, with the negative shore outside their union. Consequently \(f-1_C-1_D\) is purely nonpositive and unit, of charge five and cost 55: its negative support is the exterior negative shore of \(f\), the eight shared points, and the twelve unmarked private points on each side. It has exactly 20 points in each block. This uniquely recovers \(S\) from the unordered inverse pair, and the verified at-most-two theorem precludes any repetition of \(f\) in the binomial sum.

## Cross-block price and a four-spread

Make the graph on actual native blocks whose edges are one-point intersections. Each set of high blocks is independent in this graph. If its independence number is \(\alpha\), then
\[
 2D\le (\alpha-1)\sum_C A_C,\qquad
 F\ge\sum_C M_C-\frac{\alpha-1}{2}\sum_C A_C .
\]
Here \(\alpha\) is the independence number of the actual block graph, not an assumed abstract maximum support. If there are no blocks take \(D=F=0\) separately. One can also price a block \(C\) by the largest independent set of this graph containing \(C\), minus one, in the left inequality.

Suppose instead that an actual four-spread exists, namely four core blocks pairwise meeting in their common point \(p\) as in the [native Hoffman four-spread discussion](2026-12-21-native339-empty-Hoffman-four-six/README.md). No \(S\) has two core blocks high. Let \(r(S)\) be the number of its high blocks outside this core. Thus when \(H=4\), \(D=0\). For \(H=5\), \(\binom{m(S)}2\le r(S)\). For \(H=6\), \(\binom{m(S)}2\le 3r(S)/2\); if its two noncore blocks meet in one, the stronger bound \(r(S)\) again applies. These are termwise inequalities, requiring no claim about the existence of a particular double image. This gives an upper bound on \(D\) in terms of the one or two **noncore** extreme-angle stocks, rather than those of all native blocks.

In particular, if \(L=C339-231-22H=0\), use the independently verified fixed-block \(M_C\ge12602\) and the [independently replayed fixed-block upper bound](2026-12-21-native-unit339-or-actual135-joint/README.md#an-optional-extreme-angle-bound-when-l0) \(A_C\le8502\), with dual constant \(22381851127/2632329\). Under a real four-spread the resulting global lower bounds for \(F\) are
\[
\begin{array}{c|r|r}
H & \text{upper bound on }D & \text{lower bound on }F\\
4&0&50408\\
5&8502&54508\\
6&25506&50106 .
\end{array}
\]
For \(H=6\) with the noncore blocks meeting in one the entries improve to \(17004\) and \(58608\). The formulae not substituting \(A_C\le8502\) remain valid independently of \(L=0\). There is no assumption on the input negative triangles in any of the displayed identities or counts. Under global \(\theta=0\) all these \(F\) images belong to the triangle-free-negative unit135 stock, because their negative shore is a subset of each inverse's negative shore. This is a lower bound on a specified stock, not a nonexistence result.


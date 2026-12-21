# A 337 has at most six extreme positive-angle cocliques in one extension

Zhang, Yongxian

In a hypothetical SRG(99,14,1,2) let b be a signed-unit field of charge three and squared norm 37. Suppose its two positive vertices P have both common neighbors negative in b; this holds for every b if there is no unit 026, by the [135/337 double-profile theorem](2026-12-20-conway-135-double-profile/README.md). Write E for the eight zero vertices adjacent to P, and l for the number of edges inside E. Let H be a fixed maximal seven-extension admitting b. Let m count the eligible 22-cocliques I with b·1_I=2: I contains the two positives and no negatives. If m>0, then
\[
                 m\le {1932-265l\over 292-15l}.
\]
In particular m≤6, and the integer upper bounds for l=0,1,2,3,4,5,6,7 are respectively 6,6,5,4,3,2,1,0. This bound is pointwise in H, not a bound on the total number of all such cocliques throughout the graph. The proof has no negative-triangle assumption. In fact it suffices that the chosen cocliques be mutually eligible in a single H; the pairwise intersection calculation, not the real projection, is the step that uses eligibility.

**The cocliques intersect in eight points.** Distinct eligible 22-cocliques exchange 7, 14 or 21 points: in one extension their exchange is divisible by seven because their centered isotropic classes belong to H. They share both points of P, ruling out 21. If they exchange seven, write I=S∪Z and J=R∪Z for the standard [Fano pair](2026-12-21-222-fano-gram-populations.md), where the independent sets S,R have seven sites each, Z has fifteen, each site of S sees four in R, and each of the remaining 70 sites Y sees exactly one site of each shore. Both roots lie in Z, neither I nor J meets any negative, so S and R consist of b-zeros. Summing Ab=−4b−6 across S yields b(Y)=−42. This is impossible: all 35 negatives of b are in Y and both positives are in Z, giving b(Y)=−35. Thus any two members intersect in 22−14=8 sites.

**Projection.** The all-ones vector is denoted by 1 and the all-ones matrix by J. Let C=3Id−A+J/9. From A²=12Id−A+2J one has C²=7C; C is seven times the orthogonal projector onto the real −4 eigenspace. Every 22-coclique I has four neighbors at each exterior vertex (equality in the first two incidence moments); consequently 1_I−(2/9)1 is in that eigenspace. So are B=b+(1/3)1 and the mean
\[
        U={1\over m}\sum_I1_I-{2\over9}1 .
\]
The pairwise intersection eight gives ||U||²=8+14/m−44/9=28/9+14/m. On P the uncentered mean is 1, and on E it is 0, since each E-site is adjacent to P⊂I. Write X=C1_P, Y'=C1_E. In the order X,Y',B their Gram matrix, multiplied by nine, and the vector of their scalar products with U, also multiplied by nine, are
\[
 M=\begin{pmatrix}406&-392&168\\-392&1960-126l&168\\168&168&234\end{pmatrix},\qquad v=(98,-112,84)^T .
\]
Indeed for vertex sets S,T one has (C1_S)·(C1_T)=7(3|S∩T|−1_S^TA1_T+|S||T|/9). The positive pair is independent, there are eight P–E edges (each E-site sees exactly one root), and 1_E^TA1_E=2l. Each positive vertex has ten negative and four zero neighbors; both common neighbors are negative, so those eight zero neighbors are distinct. Centering gives B=4/3 on P and 1/3 on E, ||B||²=26, and B·U=2+22/3. Finally X·U=7(2−4/9) and Y'·U=−7·16/9.

The determinant of M/9 is 392(1932−265l)/9. Positive semidefiniteness therefore gives l≤7; the determinant is then positive as l is integral. Projection gives
\[
   {28\over9}+{14\over m}\ \ge\ {1\over 9}v^TM^{-1}v
   ={14(6492-665l)\over9(1932-265l)}.
\]
Rearranging yields the claimed bound, which decreases with l. No computer enumeration is used.

**Exact companion flag and weighted count.** For every such pair (b,I), put h=−1−b+1_I. This is a genuine charge-four norm-44 field: its negative shore consists of the two roots and the 42 zeros of b outside I, and its other entries vanish. The inverse is b=−1−h+1_I whenever I meets the negative shore of a genuine 444 h in exactly two points. This is a bijection when one retains I; constant folds, addition and negation preserve fixed-H eligibility. Hence, writing K_(444,I)(2) for the number of eligible 444s whose negative shore hits I twice, under no eligible 026 (or under the direct local common-negative condition for all inverse 337s in the count),
\[
 \sum_{I\ {\rm eligible}} K_{444,I}(2)
 = \sum_{b\ {\rm eligible}}m(b)
 \ \le\sum_b c(l(b))\le 6 B_{337}(H),
\]
where c(l) is the nonnegative integer bound above (zero when l≥7). Without a common-negative assumption the same equality of flags holds, but the numerical inequality here applies only to the subset of flags whose 337 satisfies that condition. This is a crossed angular population bound, not a lower bound on B independent of the number of cocliques, and makes no assumption that the zero shore of a 444 is triangle-free.

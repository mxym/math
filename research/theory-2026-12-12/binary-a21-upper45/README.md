# A binary length-21 minimum-distance-10 code has at most 45 words

**Theorem.** $A_2(21,10)=A_2(20,9)\le 45$ for unrestricted binary codes.
Together with the classical lower bound this gives the interval **42–45**, not an exact value.

The previous [four-point bound](https://ir.cwi.nl/pub/20724) gave 47, and this repository's [previous certificate](https://github.com/mxym/math/blob/a4a68a1f6ee7504502aef2facf182709d6b308f8/research/theory-2026-11-20/binary-a21/README.md) excluded 47 words. The argument below is independent of both upper bounds. For the lower bound see [Kaikkonen (1989)](https://doi.org/10.1109/18.45298); a small positive control is included.

## Reproduction

Use standard Python 3.10 or later, assertions enabled. No solver or numerical package is needed.

    sha256sum -c SHA256SUMS
    python3 verify.py
    python3 positive.py

The finite checks are transparent subset enumeration and integer inequalities. The supplied 690 integers in weights.txt are witnesses, not discretized assumptions about the code. All their required inequalities are checked exactly. See VERIFICATION.txt for the expected output.

## 1. Signs, defects, and two global inequalities

Puncturing gives a length-20 code of minimum distance at least 9. Conversely, appending parity to such a code gives an even-weight length-21 code of minimum distance at least 10. Both operations preserve cardinality. If there were 46 or more words, we could therefore take **exactly 46 even words**, with no assumption of linearity.

Write their sign vectors as $v_i\in\{\pm1\}^{21}$, one per row of $V$. Set $D_{ii}=0$ and define the defect of a distinct pair by $D_{ij}=(d(i,j)-10)/2\in\{0,1,2,3,4,5\}$. We use

$$
VV^\top=20I+J-4D,\qquad
A_i=\sum_j D_{ij},\quad T_i=\sum_j\binom{D_{ij}}2,\quad
s=\sum_i v_i,\quad C=V^\top V-46I.
$$

Then $v_i\cdot s=66-4A_i$, and

$$
\alpha=\|s\|^2/4=759-\sum_i A_i
$$

is positive since it is nonnegative and odd. The second energy is

$$
F_i=v_i^\top C v_i=-480+8A_i+32T_i,\qquad
\sum_i F_i=\|C\|_F^2.
$$

Indeed the diagonal square contributes $21^2$, the other 45 terms are $(1-4D_{ij})^2$, and one subtracts $46\cdot21$. The sum identity uses $\operatorname{tr}C=0$.

For two distinct columns $a,b$ let $m_a,m_b$ count their minus signs. Then $C_{ab}=46-2(m_a+m_b)+4m_{ab}$, with $m_{ab}$ the number negative in both. If $m_a,m_b$ have the same parity then $C_{ab}^2\ge4$. At least $\binom{10}2+\binom{11}2=100$ unordered column pairs have matching parity. Consequently

$$
\sum_i F_i\ge800,\qquad 4\sum_i T_i-\alpha\ge2101. \tag{1}
$$

We next bound $\alpha$ and then force the opposite inequality on the second energy.

## 2. Neighbor profiles

At a vertex write $(q,p,k,h,g)$ for the counts of neighbors of defects $1,2,3,4,5$, respectively. Defect-zero neighbors are implicit. The following are necessary:

* $g=1$ forces $p=k=h=0$; $h=1$ forces $k=g=0$ and $p\le6$. Neither $g$ nor $h$ can exceed one.
* When $g=h=0$, the possible $k$ are $0,1,2,3,4$ and the corresponding upper bounds on $p$ are $15,10,6,3,0$.
* Across a defect-4 edge, $p+p'\le10$.
* Across a defect-3 edge, if one endpoint has $k=4$, the other has $k'=1$. For $k+k'=6$ we have $p+p'\le4$; for $k+k'=5$ we have $p+p'\le7$.

Here is the proof. Relative to a center, a neighbor of defect $a$ has an agreement set of size $11-2a$. Two such sets, for defects $a,b$, intersect in exactly $6-a-b-c$ positions where $c$ is the defect between the two neighbors. This follows by taking the symmetric difference. In particular the defects on a triangle sum to at most 6.

The $k$ agreement 5-sets are disjoint; each agreement 7-set meets each of them at most once. Two 7-sets meet in at most two positions. To exclude $p$ one above each claimed cap, keep just that many 7-sets and all the 5-sets. Their total pairwise intersection is at most $2\binom p2$. In each of the $k$ groups of size 5 let $u$ range from 0 through $p$ total incidences; the remaining $21-5k$ positions have $7p-\sum u$ incidences. For $t=an+b$, $0\le b<n$, the minimum of $\sum\binom{t_j}2$ over $n$ slots of total $t$ is $n\binom a2+ab$, by balancing. Minimizing the sum of these lower bounds gives respectively 245, 111, 43, 14, 3 against capacities 240, 110, 42, 12, 0. The verifier runs the very small minimizations directly.

For a defect-4 edge the endpoints coincide on three positions and are opposite on the other 18. Each endpoint's 7-sets lie in these 18 positions. The same incidence bound excludes seven sets. If there are six, equality holds and exactly six positions have multiplicity three, the others two. Any 7-set from the opposite endpoint meets each of those six sets at least three times: the two represented words coincide on the three common positions and their distance elsewhere is $4+2|L\cap L'|$. Thus the opposite set must use at least four of the six triple positions. At most three opposite sets can do so, as their pairwise intersections are at most two (choose four triple positions per set; the omitted pairs must be disjoint). This proves $p+p'\le10$.

## 3. Defect-3 edges and the two finite cases

Orient the coordinates of a defect-3 edge $x,y$ so $x$ is all positive, $y$ positive on their five common positions $S$ and negative on the other 16 positions $R$. All agreement sets below are with the respective incident endpoint. The other defect-3 neighbors on either side have their 5-sets in $R$. Opposite-side 5-sets meet in at least two positions because the distance between the represented words is $6+2|L\cap L'|$. Three disjoint 5-sets cannot each meet a fourth in two positions. This proves the assertion when $k=4$.

Take all $b_0=k+k'-2$ other defect-3 neighbors of the endpoints and any $b_1$ of their defect-2 neighbors. These are distinct: no third word can have defects at least two to both endpoints, by the triangle bound. Weight the former vectors by 2 and the latter by 1. Their sum $W$ satisfies

$$
\|W\|^2\le20(4b_0+b_1)+(2b_0+b_1)^2
$$

since distinct inner products are at most 1. On $S$, the former vectors are entirely negative and the latter have at most one positive position. Thus $\|W\|^2\ge (10b_0+3b_1)^2/5$. This rules out $(b_0,b_1)=(4,5)$ and $(3,9)$, giving the required bound for $k+k'=6$ and leaving only $(3,8)$ to exclude when $k+k'=5$.

In the remaining case $p+p'=8$, swap endpoints if necessary so that $k\ge k'$. The possibilities for $(k,k';p,p')$ are **$(4,1;0,8)$, $(3,2;2,6)$, and $(3,2;3,5)$**. This includes their reversals by the swap, in particular the $(1,4)$ orientation. The upper bound for $\|W\|^2$ is 596. On $S$ all eight defect-2 neighbors must have exactly one positive position: a single miss gives at least $56^2/5>596$. The five entries of $W$ there are even and sum to $-54$, so their squared sum is at least $2\cdot12^2+3\cdot10^2=588$. On $R$ the sum of entries of $W$ is

$$
-12(k-1)-4p+12(k'-1)+4p'=\begin{cases}
-4 & (k,k';p,p')=(4,1;0,8),\\
4 & (k,k';p,p')=(3,2;2,6),\\
-4 & (k,k';p,p')=(3,2;3,5).
\end{cases}
$$

Indeed a defect-3 neighbor on the $x$ side contributes $2(5-11)$, a defect-2 neighbor $6-10$, and the signs reverse on the $y$ side. Every entry of $W$ is even, so the $R$ contribution is at least 8. Equality is therefore forced throughout. **All eleven chosen neighbors must have mutual distance exactly 10.**

First suppose $(k,k';p,p')=(4,1;0,8)$. On $R$, the three remaining $x$-side 5-sets are disjoint and cover 15 positions. Each $y$-side agreement 7-set has one position on $S$ and six on $R$. Its part on $R$ must meet each of the three 5-sets in exactly two positions, since the corresponding distance equals $1+16-5-6+2|\text{intersection}|=10$. Thus all eight avoid the unique uncovered position. At that position the three $x$-side vectors contribute $-6$ to $W$, and the eight $y$-side vectors contribute $+8$, giving $+2$. Yet the even entries on $R$ have sum $-4$ and squared sum 8, so exactly two must equal $-2$ and all others zero. This contradiction excludes the case.

For $(k,k')=(3,2)$ the remaining check uses only subsets of a 16-element set. Use zero-based indices in $R$ and $S$ separately.

* On the $x$ side the other two 5-sets are $A=\{0,\ldots,4\}, B=\{5,\ldots,9\}$ in $R$. Each 7-set uses one point of $S$, at most one from each of $A,B$, and at least four of the last six positions $T$. Because $p\ge2$ and pairs intersect in at most two positions, each uses exactly four of $T$. Their omitted pairs of $T$ are disjoint, and their choices within each of $S,A,B$ are distinct. Permuting the groups separately, the $i$-th 7-set has position $i$ in $S$ and in $R$ has
  $F_i=\{i,5+i\}\cup(T\setminus\{10+2i,11+2i\})$, for $0\le i<p$.
* The remaining $y$-side 5-set $L$ in $R$ must meet $A,B$ and all $F_i$ in two positions each. A $y$-side 7-set consists of an index $j$ in $S$ and a 6-set $Z$ in $R$. It must meet $A,B$ in two positions each and satisfy $|Z\cap F_i|=2+[i=j]$. These are precisely the opposite-side distance-10 conditions, obtained by complementing on $R$.
* On the $y$ side we also require $|Z\cap L|=1$ and for two such candidates $|Z\cap Z'|=2-[j=j']$ by same-side distance 10.

The function critical lists all $L$ and all $(j,Z)$ as above, filters for the chosen $L$, and searches every compatible subset of $8-p$ candidates in increasing order. Its only cardinality cut is having too few candidates. There are 72 choices of $L$ and 1,161 candidate pairs before filtering when $p=2$; for $p=3$ the numbers are 12 and 528. Neither case admits a full selection. This finishes the defect-3 edge restrictions.

## 4. Bounding the imbalance

Temporarily omit $q$, which can only increase the upper estimate for $4T_i-A_i$. This gives
$B_i=2p+9k+20h+35g\le36$ by the profile bounds. Combining this with (1) and $\sum A_i=759-\alpha$ gives $\alpha\le157$.

In fact $\sum(4T_i-A_i)\le31\cdot46$. For $k=h=g=0$ this holds pointwise. For the vertices meeting a defect-5 edge, note that $\|v_i+v_j\|=2$ on that edge, whence

$$
|A_i+A_j-33|\le\sqrt\alpha<13.
$$

Each has $T=10$, so their average $4T-A$ is at most 30. The remaining vertices have either $k>0$ or $h=1$. For these divide $B_i-31$ among the $k$ incident defect-3 edges or the single defect-4 edge respectively. On every compatible such edge the two shares sum to at most zero. This small integer comparison is checked in check_bootstrap over all profiles; it is also immediate from the bounds in Section 2. These categories are disjoint, proving the assertion.

Now (1) yields $2101\le31\cdot46+759-2\alpha$, i.e. $\alpha\le42$. In particular the odd numbers $r_i=2A_i-33$ satisfy $r_i^2=(v_i\cdot s)^2/4\le21\alpha\le882$, so $|r_i|\le29$.

## 5. A transport inequality and its integer certificate

Let $x_i=r_i/2$ and $U=\sum x_i^2$. Then $\sum x_i=-\alpha$ and $s\cdot\sum x_i v_i=-4U$. By the Gram identity and Cauchy–Schwarz,

$$
x^\top D x=5U+\alpha^2/4-\left\|\sum x_i v_i\right\|^2/4
\le 5U+\alpha^2/4-U^2/\alpha.
$$

Use $\alpha^2/4\le (21/2)\alpha$ and $U^2/\alpha\ge23U-(529/4)\alpha$, the latter by squaring $U-(23/2)\alpha$. Multiplying by 16 and substituting $r=2x$ gives

$$
\sum_i(72r_i^2+1142r_i)+\sum_{i<j}8D_{ij}r_i r_j\le0. \tag{2}
$$

Each line of weights.txt contains five integers $d,p,k,r,z$. The last is a charge to one endpoint of an edge of positive defect $d$. The profile indices $p,k$ are used only when $d=3,4$ and are replaced by $-1,-1$ otherwise. These arbitrary signed charges were found with a linear program; their derivation is unnecessary for their verification.

1. At every eligible vertex profile, with $n_d$ incident edges of defect $d$ and corresponding charges $z_d$, the program checks
   $$153F_i\le2625+72r_i^2+1142r_i+\sum_{d=1}^5 n_d z_d.$$
   It ranges over exactly the profile caps of Section 2, all $q\ge0$ giving at most 45 neighbors of positive defect, and $r^2\le882$. This is 900 profiles, with no realizability assumption.
2. For every pair of charge keys with the same $d$ that is not forbidden in Section 2, including identical keys, it checks $z+z'\le8drr'$. It performs 107,322 comparisons. No global edge-frequency or pairing assumption is made.

Summing the vertex inequalities, combining the two charges on each edge and applying (2), we obtain

$$
153\sum F_i\le46\cdot2625=120750<122400=153\cdot800.
$$

This contradicts (1). Hence the code has at most 45 words.

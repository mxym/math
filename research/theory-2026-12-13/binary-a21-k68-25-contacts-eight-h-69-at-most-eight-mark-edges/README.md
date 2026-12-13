# Six TT4 allow at most eight marks inside W at H mark degree 69

Author: Zhang, Yongxian.

Consider an even binary code of length 21, size 44 and minimum distance at least ten with exactly four unordered distance-twenty pairs. Append a column of ones to the ordinary sign matrix to form $U$, where $U^\top U=44I+2P$ and $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2=68$. Delete the eight paired endpoints. Among the remaining 36 words $Z$ call distances 12, 14, 16 and 18 contacts, marks, arms and H-pairs. Suppose there are $E=25$ unordered contacts, exactly eight H-pairs (16 endpoints $H$), and total mark degree $A=69$ on $H$. Put $W=Z\setminus H$.

**Claim.** In either surviving six-TT4 alternative, $W$ contains at most eight unordered marks. This does not exclude the alternatives at smaller mark counts, or a 44-word code.

Use the equality packet 0e75163575f90c212a5c9a37b928ea13036f07f8, README Sections 1 and 3 and ADDENDUM Sections 2–3. Degrees refer to arms. A TT4 is a degree-two row with four marks and both neighbours cubic. In the two alternatives the six TT4 subdivide the edges of $K_{2,3}$ or a theta graph of path lengths $1,2,3$. Each uses **five** cubic rows: the two isolated cubics in the cubic-induced graph and three one-mark path endpoints. In both cases the union $R$ of the five cubics and six TT4 has eleven rows and at least twelve distinct arms (two per TT4). Each TT4 has contact degree $8-2\cdot4=0$.

Write $M_W,M_H$ for the unordered marks inside $W,H$ respectively, $C_H$ for the unordered contacts inside $H$, and $V=\frac12\sum_{w\in H}w$ on ordinary 21-coordinate signs. The addendum gives $M_W\le9$; at equality,
$$
 M_H=18,\qquad C_H\in\{2,3\},\qquad \|V\|^2=8-2C_H .
$$
Assume equality. At least five H-pairs have nine marks, because each has at most nine and $69=8\cdot8+5$. For each such pair the endpoint contact degrees are even and sum to two, so one endpoint has no contacts. With $E<32$ and the six TT4 clean to $H$, the lemma in Section 1 of 92b454c6b43ff630e3b374dd6d20ac0c99b4baff applies if $C_H\le2$ and gives $M_H\le16$, a contradiction.

Thus $C_H=3$ and $\|V\|^2=2$. For a TT4 row $v$, let $p_H(v)$ count its marks to $H$. Its distances to $H$ are ten or fourteen: it has no contacts, it has no H-mate and no arm can meet an H-endpoint by the triangle perimeter bound 42. As $V$ is integral,
$$
 |8-4p_H(v)|=|v\cdot V|\le\|V\|_1\le\|V\|^2=2 .
$$
Consequently each of the six TT4 has exactly two marks to $H$ and two to $W$.

Finally let $m_R$ count the unordered marks inside $R$. The sum of eleven ordinary sign rows is odd in every coordinate. At baseline distance ten, distinct rows have product one; each unordered arm reduces the squared norm of their sum by 24 and each unordered mark by 16. Hence
$$
 21\le\left\|\sum_{v\in R}v\right\|^2
 \le11(11+20)-12\cdot24-16m_R=53-16m_R .
$$
So $m_R\le2$. Of the twelve mark incidences from TT4 to $W$, only an edge between two TT4 is counted twice, and each such edge lies in $R$. Subtracting **one** per duplicated edge gives $M_W\ge12-m_R\ge10$, impossible.

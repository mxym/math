# An exterior-deletion obstruction for full marked cubics: at most 30 contacts at energy 68

**Theorem.** Let a length-21 even binary code have 44 words and minimum distance at least ten. Suppose it has exactly four unordered distance-20 pairs and column energy $K=68$. Remove the eight endpoints of those pairs. Among the remaining 36 rows $Z$ at most **30 unordered pairs** have distance twelve. This does not preclude four such deleted pairs, nor even the indicated energy, and makes no improvement to the unconditional upper bound 44.

## 1. Inputs and conventions

Use the following two fixed inputs with their documented prerequisites:

* The corrected v2 **at most 31** result, eb388120fbd971635f21e202c0d01dfcb9a9fbec, archive SHA-256 1ce107d6e413d7a7f170f23dbe4370d82b777bd08616b37ff653ee62999e4b20. The identical screen.py, SHA-256 680292438dc0ec4231bd0aaf7a76a999c35c6a22fa09654c36a687ca821074ab, is supplied as prior.py.
* Only the **full marked root** search in Sections 1–2 at 552d3c6ecdeea26eacda5a246d8b43137ed912ec, archive SHA-256 b5cea753c424134531aaeb1a0212b7fcbf5767814698592280a08c1453977944. Its local geometry assumes four deleted pairs, not any particular energy. The recorded invocation full84 30 on the sixteen marked charts (marked.txt SHA-256 df8e8c70c2d9394a8add840aca38e4d7652d405963c0bc99a94324654aad7517) has 293,963,175 calls, 28,272 leaves, 384 with pools of size at least four, **zero compatible quartets**. We do not use its ten-mark H test or energy-84 arithmetic.

Append a constant positive column to the 44 sign rows to form $U$, and write $U^\top U=44I+2P$, $K=\sum_{i<j}P_{ij}^2$. Within $Z$, call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. Write $E$ for the contact count and $q_v,p_v$ for contact and mark degrees. Assume **$E=31$**, the last case given the first input. The arm graph has girth at least six and maximum degree at most four; its degree-four stars are entire components. The cubic vertices form $T$. Put $l_v$ equal to the number of lower-degree arm neighbours of $v\in T$, and call $v$ full if $l_v=0$. A full cubic has at most one mark; other cubics have $p_v\le l_v$. The set $\mathcal F$ of full marked cubics is independent in the arm graph at $E=31$ by the first input Section 2.1. Write $F=|\mathcal F|$.

For ordinary sign rows let $a=\frac12\sum_Z v$, $e=\|a\|^2$. The entries of $a$ are integers and $\|a\|_1\le e$. Within $T$ we have
$$
 v\cdot a=10-4p_v-2q_v .
$$
Write $t=|T|$, $l=\sum_Tl_v$, $x=\sum_Tp_v$, $u=\sum_T q_v$ and $z=u-2t$. Call a vertex **heavy** if it has at least three contacts within $Z$.

## 2. Every heavy vertex belongs to every full marked anchor list

Fix $o\in\mathcal F$. Its anchors are itself, its three arm neighbours, their six further arm neighbours and its one mark. These are the eleven anchors of the second input, with $c$ contacts internal to them. Suppose a heavy vertex lies outside the anchors. Omit **that one vertex**. On the remaining $n=24$ exterior rows there are at most $Q=31-3-c=28-c$ contacts, including those to the anchors. All the necessary local restrictions of the original test persist: relative to the root, further rows have weight ten or twelve, there is no distance eighteen to an arm vertex, no further arm to an exhausted cubic and no distance twenty between undeleted rows.

Take a largest subset of the 24 clean to each other and the anchors, choosing the lexicographically first in the original integer-mask order, and let $s$ be its size. The comparison against the original full84 cutoffs is
$$
 s\ge n-Q\ge c-4\ \ge\ 25-(30-c)=c-5,
$$
$$
 (2n-2s-Q)_+\ \ge\ (20-2s+c)_+
    =\big(2\cdot25-2s-(30-c)\big)_+ .
$$
Indeed one exterior deletion per contact proves the first estimate. Every unchosen exterior row has a contact to the anchors or subset. If $j'$ have exactly one and there are $u'$ contacts among them then $Q\ge j'+2(n-s-j')+u'$. Removing one endpoint per internal contact yields the indicated lower bound on mutually clean single-contact rows. The chosen set still has $s\le24<25$, so the upper cutoff also holds. The order and exchange tests apply to the 24 rows themselves: a single-contact row hitting a chosen row must be later than it, and two mutually clean such rows cannot hit the same chosen row.

Thus this subset of a **thinned list** gives a witness at the old test thresholds. The deleted-pair step does not insist that the subset be maximum in the larger code. It admits the four original distance-20 pairs, which meet the same distance requirements against the anchors and chosen rows; already this contradicts its zero quartet count. Even a subsequent test for a full 25 exterior rows would be valid: the unrestricted original A pool (ten or twelve in weight with the anchor distance restrictions) still contains the temporarily omitted vertex, and the completion step does not require its rows to be clean. We never count 24 as 25.

## 3. Cubic counting at high contact degree

Put $R_0=T\setminus\mathcal F$. For $v\in R_0$ let $a_v,b_v$ count its arm neighbours in $\mathcal F,R_0$ respectively. Thus $a_v+b_v+l_v=3$ and $p_v\le l_v$, including the unmarked full case.

A heavy $v\in R_0$ must occur in every list in Section 2. It can be a child of $a_v$ roots, a grandchild only through a neighbour $r\in R_0$ (each root's children are cubic and outside $\mathcal F$), and a mark of at most $p_v$ roots. Therefore
$$
 F\le a_v+p_v+\sum_{r\sim v,\ r\in R_0}a_r
 \le 3+\sum_{r\sim v,\ r\in R_0}(a_r-1)\le 6,
$$
since each such $r$ has $a_r\le2$. Adjacency here means an arm.

If $e\le4$ and $F\ge4$, this forces a neighbour $r\in R_0$ with $a_r=2$. Then $b_r=1,l_r=p_r=0$, and $10-2q_r\le4$ makes $r$ heavy too. The same inequality applied to $r$, whose only neighbour in $R_0$ is $v$, gives $F\le 2+a_v\le4$. Consequently:

* When $e\le4,F\ge5$, no member of $R_0$ is heavy. Every member has $p_v\ge1$ (otherwise $v\cdot a\ge6$), hence $l_v\ge1$.
* When $e=0,F=4$, every heavy member of $R_0$ has $a_v=2,b_v=1,l_v=p_v=0$, and its unique neighbour there is also heavy. They form a matching. All other members have exactly two marks since $q_v=5-2p_v$ is nonnegative and at most two. Therefore $2(t-F)-(x-F)$ must be a multiple of four.

If $v\in\mathcal F$ is heavy, each other member of $\mathcal F$ must share an arm neighbour with $v$ or be its mark. There is at most one mark and at most six such other roots reached in two steps. Thus $F\le8$. When $e\le4,F\ge5$, each arm neighbour is in $R_0$ and has $l_r\ge1$ as just proved, so there are at most three other roots reached in two steps and $F\le5$. Moreover, if only members of $\mathcal F$ can be heavy, then
$$
 z\le F(1+e/2)
$$
since $p_v=1$ gives $q_v\le3+e/2$ there.

One remaining support case will be used: **$e=6,F=8$**. Only members of $\mathcal F$ can be heavy. If $z>4$ there are at least two heavy ones. For each, equality in $F\le8$ forces all six vertices two arm steps away to be in $\mathcal F$. Hence all three of its neighbours are unmarked full cubics in $R_0$. They have $q_r\le2$, so $r\cdot a\ge6$ forces equality, $\|a\|_1=e=6$. The integer vector $a$ has six nonzero entries, all units; each such neighbour agrees with their signs on all six positions. The two heavy roots share at most one neighbour by girth, giving at least five distinct rows agreeing on those six positions. Restrict five to the other fifteen positions. Their ten distances sum to at least 100, but each column contributes at most $2\cdot3=6$, a contradiction.

## 4. Exhaustive arithmetic

Use the exact $E=31$ control of the first input. It leaves 278 of 6,428 rows; none has a leaf, isolated vertex off H or four-star. For every row try the actual integer
$$
 (x-l)_+\le F\le\min\{x,\lfloor(3t-l)/6\rfloor\}.
$$
In the three inequalities of Sections 2.1–2.2 there, replace the upper bound for total nonfull deficit by the **actual** $d=l+F-x$. Explicitly the former $G$ must satisfy $G\le6d$, also $2G\le3d$ at $e<4$ and $2G\le9d$ at $e=4$. These only use incidence counting, mark capacities, and the sign argument at $e=4$. They give 285 expansions; the signed-excess value $z$ is positive in all. There must be a heavy cubic.

| Case | Rows | Contradiction from Section 3 |
|---|---:|---|
| size | 14 | $F>8$ |
| three | 253 | $e\le4,F>5$ |
| sum | 13 | $e\le4,F=5,z>F(1+e/2)$ |
| support | 3 | $e=6,F=8,z=16$ |
| matching | 2 | $e=0,F=4$ and the divisibility test fails |

This proves the theorem. Run **sh replay.sh** with Python 3.10 or later (assertions enabled), sha256sum and cmp for the entire new calculation. Rows in rows.txt follow the first input's column names, then $F,d,G$ and the case. The long searches underlying the two earlier inputs are not repeated.

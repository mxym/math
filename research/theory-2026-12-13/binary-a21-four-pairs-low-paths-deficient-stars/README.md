# Four deleted pairs: low paths and deficient cubic stars below 26 contacts

Let an even binary code of length 21, minimum distance at least ten and size 44 have exactly four unordered pairs at distance twenty. Delete their eight endpoints to obtain $Z$. Distances twelve, fourteen, sixteen, eighteen in $Z$ are called contacts, marks, arms and H-pairs, of respective degrees $q_v,p_v,\delta_v,\eta_v$. Other degrees and edges refer to arms. Put $H$ equal to the H-endpoints, $W=Z\setminus H$, $T$ equal to the cubic vertices, $L=W\setminus T$. Write $h=|H|$. Suppose $W$ consists of $t$ cubics, $k$ vertices of degree two (K-rows), and $j$ leaves. With ordinary sign coordinates put $a=\frac12\sum_Z v$ and $e=\|a\|^2$.

**Theorem.** Suppose the number $E$ of unordered contacts in $Z$ is at most 25. Then the following profiles $(h,j,k,t,e)$ are impossible:
$$
 (10,0,12,14,0),\quad (12,0,10,14,4),\quad
 (14,1,8,13,2),\quad (16,1,8,11,0).
$$
Moreover in profile $(14,0,10,12,2)$ we must have $E=25$; the subgraph on $T$ is a forest with either three components, one an isolate, or four components, one or two of them isolates. There are at least six nine-mark H-pairs, and seven in the three-component case.

Only the listed profiles are addressed. The column energy of the complete code is not specified. The proof is analytic; **sh replay.sh** runs supplementary small checks of numerical inequalities and necessary path tests with Python 3.10+ and assertions enabled. The earlier results cited below are not rerun.

## 1. Local inputs

Use the local arguments of af00762cddee21a3a46ffb9e8ba3449a57455060 Section 1 and its cited inputs, not its energy-specific arithmetic. In detail:

* H-pairs are disjoint, incident to no arms. Arm girth is at least six. Incident arm agreement blocks are disjoint five-sets, so siblings are at distance ten. The ends of a simple three-edge path with cubic internal vertices are at distance ten if at least one internal vertex has a mark (12a08fab6d27a80bb5115769cb6e668f47673b3c Section 4).
* $d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v$, $|d_v|\le\|a\|_1\le e$ since $a$ is integral. For $v\in T$ write $l_v$ for its number of neighbours in $L$. Then $p_v\le l_v$ (no marked full cubic at $E\le30$).
* Each H-pair is incident to at most nine marks. An H9 is such a pair with nine marks; its anchor consists of that pair and its nine marked rows. By 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2, for every set $D$ exterior to its anchor,
$$
 F(D)=\sum_{v\in D}(q_v-2)-c(D)\le E-23\le2
$$
with $c(D)$ the contacts internal to $D$. This also applies to every $D\subset W$ of total mark degree **less** than the number of H9: some H9 anchor then misses $D$. The same exterior argument with the empty set at a ten-mark pair gives $0\le E-27$, explaining its exclusion.
* A K-row with two cubic neighbours is TT. None has five or more marks: the only case not already excluded by $|d_v|\le e\le4$ is exactly five at $e=4,q_v=0$, contrary to $E+q_v\ge29$ by 17dc727c78f5dce3092c7f088fc5aa443bf1f39e. A TT with four marks whose grandchildren have degrees two or three requires a total weight of at least two at its two cubic neighbours. Here $r_v=l_v-p_v$ on $T$ and the incidence weight is
$$
 \kappa_v=\begin{cases}0&r_v=0,\\1&r_v=1,\ l_v\ge2,\\2&\text{otherwise}\end{cases}
$$
by eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1. If a leaf is present, at most two TT have it as a grandchild. If no cubic is isolated in the subgraph on $T$, at most **one** TT does: the leaf's neighbour, if cubic, has at most one additional neighbour in $L$.

Let $l=\sum_T l_v$, $(A,x,B)$ be total mark degrees on $H,T,L$, $r=l-x$ and $I$ the number of isolates of the subgraph on $T$. Then
$$
 P=A+x+B=\tfrac14(20h+10t+16k+22j-2e)-E.
$$
This is even, and $A\le9h/2$ with at least $A-4h$ H9. The subgraph on $T$ has $(3t-l)/2$ edges. With $R=\sum_T l_v\kappa_v$,
$$
 R\le3r,\qquad R\le2r+2I.
$$
Indeed $l_v\kappa_v>2r_v$ only at $l_v=3,p_v=1,2$; the excess is respectively two and one. There are at least $n=\max(0,l-k-j)$ TT since each non-TT K-row uses at least one incidence not directed at a cubic. For $e=0,2$, each K-row has at most four marks; a leaf has at most $b=\lfloor(22+e)/4\rfloor$. Thus
$$
 B\le4k+jb-n+\min(n,\lfloor R/2\rfloor+2j). \tag{1}
$$

## 2. Short runs of one-mark cubics

Write $z_v=q_v-2$ on $T$, so $d_v=6-4p_v-2z_v$. The sum of any three consecutive distinct vertices on an arm path is itself a sign row: at each position not both incident edges can agree. Therefore
$$
 \sum_{\text{three}} z_v\ \ge\ 9-2\sum_{\text{three}}p_v-e/2. \tag{2}
$$
Here and below the three vertices are cubic. They have no internal contact, since the outer two are siblings.

Assume at least four H9. For $e\le4$ no three consecutive cubics can have total mark degree at most two: (2) would give at least three, contradicting $F\le2$. In particular on any cycle induced or not on $T$ every vertex has exactly one mark: each has $l_v\le1$, and a zero violates (2). On **any path or cycle** of one-mark cubics, four consecutive distinct vertices have no internal contact by the three-edge rule. At least three positive $z_v$ among the four are impossible: select just three positives, of total mark degree three, contradicting $F\le2$. Otherwise select the at most two positive terms alone. Their total mark degree is at most two and $F\le2$ bounds their sum by two. Hence the positive part sum, and thus the whole sum, on the four is at most two. We never need all four simultaneously outside an anchor. Both applications below at $e=2$ in fact have at least five H9.

* **$e=0$.** With any H9, a zero-mark cubic is impossible since it has $q_v=5$ and violates $F\le2$ on its own. Thus $1\le p_v\le2$ and the subgraph on $T$ has maximum degree two. At four or more H9 a run of three one-mark cubics is impossible since they each have $z_v=1$. Hence components are paths of at most four vertices, allowing isolates.
* **$e=2$.** Any run of one-mark cubics has $z_v\ge0$; each consecutive triple sums to at least two by (2), while each consecutive four sum to at most two. This precludes a run of six: the two outer positions of each four must be zero, so all six would be zero. In particular there is no cycle (girth at least six). A cubic of degree three within $T$ is unmarked. It has at most one neighbour of internal degree at least two, otherwise a forbidden triple of mark sum at most two. That neighbour cannot continue to another vertex of internal degree at least two, again by the same triple. Nor can it be a second branch point, since two adjacent unmarked cubics and a further neighbour of the first give a triple with total at most two. Thus a component with a branch has at most five vertices. A path has at most seven, since its interior consists of one-mark vertices apart from a possible zero. A zero interior vertex cannot lie among three consecutive interiors by the same forbidden triple. More explicitly, if there are at least three interior vertices, every interior vertex belongs to such a triple and all have one mark.
* **$e=4$.** On a cycle in $T$ all vertices have one mark and each consecutive triple has sum of $z_v$ at least one. A value at least two would force the next three values nonpositive by $F\le2$ on pairs, impossible. If a vertex has negative value, the two preceding and two following values must all be one, giving three positives among four consecutive vertices. Hence on a cycle $z_v\ge0$ and $d_v\le2$. Also no additional edge in $T$ can touch such a cycle, as a vertex with three cubic neighbours is unmarked. Consequently the number of edges in the subgraph on $T$ is at most $t-I$, with equality only if all nontrivial components are cycles.

## 3. Four excluded profiles

**$(10,0,12,14,0)$.** We have $P=133-E\ge108$, $A\le45$, $B\le48$, so $x\ge15$. By (1), using $n\ge l-12$,
$$
 x+B\le60+\lfloor r/2\rfloor.
$$
Thus $r\ge6+2(45-A)$, whereas $r\le24-x\le9$. Therefore $A\ge44$, giving at least four H9. As $x\le24-6=18$, at least $28-18=10$ cubics have one mark. The contact graph on these vertices has maximum degree three (each has $q_v=3$). It has an independent triple, by greedily discarding at most four vertices per selection. This violates $F\le2$ on that triple.

**$(12,0,10,14,4)$.** Again $P=133-E\ge108$. Put $X=(20-l)/2$, the number of K-K edges. A heavy K-row has five marks. Let $J$ count them. Each is non-TT and negative relative to the signs of $a$ on four unit positions, since $d_v=-4$ (a single entry of magnitude two would be insufficient). If there are at least three, no two can share an arm: the half-sum of that pair has dot product at least $4-1=3$ with the third by their five agreement places, contrary to the minimum distance bound of one. Thus $J=0$ for $X=0$, $J\le2$ for $X=1$, and $J\le X$ for $X\ge2$.

Let $N$ count TT with four marks. Since at most $2X$ rows are non-TT,
$$
 34+2X+r\le54-x\le B\le30+2X+J+N,\qquad B\le40+J,\qquad 2N\le R.
$$
If $X=0$, this requires $r\ge8$ by $N\le3r/2$, but $B\le40$ gives $r\le6$. If $X=1,2$ then $N\ge2+r$, so $r\ge4$ and $I\ge2$ by $R\le3r,2r+2I$. If $X=3$, $N\ge1+r$ so $r\ge2$. In every remaining case
$$
 A\ge108-(20-2X-r)-(40+J)=48+2X+r-J\ge52,
$$
giving four H9. By Section 2 there are $11+X$ edges on $T$, at most $14-I$. This rules out $X>3$, and $X=2$ since then $I\ge2$. At $X=3$ every component is a cycle, giving $r=0$, impossible.

At $X=1$ we have exactly two isolates, the other twelve vertices lying on cycles. Only the two isolates can contribute to $r$. Since $2N\ge2r+4$, both must contribute the maximum excess two to $R-2r$. Hence both have one mark and $r=4$. Then $N=6$ and $J=2$, so the two ends of the unique K-K edge are heavy. Neither isolate is adjacent to these ends: each isolate has weight two at all three incidences, and all twelve weight units are needed by the six TT with four marks. Thus each heavy end has a cubic neighbour on a cycle. On the four active positions both heavy ends agree, so that cubic neighbour is positive on all four by disjointness of incident agreements. This gives $d_v=4$, impossible on the cycle by Section 2.

**$(14,1,8,13,2)$.** Here $P=139-E\ge114$, $A\le63$, $B\le38$ so $x\ge13$. By (1), $x+B\le49+\lfloor r/2\rfloor$ using $n\ge l-9$. Thus $r\ge4$ but $r\le17-x\le4$. This requires $l=17,x=13,A=63,B=38$ and $R=12$, so $I\ge2$. With seven H9, the cubic subgraph is a forest. It has eleven edges but at most eleven nonisolated vertices, impossible.

**$(16,1,8,11,0)$.** We have $P=145-E\ge120$, $A\le72$, $B\le37$ and $x\ge11$. Thus $r\le6$ and $x+B\le48+\lfloor r/2\rfloor$ by (1), so $A\ge69$ gives at least five H9. The eleven cubic vertices form paths of at most four vertices. With $(33-l)/2\ge8$ edges they have at most three components, so exactly three and no isolate. Thus $R\le2r$. We can improve the allowance $2j$ in (1) to one as in Section 1. This gives $x+B\le37+9+1=47$, impossible.

## 4. A restriction in profile $(14,0,10,12,2)$

Write $\Delta=(63-A)+(25-E)\ge0$. We have $P=139-E$, so $x+B=51+\Delta$ and $x\ge11+\Delta$. By (1),
$$
 51+\Delta\le50-r+\lfloor R/2\rfloor .
$$
Hence $I\ge1+\Delta$ and $2+2\Delta\le r\le9-\Delta$. In particular $\Delta\le2$ and $A\ge61$ gives at least five H9. The forest on $T$ has $c=(l-12)/2\le4$ components of size at most seven. Thus $12\le7c-6I$. It follows that $c=3,I=1,\Delta=0$ or $c=4,1\le I\le2,\Delta\le1$. Since $139-E$ is even, either case gives $E=25$. There are at least six H9, and seven when $c=3$.

These counts also give a useful equality condition. If $I=1+\Delta$ then $R=2r+2I$, so every isolate has $p_v=1$ and weight two on all three incidences. Inequality (1) is tight, $n=l-10$ TT are present and every one of the $R$ units is spent at TT roots with four marks: indeed if more than $n$ were TT then $B\le40-\#\mathrm{TT}+\lfloor R/2\rfloor$ would be too small. Thus the three neighbours of such an isolate have four marks each. Their closed star with it has degree sum thirteen. At most seven marks can go to H by 8e5ecae82037e76388407e8d937915645cd7c22e, so at least six distinct marks lie within $W$, since none lies wholly in the star. We do not exclude this profile in general.

## Archived verifier

```
printf '%s  %s\n' 3bf528ad59f14316b99973f5266316191835c0ad87b6ebd86a967d245b3f375f binary-a21-four-pairs-low-paths-deficient-stars-v2-20261213.zip | sha256sum -c
unzip binary-a21-four-pairs-low-paths-deficient-stars-v2-20261213.zip -d a21-path-replay
cd a21-path-replay
sh replay.sh
```

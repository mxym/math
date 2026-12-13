# Exactly four distance-20 pairs: the column-energy-84 boundary

**Conditional part of the proof, independent of the long run.** In the setting below, suppose the nine-mark anchor test in Section 1 has zero completions. This document proves that then $K\le76$ for exactly four pairs. The test is a new finite input: until all charts are closed, the implication is conditional. It would not exclude four pairs or improve the unconditional upper bound 44.

## Setting and fixed inputs

The even binary code has length 21, size 44 and minimum distance at least ten. It has exactly four unordered distance-20 pairs. Use sign rows $V$ (zero positive), $U=[\mathbf1,V]$, $U^\top U=44I+2P$ and $K=\sum_{i<j}P_{ij}^2$. Delete the eight endpoints of those four pairs to leave $Z$. Between distinct rows set $D=(d-10)/2$. Call defects one to four contacts, marks, arms and H-pairs, respectively. All degrees below count in $Z$. Let $E$ be the number of contact **edges** and $q=2E$ the ordered sum.

Use the following results, with README SHA-256 values to fix the versions.

* Four84, 3101c24304c60ec369cbfba553f5e816e3ec5ddc, 735b5a4be5a0521af9fbb32eed2d4038de00b7923529fd7ffd5bdb822bdeabb2, and its pinned prerequisites. These give $K\le84$ and $K\equiv4\bmod8$. Suppose $K=84$.
* The all-H exclusion and lower contact bound at 79704e48c0362e6cb909b9407c01e3787bf8878d and the upper contact bound at 90f1730f978584bf660831e1e85b1c4c1c7b9b10: not all rows of $Z$ are H-endpoints, and $19\le E\le30$.
* The two contact tests, 6c24599245eb575641134a638e6f831652d2778812d8874fababbf2c9012b4e9: $E\le26$ and no H-pair has ten marks. The middle-range theorem, 1ae9f0e2c93a1b15f49e88034b1605bc59054024991ca13ad927b32f55e46e73: at least one H-pair then has nine marks. The cap ten itself follows from Four108 Section 3.4.

## 1. The nine-mark anchor test and its use with deletions

An H-pair together with its nine marks is an **anchor** of eleven rows with no internal contacts. Use Four92 Section 3 (commit abd63f2778a88ced18a538cff535ec18a175ae85): no seven exterior rows of $Z$ can be contact-free to this anchor and each other. Here and below "exterior" means the 25 rows of $Z$ outside that anchor.

The new finite test rules out a largest clean set of size $s=3,4,5,6$ among any retained exterior rows, together with $28-2s$ further mutually contact-free rows each making exactly one contact to the union of the anchor and the clean set. We choose the lexicographically first maximum clean set **among the retained rows**, using the 18-bit head order of the normalized chart. A clean set has no contacts internally or to the anchor. The test includes the original four deleted pairs and the existence of a completion to all 36 rows of $Z$. Its search details and terminal counts are given separately.

For any chosen anchor and any set $X$ of exterior rows, put
$$
 F(X)=\sum_{v\in X}(q_v-2)-c(X),
$$
where $q_v$ is contact degree in $Z$ and $c(X)$ counts contact edges internal to $X$, once each. Removing $X$ leaves $n=25-|X|$ exterior rows at cost $Q=E-2|X|-F(X)$, including contacts into the anchor: the internal edges had been counted twice. If $F(X)\ge E-22$ then $n-Q\ge3+|X|$ and $2n-Q\ge28$. A largest clean set in these $n$ rows has size $s\ge n-Q$ by covering each contact with one exterior endpoint, and $s\le6$ by Four92. All $n-s$ omitted rows touch the union. If $j$ of them do so exactly once and have $a'$ contacts among themselves, then $Q\ge j+2(n-s-j)+a'$. Thus deleting one endpoint per such internal edge leaves at least $j-a'\ge28-2s$ mutually clean single-touch rows. The original rows, **including any discarded ones**, supply a completion if requested. No smaller code is asserted to be a new 36-row example.

Consequently the test gives for every anchor and every exterior $X$
$$
 F(X)\le E-23. \tag{1}
$$
In particular $X=\varnothing$ excludes $E\le22$.

## 2. The short integer screen

Write $h$ for the number of H-endpoints and $W$ for the other $w=36-h$ rows. Let $(i,j,k,t,f)$ count $W$ by arm degree $0,1,2,3,4$, writing $T$ for the $t$ cubic vertices. At a cubic vertex $v$, let $l_v$ count its lower-degree arm neighbours and put $l=\sum_T l_v$, $N=j+2k-4f$. Set $a=\tfrac12\sum_Zv$, $e=\|a\|^2$, $b=3i+2j+k-f$. Use Four108 Sections 1–2 and Four84 Section 1. With arm degree $\delta_v$, H-indicator $\eta_v$, mark degree $p_v$ and contact degree $q_v$, we have
$$
 d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\qquad |d_v|\le e,
$$
$$
 e=88-3b-h-2E,\qquad P_*=\sum_Zp_v=46+3b+3h.
$$
Four-stars are components, $b$ and $e$ are even, and arm girth is at least six (a square would require $q\ge64$). The screen takes $E=23,24,25,26$, all even $2\le h\le34$, all nonnegative counts of sum $w$ with $j\ge4f$, $b$ even, $e\ge0$, and $0\le l\le\min(N,3t)$ with $l\equiv N\bmod2$.

Let $(A,y)$, $(x,u)$, $(B,R)$ be the sums of mark and contact degrees on H-endpoints, $T$, and the other $m=w-t$ rows, respectively. Use
$$
 A\le9h/2,\quad x\le\min(3t,t+\lfloor2l/3\rfloor,l).
$$
Here $p_v\le l_v$ at **each** cubic vertex, including full ones by the full-root exclusion in the two contact tests. The bound $t+\lfloor2l/3\rfloor$ is redundant when $l\le3t$. For the remaining class use
$$
 B\le i\min(15,\lfloor(28+e)/4\rfloor)+j\min(10,\lfloor(22+e)/4\rfloor)
 +4k+M(4)+\min(N-l,M(8)).
$$
Isolates, leaves and four-star centres use the degree caps of Four108 and the row formula. A degree-two row has at most six marks, and at most five if both arm neighbours are cubic (Four108 Section 3.2); at most $N-l$ have some noncubic neighbour. For five or more marks $d_v\le-4$, and for six $d_v\le-8$. Thus for threshold $c=4,8$ the number $M$ of such vertices satisfies $M^2 c^2\le eM(M+20)$ by Cauchy, as off-diagonal row products are at most one. Use $M(c)=0$ if $c>e$, otherwise $k$ if $c^2\le e$, else $\min(k,\lfloor20e/(c^2-e)\rfloor)$.

Try all nonnegative sums with these caps, $A+x+B=P_*$ and $y+u+R=2E$. For a class of size $n$ with product sum $d$ and squared row-sum norm bounded above by $r$ require $r\ge0$, $|d|\le ne$, $d^2\le er$. Write $D_H=20h-4A-2y$ and $D_T=10t-4x-2u$. The four classes tested are:

| Class | $d$ | $r$ |
|---|---:|---:|
| H-endpoints | $D_H$ | $h(h+4)-8(2A-P_*)_+-8(y-E)_+$ |
| $W$ | $2e-D_H$ | $w(w-16)+12b-8(P_*-2A)_+-8(E-y)_+$ |
| $T$ | $D_T$ | $t(t-16)+12l-8(u-E)_+$ |
| remaining $m$ | $2e-D_H-D_T$ | $m(m+20)-12(j+2k+4f-l)-8(2B-P_*)_+-8(R-E)_+$ |

Indeed each internal edge of defect $D$ subtracts $8D$ from the baseline $n(n+20)$. Charge all internal H-pairs and arms: the cubic class has $(3t-l)/2$ arms and the remaining class $(j+2k+4f-l)/2$. A class with mark-degree sum $Y$ has at least $(Y-P_*/2)_+$ internal marks, and similarly at least $(Y'-E)_+$ contacts if its contact sum is $Y'$. The four tests are separate, so edges can be used in different inequalities.

There are at least $g=A-4h$ distinct nine-mark H-pairs (each other pair has at most eight). A cubic vertex belongs to at most $p_v$ of their anchors, since it is not an H-endpoint and must mark a different endpoint for each. The program asserts the minima for $g$ needed below, rather than assuming them.

| $E$ | Screen rows | Lists of Section 3 | Other: $e=0$ | $e=2$ | $e=4$ | $e=6$ |
|---:|---:|---:|---:|---:|---:|---:|
|23|6,066|3,241|69|835|1,482|439|
|24|665|378|10|34|243|0|
|25|12|11|1|0|0|0|
|26|3|3|0|0|0|0|

## 3. Reusing the actual arm lists with the new budget

If $i=j=f=0$ and $(t,k,(2k-l)/2)$ is one of
$$
 (6,6,0),(6,6,1),(8,6,0),(8,6,1),(8,4,0),(10,6,0),
$$
then Four84 Sections 4.1–4.2 give every possible list of $W$ rows, up to row permutation and coordinate isometry. Those sections depend only on the arm graph, girth, and allowed distances inside $W$, **not** on the old value of $K$. The 257 graphs yield the seven actual lists in rows.txt. These are the lines of Four84 SHORT.txt from the first line beginning "0 6 6 0 " up to the last solution at index 154, with SHA-256 b275cc795418bc6faf9319183f16e3e5df8e7bb9a3ba65e9158114e0b55e803f for rows.txt. The **old contact-budget conclusion is not used**.

Repeat the signed-triple test of Four84 Section 4.3. A pair contributes a signed support of size three (its half-sum). A row of $W$ cannot match all three signs, and two mismatches force one contact to that pair. For two supports $g_1,g_2$, total cross defect is $1-g_1\cdot g_2$; this excludes identical signed triples and forces at least one contact for an even-sized intersection. For identical supports differing in two signs each endpoint has two mismatches to the other triple, forcing at least two contacts. Charge these lower bounds on disjoint sets of edges. Choose $h/2$ distinct signed triples, adding pair costs at each choice. With the remaining choices sorted by current charge, prune when their minimum charge times the number required exceeds the remaining budget. With $E_W$ actual contacts in $W$ the new budget is
$$
 \frac{88-3k-h}{2}-E_W,
$$
dropping $e\ge0$ and so allowing **two more** contacts. The seven budgets are $23,23,23,20,20,21,19$, all with zero hits.

## 4. The analytic cases

For three vertices forming a two-edge arm path, no column has all three signs equal: the two agreement sets at the common vertex are disjoint. Thus their sum is a sign row. Since $a$ is integral,
$$
 d_1+d_2+d_3\le\|a\|_1\le e. \tag{2}
$$
We use (2) on the arm graph. In contrast, adjacency forced by (1) below is always a **contact** (distance twelve), never an arm.

### 4.1. $E=23$

In every remaining case $g\ge2$. A cubic vertex with $p_v\le1$ is exterior to at least one anchor, hence $q_v\le2$ by (1) for its singleton. Thus $d_v=10-4p_v-2q_v\ge2$ for such a vertex, and $d_v\ge6$ if $p_v=0$.

* At $e=0$, all cubic vertices would have at least two marks, contrary to $x\le l<2t$.
* At $e=2,4$ no cubic vertex has zero marks. Let $s$ count cubic vertices with at least two marks, called high here. Then $s\le l-t$. The others have induced arm degree at most one by (2), and together have at least $3(t-s)-(l-2s)$ arms to cubic vertices counted by incidence. Thus at least $2t-l$ edges go to the high vertices. Each high vertex has at most one cubic arm neighbour since $l_v\ge2$. Hence $2t-l\le s\le l-t$, contrary to $3t>2l$.
* At $e=6$ the screen verifies $l=t$ and $u>2t$. Some cubic vertex therefore has at least two marks. Write $s>0$ for the number with at least two, $z$ for the number with zero. Then $s\le z-(t-x)$ since $x\ge t-z+s$. A zero-mark cubic vertex has $d_v\ge6$ so can have at most one cubic arm neighbour with at most one mark, by (2). The sum of $l_v$ on zero-mark vertices is at most $l-x=t-x$. Thus at least $2z-(t-x)$ edges go from zero-mark vertices to the $s$ vertices. Each of the latter can receive at most one. This forces $z=0$ and hence $s=0$, a contradiction.

### 4.2. $E=24$

Here $g\ge4$. Every cubic vertex is exterior to some anchor, so $q_v\le3$ by (1). Any two cubic vertices with $p_v\le1$ and $q_v=3$ must be in contact: together they belong to at most two of the at least four anchors, so choose one omitting both. A noncontact pair would have $F=2$, forbidden. There are therefore at most four such vertices, by their contact degrees.

* At $e=0$, $q_v=5-2p_v$ forces at least one mark per cubic vertex and exactly three contacts at those with one mark. At least $2t-x>4$ have one mark.
* At $e=2$ the screen gives $u-2t>4$, so more than four cubic vertices have contact degree three. They have at most one mark by $|d_v|\le2$.
* At $e=4$ we have $l=t\ge12$. Let $z$ count cubic vertices with zero marks, $r$ those with one mark and three contacts, $s$ those with at least two marks. The zero-mark ones have three contacts, so $z+r\le4$. Moreover $s\le z$ since $x\le t$. All vertices outside the $r+s$ groups in $T$ have $d_v\ge2$ and hence induced arm degree at most one by (2). The $r+s$ groups have at most $2r+s$ incidences with cubic arm neighbours. The remaining $t-r-s$ cubic vertices therefore have at least $2t-2r-s$ such incidences, at least $t-r$ of them going to the groups. It follows that $t\le3r+s\le3r+z\le12$. Thus $t=12$, $r=4$, $s=z=0$. All twelve have one mark; $u\le28$ and $D_T\ge16$. Yet the four vertices of contact degree three give six internal contact edges. The cubic norm is at most $12(12-16)+12\cdot12-8\cdot6=48$, contradicting $16^2\le4\cdot48$.

### 4.3. $E=25$

There is only one row outside Section 3. Here $e=0$ and $g=t=l=10$. Each cubic vertex is exterior to some anchor, so (1) gives $q_v\le4$. Thus $q_v=5-2p_v$ implies $p_v\ge1$, and since $x\le t$, every cubic vertex has one mark and three contacts. Choose any ten distinct nine-mark H-pairs. The number of incidences of their anchors with the ten cubic vertices is at most ten. Some anchor therefore omits at least nine cubic vertices. In the contact graph of those omitted vertices, the maximum degree is at most three. Greedily taking a vertex and removing its closed neighbourhood yields three pairwise noncontact vertices. They make $F=3$ outside that anchor, violating (1).

## Replay of the short part

In a fresh directory run **sh replay.sh** with Python 3.10+, GNU C++20, sha256sum and cmp. Keep assertions enabled. This does not repeat Four84's prior enumeration or the new nine-mark anchor test; it verifies the short arithmetic, table assertions and all seven new triple budgets.

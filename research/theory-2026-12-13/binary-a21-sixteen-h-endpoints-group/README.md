# Four deleted pairs: a group inequality for adjacent K-rows

**Theorem.** Let 44 even binary words of length 21 have minimum distance at least ten and exactly four unordered pairs at distance twenty. Remove their eight endpoints, leaving $Z$. Within $Z$ call distances twelve, fourteen, sixteen, eighteen **contacts, marks, arms, H-pairs** respectively. Suppose there are at most 25 unordered contacts and $e=\|\frac12\sum_Z v\|^2=6$ in ordinary sign coordinates. Then $Z$ cannot consist of sixteen H-endpoints, twelve vertices of arm degree three (cubics) and eight vertices of arm degree two (K-rows).

No specific column energy of the complete 44 words is assumed. This does **not** exclude 25 contacts in other profiles or rule out size 44. Run **sh replay.sh** with Python 3.10+ (assertions on), GNU C++20 with 64-bit long long, sha256sum and cmp. Earlier theorems are inputs, not rerun.

## 1. Inputs and local arithmetic

Let $E$ be the contact count, $H$ the H-endpoints, $T$ the cubics, $L$ the K-rows and $W=T\cup L$. Write $q_v,p_v,\delta_v,\eta_v$ for the contact, mark, arm and H-pair degrees; all other edges and neighbours refer to arms. Put $a=\frac12\sum_Z v$. The notation and local inputs are those of af00762cddee21a3a46ffb9e8ba3449a57455060 Section 1 (the at-most-25 proof), with its references. We apply **the local arguments**, not its energy-68 equations or allocations. Explicitly:

* $d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v$, $|d_v|\le e$. The H-pairs are disjoint with no incident arms. There are at most nine marks incident to an H-pair by the outside deletion test $0\le E-27$ necessary for ten.
* Write $l_v$ for the number of K-neighbours of a cubic. Then $p_v\le l_v$ because $E\le30$. At a K-row $d_v=16-4p_v-2q_v$ implies $p_v\le5$. A K-row with two cubic neighbours (TT) has at most four marks: five would give $q_v\le1$, contradicting $E+q_v\ge29$ from 17dc727c78f5dce3092c7f088fc5aa443bf1f39e.
* For a cubic write $r_v=l_v-p_v$. Give each of its incidences with a K-row weight $\kappa_v=0$ if $r_v=0$, one if $r_v=1,l_v\ge2$, two otherwise. At TT with four marks the two weights sum to at least two, by eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1 (all grandchildren have degree two or three here). Also $l_v\kappa_v\le3r_v$.
* Each closed cubic star sends at most one mark to **each** H-pair by 8e5ecae82037e76388407e8d937915645cd7c22e.

Write $l=\sum_T l_v$. Of the 26 arms, $(36-l)/2$ are within $T$, $l$ between $T,L$ and $X=(16-l)/2$ within $L$. Use $(A,y),(x,u),(B,R)$ for the total mark and contact degrees in $H,T,L$ respectively. Summing $d_v$ gives
$$
 12=320+120+128-4(A+x+B)-4E,\qquad P=A+x+B=139-E.
$$
Here $P$ is even. Try each $0\le E\le25$ with this parity, even $0\le l\le16$, nonnegative sums with $x\le l$, $A\le72$, $y+u+R=2E$. There are at least $n=\max(0,l-8)$ TT rows since there are at most $2X$ non-TT. Their weight bound gives
$$
 B\le5(8-n)+3n+\min(n,\lfloor3(l-x)/2\rfloor).
$$

File small.py tests $|D|\le6m,D^2\le6N$ for each class, $D=\sum d_v$, $m$ its size, $N$ the following upper bound for its squared sum norm. These count the exact arms or H-pairs, then forced internal marks and contacts: a class of mark sum $z$ has at least $(2z-P)_+/2$ internal marks, similarly contacts. Each internal mark or contact costs sixteen or eight relative to distance ten.

| class | $D$ | $N$ |
|---|---|---|
|$H$|$320-4A-2y$|$320-8(2A-P)_+-8(y-E)_+$|
|$W$|$12-D_H$|$176-8(P-2A)_+-8(E-y)_+$|
|$T$|$120-4x-2u$|$12l-48-8(u-E)_+$|
|$L$|$128-4B-2R$|$32+12l-8(R-E)_+$|

The 3,758 profiles use the same field order as in af00762c…; 191 have $E=23$ and the rest $E=25$. Use its grid.cpp unchanged, with the actual input $E$. It tries every allocation of unordered mark and contact counts on $TT,TL,LL$ and the remaining counts by subtraction. Check the Gram matrix of $\sum_T v,\sum_L v,V$ where $V=\frac12\sum_H v$. Also use:

1. For $c_T$ contacts in $T$, each H9 anchor contains at least
$$
 \max\{0,\ \lceil(u-24-c_T-(E-23))/4\rceil,\ \lceil(36-12-11-E+u-c_T-6)/5\rceil\}
$$
cubics by exterior deletion and clean noncubics (3a954af496f951c4baf427a87509aa84fb370d62 Section 2). Multiply by the lower bound $A-64$ on the number of H9, requiring this many distinct marks between $T$ and $H$.
2. If $c$, the number of contacts within $H$, is at most one, there are at most sixteen marks within $H$ by the eight-triple common-position argument of 939862e5c53201c2af02dfa12acd396255e9106e Section 2. Its witness among 32 other rows requires only $E<32$.

All **56,906** retained allocations have $E=25$ and hence $P=114$. Let $M$ be the number of unordered marks within $W$. In a given allocation, there are $114-A-2M$ marks between $W$ and $H$, and $A-57+M$ marks within $H$. Thus
$$
 \|V\|^2=80-4(A-57+M)-2c .
$$
The table records maxima over allocations, without claiming realizability.

    l   A   x   B   count   max M
   12  70  12  32    3448       3
   12  71  12  31     563       2
   12  72  12  30      41       1
   14  71  11  32     574       2
   14  71  12  31    6686       2
   14  72  11  31      37       0
   14  72  12  30    2096       1
   14  72  13  29    9484       2
   14  72  14  28   24899       3
   16  72  10  32      25       0
   16  72  11  31    1459       1
   16  72  12  30    7594       1

## 2. The endpoint group

Take $U_0$ to be **all** the distinct K-rows incident with at least one K-K edge; put $n_0=|U_0|$, $C=\sum_{U_0}v$, and $I$ the number of marks wholly inside this set. If $b_0$ is a lower bound for its total mark degree, the following are simultaneous bounds:
$$
 \|C\|^2\le n_0(n_0+20)-24X-16I=Z_0,\qquad
 C\cdot V\le 8n_0-4(b_0-M-I)=W_0 .
$$
For the first inequality start from all mutual distances ten, account for every K-K edge and subtract sixteen per internal mark, dropping contacts. For the second, the total mark degree counts each internal mark **twice** and each mark from $U_0$ to $W\setminus U_0$ once. The latter marks number at most $M-I$. Hence at least $b_0-2I-(M-I)=b_0-M-I$ marks go from the group to the H-endpoints. Each reduces the cross product by four because $V$ is a half-sum. These counts are by unordered pairs, so many marks at a single row cause no exception.

* If $l=12$ then $X=2$ and $x=l$. The two edges have three distinct endpoints if they share a vertex and four otherwise. Every other K-row is TT with both weights zero, so $b_0=B-3(8-n_0)$. If $b_0>5n_0$ this is impossible.
* If $l=14$ and both ends of the one K-K edge have five marks, use $n_0=2,b_0=10$.

For each applicable row and **every** $0\le I\le M$, verify.py checks that $Z_0<0$ or that $W_0<0$ and $W_0^2>Z_0\|V\|^2$. This contradicts Cauchy. For the second bullet the check is needed and run only when $A=72$ as explained next. Allowing impossible values of $I$ is a relaxation, not a coverage assumption.

## 3. Closed stars at $l=14,16$

Give each cubic its actual mark count as $\widehat p_v$, each non-TT K-row five, and each TT row $3+[\,\text{sum of weights at least two}\,]$. Let $N_4$ count the TT rows given four. Put
$$
 r=l-x,\qquad R_*=\sum_T l_v\kappa_v,\qquad
 \epsilon=\sum_W\widehat p_v-42\ge72-A\ge0.
$$
Then $2N_4\le R_*\le3r$. If $R_*>2r$ there is a cubic with $l_v\kappa_v>2r_v$, possible only at $l_v=3,p_v=1$ or 2. For its closed star $S$ the degree upper bounds sum to at least eleven, and at least thirteen when $p_v=1$ (each K-neighbour then has bound at least four). By the last input of Section 1, at most eight marks from the star go to $H$. No mark lies wholly inside the star by the arm and sibling distances. Even deducting all the slack in $W$ gives
$$
 M\ge\sum_S\widehat p_v-8-\epsilon+(72-A).
$$

For $l=16$, $4\le r\le6$ and $\epsilon=N_4-r-2\le r/2-2\le1$. Hence $R_*\ge2r+4$ and $M\ge11-8-1=2$, contrary to the table.

For $l=14$, $r\le3$ and $\epsilon=N_4-r\le r/2$. If $\epsilon=0$ then $A=72$ and all bounds are attained. Both non-TT rows have five marks, excluded by Section 2. Otherwise $\epsilon=1$ and $r\ge2$, so $x\le12$ and $M\le2$ by the table. We have $R_*\ge2r+2$ but $R_*-2N_4\le r-2\le1$. Take the exceptional cubic. If $p_v=2$, its three unit incidences cannot all go to TT roots given three: they would leave at least three units outside the $N_4$ charged roots. Its star therefore has bound sum at least twelve in either case. Thus $M\ge12-8-1=3$, impossible.

This proves the theorem. No long arm-graph enumeration is needed.

## Archived verifier

```
printf '%s  %s\n' 44414637aba8f0fd12d4a1c1210a7de092fd1a2ca3f72f1f5400939b265adae1 binary-a21-sixteen-h-endpoints-group-20261213.zip | sha256sum -c
unzip binary-a21-sixteen-h-endpoints-group-20261213.zip -d a21-h16-replay
cd a21-h16-replay
sh replay.sh
```

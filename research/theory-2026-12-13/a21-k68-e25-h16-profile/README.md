# Eight H-pairs at the 68/25 boundary: the remaining degree profile

Let an even binary code of length 21, minimum distance at least ten and size 44 have exactly four unordered distance-twenty pairs. Append a constant column of ones to its sign matrix, giving $U$, and write $U^\top U=44I+2P$, $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2$. Suppose $K=68$. Remove the eight paired endpoints, leaving $Z$ with exactly $E=25$ unordered pairs at distance twelve and $h=16$ endpoints of pairs at distance eighteen.

In $Z$, call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs; all other distances are ten. H-pairs are disjoint and incident with no arms by the perimeter bound 42 on triangles. Let $H$ be their endpoints and $W$ the twenty other rows. Degrees $\delta_v$ and neighbours are in the arm graph. Incident agreement five-sets are disjoint, so $\delta_v\le4$ and siblings have distance ten. The girth is at least six by 9c3c0f39cd16cc11f7d2d81999f430e1ad48347d Section 1, whose girth argument uses $E=25$, not the number of pairs.

Let $i,j,k,t,f$ count degrees zero to four in $W$. Denote the cubics by $T$, the remaining rows of $W$ by $L$, degree-two rows by K-rows. At a cubic $v$ let $l_v$ count neighbours in $L$, with $l=\sum_T l_v$. On ordinary 21-place signs write $a=\frac12\sum_{v\in Z}v$, $e=\|a\|^2$. Let $p_v,q_v$ denote mark and contact degrees; write $A,x,B$ for mark-degree sums on $H,T,L$ respectively. The per-row identity and Four108 Section 1 at d4bf565dc8279714fbfb5506d689b38e16950fa1 give
$$
 d_v=v\cdot a=28-6\delta_v-8[v\in H]-4p_v-2q_v,\quad |d_v|\le\|a\|_1\le e,
$$
$$
 b=3i+2j+k-f,\qquad e=30-3b,\qquad A+x+B=90+3b .
$$
Indeed $a$ is integral; the four-pair identities before substitution are $3b+h+2E+e=130-K/2$ and $A+x+B=25+K/4+3b+3h$.

The following local inputs are used with the same four removed pairs:

* $p_v\le l_v$ on $T$, by Four108 Section 2 when $p_v\ge2$ and the full marked test at 552d3c6ecdeea26eacda5a246d8b43137ed912ec for $p_v=1,l_v=0$ ($E\le30$).
* Every H-pair has at most nine incident marks. The mark norm bound gives at most ten and the exterior test at 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2 for an empty set at ten would require $0\le E-27$. Hence $A\le72$.
* A K-row joining two cubics is TT, and TT4 means such a row with four marks. It is regular if the four further neighbours of its two cubic neighbours all have degree two or three. At a cubic put $r_v=l_v-p_v$, $r=l-x$ and
$$
 \kappa_v=\begin{cases}0&r_v=0,\\1&r_v=1,\ l_v\ge2,\\2&\text{otherwise}.\end{cases}
$$
At a regular TT4 the two cubic neighbours supply weights summing to at least two (eb388120fbd971635f21e202c0d01dfcb9a9fbec Section 2.1). The required distinctness follows from the girth. The total weight over incidences directed to $L$ is $R=\sum_T l_v\kappa_v\le3r$, since $l_v\kappa_v\le3r_v$ individually.

**Theorem.** These assumptions force
$$
 e=0,\quad (i,j,k,t,f)=(0,0,10,10,0),\quad A\le70 .
$$
This is a necessary condition only, not an exclusion of eight H-pairs. The optional **sh replay.sh** checks the small arithmetic profile table; it uses Python 3.10+ with assertions on, sha256sum and cmp. No cited theorem or graph search is rerun.

## 1. The cubic norm

By Four108 Section 1 every degree-four vertex is the centre of an isolated four-arm star, so $j\ge4f$ and $b\ge7f$. The degree sum $60-b$ is even, giving $b\in\{0,2,4,6,8,10\}$. At most
$$
 N=j+2k-4f
$$
incidences are available to cubics from $L$, since a leaf on a degree-four star is already used. Also $N-l$ is even. For $D=\sum_T v$ let $c$ count unordered contacts inside $T$. There are $(3t-l)/2$ arms inside $T$, so
$$
 \|D\|^2\le t(t+20)-12(3t-l)-8c=t(t-16)+12l-8c .
$$
Indeed each arm or contact lowers the squared norm by 24 or 8, respectively; omitted marks only reduce it further. The contact degree sum on $T$ is at most $25+c$. Hence
$$
 D\cdot a\ge10t-4l-50-2c,\qquad
 (10t-4l-50-2c)_+^2\le e\big(t(t-16)+12l-8c\big). \tag{1}
$$

Suppose $b\le6$. Then $f=0$, and with $s=2i+j$ we have $t=20-b+s$, $l\le2b-3s$. Thus the norm cap before deducting contacts is at most $80+b^2-(12+2b)s+s^2\le80+b^2$ since $3s\le2b$. The dot product is at least $150-18b-2c$. For $b\le4$ we have $c\le12$ and the latter bound is at least 54, whereas $e\|D\|^2\le30\cdot96<54^2$. At $b=6$ we have $c\le14$, and
$$
 (42-2c)^2-12(116-8c)=48+4(c-9)^2>0,
$$
again impossible.

## 2. The case $b=8$, $e=6$

If $f>0$ the only possibility is $f=1,j=4,i=0,k=1$, giving $t=14,l\le2$, negative norm cap. Otherwise $s=2i+j$, $t=12+s$ and $l\le16-3s$. For $s\ge2$ the cap before contacts is at most $144-28s+s^2\le92$ ($s\le5$), hence $c\le11$. The dot product is at least $140-40-50-22=28$ and $28^2>6\cdot92$.

For $s=0$ the profile is precisely the obstruction at 436505dcef088139a88d5c26f6fdbe312e284310: four deleted pairs, $E\le25$, $e=6$, sixteen H-endpoints, twelve cubics, eight K-rows. No further condition on $l$ is needed.

For $s=1$ there is one leaf, six K-rows and thirteen cubics. If $l\le11$ then $c\le11$ and
$$
 (36-2c)^2-6(93-8c)=162+4(c-12)^2>0,
$$
contradicting (1). Thus $l=13$, using all lower incidences. The six K-rows are TT. None has more than four marks: the only higher possibility from $d_v=16-4p_v-2q_v\ge-6$ is $p_v=5,q_v\le1$, excluded by the TT5 test 17dc727c78f5dce3092c7f088fc5aa443bf1f39e, which requires $E+q_v\ge29$.

Here $x+B\ge114-72=42$. The leaf has at most seven marks, so $B\le31$, $x\ge11$ and $0\le r=13-x\le2$. At most two TT4 are irregular: the leaf's unique cubic neighbour has only two other arms. The number of regular TT4 is at most $\lfloor3r/2\rfloor$ by weight. Hence
$$
 x+B\le13-r+7+3\cdot6+2+\lfloor3r/2\rfloor\le41 ,
$$
a contradiction.

## 3. The case $b=10$, $e=0$

Now $x+B\ge120-72=48$. The mark caps from $d_v=0$ at degrees zero, one, two and four are respectively $7,5,4,1$. Consequently
$$
 x+B\le N+7i+5j+4k+f=60-11i-6j+3f.
$$
Since $j\ge4f$, this forces $f=0$ and $(i,j)$ one of $(0,0),(0,1),(0,2),(1,0)$.

* At $(0,1)$ we have $k=8,t=11$. Apply 382b022fe84438ca5c4f629f1bc367090321a2de, the $(h,j,k,t,e)=(16,1,8,11,0)$ case with four deleted pairs and $E\le25$.
* At $(0,2)$ we have $k=6,t=12$, $x\le l\le14$, $B\le34$. Equality throughout is necessary. All six K-rows are TT4 since $l=N$, while at most four are irregular (two per leaf). But $r=0$ permits no regular TT4.
* At $(1,0)$ we have $k=7,t=12$, $B\le35$ and $13\le x\le l\le14$. Evenness gives $l=14$, hence all seven K-rows are TT, with no leaf or degree-four neighbour and no incidence to the isolated row. Since $r\le1$, at most one is TT4. Then $B\le7+3\cdot7+1=29$, too small.

This leaves $(0,0)$, ten cubics and ten K-rows. At exactly this degree profile, zero sum of $Z$, four deleted pairs and $E\le25$, the **second application** of 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa, Section 4, gives $A\le70$. No lower bound on $A$ is claimed in this note.

Reproduction archive: `binary-a21-k68-25-contacts-eight-h-pair-profile-20261213.zip`, SHA-256 `82d99050d452957058d27e997651cdd512c13519a15d61cb41885fc65d345a7f`.

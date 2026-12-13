# Four distance-20 pairs, energy 84: a nine-mark pair is necessary in the middle contact range

**Claim.** Let an even binary code of length 21, size 44 and minimum distance at least ten have exactly four distance-20 pairs and column energy $K=84$. Delete those eight endpoints to obtain $Z$. If $Z$ has 19 to 26 **unordered** distance-12 pairs, then it contains a distance-18 pair whose endpoints together have at least nine distance-14 neighbours in $Z$.

The hypothesis is $38\le q\le52$ in terms of the **ordered** contact sum. Neither the nine- nor ten-mark possibility is excluded here. No conclusion about $q=54,56,58,60$ is asserted, nor is this an exclusion of four pairs or of size 44.

## 1. Notation and dependencies

Use **Four84**, commit 3101c24304c60ec369cbfba553f5e816e3ec5ddc, README SHA-256 735b5a4be5a0521af9fbb32eed2d4038de00b7923529fd7ffd5bdb822bdeabb2, with Four92, Four100 and Four108 pinned there. In particular we need the actual TT4 and TT5 tests and their stronger clean-set interpretation in Four84 Section 2.2, **not** more generous contact budgets for either test. The present program only performs the new short arithmetic.

Use signs with zero positive, and write the column Gram matrix after appending the constant positive column as $44I+2P$; the energy is the sum of $P_{ij}^2$ for $i<j$. On distinct words set $D=(d-10)/2$, calling defects one through four contacts, marks, arms and H-pairs. All following degrees are in $Z$ unless specified otherwise. H-pairs are disjoint and have no incident arms, since the defect sum on a triangle is at most six. A row cannot mark both H-endpoints. The arm graph has girth at least six as in Four84 Section 1 (here a square would require $q\ge64$).

Let $h=2s$ count H-endpoints, with other $w=36-h$ vertices $W$. Put $(i,j,k,t,f)$ for the counts in $W$ by arm degrees zero to four. Call vertices of arm degree two K-vertices and those of degree three cubic. At a cubic vertex let $l_v$ count its lower-degree arm neighbours and put $l=\sum_{\rm cubic} l_v$, $N=j+2k-4f$. A full cubic vertex has $l_v=0$. A TT root is a K-vertex with two cubic arm neighbours. Write $\delta_v,\eta_v,p_v,q_v$ for arm degree, H-indicator, mark degree and contact degree. With $a=\frac12\sum_Z v$, $e=\|a\|^2$, $b=3i+2j+k-f$, use Four108 Sections 1–2 at energy 84:
$$
 d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\quad |d_v|\le e,
 \qquad P_*=\sum_Zp_v=46+3b+3h,\quad q=88-3b-h-e.
$$
Write $(A,y)$ for the mark and contact degree sums on H, $(x,u)$ for the cubic class, $(B,R)$ on the rest, and $r$ for contacts internal to H.

Suppose no H-pair has nine or more marks. In screen.py take all even $0\le h\le36$, nonnegative counts summing to $w$ with $j\ge4f$, even $b$ and all even $e$ from zero through $88-3b-h$ giving $38\le q\le52$. Use all $0\le l\le\min(N,3t)$ with $l\equiv N\bmod2$. Apply the same necessary inequalities as in Four84 Section 3, including the class-sum and closed-star tests there, **with $A\le8s$ by hypothesis**. In particular the cubic sum is at most $l$: full vertices are unmarked at $q\le52$ by Four100 Section 1.2, and $p_v\le l_v$ elsewhere. TT vertices have at most five marks. The TT contact penalties of Four84 are used only at their stated thresholds ($q\le40$ for four or five marks, $q\le42$ for five marks). No stronger penalty at 44 is assumed.

There are 1,825 rows: 22 at $q=42$ and 1,803 at $q=44$. All have $i=j=f=0$. In particular there are no non-H classes other than the K-vertices and the cubic vertices.

## 2. What the existing TT certificates exclude

Use a root with $p=4$ or $5$ marks and no contacts. Its $7+p$ anchors consist of the root, its two cubic neighbours, four grandchildren and the marks. They are distinct; the grandchildren have distance ten from the root, and the first seven have arms. In coordinates centred at the root every exterior word has weight ten. Let $c$ be the number of **unordered contacts inside the anchors**.

We may discard some **nonanchors** without changing this list. If $n$ exterior words remain and they cost at most $C-c$ contacts (including their contacts into the anchors), a largest clean subset has size $s'\ge n-C+c$. Clean means contact-free to the anchors and each other. There must be at least $(2n-2s'-C+c)_+$ further mutually clean words with exactly one contact to the union of this set and the anchors: all omitted rows touch the union, and every second contact into it or internal contact among single-touch rows costs one more. The lexicographic exchange conditions of Four84 apply to this largest clean set in the **remaining** words.

The TT4 test rules out $s'\ge5+c$ with at least $(28-2s'+c)_+$ such words; the TT5 test rules out $s'\ge3+c$ with at least $(26-2s'+c)_+$. Both include the four deleted pairs and the completion to the full code, which would be available from the original words even though we obtained the local conditions from a subset. If needed truncate at 23 clean words as in Four84 (the required one-contact number there is zero). Thus it suffices to find the following deletions:

| Test | $q$ | Nonanchors discarded | $n$ | $C$ at most | $n-C$ at least | $2n-C$ at least |
|---|---:|---|---:|---:|---:|---:|
|TT4|42|one with at least three contacts|24|18|6|30|
|TT4|42|two with four distinct incident contacts in total|23|17|6|29|
|TT5|44|one with at least two contacts|23|20|3|26|

## 3. The 22 rows at 42

The program checks $e=0$, $l=2k$, $B=4k$, $R=0$, $A=4h$ and $h=4,10,16$. All K-vertices are TT4 roots with no contacts by $d_v=0$ and $R=0$. Every H-pair has exactly eight marks, hence four contacts in total by the same identity. Its endpoints are not in contact with each other, so those four are distinct.

When $h=10,16$, any TT4 chart contains at most four H-vertices (among the marks). Some H-pair is wholly exterior. Discard it as in the second line of the deletion table. When $h=4$, we have $u>t$ and $k>7$. Choose a cubic vertex of contact degree at least two, hence at least three by $d_v=0$, and therefore with at most one mark. It can occur in at most three TT4 lists as a child and at most six as a grandchild, but more precisely in at most
$$
 l_v+2(3-l_v)+1\le7
$$
lists altogether: a grandchild is reached through a cubic neighbour, leaving at most two root choices there, and the final unit allows a mark. Choose a root avoiding this vertex and apply the first line.

## 4. The 1,803 rows at 44

### 4.1. Many contact-free TT5 roots

There are at least
$$
 n=B-4k-2(2k-l)
$$
TT5 roots: at most $2k-l$ K-vertices are not TT and they have at most six marks. Take any $n$ of these TT5 roots. Each has $d_v=-4-2q_v$. If $Q$ is their contact sum, Cauchy and the pairwise sign products at most one give
$$
 (4n+2Q)^2\le e\,n(n+20).
$$
The program checks $0<n\le k$ and
$$
 g=n-\min\left(R,\left\lfloor\frac{\sqrt{e\,n(n+20)}-4n}{2}\right\rfloor\right)\ge6
$$
using integer square root. Thus there are at least $g$ TT5 roots without contacts.

Call a vertex heavy if its contact degree is at least two. By the third line of the deletion table **every heavy vertex must occur in every one of those contact-free TT5 lists**. An H-vertex can occur only among the marks, hence a heavy one can occur at most $\lfloor(20+e-4)/4\rfloor$ times by its row formula. The program verifies this is less than $g$ in all 1,338 rows with $y>h$, excluding them.

In the remaining rows $u>t$, so there is a heavy cubic vertex. Any cubic vertex occurs in at most
$$
 l_v+2(3-l_v)+p_v\le6
$$
lists by the same child, grandchild and mark count as above. This excludes the next 280 rows with $g>6$.

### 4.2. Equality in the coverage count

In the last 185 rows $g=6$, $e\le6$, $x=l$. For each heavy cubic vertex the six-list count must be tight, including the two possible roots through **each** cubic neighbour. Each such neighbour therefore has exactly two K-neighbours and one cubic neighbour. Also $p_v=l_v$ at every cubic vertex by $x=l$.

Let $n_i$ count cubic vertices with $l_v=i$. All $n_0$ full vertices are heavy since $d_v=10-2q_v\le6$. Let $a_1$ count heavy vertices among the $n_1$. By the equality just proved,
$$
 3n_0+2a_1\le n_2.
$$
Each counted incidence goes to a vertex with precisely two lower neighbours, which has only one cubic neighbour and cannot be used twice. Now take the $m=n_1-a_1$ other vertices of that class. Their $d_v=6-2q_v$ are at least four. Each has two cubic neighbours, and there are only $(3t-l)/2$ arms internal to the whole cubic class. Hence at least $(2m-(3t-l)/2)_+$ arms are internal to these $m$ vertices. Cauchy gives
$$
 16m^2\le e\{m(m+20)-24(2m-(3t-l)/2)_+\}.
$$
The five $(t,l,e)$ signatures and row counts are $(14,16,6):31$, $(16,20,4):54$, $(18,18,6):16$, $(18,20,6):64$, $(20,24,4):20$. In shapes, try $0\le n_0\le t$, $0\le n_3\le t-n_0$, solve $n_2=l-t+n_0-2n_3$, $n_1=t-n_0-n_2-n_3$, require nonnegativity and try every $0\le a_1\le n_1$. The two inequalities never hold together. This proves the claim.

## Replay

Use **sh replay.sh** with Python 3.10 or newer (standard library, assertions enabled), sha256sum and cmp. This is a short check of the new integer screens and all terminal hypotheses. It does not repeat the already published TT extensions.

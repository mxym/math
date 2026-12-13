# A clean noncubic set at a large H-anchor: at most 27 contacts at energy 68

**Theorem.** Suppose 44 even words of length 21 have minimum distance at least ten and exactly four unordered pairs at distance twenty. Append a column of ones to their sign matrix to obtain $U$ and set $U^\top U=44I+2P$ and $K=\sum_{i<j}P_{ij}^2$. If $K=68$, after deleting the eight endpoints of the four distance-twenty pairs the remaining 36 rows $Z$ have at most **27 unordered pairs at distance twelve**. This does not rule out $K=68$, four deleted pairs or size 44.

## 1. Inputs and profiles

Use the preceding at-most-28 theorem 4a599f7f5df6cd3a9ac073f5d4664f7010cf175c. Thus suppose exactly $E=28$ unordered contacts (distance twelve). Distances fourteen, sixteen and eighteen are marks, arms and H-pairs. The H-endpoints have no arm. Let $W$ be the rows off H, and call the vertices of arm degree three cubics. Let $T$ be their set. Use the conventions and computations of:

* eb388120fbd971635f21e202c0d01dfcb9a9fbec, Sections 1–3, the at-most-31 arithmetic with the fifth-mark completion and three deficit conditions.
* 46d3de6aa99d1935c9b3f5cc36b3f8fd0f5925e6 and 62a282b667dc22527490b071b19e378a16a69440: no marked cubic with three cubic neighbours at $E\le30$. In particular $p_v\le l_v$ for every cubic, with $p_v$ its mark degree and $l_v$ its number of neighbours of lower arm degree.
* 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc, Sections 1–2, the exact Gram and exterior-deletion **methods**, not the numerical rows for $E=29$.

The entries printed in SCREEN.txt are
$$
 h,i,j,k,t,f,e,2E,l,A,y,x,u,B,R
$$
where $h$ is the number of H-endpoints, the next five count degrees zero to four in $W$, $e=\|a\|^2$ for $a$ half the ordinary sign sum on $Z$, $l=\sum_Tl_v$, and $(A,y),(x,u),(B,R)$ are total mark and contact degrees on H, $T$ and the remaining class $L=W\setminus T$, respectively. These are degree sums, not counts of unordered edges. The per-row identity is
$$
 d_v=v\cdot a=28-6\delta_v-8\eta_v-4p_v-2q_v,\qquad |d_v|\le e,
$$
with arm, H and contact degrees $\delta_v,\eta_v,q_v$.

Use prior.py unchanged (SHA-256 680292438dc0ec4231bd0aaf7a76a999c35c6a22fa09654c36a687ca821074ab), now branches(28); its 158,401 rows reduce to 10,795 by $x\le l$. As for $E=29$, keep the old H10 test and apply the coarse, weighted and phase inequalities with the **actual** deficit $\Delta=l-x$ (the quantity $G$ from gates is zero as a placeholder when $j>0$). This leaves 930 profiles.

One has $h=36$. Then $A=150>18\cdot8$, so some pair has nine or ten marks. Use the second, four-deleted-pair version of Section 3 of the preceding at-most-28 theorem; no independence number hypothesis is needed. Explicitly, complete the mates of those $p$ marks, forming the base with $c$ internal contacts before the remaining $34-2p$ exterior vertices. At least $34-2p-(28-c)$ of these exterior vertices are mutually free of contacts and have no contacts into the original anchor, by covering its remaining incident and exterior contact edges. The old clean-set bounds six or three (below) give $c\le18,17$ for $p=9,10$ respectively. Both are covered by the actual searches with $c\le19$ and total budget 29. Hence all H is impossible.

For the others use the three sign sums on $T,L,H$, halving the last sum. Run grid on every profile with all unordered mark and contact allocations on $TT,TL,LL$ and the forced remaining counts by subtraction. Use all principal minors as in the $E=29$ proof, with the general class-size convention of 4278f08eb78f421a7d2e6c605e4fb4837583ea97 Section 1: $n=|L|=36-h-t$ and $j+2k+4f-l$ is twice its internal arm count. In particular the leaf, when present, belongs to $L$. The two columns after the colon are the number of Gram passes and the number also passing Section 2. There are 104 non-all-H profiles and 1,670 allocations passing Gram, not necessarily realizable.

## 2. Counting independent exterior rows off the cubics

Consider an H-pair with $p=9$ or 10 marks. Its two endpoints and its $p$ marks form an anchor, itself free of contacts. Let $s$ denote its number of cubics, necessarily among the marks. Denote by $c$ the number of unordered contacts within $T$, so exactly $E-u+c$ contacts have **neither** endpoint cubic. Any cubic in the anchor has at least one mark and hence $q_v\le3+e/2$ by the per-row formula.

**Clean noncubics.** Start with all $36-t-(p+2)+s$ noncubic exterior rows. Cover every contact between two such rows or from one to a noncubic anchor row by removing at most $E-u+c$ of these exterior rows, one exterior endpoint per edge. Cover contacts from these rows to the $s$ cubic anchor rows by removing at most $(3+e/2)s$ more. The remaining set has no contacts to the anchor or among its members. Thus
$$
 36-t-(p+2)-E+u-c-(2+e/2)s\le L_p,\qquad (L_9,L_{10})=(6,3).
$$
The upper bound is Four92 Section 3 at abd63f2778a88ced18a538cff535ec18a175ae85. It uses the same four actual deleted pairs. This clean-set count does not pretend the remaining rows form a new 36-row code.

**Deletion.** For every exterior set $X$ put $J_X=\sum_X(q_v-2)-c(X)$, with $c(X)$ its internal contacts. By the deletion argument at 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2,
$$
 J_X\le b_p,\qquad (b_9,b_{10})=(E-23,E-27)=(5,1).
$$
Indeed after temporary omission the exterior size $n$ and remaining contact count $Q$ including contacts to the anchor satisfy $2n-Q=2(34-p)-E+J_X$. A violation gives at least 28 or 22, the earlier clean and single-contact targets; all omitted rows and the four actual pairs can be restored as in that proof. The underlying completions are 98af8fd0fb0295458756c44fc9d9bd4b342e320c (nine) and 552d3c6ecdeea26eacda5a246d8b43137ed912ec (ten). Take $X$ to be the exterior cubic rows. Since $c(X)\le c$,
$$
 u-2t-c-(1+e/2)s\le b_p .
$$

Take $a_9,a_{10}$ the nonnegative integral lower bounds on $s$ from these two inequalities. If $n_9,n_{10}$ count the corresponding H-pairs then
$$
 n_9a_9+n_{10}a_{10}\le p_{TH},
$$
where $p_{TH}$ counts unordered marks between cubics and H. Every incidence uses a distinct such mark, since an endpoint belongs to a single H-pair. Try every $n_{10}$ from $\max(0,A-9h/2)$ to $\min(h/2,\lfloor A/10\rfloor)$. Using $n_9=\max(0,A-4h-2n_{10})$ is a relaxation by the eight-mark cap on all others. Reject if their sum exceeds $h/2$.

**Extra restriction at $e=0$ with a ten-mark pair.** Cubics have $(p_v,q_v)=(0,5),(1,3),(2,1)$. A zero-mark cubic is exterior and violates the singleton deletion bound. Hence $x\ge t$. Any two of the $2t-x$ one-mark cubics outside the anchor must be in contact, since otherwise $J_X=2>1$ for those two. At most four can thus be outside (contact degree three). Each other H-endpoint free of contacts must be in the ten marks by eb388120… Section 2.3: the weighted defect sum of an exterior row is five, impossible for a contact-free H-endpoint by parity. Every H contact degree is even at $e=0$, so at least $h-2-y/2$ such endpoints are needed. The two types are disjoint, forcing
$$
 2t-x-4+\max(0,h-2-y/2)\le10.
$$

These tests leave 40 profiles with 260 allocations.

## 3. Combining the two deficit charges at $e=4$

When $j=0$ and $e=4$, we improve the old phase bound $2G\le9\Delta$ to **$G\le4\Delta$**. Recall that a TT root is a degree-two vertex with two cubic neighbours and $n_4,n_5$ count those with four and five marks respectively. We have $G\le n_4+2n_5$. Use the same local inputs as in eb388120… Sections 2.1–2.2. For a nonfull cubic vertex let $r=l_v-p_v$. Give each incidence weight $\kappa=0$ if $r=0$, one if $r=1,l_v\ge2$, two otherwise. Then $2n_4+n_5\le\sum l_v\kappa$.

Charge each TT5 root once more to **one** neighbour of positive deficit, available by that proof. An upper bound $b$ for the number of such charges at a vertex is zero for $r=0$, one for $r=1,l_v=3$, and $l_v$ otherwise. For the exceptional case, all TT5 roots are opposite $a$ on its support and $\|a\|_1=4$. Two adjacent to this same cubic would force it to agree with $a$ there by disjointness of incident agreement blocks. Then $d_v=4$, impossible for $p_v=2$. For every $1\le l_v\le3,\ 0\le p_v\le l_v$,
$$
 l_v\kappa+3b\le8r.
$$
The nine lines labelled phase verify this directly. Adding gives $2G\le2n_4+4n_5\le8\Delta$. Thus 27 allocations at $h=12$ and 11 at $h=18$ are excluded: each would require $G=9$ with $\Delta=2$.

## 4. The three remaining arm lists

All remaining allocations have $h=22$, $i=j=f=e=0$, $k=6$, $t=8$. There are 17 allocations at $l=10$ and 205 at $l=12$. Use **only** the corresponding arm lists in Four84 Sections 4.1–4.2, 3101c24304c60ec369cbfba553f5e816e3ec5ddc. Their classification of the actual $W$ for $(t,k,(2k-l)/2)=(8,6,1),(8,6,0)$ uses girth and signed cuts and is independent of energy. The seven-list original rows.txt is the same as in 4278f08e… (SHA-256 b275cc795418bc6faf9319183f16e3e5df8e7bb9a3ba65e9158114e0b55e803f); select the three lines with $t=8,k=6$.

Apply the signed-triple argument of Four84 Section 4.3 at the **new** budget $28-E_W$, with $E_W$ the actual unordered contacts in $W$. The common three signed positions of each H-pair must have at least one mismatch to every row of $W$, with two mismatches forcing a contact. For two signed triples the sum of cross defects is one minus their inner product, hence negative sums are impossible and even support intersection forces at least one contact. Equal support and two sign differences force two contacts by the same mismatch test to both endpoints. Charge these costs once per triple against $W$ and once per unordered pair of triples. Identical signed triples cannot repeat. Choose eleven triples, branching on the first chosen in current increasing cost order, adding the pair charges from it to all remaining options. Re-sort and reject when the number still needed times minimum current cost exceeds remaining budget. This relaxation has zero hits on budgets 24, 24, 25 with node counts 538, 538, 372. This finishes the proof.

Run **sh replay.sh** with Python 3 and GNU C++20, assertions enabled. It checks all new arithmetic and the three actual lists against fixed outputs, not the cited earlier classifications or long searches.

# With mark degree 69 the five-TT4 alternative is impossible

We use the boundary setup of 0e75163575f90c212a5c9a37b928ea13036f07f8. Let an even binary code of length 21, size 44 and minimum distance at least ten have exactly four unordered pairs at distance twenty. Append a column of ones to the ordinary sign matrix, giving $U$ with $U^\top U=44I+2P$, and let $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2=68$. Delete the eight paired endpoints. In the remaining 36 rows $Z$, call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. Assume exactly $E=25$ unordered contacts, $h=16$ endpoints $H$ of H-pairs, and total mark degree $A=69$ on those endpoints. Write $W=Z\setminus H$. Degrees refer to arms, a cubic has degree three and a TT4 is a degree-two row with four marks and both neighbours cubic.

**Theorem.** The remaining five-TT4 case in the cited ADDENDUM, Section 3, is impossible. This does **not** exclude the two six-TT4 alternatives, mark degree 69 in general, or a 44-word code.

This is a short analytic argument. No new family of graphs or numerical search is used.

## 1. Eight triples with at most two internal contacts

Use the same terminology for any 36 even length-21 words at minimum distance at least ten, without a distance-twenty pair, with exactly eight H-pairs. H-pairs are disjoint by perimeter at most 42, and an H-endpoint has no arm. Write $M_H,C_H$ for the numbers of unordered marks and contacts inside $H$.

**Lemma.** Suppose $E<32$, $C_H\le2$, at least five H-pairs each have an endpoint with no contacts to the other H-pairs, and at least three distinct rows of $W$ have no contacts to $H$. Then $M_H\le16$.

For pair $i$ let $J_i$ be its support of three agreement positions and $g_i$ its signed half-sum, with entries of absolute value one exactly on $J_i$. Write $V=\sum_i g_i$. Its squared norm is
$$
 \|V\|^2=\tfrac14(16\cdot36)-8\cdot8-4M_H-2C_H
         =80-4M_H-2C_H. \tag{1}
$$
Indeed the baseline product one at distance ten drops by 16, 8 and 4 at H-pairs, marks and contacts.

For two H-pairs the four cross defects $(d(x,y)-10)/2$ sum to $1-g_i\cdot g_j$. An even support intersection forces at least one contact since the sum is odd and cross distances are ten, twelve or fourteen. Equal supports force at least **two** contacts: an exterior row with $m$ mismatches to the common signs of a pair on its support has distances to that pair summing to $18+2m$. Hence no contact implies $m$ odd, and $m=2$ forces one contact. Among the other 32 rows there is one clean to all four endpoints since $E<32$. Thus on equal supports the signs differ in evenly many places. Identical signs give negative cross-defect sum. With two differences both endpoints of one pair have two mismatches to the other, as claimed.

Choose a most-used position and let $d$ be the number of triples containing it, counting the eight labels separately. If $d\le3$, the number of meeting pairs counted even with multiplicity is at most 24: for a position of multiplicity $s\le3$ we have $\binom{s}{2}\le s$. This leaves at least four disjoint pairs, contrary to $C_H\le2$. So $d\ge4$.

Call the $d$ triples through the chosen centre the central group. Each consists of the centre and a two-position petal $P_i$. Set
$$
 r=\sum_{1\le i<j\le d}|P_i\cap P_j|.
$$
It costs at least $r$ contacts in this group: one place of overlap gives an intersection of size two, and two places mean equal triples. In particular $r\le2$; every petal position occurs at most twice, and there are exactly $r$ positions occurring twice. The remaining $8-d$ triples avoid the centre. Each outside triple can meet at most $3+r$ members of the central group. Charging one contact for every missing pair, disjointly from the internal charges, gives
$$
 C_H\ \ge\ r+(8-d)(d-3-r)_+. \tag{2}
$$

* **$d=8$.** Of the sixteen petal incidences, $16-2r$ are on positions of multiplicity one. Each contributes one to $\|V\|^2$. By (1), $4M_H\le80-2C_H-(16-2r)\le64$, as desired.
* **$d=6,7$.** Even one outside triple gives cost at least $r+(d-3-r)_+=d-3\ge3$.
* **$d=5$.** By (2) only $r=2$ remains. All contacts have been spent internally. Thus every outside triple meets every central one, and every pair involving an outside triple meets in exactly one place by the intersection costs above. To meet five central triples with three places it must contain both positions used twice. Any two outside triples would then meet twice, impossible.
* **$d=4$.** If $r=0$ the four outside triples cost at least four contacts. If $r=1$, at most one outside triple can miss any central triple. At least three must therefore contain the one position occurring twice among petals. Its total multiplicity is then at least five, contradicting maximality of $d$.

It remains to examine $d=4,r=2$. Again every pair involving an outside triple must meet in exactly one position. Write $x,y$ for the two positions repeated among the petals. Each outside triple uses at least one of them in order to meet all four central triples. Each of $x,y$ can occur in at most two outside triples by maximality of $d$. Thus two outside triples use $x$, two use $y$, and none uses both.

Let $I_x,I_y$ be the sets of central labels whose petals contain the corresponding position, each of size two. If they differ, take $i\in I_y\setminus I_x$. Both outside triples containing $x$ avoid $y$, and so to meet $i$ they must both use its other petal position. They now share two places, a contradiction. Thus $I_x=I_y$: two central triples coincide. The other two central petals are disjoint from each other and from $\{x,y\}$. Each outside triple takes one place from each of the three disjoint two-sets (including $\{x,y\}$). The union of all eight supports therefore has precisely **seven** places, with just one equal pair of supports.

### The seven-place projection

On these seven binary coordinates define the eight affine functions
$$
 L_i(v)=1+\#\{\text{mismatches with the common signs on }J_i\}\pmod2.
$$
Their linear parts are the support incidence rows. Any of the specified clean exterior rows gives the all-zero vector of values, by the odd mismatch rule above. For each of at least five H-pairs, the specified clean endpoint gives the corresponding unit vector: it agrees on its own triple and is clean to the other seven pairs.

If a subset of the linear parts sums to zero, the same sum of affine functions is constant, hence zero by evaluation at a clean exterior row. The unit values exclude the five clean labels from the subset. At most three labels remain. Every incidence row has odd weight three, so a nonempty dependence among at most three must consist of two equal rows. There is just one such pair among the eight, so the dependence space has dimension at most one. The linear rank is therefore seven. The all-zero affine value has a unique projection on these seven coordinates.

At least three distinct rows of $W$ must have this same projection. In the remaining fourteen positions their three pairwise distances can sum to at most 28, below the required 30. This contradiction completes the lemma.

## 2. Application to the five-TT4 case

Here are the precise inputs from the equality packet, 0e75163575f90c212a5c9a37b928ea13036f07f8, README Sections 1–4 and ADDENDUM Section 3. The surviving five-TT4 case is $(z,u,y)=(2,0,2)$. The four cubics $a,b,c,d$ and the five distinct TT4 labelled $ab,ac,ad,bc,bd$ by their cubic neighbours form the indicated nine-row set. Exactly one H-pair receives three marks from these rows, namely from $c,d,ab$; every other H-pair receives two. Both $c,d$ have only one mark in total. Also $M_W=9$, $M_H=9+M_W=18$ and $C_H$ is two or three, where $M_W$ counts unordered marks inside $W$.

Let $v$ be the row labelled $ab$. It has **exactly one** mark to $H$. Indeed, it participates in the exceptional triple of marks. It cannot mark another H-pair, for it would need a second row of the nine to mark that same pair. Rows $c,d$ have spent their only mark. The rows $a,b$ are adjacent to $v$, and each of $ac,ad,bc,bd$ is its sibling via $a$ or $b$. These are all forbidden partners by the closed-star spacing proved in the cited README Section 4.

The ordinary sign sum of $Z$ is zero. Consequently each TT4 has zero contacts ($q=8-2\cdot4$), so all five are clean to $H$. In particular
$$
 v\cdot V=\tfrac12(16-8\cdot1)=4 .
$$
Here the other fifteen distances to $H$ are ten, since no arm meets an H-endpoint and $v$ has no H-mate. Because $V$ is integral, $4\le\|V\|_1\le\|V\|^2$. By (1) and $M_H=18$, $\|V\|^2=8-2C_H$, forcing $C_H\le2$.

There are at least five H9 by the earlier marks result. Each has a clean endpoint since its endpoint contact degrees are even and sum to two. Thus the lemma applies: $E=25<32$, $C_H\le2$, five clean endpoint witnesses and at least three clean exterior rows. It yields $M_H\le16$, contradicting 18.

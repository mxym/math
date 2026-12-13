# Six H9 and five H8 at exactly 25 contacts

**Theorem.** Let an even binary code of length 21, minimum distance at least ten and size 44 have exactly four unordered pairs at distance twenty. Delete their eight endpoints, leaving $Z$. Assume the ordinary sign rows of $Z$ sum to zero and the number $E$ of unordered pairs at distance twelve in $Z$ is **exactly 25**. Call distances twelve, fourteen, sixteen and eighteen in $Z$ contacts, marks, arms and H-pairs. Write $q_v,p_v$ for contact and mark degrees; degree alone refers to arms. Write $H$ for the H-endpoints and $W=Z\setminus H$.

Suppose $|H|=22$ and $W$ has one of the following profiles:

* six cubics, eight degree-two rows;
* seven cubics, six degree-two rows, one leaf.

Then $A=\sum_{v\in H}p_v$ is **at most 93**. The new exclusion of $A=94$ is not asserted here when $E<25$. The theorem does not exclude other profiles, every code at 25 contacts, or a 44-word code in general.

The proof uses the previous bound 023457bb14f253b94d96ef0abbb739905b201c0c, with exactly the hypotheses stated there. Its equality classification leaves only **six** pairs with nine marks each (H9) and **five** with eight (H8). In particular it is **not** permissible to call on a theorem forcing a star from seven H9. We regenerate the six-support domain independently.

Run **sh replay.sh** with Python 3.10+, assertions enabled, sha256sum and cmp. This reruns the whole nonstar test (including all 309 final unsigned lists), plus a small check on the star count. No external files are needed. The earlier results cited in the analytic part are not rerun.

## 1. Counting and intersections

Use the local facts of 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa Section 1 and 023457bb… Sections 1–3. Each H-pair has a support $J_i$ consisting of its three agreement places. Write $g_i$ for the half-sum of its two sign rows and $V=\sum_i g_i$. Between two H-pairs the number of contacts plus twice the number of marks equals $1-g_i\cdot g_j$. In particular disjoint supports force a single contact. The endpoints of an H9 have zero and two contacts respectively, by zero sum; call them clean and dirty. An H8 has four contacts counted at its two endpoints.

A support of an H9 meets any of the other ten in at most one place. Among two H9 an intersection precludes contacts: the number is even and only a dirty-dirty contact is possible. For H8 versus H8 we need the following details:

1. If the supports meet twice, signs on the intersection are mixed, giving one contact, no mark. Indeed equal signs in both places would give dot product two. Opposite in both would give at most one mark across the pairs; at least seven of the eight marked rows of the first would thus have to agree on both places with the second and disagree on its third place. This is impossible, since the squared norm of the sum of the eight marked rows is at most $8(20+8)=224$, of which $3\cdot8^2=192$ is on their own triple. Each outside column therefore has at least two of each sign.
2. Identical supports require two opposite signs and one equal, giving two contacts and no marks. All equal is impossible by the dot product. One difference gives eight contacts to the other pair from the eight marked rows (they have two mismatches). Three differences would make a marked exterior row of one pair agree with the other on its whole support, impossible.
3. Among three H8 containing a common centre and each pair intersecting in at least two places, all three supports must be identical. To recall why, between any two of these H8 there are no marks. At a mixed intersection the other pair spends at least two **external** contacts on the marked rows of the first, by the outside-column bound on its unshared position. This excludes a repeat plus a different member, costing at least three internal and two external contacts at a repeated member. With three distinct supports the three petal two-sets (after deleting the centre) intersect pairwise. A common petal would require three pairwise opposite centre-times-petal signs. Otherwise the sets form a triangle. For any one of them, the other two each have just two external contacts available, both needed on its marked rows. They must therefore have equal signs at their common petal outside the first set, since exactly two of eight rows disagree with each. They have opposite signs at the centre. Repeating for each choice of the first set gives another impossible three pairwise opposite signs. Four identical supports are also impossible by contact degrees.

Write $M$ and $c$ for the unordered marks and contacts inside $H$, and $m$ and $c_W$ for those inside $W$. The degree identity
$$
 q_v=14-3\deg(v)-4[\,v\in H\,]-2p_v
$$
gives total mark degree $157-E=132$ in both profiles (17 arms). Hence $M=28+m$. The sum of contact degrees on $H$ is $6\cdot2+5\cdot4=32$, so $c_W=25-32+c=c-7$. In particular
$$
 c\ge7,\qquad o\le\|V\|^2=143-4M-2c=31-4m-2c\le17 , \tag{1}
$$
where $o$ is the number of positions used oddly often among the eleven supports. Every such position contributes at least one to the squared norm.

## 2. Six H9 that do not form a star

A star has one centre common to its supports, and all remaining positions (petals) distinct. The following finite calculation addresses **only nonstar** six-H9 families. It does not prescribe orientations of any signs.

### 2.1. Projection test

For a pair set $L_i(v)=1+\#\{\text{mismatches against }g_i\text{ on }J_i\}\pmod2$. It is one on its two endpoints. For exterior rows it is one exactly for a single contact, by the distance-sum table: for $a$ mismatches the two distances sum to $18+2a$. A double contact, possible at H8, has zero syndrome. The linear parts of these affine functions are the binary support incidences.

Take first the six H9. Disjointness is a graph of maximum degree two on them. If it has $z$ edges the twelve endpoints send $12-2z$ contacts outside, so at least $D=12+2z$ exterior rows have zero syndrome. The six clean endpoints have unit syndromes. Thus their incidence rank is six.

Separately take these same six H9 with **any two** of the five H8. Let $c_0$ be the lower bound on contacts within those eight pairs obtained by charging one per disjoint pair or intersection of size two, two per repeated support pair, zero for intersections of size one. At least $D=20-(6\cdot2+2\cdot4-2c_0)=2c_0$ exterior rows have zero syndrome. In our nonstar calculation $z>0$ (checked in the six-support enumeration), so $D>0$. Any binary dependence would give an affine constant zero because a zero-syndrome row exists. The six clean endpoints exclude every H9 coefficient in it. Hence the required rank $r$ is eight or, if the two H8 supports are identical, seven.

For either test let $n$ be the union size and $r$ the rank. We have $n\ge7$ since the six H9 triples alone use eighteen different pairs of positions. There are $2^{n-r}$ zero-syndrome projections. Each may host at most two rows by the triangle perimeter bound $2(21-n)<30$, or only one if $n\ge12$ by minimum distance. Apply this capacity bound.

If $D>2^{n-r}$, at least $d=D-2^{n-r}$ projections must be doubled. Translate by a doubled projection. The zero projections now form the linear kernel, with zero itself doubled. For each of the six H9 choose the projection of its clean endpoint from **all** words with unit image for that label. Its mate flips precisely the positions of the union outside its support. Both projections must be at distance at least $n-6$ from every doubled projection: the two rows there and the endpoint would otherwise have perimeter at most $2(n-7)+2(21-n)=28$. File supports.py forms, for each endpoint choice, the set of safe kernel positions. It looks for $d$ positions including zero covered for every label by some choice for that label. No joint compatibility among the choices is required. This is a necessary test only.

### 2.2. Enumeration and joining

The script represents a support family by sorted masks, one per used position, with one bit per label. Enumerate the 19 disjointness graphs for six H9 as sorted path and cycle components, allowing isolates and ordering cycles before paths on a tie. Each new triple chooses up to three old places, adding new places for the rest. For equal existing masks use an initial segment, since these positions are interchangeable by a genuine permutation. Require intersection one on graph nonedges and zero on edges. Of 158 lists, 51 fail rank, 64 capacity, 10 a single-label doubled test and six the combined doubled test. One star and **26 nonstar lists** remain. The sole surviving list with $z=0$ is the star.

For each remaining nonstar, append H8 labels in order, choosing old and new positions in exactly the same way. Disallow intersections above one only against the six H9, not against earlier H8. At every step reject when the forced contact incidence exceeds two at any H9 or four at any H8. The first stage adds two H8 and applies the eight-label projection test of Section 2.1: of 4,982 lists, 527 fail rank, 2,123 capacity, 1,656 the single-label test and four the joint doubled test. Keep the other 672 lists.

Now regenerate all five H8 with the same incidence caps, requiring each pair of appended labels to pass the preceding **two-H8** test. In restrict keep the original six labels in their original order and the two indicated H8 labels in insertion order, renumber the latter to 6 and 7, discard unused positions and sort. This gives exactly the multiset of projected position masks; no choice of distinguished signs or of a favoured pair is involved. Numbers joined at depths zero through five are 26, 415, 672, 418, 188 and 309. All **309** unsigned terminal lists are printed in COUNTS. In each the number $o$ of odd masks plus twice the lower bound on internal contacts from the full eleven-label list exceeds 31 (the smallest sum is 35), contrary to (1).

## 3. Six H9 in a star

A further H8 either contains the centre and uses two petals fresh relative to the six H9, or avoids the centre. The latter meets two or three of the six H9 supports: fewer would require at least five contacts. Let $r$ count the centred H8.

* If $r=0$, the five H8 consume at least fifteen contacts from the six H9, which have only twelve.
* If $r=1$, the other four H8 must each meet three H9, consuming all twelve contacts. Each has all three positions on H9 petals, so is disjoint from the centred H8, consuming all four of its contacts too.
* If $2\le r\le4$, an avoiding H8 cannot meet three H9, since it would be disjoint from all $r$ centred H8 in addition to three H9. It therefore meets two H9, has spent all four contacts, and must meet every centred H8 on its one remaining place. Thus all centred H8 share a petal. Four are impossible by Section 1. Three have identical supports and no contacts left outside their three pairs.

In each of the possible cases $r=1,2,3$, the six H9 and one centred H8 form a seven-support star with at most four contacts to $W$: the respective bounds are $0,4,4$. On an arm between opposite centre signs at least two contacts from its endpoints to those seven pairs are required. Indeed, on each untouched support the rows have odd mismatch counts and differ exactly once on the two petals, so $16\le1+7+\text{contacts}+6$. At most seven arms have equal centre signs (a matching), leaving at least ten opposite arms. The available weighted sum is at most $3\cdot4<2\cdot10$.

### 3.1. All five H8 centred

View their five petal two-sets as the edges of a multigraph. Three disjoint edges would give a nine-support star. This is impossible by ae9d6be0681bda89f830533276a33a7e12e2606f Section 2: there the hypothesis of seven H9 is used only for $F$ on sets in $W$ with total mark degree at most four, so **six suffice**. For clarity, in a nine-support star opposite arms require at least four contacts from their endpoints. In the zero-sum profiles a cubic has one or two marks, a degree-two row two through four, a leaf four or five. At most one degree-two row can have two marks and it must contact every one-mark cubic, by $F\le2$. With no one-mark cubic, the two-mark cubics cannot each obtain two arms to the sole possible exceptional degree-two row and leaf. Otherwise each row has at most three contacts to the star; no degree-two row has four marks. The mark degree in $W$ is 38, in particular at least 35, so the count $s$ of one-mark cubics is at most one or two in the two profiles, respectively. The two-mark cubics then require at least ten arm incidences to one-mark cubics, the exceptional row or leaf, which have total degree at most five or nine respectively. Here $F$ is exactly the bound recalled in 023457bb… Section 1.

If three petal edges pairwise intersect they must be identical by Section 1; these three then constitute a component, since any further incident edge would either contradict that fact or give four repeats. Otherwise the multigraph has maximum degree two and no triangle; a doubled edge forms a component. A path or a doubled edge has a matching covering at least half its edge count in the sense of matching size, as does an even cycle. With five edges and no three-edge matching, this leaves just a five-cycle or a triple edge with two further intersecting edges.

### 3.2. Five-cycle: the alternating marks

On a petal cycle of length five, each adjacent pair of H8 has a mixed intersection. If their centre signs differ, their shared petal signs are equal, adding four to $\|V\|^2$ there. A nonconstant centre signing has at least two transitions. The thirteen odd places (centre and twelve H9 petals) already contribute at least thirteen, so this gives at least 21, contradicting (1).

Thus the five H8 centre signs are identical. No adjacent H8 pairs carry a mark between them. For any two other labels their only shared place is the centre, so only opposite centre signs can carry a mark, and at most one mark can occur per opposite pair. Write $u$ for the number of H9 with sign opposite to the five H8. There are $u(11-u)\le30$ opposite label pairs, and at least $M\ge28$ internal marks. Thus $u\ge4$ and at most two opposite pairs lack their mark. Consequently **some H9 is marked to every one of the five H8**: if not, each of the $u$ labels would lose a different opposite pair.

Fix this H9 and label its two endpoints 0 and 1. At each of the five H8, record which endpoint of the H9 participates in the unique mark between the two pairs. The recorded word disagrees with the H8 pattern on its entire triple, by the distance-sum test. At consecutive H8, the centre signs agree, so the shared petal signs are opposite by mixed intersection. One word cannot disagree with both these opposite signs on that same place. Hence consecutive records are different. Alternation around five edges would give the initial record its own opposite, which is impossible.

### 3.3. Triple edge

Each of the three identical-support H8 has spent all four contacts. Select one of them, one of the other two H8, and all six H9 to form an eight-support star. If the two remaining petal edges are identical, the selected pairs send at most $12+2=14$ contacts to $W$, impossible by 023457bb… Section 1 (at least five H9 suffice).

If the two petal edges meet in one place, the bound is instead $12+3=15$. The odd positions are the centre, twelve H9 petals, the two petals used three times, and two petals used once. Thus $o=17$ and (1) forces $c=7$ and $c_W=0$.

Here is the equality check for the eight-support charge. Let $d_v$ count contacts from $v\in W$ to the selected star, truncated at three, and $Y$ the untruncated sum. As in 023457bb… Section 1, assigning three units per opposite arm and supplementing each matching endpoint by $(3/2-d_v)_+$ gives
$$
 120=12\cdot17-6\cdot14\le 5Y+\sum_W((4\deg(v)-5)d_v-\min(6,4d_v)).
$$
Thus the sum of summands must be at least 45. There are at most two one-mark cubics, since three would give $F=3$ with $c_W=0$. With at most one the summands sum to at most 36 by the cited table. With two, no exceptional two-mark degree-two row exists as it would have to contact them. The upper bound is now $3(t-2)+30$ for $t$ cubics. Only $t=7$ is possible, with equality throughout. The two one-mark cubics then have $d_v=3$, the five two-mark cubics $d_v=1$, leaving total $d$ at most four for other rows. Each of the five two-mark cubics has at least two opposite arms. Equality in the charge requires **exactly** three units on each such arm, so its other vertex must have $d_v=2$. At most two such vertices exist, both noncubic, supplying at most four incidences instead of ten. This is the final contradiction.

Reproduction archive: `binary-a21-zero-sum-six-nine-five-eight-20261213.zip`, SHA-256 `7bf810cdc5951d69bbff7bf6a23eec34cbdb52b174e1a4b8a7a5e54ddcf48372`.

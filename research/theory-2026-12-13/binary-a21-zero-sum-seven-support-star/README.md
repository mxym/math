# Seven nine-mark supports and an eighth pair at zero sum

Let $Z$ consist of 36 even binary words of length 21, minimum distance at least ten, with **zero sum of the ordinary 21-coordinate sign rows**. In $Z$ call distances twelve, fourteen, sixteen, eighteen contacts, marks, arms and H-pairs. An H$p$ is a pair incident to exactly $p$ marks; its support consists of the three places of agreement.

**Star theorem.** If seven chosen H9 are accompanied by one more H8 or H9, the seven supports have a common centre and fourteen otherwise distinct places. Every further H9 must join this star with two fresh places. In particular there are at most ten H9, and if there are ten then no H8.

This statement concerns the indicated 36 words alone. The two applications below also assume a code of 44 even words of length 21 and minimum distance at least ten with exactly four distance-twenty pairs. Delete their eight endpoints to form $Z$, suppose its sign sum is zero, and assume it has at most 25 unordered contacts. Put $h$ equal to the number of H-endpoints in $Z$ and $A$ equal to their total **mark degree** (marks inside this set counted twice).

* For $h=22$ we have $A\le97$; no assumption on the other degrees is needed.
* For $h=16$ with the remaining twenty rows consisting of ten cubics and ten degree-two vertices in the arm graph, $A\le70$.

These bounds exclude the branches $h=22,A\ge98$ and $h=16,A\ge71$ under the specified hypotheses. They do not by themselves exclude lower $A$, every profile at 25 contacts, or a 44-word code.

Run **sh replay.sh** with Python 3.10+, assertions enabled, sha256sum and cmp. File supports.py is a small complete generator for the support step. No numerical solvers or external files are needed. The contact deletion bound cited in Section 4 is not rerun.

## 1. Supports, contact degrees and projection

Let $q_u,p_u$ be the contact and mark degrees at $u$. The triangle perimeter bound of 42 shows H-pairs are disjoint and no arm touches an H-endpoint. Each endpoint $u$ has $q_u=10-2p_u$ by dotting with the zero sum. Thus at an H9 one endpoint has zero contacts (clean), the other two contacts (dirty); an H8 has four contacts counted at its endpoints.

For a pair $i$ let $J_i$ be its support and $g_i$ the half-sum of its two sign vectors. For any row outside the pair the distances to it sum to $18+2m$, where $m$ is the number of mismatches on $J_i$. Thus $m=1,2,3$ give respectively $(10,10),(10,12)$ or one of $(10,14),(12,12)$, in either order. For an H9 the last double contact is impossible. Define the affine binary function $L_i=1+m\bmod2$. This is one on the endpoints. Outside the pair it is exactly the indicator of a single contact to it, also for H8, where a double contact gives zero.

We recall the intersection argument of 5f0fdd532d18fd2e4f08fe9840f3f7d9a140cf19 and include the needed extension to H8. Let $i$ be an H9 and $j$ an H8 or H9. The nine rows marked to $i$ are all opposite on $J_i$. Their squared sum norm is at least $3\cdot9^2+18=261$ by parity elsewhere, and at most $9(20+9)=261$ by minimum distance. Thus they are at mutual distance ten, with a four-five split in every column outside $J_i$. At most one endpoint of $j$ belongs to them. Across the two pairs, contacts plus twice marks equals $1-g_i\cdot g_j$.

* On two shared places the signs cannot both be equal by this identity. If both are opposite, at least eight of the nine rows agree with $j$ on both, hence must all disagree on the third place, impossible. For mixed signs there is exactly one contact across the pairs and no mark. At least four of the nine rows disagree on the third place, giving two mismatches each and four **additional** contacts to $j$, impossible.
* For identical supports, zero sign differences are impossible by the identity. One difference gives nine contacts from the marked rows to $j$. Two differences force both endpoints of $i$ to have a contact to $j$, contradicting a clean endpoint. Three differences force both endpoints of $j$ to have a mark to $i$ as double contacts to $i$ are impossible.

Thus supports meet in at most one place. A disjoint pair of supports gives **one contact** and no mark. Between two H9, intersecting supports have no contact, since the number would be even and only the dirty endpoints can have one. This last conclusion is not assumed for an H8.

Use the seven H9 only, labelled 0 through 6. Disjointness is a graph of maximum degree two on them; write $z$ for its number of edges. Their clean endpoints give all seven unit syndromes $(L_i)$; at least $22-(14-2z)=8+2z$ rows outside their fourteen endpoints give zero, by counting contacts. Consequently the binary incidence rows have rank seven, since differences with a zero syndrome span seven dimensions. On their union of $n$ places there are $2^{n-7}$ zero-syndrome projections. Each can host at most two rows, as otherwise three would have perimeter at most $2(21-n)<30$. Thus $8+2z\le2^{n-6}$.

## 2. Complete projection check

Generate all 29 disjointness graphs up to isomorphism by ordered component sizes (paths and cycles, isolates allowed, cycles before paths on a tie). Prescribe intersection one on every nonedge and zero on each edge. Add each triple using zero to three distinct old places and otherwise new places. Positions used identically on earlier labels can be taken in initial order. Sort the incidence masks after each addition. This is the coverage of 7938b9ef91ea4218451d12fff9c836167e5f3c6d Section 6, **without its extra bound on the number of odd positions**. We get 245 lists, 166 after rank and 26 after the projection bound. In a mask the bit for label $i$ is $2^i$. Flipping a set of projection places adds the XOR of their masks to its syndrome.

Fourteen lists have $n=10,z=4$; all eight projections must each have two rows. A place belonging to just one label occurs in each list. Flip this place on the corresponding clean endpoint. The resulting projection has zero syndrome and cannot host two rows: with that endpoint the perimeter would be at most $2+2(21-10)<30$.

For nine lists with $n=11$ there is a nonempty set $Q$ of at most four places whose masks XOR to zero. Translation by $Q$ pairs the sixteen projections; at most two rows in each projection pair are possible by perimeter $2|Q|+2(21-11)<30$. This contradicts $z\ge5$ in six lists. For the other three $z=4$ so every projection pair must have two rows; a singleton-label place $j$ with $|Q\cup\{j\}|\le4$ is found. Flip it on the clean endpoint of that label. Its projection pair cannot have two rows by the same perimeter bound with $Q\cup\{j\}$.

Three lists remain.

**Four doubled projections.** For the path on seven labels, $z=6$, the masks are
$$
 1,4,8,16,18,34,36,41,64,74,85 .
$$
At least twenty rows must occupy sixteen projections, so at least four projections are doubled. Translate all projections by one of these; the zero-syndrome projections become the binary kernel, and the clean endpoints have projected incidence images the respective unit vectors. Choose the other three doubled projections in all $\binom{15}{3}=455$ ways. For each label try all projections of its clean endpoint with that unit image. Its mate flips the complement of its triple within the eleven places. **Both** must be at projected distance at least five from every doubled projection, as otherwise the perimeter with those two rows would be at most $2\cdot4+20=28$. File supports.py, check_doubles, finds that for all 455 choices at least one label has no possible pair, with the first failing label counts $348,83,4,12,0,8,0$. No constraint on simultaneous orientations is needed.

**The eighth label.** The graph is an isolate 0 and the six-cycle on labels 1 through 6, with $z=6$. Its twelve masks are
$$
 1,2,4,8,16,18,32,36,43,64,72,85 .
$$
Add the stipulated eighth pair. Its support must meet each of the six cycle triples as they have spent both contacts. Intersections are at most one by Section 1. Choosing every possible subset of up to three old places with no repeated earlier label, then new places as needed, gives just
$$
 1,2,4,8,16,32,43,64,85,146,164,200 .
$$
Its rank is eight. There are seven disjoint pairs of supports, so at least seven internal contacts, and the sixteen endpoints have total contact degree at most eighteen. Among the twenty remaining rows at most four can therefore meet any of these pairs by a contact. At least sixteen have zero syndrome, now using all eight components. There are sixteen such projections, each usable **once** since the nine other places cannot give distance ten. The clean endpoint of label 0 still has unit syndrome. Flip either place 1 alone, or the four places $2,8,32,43$ whose masks XOR to 1. Both distinct resulting projections are required, but with that endpoint their perimeter is at most $2\cdot5+2\cdot9=28$.

## 3. The star

The sole remaining list is one place shared by the seven labels and two fresh places per label. Any further H9 avoiding the centre would meet at most three of the seven, requiring at least four contacts, too many. If it contains the centre, neither other place can lie in any earlier triple since intersection two or three is impossible. The same intersection argument applies pairwise among the added H9. Thus at most ten H9 fit. With ten, a further H8 cannot use the centre (no remaining free places) nor avoid it (at least seven disjoint partners, but only four contacts). This proves the star theorem.

## 4. Applications with four deleted pairs

An H-pair has at most nine marks here: the large-anchor bound of 970ce13f5f7f1f5c0ce7c78981b192dc77dd12bc Section 2 and its inputs give at most ten, and an H10 would require $0\le E-27$ where $E$ is the unordered contact count. For an H9 anchor consisting of the pair and its nine marked rows, any exterior set $D$ satisfies
$$
 F(D)=\sum_{v\in D}(q_v-2)-c(D)\le E-23\le2,
$$
with $c(D)$ its internal contacts. For rows outside all H-pairs with total mark degree below the number of H9 there is always an anchor missing them.

When $h=22$, $A\ge98$ among eleven pairs means ten H9 and one H8, or eleven H9. Both contradict Section 3.

When $h=16$, $A\ge71$ among eight pairs means seven H9 and an H8 or H9. Write $W$ for the remaining twenty rows, with 25 arms among them, maximum degree three. In a star on $b$ supports let $c_v$ count contacts from $v\in W$ to the $b$ pairs. An arm $uv$ whose centre signs differ satisfies
$$
 c_u+c_v\ge b-5.
$$
Indeed on the two private places of any support to which neither has a contact they differ in exactly one position: both mismatch counts are odd and their centre bits differ. Allow two differences on other petals and all positions outside the star. Thus $16\le1+b+c_u+c_v+(20-2b)$.

Let $s\le10$ count arms whose centre signs are equal. These form a matching, since two arm neighbours of one row have disjoint agreement sets. If the eighth support avoids the centre, it has at least four contacts to the seven pairs. Hence with $b=7$ we have $\sum_W c_v\le10$. Summing the arm bound gives $2(25-s)\le3\cdot10$, forcing $s=10$. But then every vertex is on a matching edge and has at most two opposite-sign edges, so the right side is at most twenty, impossible.

Otherwise all eight supports form a star. Use $b=8$ and put $d_v=\min(3,c_v)$; truncation preserves the arm inequalities. Then $\sum_W d_v\le18$. With $\deg_-(v)$ the number of opposite-sign arms incident at $v$,
$$
 3(25-s)\le\sum_W\deg_-(v)d_v\le\min(54,\ 36+3(20-2s)).
$$
The second bound uses at most two opposite arms on each matching endpoint and adds at most three at each unmatched vertex. The bounds give $s\ge7$ and $s\le7$, with equality throughout. In particular all six unmatched vertices have $d_v=3$, and the bound by $3\sum_W d_v$ forces each of them to be cubic. At a cubic $q_v=5-2p_v$ by zero sum, so $q_v\ge3$ forces $p_v\le1$. This six-set has total mark degree at most six, so is exterior to some H9 anchor. It has at least eighteen contacts to $H$, whence $F(D)\ge18-12=6$ even allowing internal contacts. This contradiction completes the two applications.

## Archived verifier

```
printf '%s  %s\n' ea741f05893b141a03970fa2af76d6c98ac16eed1b420cf0732d674ef9719b72 binary-a21-zero-sum-seven-support-star-20261213.zip | sha256sum -c
unzip binary-a21-zero-sum-seven-support-star-20261213.zip -d a21-seven-star-replay
cd a21-seven-star-replay
sh replay.sh
```

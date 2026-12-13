# An eight-support contact charge and the 22-endpoint case

Consider a 44-word even binary code of length 21, minimum distance at least ten, with exactly four unordered pairs at distance twenty. Delete their eight endpoints to form $Z$. Assume the ordinary sign rows of $Z$ sum to zero and there are at most 25 unordered pairs at distance twelve in $Z$. In $Z$ call distances twelve, fourteen, sixteen, eighteen contacts, marks, arms and H-pairs, and write $q_v,p_v$ for contact and mark degrees. Degree alone refers to arms. Write $H$ for the H-endpoints, $W$ for the remaining rows, and $A=\sum_{v\in H}p_v$. An H$p$ is an H-pair incident to $p$ marks.

**Theorem.** If $|H|=22$ and $W$ has either six cubics and eight degree-two rows or seven cubics, six degree-two rows and one leaf, there are at most **six H9 pairs**. Thus $A\le94$, and equality requires six H9 and five H8. Lower $A$ and the equality case remain unexcluded by this theorem.

The argument is analytic. The auxiliary command **sh replay.sh** checks the integer bounds in Section 1 and the final mark partitions. The input theorems below are not rerun.

## 1. Charging opposite arms

Use the large-anchor inputs recalled in 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa Section 4: each H-pair has at most nine marks, and for $D$ exterior to an H9 anchor (the pair with its marked rows),
$$
 F(D)=\sum_{v\in D}(q_v-2)-c(D)\le2,
$$
with $c(D)$ the internal contacts. If there are at least five H9 then this holds for any $D\subseteq W$ of total mark degree at most four. H-pairs are disjoint and have no incident arms. By zero sum,
$$
 q_v=14-3\deg(v)-4[\,v\in H\,]-2p_v .
$$

A support is the three agreement places of an H-pair. A star of eight supports has one common centre position and otherwise sixteen distinct places, two petals per pair. Temporarily assume there are at least five H9, and take **any** such eight pairs, not necessarily all H9. Let $Y$ count the contacts from $W$ to their endpoints. Let $t,k,j$ count cubic, degree-two and degree-one vertices in $W$, $n=|W|$, $g$ the number of arms. We use the following two consequences of the same charge:
 
* For the two profiles of the theorem ($n=14,g=17$), necessarily $Y\ge15$.
* For $|H|=16$ and $t=k=10,j=0$ ($n=20,g=25$), necessarily $Y\ge24$.

For each $v\in W$ let $d_v$ be its contact count to the eight pairs, truncated at three. On an arm $uv$ with different centre signs one has $d_u+d_v\ge3$. Indeed, a support receiving no contacts from either row has odd mismatch count for both against that pair's common sign pattern, since two mismatches would force one contact. So the two rows differ on exactly one of its petals. Before truncation, at most one further difference per touched support plus the centre and four outside positions give $16\le8+\text{contacts}+1+4$. Truncation preserves the required bound.

Arms with the same centre sign form a matching by disjointness of agreement sets on incident arms. On such an arm add $(3/2-d_v)_+$ at each end to obtain charge at least three. Each row is charged this supplement at most once. Hence
$$
 12g-6n\le5Y+\sum_W\left((4\deg(v)-5)d_v-\min(6,4d_v)\right).
$$
Indeed $3g\le\sum\deg(v)d_v+\sum(3/2-d_v)_+$, and $\sum d_v\le Y$.

The respective summands at $d_v=0,1,2,3$ are $0,3,8,15$ at a cubic and $0,-1,0,3$ at degree two; they are nonpositive at a leaf. By the singleton bound on $F$, a cubic has either one mark and three contacts or two marks and one contact. The only possible degree-two row contributing positively has two marks and four contacts. There is at most one, since two would give $F\ge3$ on their pair. It must contact each one-mark cubic, since otherwise they give $F=3$.

Let $s$ count one-mark cubics. Among any three of them there is a contact, by $F\le2$. Therefore for $s\ge3$ at most one of them can have $d_v=3$: two with all three contacts going to $H$ and any third give a contradiction. The other $t-s$ cubics contribute at most three each.

* For $0\le s\le2$ the sum of summands is at most $3(t-s)+15s+3$.
* For $3\le s\le4$ it is at most $3(t-s)+15+8(s-1)$. The exceptional degree-two row has at most $4-s$ contacts left and cannot contribute positively.
* For $s\ge5$ the graph of contacts on these $s$ cubics has independence number at most two, so by the triangle-free edge bound on its complement there are at least $b_s=\binom{s}{2}-\lfloor s^2/4\rfloor$ internal contacts. Thus $\sum d_v\le3s-2b_s$ on these cubics. A cubic summand is at most $5d_v$, so the total is at most $3(t-s)+5(3s-2b_s)$; the exceptional degree-two row cannot occur.

These bounds give at most 45 for $t=6$, 48 for $t=7$, and 57 for $t=10$. In the first two profiles $12g-6n=120>5\cdot14+48$. In the other profile $12g-6n=180>5\cdot23+57$. These are the claimed contact charges.

## 2. Three or more H8 around seven H9

Return to the two 22-endpoint profiles. Suppose there are at least seven H9. We use ae9d6be0681bda89f830533276a33a7e12e2606f: $A\le95$, and under the present assumption of at least seven H9 there is **no nine-support star**. We also use the star theorem of 7a67451cb03333b3fa8ef99ba04830f8bb30b2aa.

Among endpoints of the remaining pairs, no endpoint may have at most two marks: its contact degree is at least six, it misses an H9 anchor and violates $F\le2$ on its own. Nor can two such endpoints have three marks apiece: their total mark degree six leaves an omitted H9 anchor, but $F\ge3$. Here the endpoints are outside the seven or more H9 pairs, so a mark is needed to put them in such an anchor. Consequently, apart from H9, the other pairs are H8 with at most one H7. At least eight H9 would give either a nine-support star immediately or eight H9 with at least one H8, which must meet the centre and use two fresh places by the cited paper. Thus there are exactly seven H9 and at least three H8.

The seven H9 form a star. A support of an H8 may meet each of these in at most one place, by 7a67451c… Section 1. Disjointness with any other support costs one contact, and each H8 has four. If the H8 avoids the centre it must therefore meet exactly three H9, using its three places among their petals. It has spent all four contacts, so cannot coexist with an H8 containing the centre: that other H8's petals must be fresh relative to the seven, making the two H8 disjoint. Nor can all three or more H8 avoid the centre. They would leave at most $14-3\cdot4=2$ contacts from the seven H9 to $W$. At least $17-7=10$ arms have opposite centre signs, each requiring at least two contacts from its ends to the seven H9 by the same petal count ($16\le7+\text{contacts}+1+6$), whereas the available sum is at most $3\cdot2$.

It follows that every H8 uses the centre. Their petal two-sets must pairwise intersect, or we obtain a nine-support star.

## 3. The H8 intersections

For an H8, its eight marked rows agree opposite on its triple. The squared norm of their sum is at most $8(20+8)=224$, of which $3\cdot8^2=192$ is on the triple. Thus every outside column has at least two rows of each sign: seven against one would already cost 36.

Between H-pairs $i,j$, with $g_i,g_j$ the signed agreement triples, the number of contacts plus twice the number of marks is $1-g_i\cdot g_j$. We check the two possible intersections among the H8 of Section 2.

* If they meet in two places, the signs cannot agree on both by the identity. If they disagree on both, the right hand side is three, so at most one of the eight marked rows of $i$ is an endpoint of $j$. At least seven exterior rows then agree with $j$ on both places and must disagree at its third, impossible. Thus signs are mixed, giving one contact and no marks across the pairs.
* On identical supports, equal signs on all three are impossible; a single sign difference forces all eight marked rows of one pair to have two mismatches against the other and therefore one contact each, impossible. Three differences would make any exterior marked row of one pair agree with the other everywhere, impossible as even one mismatch is necessary. Thus two signs differ, so every endpoint has two mismatches against the other pair and there are two contacts but no marks.

In particular the eight rows marked to one of this family lie **outside all the H8 endpoints**. For a mixed intersection each such row has one mismatch on the two shared places, and at least two have an additional mismatch on the remaining place. Thus the other H8 spends at least two contacts **outside the family**, in addition to its contacts to the other H8 pairs.

If the family has a mixed intersection and at least four members, one member spends at least three internal and two external contacts, impossible. For three members with a mixed intersection, no support can repeat, since a repeated member would likewise spend at least three internal and two external contacts. So all three intersections are mixed. Each H8 has exactly two external contacts left.

Their three distinct pairwise-intersecting petal sets either share a place or form a triangle. A shared place would force the products of centre and shared-place signs to be pairwise opposite, since each intersection has mixed signs. This is impossible for three products. In a triangle, take one member $i$ and the other two $j,k$. On the petal common to $j,k$ but outside $i$, exactly two of the eight rows marked to $i$ disagree with $j$ and exactly two disagree with $k$, by the outside-column bound and the two available external contacts each. Hence $j,k$ have the same sign there. Their centre signs must be opposite by mixed intersection. Applying this to all three choices of $i$ would give three pairwise opposite centre signs, impossible.

Finally if all H8 use one identical support, every member spends two contacts on each other member, so there are exactly three and no external contacts from them. Use the seven H9 and one such H8 as an eight-support star. The contacts to $W$ number at most fourteen, contradicting Section 1. This last step is needed: a pair of identical supports was not discarded merely because of the repetition.

Thus there are at most six H9. The mark sum is at most $6\cdot9+5\cdot8=94$, with equality only for that precise distribution.

Reproduction archive: `binary-a21-eight-support-charge-20261213.zip`, SHA-256 `3b9b71006d2363962b0a19e3b55557446e626af4fcf7cf0eca7e59280313d96f`.

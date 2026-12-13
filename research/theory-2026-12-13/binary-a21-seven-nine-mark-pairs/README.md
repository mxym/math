# Seven nine-mark pairs force at most twelve internal marks

**Theorem.** Let $Z$ be 36 even binary words of length 21 with minimum distance at least ten. Write the words also as sign rows, and put $a=\frac12\sum_{u\in Z}u$. Suppose $\|a\|^2\le2$. Call distances twelve, fourteen and eighteen contacts, marks and H-pairs. Suppose seven chosen H-pairs are each incident to exactly nine marks in $Z$. Then among their fourteen endpoints there are at most **twelve unordered marks**.

No condition on column energy is used. Neither the existence of a larger 44-word code nor the absence of further H-pairs is required in the theorem. As an application we finish the two-isolate profile left by 70aeaf7117e63ab5d1e2200ab5affd506da4e9fc. Other profiles are not excluded here.

Run **sh replay.sh** with Python 3.10+, assertions enabled, sha256sum and cmp. The finite part lists signed-support **necessary conditions without choosing signs**, and uses no old input files. The two small surviving incidence patterns are excluded analytically in Section 4.

## 1. A nine-mark support

The triangle perimeter bound 42 makes the H-pairs disjoint. Every endpoint has all distances other than to its mate among ten, twelve and fourteen. For pair $i$ write $J_i$ for its three agreement positions, $g_i$ for the half-sum of its two sign rows, supported there, and $S_i$ for the marked rows. For any exterior word with $m$ mismatches against the common pattern on $J_i$ the two distances sum to $18+2m$. Thus the only possibilities are

| $m$ | distances, in either order |
|---|---|
| 1 | 10,10 |
| 2 | 10,12 |
| 3 | 10,14 or 12,12 |

There are nine distinct rows in $S_i$, all opposite to $g_i$ on $J_i$. The squared norm of their sum is at most $9(20+9)=261$ by the minimum distance, and at least $3\cdot9^2+18=261$ by their agreement on the three positions and odd column sums elsewhere. Thus their mutual distances are ten, and
$$
 R_i=\sum_{w\in S_i} w=-9g_i+b_i
$$
with $b_i$ zero on $J_i$ and a sign on every other position. In particular outside $J_i$ the nine rows split four against five in every column.

**No double contact.** If $z$ has both distances twelve, it is outside $S_i$ and opposite on $J_i$. Hence
$$
 9\ge z\cdot R_i=27+z\cdot b_i\ge9.
$$
So $z$ agrees with $-b_i$ off $J_i$. For an endpoint $u$ of $i$, with $p_u$ marks, $u\cdot R_i=9-8p_u$ and therefore $u\cdot b_i=36-8p_u\ne0$. This contradicts $u\cdot z=-3-u\cdot b_i=-3$. The affine binary function
$$
 L_i(z)=1+\#\{\text{mismatches on }J_i\}\pmod2
$$
is consequently one exactly at the pair's endpoints and at the rows having a contact to this pair.

For contact degree $q_u$ an endpoint has $u\cdot a=20-4p_u-2q_u$. In particular the total contact degree of a chosen pair is $q_i=2-g_i\cdot a\le4$, using integrality of $a$ and $\|a\|_1\le\|a\|^2\le2$.

## 2. Intersections and signs

Consider two different chosen pairs $i,j$. Write $m_{ij},c_{ij}$ for the numbers of marks and contacts between them. At most one endpoint of pair $j$ is in $S_i$, since these nine rows have mutual distance ten, so $m_{ij}\le1$. Summing the four inner products gives
$$
 c_{ij}+2m_{ij}=1-g_i\cdot g_j .
$$
Also $c_{ij}\le2$ by no double contact. The following covers all support and sign intersections.

* Empty intersection forces one contact and no mark.
* Intersection one permits dot product one (neither) or minus one (a mark or two contacts). We need no choice between these last alternatives.
* Intersection two with equal signs at both places would give dot product two, impossible. Opposite signs at both places make every member of $S_i$ agree with $g_j$ at those two places. At least eight members are exterior to pair $j$, hence must disagree at its third place, contrary to the four-five split. In the mixed case the dot product is zero, forcing one contact and no mark between the pairs. All nine members of $S_i$ are then exterior to pair $j$. At least four disagree at the third place, so have two mismatches each and give four more contacts, contrary to $q_j\le4$.
* For identical supports, zero sign differences are impossible by the dot product, and three are impossible since each endpoint would have three mismatches, requiring two marks between the pairs by no double contact. One difference gives nine contacts from $S_i$ to pair $j$: all these rows have two mismatches and neither endpoint of $j$ is in $S_i$. Thus exactly two signs differ, and both endpoints of $j$ have two mismatches, giving two contacts. In this case $L_i=L_j$ as affine functions.

Let $H$ denote the fourteen chosen endpoints, $W=Z\setminus H$, and $M,c$ the unordered marks and contacts internal to $H$. Suppose $M\ge13$. Then with $V=\sum_i g_i$ we have
$$
 0\le\|V\|^2=63-4M-2c\le11-2c,\qquad c\le5.
$$
Three copies of any one support would already give six contacts. Thus at most two distinct supports have multiplicity two; all others occur once.

## 3. Rank and projection bounds

Let $b=0,1,2$ count the repeated supports. Collapse each repeated support to one label, leaving $t=7-b$ distinct triples. Let $z$ count disjoint pairs of triples with their original multiplicities (a disjoint double and single contribute two). Necessarily $c\ge z+2b$.

Let $n$ be the union size, $r$ the binary rank of the $t$ incidence rows, and $o$ the number of positions used oddly often with original multiplicities. Then $o\le\|V\|^2$. We have $n\ge7$: at least five distinct triples with no repeated two-subset use at least fifteen pairs of places, and equality on six places would partition all pairs into triangles, impossible since each place occurs in five pairs.

The syndrome consists of the $t$ affine functions $L_i$, one per distinct triple. The sum of the seven contact degrees is $14-V\cdot a$. Thus at most $14+\lfloor\sqrt{2(11-2c)}\rfloor-2c$ contacts go from $H$ to $W$. At least
$$
 D(c)=8+2c-\lfloor\sqrt{2(11-2c)}\rfloor
$$
rows of $W$ have zero syndrome. This number is positive. At most $2^{n-r}$ different projections on the union have zero syndrome. Each projection hosts at most two rows, since on the other $21-n$ places three rows have perimeter at most $2(21-n)<30$. Hence $D(c)\le2^{n-r+1}$.

**Rank loss costs four further contacts.** If $r<t$, select any nonempty linearly dependent sum giving zero in the binary incidence rows, taking one actual H-pair per selected label. The corresponding sum of affine functions is constant, and zero since a zero-syndrome row exists. The number of selected labels is even by the odd row weights, and at least four by distinctness. At each endpoint of each selected pair, its own function is one, so at least one other selected function is one. Thus every such endpoint has a contact to another selected pair. In particular there are at least as many internal contacts as selected labels. Since $c\le5$ the number of labels must be four. Their triples have even multiplicity at every position, so each triple meets **all three** others once: its three places must each be covered and no one other triple covers two. These four or more contacts count neither disjoint pairs nor repeated pairs. Therefore in all cases
$$
 c\ge c_*:=z+2b+4[\,r<t\,].
$$

### Complete support list

File supports.py takes the first $b$ labels to have multiplicity two. It constructs one triple at a time. Choose up to three distinct old positions with disjoint earlier incidence masks, so no previous triple meets the new one more than once. The rest of the positions are new. Among equal masks choose an initial segment, since permuting these positions preserves every earlier triple. Sort the new masks. Add the multiplicity-weighted count of new disjoint pairs. These are necessary restrictions for **all signs**, not a choice of a preferred signing.

Discard $z+2b>5$, then $c_*>5$ or $o>11-2c_*$, then $D(c_*)>2^{n-r+1}$. Both bounds are monotone in the required direction. The full counts are:

| $b$ | before rank test | after rank and odd positions | after capacity | $(z,n,o,r)$ remaining |
|---:|---:|---:|---:|---|
| 0 | 186,168 | 16,380 | 2,520 | (4,10,3,7) |
| 1 | 2,441 | 300 | 60 | (2,9,3,6) |
| 2 | 43 | 0 | 0 | none |

The program checks equality of the surviving sets with the full orbits of the two representatives below under all permutations preserving multiplicity. A place is named by the nonempty bit mask of its **distinct** incident labels, numbered from zero. All masks in either representative are different. For both representatives $c\ge4$ and $o=3$, so $c=4$ and every contact inside $H$ is already accounted for by disjoint or repeated pairs. Thus $D(c)=14$ zero-syndrome rows are required in eight projections, at most two rows each.

## 4. The last two orbits

For an H-endpoint, flipping a set of places of its projection adds the XOR of their masks to its syndrome. If this yields a zero-syndrome projection by at most $n-7$ flips, that projection can host **at most one** row of $W$: otherwise the endpoint and those two rows have perimeter at most $2(n-7)+2(21-n)=28$. There is room for at most two such restricted projections among the eight.

**Repeated support.** The nine places are
$$
 1,\ 2,\ 6,\ 12,\ 21,\ 24,\ 32,\ 43,\ 48.
$$
Label 0 is repeated and intersects every other label. All four of its endpoints have syndrome the unit vector of label 0. Flip place 1 on each; this gives four distinct restricted projections. Within either pair the endpoints differ outside the triple, and between the pairs the signs differ on two places of the triple. Applying the same flip preserves these distinctions. This is impossible.

**Distinct supports.** The ten places are
$$
 1,\ 2,\ 5,\ 12,\ 24,\ 43,\ 48,\ 64,\ 86,\ 96.
$$
Label 1, with places $2,43,86$, meets every other label, so both its endpoints have unit syndrome for label 1. Flip place 2, getting two distinct restricted projections. They agree on all three places $2,43,86$.

Label 2, with places $5,12,86$, is disjoint only from label 5. That pair of labels has exactly one contact. Thus the two endpoints of label 2 have syndrome masks 4 and 36 in some order. Flip places $1,5$ in the first case and $12,24,48$ in the second: the respective XORs are 4 and 36. Both require at most three flips, and neither changes any of $2,43,86$. These two endpoints differ on $2,43$, so their restricted projections cannot **both** be among the first two. This third restricted projection is impossible. The theorem follows.

## 5. Application to the remaining two-isolate profile

Use the notation and result of 70aeaf7117e63ab5d1e2200ab5affd506da4e9fc, Section 4. In a 44-word even code of length 21, minimum distance ten or more, with exactly four distance-twenty pairs, delete those eight endpoints. Suppose $Z$ has at most 25 unordered contacts, fourteen H-endpoints and, among the other 22 rows, twelve cubic and ten degree-two vertices in the distance-sixteen arm graph. Suppose $\|a\|^2=2$. The cited result and its input 382b022fe84438ca5c4f629f1bc367090321a2de leave two isolated cubics in the induced cubic graph, each with two marks, and all seven H-pairs have nine marks. The total mark degree of $W$ is 51; there are 20 cubic-to-degree-two incidences, so every degree-two row has two cubic neighbours.

In the weight count there, $R-2N=0$ since $I_1=0,I_2=2,\Delta=0$. Each of the two isolates has incidence weight one along each of its three edges. Thus each of its neighbours must have four marks, since a neighbour without four marks would waste the incident unit. One such isolate with its three neighbours has total mark degree $2+3\cdot4=14$. By the closed-star theorem 8e5ecae82037e76388407e8d937915645cd7c22e at most seven go to $H$. There is no mark internal to that star (arms and siblings), so at least seven **different** marks are internal to $W$. At most $51-2\cdot7=37$ go across from $W$ to $H$. As $H$ has total mark degree 63, at least $(63-37)/2=13$ marks lie inside $H$, contrary to the theorem.

This excludes the specified profile, not all profiles at 25 contacts.

## Archived verifier

```
printf '%s  %s\n' dcdb330984a5df0417aef0be899788733f4f5156db3f8e74badf1303cb567eb6 binary-a21-seven-nine-mark-pairs-20261213.zip | sha256sum -c
unzip binary-a21-seven-nine-mark-pairs-20261213.zip -d a21-seven-mark-replay
cd a21-seven-mark-replay
sh replay.sh
```

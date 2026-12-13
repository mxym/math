# Energy 76 and exactly 26 contacts: a single remaining arm profile

**Author:** Zhang, Yongxian

**Scope.** Begin with an even binary code of length 21, size 44, minimum distance at least ten, exactly four pairs at distance twenty and column energy $K=76$. Work on $Z$ after removing their eight endpoints. In this note assume exactly $E=26$ unordered contacts (distance twelve) in $Z$. We first exclude $e=0$ and $h=20$, for $e$ the squared norm of the half-sum on $Z$ and $h$ the number of endpoints of pairs at distance eighteen. The result is that **only $(h,e,k,t,l)=(14,2,8,14,16)$ can remain**. We do not exclude this profile, reduce the overall upper bound 44, or exclude this energy. No profile found specifically for $E=26$ is applied at smaller contact counts.

## 1. Integer profiles and the previously classified arm lists

Use the notation and Sections 1–2 of **At most 26 contacts**, 12a08fab6d27a80bb5115769cb6e668f47673b3c. Use the same projection and three-class Gram test at $q=52$, keeping $h<36$. The only new initial restriction is $A\le9h/2$, by the local ten-mark test at 552d3c6ecdeea26eacda5a246d8b43137ed912ec Sections 1–2 (with the actual four deleted pairs). Counts $(i,j,k,t,f)$ are arm degrees zero to four off the $h$ H-endpoints. As before, the uppercase letter $K$ alone means column energy; a K-row is a degree-two vertex. The class $T$ consists of the cubics, $B_0$ of all other non-H vertices. **When $j=1$, $B_0$ includes that leaf.** Thus use $n=36-h-t$ in place of $k$ in its baseline norm and cross products, and $-12(j+2k+4f-l)$ in place of $-12(2k-l)$ in its squared norm: the internal arm incidence count of this class is $j+2k+4f-l$. All other entries retain exactly the same meaning. Every row reaching that test has $i=f=0$. The $l$ cubic to lower arm incidences are the sum of $l_v$ over $v\in T$, with $p_v\le l_v$ at each cubic as before. $A,y$ denote H mark and contact sums, $x,u$ the cubic sums and $B,R$ the other sums.

There are 2,155 initial joint passes and 1,809 projection passes. TABLE.txt prints all the latter and the number and maximum $c_{TT}$ of the passing allocations of marks and contacts. Here $c_{TT}$ counts unordered contacts among cubic vertices. A pass is not a claim of realizability.

| $h$ | $e$ | Rows with a Gram pass | Passing allocations |
|---:|---:|---:|---:|
|6|4|26|459|
|10|0|3|8,177|
|12|4|353|23,262|
|14|2|233|72,949|
|16|0|22|16,154|
|18|4|209|2,397|
|20|2|482|15,295|
|22|0|57|1,061|

Use the seven actual lists of the non-H rows $W$ already classified for six specific arm profiles in 3101c24304c60ec369cbfba553f5e816e3ec5ddc Sections 4.1–4.2. These lists are independent of energy. As in the short proof at 98af8fd0fb0295458756c44fc9d9bd4b342e320c Section 3 (same rows.txt SHA-256 b275cc795418bc6faf9319183f16e3e5df8e7bb9a3ba65e9158114e0b55e803f), test the signed triples of all H-pairs. Use the new budget $(92-3k-h)/2-E_W$, with $E_W$ the actual number of contacts in each listed $W$, dropping $e\ge0$. The seven budgets $25,25,25,22,22,23,21$ all give zero hits. This covers, **only for $i=j=f=0$**, the profiles
$$
(t,k,(2k-l)/2)=(6,6,0),(6,6,1),(8,6,0),(8,6,1),(8,4,0),(10,6,0).
$$
Here we use only $(8,6,0),(8,6,1)$ at $h=22$ and $(10,6,0)$ at $h=20$.

## 2. From small sets to arbitrary sets

Let $g=A-4h$; since every H-pair has at most nine marks, at least $g$ of them have nine. Their anchors (a pair and its nine marks) are internally contact-free, with mutual distance ten among the nine marks. For every set $X$ exterior to one such anchor, the cited nine-mark deletion inequality gives
$$
 F(X)=\sum_{v\in X}(q_v-2)-c(X)\le3
$$
at $E=26$, where $c(X)$ counts internal contacts. In particular this holds for any subset of fewer than $g$ cubic vertices with $p_v\le1$, as each belongs to at most one anchor.

If $g\ge5$, the inequality holds for **every** subset of such vertices. Suppose otherwise and choose an inclusion-minimal violating set $X$, $F(X)=b\ge4$. Each $v\in X$ satisfies
$$
 q_v-2-\deg_{X,\mathrm{contact}}(v)=F(X)-F(X\setminus\{v\})\ge b-3.
$$
Summing yields $|X|(b-3)\le b-c(X)\le b$, so $|X|\le4$. This contradicts the small-set result. The anchors used to justify small sets need not be the same.

## 3. Excluding $e=0$

In this case every cubic has $(p_v,q_v)$ equal to $(0,5),(1,3)$ or $(2,1)$. Call the middle type a one-mark vertex. If $g\ge4$ then there is at most one zero-mark cubic by the inequality for two vertices. It must contact every one-mark cubic by the same test.

**$h=22$.** After the fixed-list exclusions, $g\ge5$, $t\ge8$, $x\le l\le t$, $c_{TT}\le1$ in all profiles. A unique zero-mark vertex would have to contact $2t-x-2\ge6$ one-mark vertices. With none, the $2t-x\ge8$ one-mark vertices have $F\ge8-1>3$, also impossible.

**$h=10$ or $16$.** Here $g\ge4$ and $t\le x\le l\le t+4$, with $t=16,12$ respectively. A unique zero-mark vertex would have to contact $2t-x-2\ge6$ one-mark vertices. Thus the arm graph induced by the cubics has maximum degree two since $l_v\ge p_v\ge1$. Its total shortfall from degree two is $l-t\le4$, so it has at most two path components (counting isolates) besides cycles. Every degree-two vertex of this graph has one mark.

Four consecutive one-mark cubics along a path or cycle have no mutual contacts, by the three-step result of 12a08fab6d27a80bb5115769cb6e668f47673b3c Section 4. They have $F=4$, so all nine-mark anchors must be met. This requires exactly four such anchors and each vertex must belong to a different one. Five consecutive one-mark cubics are impossible: their first and last four must each have this property, so the two ends belong to the same anchor and cannot be in contact. All five are then mutually free of contacts; either end together with the other end and any two interiors gives four meeting at most three anchors, impossible. This argument includes a cycle of length at least six, and smaller cycles are already forbidden by girth. Hence the graph consists of paths of at most six vertices each.

Only $t=12$ with two paths of six remains. On each path the four interiors have one mark each, each lying in a different one of the same four anchors. From **each** interior there must be at least two contacts into the opposite four interiors. Otherwise it misses at least three of those four, including the one in its own anchor by the no-contact property. Take that one and two other missed vertices: together with the original vertex they are mutually free of contacts but meet at most three anchors.

Weight both paths by $1,4,5,5,4,1$ in path order and add the sum of the eight K-rows. Across the interiors give positions of weights $4,5$ respective prices $8,12$; the product of two weights covers both prices. Since all internal positions have at least two cross contacts, their total edge weight is at least $2\cdot2(8+12+12+8)=160$. As in the previous path norm computation, the upper bound on the squared norm of this positive combination is
$$
 4960-3504-8\cdot160-416+224=-16.
$$
Here the terms are the cubic baseline, internal paths, cross contacts, twice the product with the K-row sum (each path end has two K-neighbours, each interior one), and the K-row sum squared. This contradiction finishes $e=0$.

## 4. Excluding $h=20$

The fixed-list test leaves only $t=x=l=10$, $e=2$, $A\ge86$ and hence $g\ge6$. Cubic rows with $p_v\ge2$ have $q_v\le2$ by $10-4p_v-2q_v\ge-e$. Apply Section 2 to the set of all cubics with $q_v>2$. Its $F$ is at least $u-2t-c_{TT}$, so $c_{TT}\ge u-2t-3$. The table retains exactly one Gram allocation with this property at $h=20$, $l=10$: $u=26$, $c_{TT}=3$, $p_{HH}=27$, $c_{HH}=0$.

With no contacts between the ten H-pairs, their signed half-sums are triples whose supports meet pairwise exactly once. Indeed the sum of cross defects is $1-g_i\cdot g_j$ for signed triples $g_i,g_j$ and is even, so the support intersection is odd. Equal supports are impossible: an outside row clean to both exists since $26<32$, and on the common support it mismatches each in one or three positions. Thus the two triples differ evenly. Identical signs violate the defect sum, and if they differ twice, each endpoint of one mismatches the other triple twice, giving a contact.

The ten triples must share a coordinate: otherwise each coordinate belongs to at most three triples by intersecting a triple missing it, and a fixed triple meets at most six others. The cross defect sum now shows that there is one mark between opposite centre signs and zero otherwise. This gives at most $5\cdot5=25$ marks within H, contradicting 27.

## 5. A TT root with five marks and no contact

### 5.1. Why this covers all remaining $e=4$ profiles

For the Gram-positive rows at $h=6,12,18$ respectively, $(k,t)=(10,20),(8,16),(6,12)$, $e=4$, $i=j=f=0$, $l=2k$ and **$B>4k$**, as checked in screen.py. Thus every K-row has two cubic neighbours (a TT root) and at least one K-row has at least five marks. At a K-row, $-4\le v\cdot a=16-4p_v-2q_v$, so the chosen root has **exactly five marks and no contact**.

The following local test excludes this configuration when $E\le26$, independently of $h$ or $e$. It uses four removed pairs and the same 36 rows of $Z$. It does not exclude a TT root with five marks and positive contact degree under other hypotheses.

### 5.2. Anchors and pools

The twelve anchors are the TT root, its two cubic children, the four distinct grandchildren, and its five marks. Root and children have exhausted their arms. Use the TT5 chart geometry in 3101c24304c60ec369cbfba553f5e816e3ec5ddc Section 2.2. The exact generators gen5tt.py and reduce5tt.cpp and the original two input hashes are included. No old local contact threshold is used. Normalize the root to zero; its two children are the complements of the first and second five-bit blocks. Each root mark agrees on seven slots, at most one per block. Two such seven-sets meet in at most two slots. Choose the next set by counts in each cell of identical block and prior membership, and take initial slots of that cell. Grandchild supports are a whole block plus five slots, at least two in the opposite block, and each support meets each mark agreement set at least three times. Siblings use disjoint outside sets. Require all cross distances at least ten. This generates 5,688 rows. Equality of keys in the reducer is certified by the actual column multisets after row permutations (children with their branches, siblings, and marks); it leaves 1,043 representative lists.

Let $c$ count unordered contacts within these twelve rows. The remaining 24 must all have weight ten, because the root has exhausted its arms and marks and has no contact. They have distances ten, twelve or fourteen to the children (equivalently two, three or four ones in each five-bit block). Forbid eighteen also to the grandchildren, since they have arms. Require all distances at least ten but not twenty. Use contact budget $Q=26-c$ for the 24 rows including their contacts to anchors; the run arguments **5 26 0** mean exactly five marks, budget 26 and zero rows discarded.

Choose the lexicographically first maximum set of exterior rows without contacts to one another or to the anchors, ordering masks increasingly. Its size $s$ is at least $24-Q$ by deleting one exterior endpoint per contact. As in the previous one-contact tests, there must be at least
$$
 j=\max(0,48-2s-Q)
$$
mutually clean omitted rows each touching exactly one vertex of the union of the anchors and this set. Indeed, all omitted rows touch that union, and if $j'$ touch it exactly once with $r'$ contacts among them, then $Q\ge2(24-s)-j'+r'$. Cover these $r'$ edges. Any single-contact row hitting a clean member is later in mask order than that member, by replacement, and at most $s$ mutually clean such rows can hit the clean set, since two hitting the same member replace it with two.

In tt5.cpp, rec enumerates the clean sets; the clean choice order is separate from the unrestricted zero-contact pool. Pool and pre are filtered in stages, initially retaining rows with at most one contact to anchors. Appending a new clean member intersects both unrestricted pools with its clean neighbours, also moving later contact neighbours in the old zero pool into the one pool. The code enforces the above lower bound on those originally touching anchors. The predicate compatible tests a mutually clean set of size $j$ in the resulting one pool. To seek a clique of size at least $r$, greedily remove $r-1$ independent sets and branch on a vertex of the remainder; earlier remainder choices can be discarded in subsequent branches since those cases were taken, but the independent sets are still available as neighbours. The same principle applies in rec for the lower bound on the clean size. When the lower bound is met, rec still tries larger sets.

### 5.3. Four removed pairs

At every passing clean set test only the anchors and the selected clean rows against the four deleted pairs; do **not** require a particular choice of the one-contact rows here. Each pair at distance twenty has an endpoint of weight ten, since distances to zero are ten or twelve with sum at most 22. From that endpoint complement all but one bit. For another fixed word, distance ten gives ten or twelve to the mate. At distance twelve the retained bit must be a disagreement and this suffices. Thus the base pool in check enumerates all pairs fitting the anchors. Filter against the selected clean rows. For the four-pair test take a last pair and intersect earlier choices with its compatible neighbours, requiring each of the four cross distances ten or twelve. No four-pair choice occurs; the further tail check in the code is never needed.

Range boundaries passed to the program are zero-based half-open; e.g. 0 100 covers charts 1 through 100. The eleven B*.txt receipts come from a single fail-fast run of tt5.cpp; each completed range was promoted **only after child exit zero**. A separate run of detail.cpp adds the chart number, chosen clean rows and resulting pair pool at every call to check. Each range exited zero with the original standard output after removing these Y lines, checked by cmp. The detailed run's status lines are in DETAIL.txt. In POOLS.txt, each Y line gives one-based chart, $s$, the $s$ masks, pool size, and both masks of every pair. audit.py verifies the ranges, counts and receipt hashes. The total is **128,999,440 clean recursion calls, 128,766,100 one-pool calls and 3,513 calls to check**, with no compatible quartet.

As an independent last-stage check poolcheck.cpp takes the recorded clean lists, enumerates all weight-ten masks fitting their anchors, tries each of the 21 possible retained bits literally, filters both ends against the recorded list, compares each pool, and tries every four-subset with explicit distances. It does not independently prove the upstream choice of clean lists.

The literal test sees 240 charts, 617 nonempty pools among the 3,513, 1,956 entries, largest pool 24, and **72,529 four-subsets**, all failing.

## 6. What remains

Exactly 233 rows of the necessary arithmetic survive, listed again after the header 'remaining h14' in TABLE.txt. Every one has
$$
 h=14,\ e=2,\ (i,j,k,t,f)=(0,0,8,14,0),\ l=16,\quad
 (A,x,B)\in\{(62,16,32),(63,15,32),(63,16,31)\}.
$$
No claim of realizing any of these rows is made.

## Independent verification

The original `binary-a21-four-pair-k76-contact26-single-profile-20261213.zip` has SHA-256 `aceb4437cc78824cfea91593cb31cde7644d091739aa3f3db977900a5575bf39`. The proof and its scope were independently reviewed. The full replay regenerated all 1,043 TT5 charts, checked each of the 11 complete ranges and all 3,513 removed-pair pools, and matched the stored results. The separate literal check found zero compatible quartets among 72,529 four-subsets. See `independent-replay.log`.

## Replay

Use Python 3.10+, GNU C++20 and a shell with sha256sum, awk, grep and cmp. Run **sh replay.sh** in a fresh directory for all stages, generating the detailed receipts and comparing both the original terminal lines and the Y pools. **sh replay.sh short** instead checks all arithmetic, the seven lists, the TT5 chart generation, all 11 receipts and the literal Y replay but does not regenerate the long clean searches. **sh replay.sh range 700** adds one chosen range (start index 0,100,...,1000) to short. **sh replay.sh original** reruns the original tt5.cpp with its aggregate terminal lines instead of detail.cpp. Both versions of the long run are included for provenance; it is not necessary to repeat both.

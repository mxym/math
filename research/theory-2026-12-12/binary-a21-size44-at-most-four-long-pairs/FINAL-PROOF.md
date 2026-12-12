# At most four distance-20 pairs in an even binary (21,44,10) code

**Theorem.** In any set of 44 even binary words of length 21 and minimum distance at least ten, there are at most **four unordered pairs at distance twenty**.

This excludes the entire case of five pairs, not the cases of zero to four pairs. It is not a reduction of the overall upper bound 44 on code size.

Use **SoleProfile** (README SHA-256 f67f39345b8b1927e59b8103e05f58c8c5d80449a3258ab457e736b526d13e4b, full ZIP e4cf9c7fb12555a9f14167db7716db25fe07d40a97bb3a2b9bad237313d3694c), with its inputs. In particular, the bound of five pairs is 00-Structure/05-FivePairs in the cumulative Q34 archive (SHA-256 579dce3f207c43862b5f131a1e72c3b4ec17a6d8e36d7a4df4bd16809cc95dae).

## 1. A root with four marks and no contacts

Suppose there are five distance-20 pairs. Delete their ten endpoints to obtain $Z$, of size 34. Within $Z$ write $D=(d-10)/2$ on distinct words. A contact is a defect-one edge, a mark of a vertex is its defect-two neighbour, and an arm is a defect-three edge. Denote mark and contact degrees by $p_v,q_v$ respectively. Let $H$ consist of the endpoints of the distance-18 pairs. Off $H$, let $K,T$ be the classes of arm degrees two and three respectively. For $v\in T$ write $l_v$ for the number of its neighbours in $K$ along arms.

By SoleProfile and the saturation in FourProfiles Section 4:

* $|H|=16,\ |K|=10,\ |T|=8$. All arms are off $H$. There are 20 arms between $K$ and $T$, hence none within $K$ and just two within $T$. In particular at least four vertices of $T$ have $l_v=3$.
* $\sum_Z q_v=28$: exactly **14 unordered contacts in $Z$**. On $K$ one has $p_v=4$ and on $T$ one has $p_v=l_v-1$.
* In signs, $a_0=\tfrac12\sum_Z v$ is integral of squared norm three, with
$$
d_v=v\cdot a_0=15-4p_v-2q_v\quad(v\in K),\qquad
d_v=9-4p_v-2q_v\quad(v\in T).
$$

Orient the three unit slots of $a_0$ positively. Each vertex of $K$ has $d_v=-1-2q_v\ge-3$, so it has at most one positive sign on these slots and $q_v\le1$. In particular a positive sign anywhere on the three slots forces $q_v=0$.

Take a centre $x\in T$ with $l_x=3$. It has $p_x=2$ and hence $d_x=1-2q_x\le1$. It cannot be positive on all three slots. Any negative slot at $x$ requires at least two positive entries among its three $K$-neighbours: at most one neighbour can agree there with $x$, since the arm agreement blocks are disjoint. Two negative slots would require at least four positive entries, more than the three neighbours can supply. Thus $x$ is negative on exactly one slot and $q_x=0$. At least two of its $K$-neighbours have $q_v=0$.

Choose one such neighbour for the **root**. It has four marks, no contacts, and its two arm neighbours are both in $T$. One of the two sides has centre $x$ with $l_x=3,\ q_x=0$ and its two grandchildren of the root are in $K$, each of contact degree at most one. We retain this **distinguished-side condition** when reducing the anchor charts. The extension test will no longer need to impose it.

## 2. Covering the eleven anchors

Use the twelve-anchor construction of SoleProfile Section 1.1 with four marks instead of five. The eleven anchors, in order starting at index zero, are the translated zero root, its two arms with respective agreement blocks $X,Y$ (the first and second blocks of five), two grandchildren on each side, and the four marks. The grandchildren are distinct by girth at least six; they have weight ten. The marks have weight fourteen. The two neighbours at indices 1,2 and the root have exhausted their arm degrees.

For completeness, charts.py grows seven-sets of mark agreements with the root, meeting either block in at most one slot and each other in at most two. As before, the slot classes for the next choice are determined by block and previous mark incidences, and canonicalization minimizes over orders of the marks after sorting columns within each block. There are 4, 30, 35, 135 systems at the four successive depths. For the branch over $X$ take supports $X\cup B$ where $B$ is a five-set outside $X$ meeting $Y$ in at least two places, requiring each support to meet every seven-set in at least three places. Take disjoint $B$'s within the branch, do the same over $Y$ and test all four cross distances. These are necessary conditions, as in SoleProfile. The two branch totals are 11,667 each, giving 2,346,335 combinations over the separate systems, of which 421,150 pass the cross test.

A side is **eligible** for the distinction in Section 1 if, counting contacts only among the anchors, its centre has none and each of its two grandchildren has at most one. These necessary tests are not taken as sufficient to make a side satisfy the original condition. Discard only charts with no eligible side. Explicitly, on **each** of the two sides of every discarded chart, either the centre already has at least one anchor contact, or one of its grandchildren already has at least two anchor contacts. This condition is recalculated from each original chart by verify.py; no other raw row is discarded.

| Number of eligible sides | Raw charts |
|---:|---:|
|0|5,158|
|1|100,604|
|2|315,388|

The 415,992 retained charts are covered by 18,731 representatives. The code reduce.cpp allows exchange of the two whole branches, independent exchanges of the grandchildren within either branch and permutations among the four marks. Keys minimize sorted columns over these row orders. The file map.txt.xz gives the full text map after XZ decompression. Each line gives one-based source chart number before filtering, representative number, and original chart number of that representative, then the **eleven row images** and **21 column images** from source to representative (both zero-based). The exact source and image rows are in raw.txt and reps.txt generated on replay.

The separate verify.py rechecks basic anchor data and the filter, and checks the role constraints and every matrix entry of each permutation. In particular, **each eligible marked side is sent to its image side with both grandchildren**, and the resulting set of eligible sides equals that computed afresh on the representative. A side switch is allowed only together with this transport. Nothing requires choosing the first of two eligible sides: the extension search on the image chart is identical for either marking, dropping all additional requirements on the distinguished side. Thus forgetting the marking *in that search* can only enlarge the family tested.

## 3. A 14-contact test with 23 exterior words

Let $c$ count unordered contacts among the eleven anchors and set $Q=14-c$. The one-contact argument of SoleProfile Section 1.2 now has 23 exterior words. A largest set $S$ of them clean to the anchors and mutually clean has $s=|S|\ge23-Q$. Every other exterior word has a contact with the anchors or $S$. If $j$ have exactly one such contact and they have $u$ mutual contacts, then
$$
Q\ge j+2(23-s-j)+u,\qquad j-u\ge46-2s-Q .
$$
So at least $\max(0,46-2s-Q)$ mutually clean words are required from the one-contact pool.

The program cover.cpp uses the following direct tests.

1. Exterior words all have weight ten, since all arms and marks at the root are given, the root has no contacts and cannot be on a pair of distance 18. The distances to the two arms are $6+2|X\cap v|$ and $6+2|Y\cap v|$ for support $v$. Thus the two intersection sizes must be in $\{2,3,4\}$; for the clean and one-contact pools they cannot both be three. Test the four marks, forbidding distances below ten and equal to twenty, then the four grandchildren, forbidding distances below ten and at least eighteen. The latter have arms, so cannot be on a distance-18 pair. Count each contact and retain only zero- and one-contact words. The first-stage cache depends solely on the four mark words since the two arm blocks are fixed.
2. To append a clean word, restrict the unrestricted clean pool to clean neighbours and the one-contact pool to the union of its clean neighbours there and its distance-12 neighbours in the previous unrestricted clean pool. Clean adjacency means distance at least ten except 12 and 20. Only the pool of choices *for the next clean word* is subject to branch order. The one-contact pool is not restricted by that order.
3. At depth $s$, if another $d=23-Q-s>0$ clean words are required, remove $d-1$ independent sets from the choices for the next word. Each is built greedily by striking out neighbours of each selected vertex from that independent set's candidate list. Every qualifying extension must use a remainder vertex. Branch on its first such vertex, excluding only previous remainder vertices and restricting to clean neighbours. This preserves every qualifying clean set. When $d\le0$ test the present set and continue with no independent sets removed, through size 23. A child branch is omitted when it has fewer available vertices than the outstanding requirement.
4. At each tested size the routine clique checks the one-contact target. It chooses the last vertex of a putative ordered clique, passing all earlier compatible vertices to the next level. A terminal hit is a target of zero at entry or after selecting all required vertices.

The run reached 190,747,419 nodes and 24,484 calls of the one-contact clique routine with **zero terminals**. The maxima of the initial clean and combined pool sizes were 259 and 1,411; array limits are checked. Counts for clean sets of sizes 9 through 15, including four of size 15, are in TERMINALS.txt. Hence the required root cannot occur. This excludes five distance-20 pairs and proves the theorem.

## 4. Reproduction

In a separate clean directory use Python 3.10+ with its standard lzma module, GNU C++20 on a platform with 64-bit unsigned long long, sha256sum and cmp. Keep assertions enabled.

    sh replay.sh

For the entire mapping and eligibility check alone, without compiling or running the extension search, use

    sh maps.sh

After this, to run just the extension check one can use

    g++ -std=c++20 -O3 -march=native cover.cpp -o cover
    ./cover < reps.txt >> rerun.txt
    cmp rerun.txt TERMINALS.txt

The complete replay driver checks the package, regenerates the raw charts, representatives and permutations, compares the entire decompressed map and the intermediate SHA-256 values, verifies every mapping independently, runs the cover and compares the counters to TERMINALS.txt. Progress counters on stderr are not part of the expected stdout. The older packages are mathematical inputs, not files required by this driver.

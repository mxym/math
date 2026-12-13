# No eleven distance-eighteen pairs at the 68/25 boundary

**Theorem.** In an even binary code of length 21, size 44 and minimum distance at least ten, suppose exactly four unordered pairs have distance twenty, the column energy is 68 and there are exactly 25 unordered distance-twelve pairs after deleting the eight endpoints. Then the remaining rows cannot have exactly eleven distance-eighteen pairs.

This only excludes the specified value $h=22$. It does not exclude other $h$, lower the overall contact cap, or change the size bound. Run **sh replay.sh** with Python 3.10+ (assertions on), sha256sum and cmp. It checks every arithmetic profile and the old price and signed-triple interfaces below. Earlier propositions cited for whole branches, including the graph-10 theorem, are not re-proved by this script.

## 1. Parameters and coverage

Take 44 even binary words of length 21 and minimum distance at least ten, with exactly four unordered pairs at distance twenty. Append a constant column of ones to the ordinary sign matrix, giving $U$; put $U^\top U=44I+2P$ and $K=\sum_{\alpha<\beta}P_{\alpha\beta}^2$. Assume $K=68$. Delete the eight endpoints, leaving $Z$ with $E=25$ unordered pairs at distance twelve and exactly $h=22$ endpoints of pairs at distance eighteen.

Call distances twelve, fourteen, sixteen and eighteen contacts, marks, arms and H-pairs. By perimeter 42, H-pairs are disjoint, no arm meets an H-endpoint, and every vertex has at most four arms (their agreement five-sets are disjoint). Write $H$ for the H-endpoints and $W$ for the fourteen other rows. All degrees and neighbours not qualified otherwise refer to arms. Write $i,j,k,t,f$ for the counts of degrees zero through four in $W$, $T$ for the $t$ cubic vertices and $L=W\setminus T$. Degree-two rows are called K-rows.

Use $a=\tfrac12\sum_Z v$ with ordinary 21-place sign rows, $e=\|a\|^2$, $d_v=v\cdot a$. Write $p_v,q_v$ for mark and contact degrees. Write $A,x,B$ for the sums of mark degrees on $H,T,L$, $u=\sum_Tq_v$, $c$ for the number of unordered contacts within $T$. At a cubic let $l_v$ count neighbours in $L$ and $l=\sum_T l_v$. By Four108 at d4bf565dc8279714fbfb5506d689b38e16950fa1 Sections 1–2, and the local full marked test at 552d3c6ecdeea26eacda5a246d8b43137ed912ec Sections 1–2 ($E\le30$),
$$
 b=3i+2j+k-f,\qquad e=24-3b,\qquad A+x+B=108+3b,
$$
$$
 |d_v|\le\|a\|_1\le e,\qquad
 d_v=28-6\deg(v)-8[v\in H]-4p_v-2q_v,\qquad p_v\le l_v\ (v\in T).
$$
Here $a$ is integral. The constants use $h=22$, $2E=50$ and $K=68$. For $S=\sum_T v$ we have
$$
 \|S\|^2\le t(t-16)+12l-8c,\quad
 S\cdot a=10t-4x-2u,\quad u\le25+c .
$$
Indeed a sum over $t$ rows has baseline squared norm $t(20+t)$, with each unordered arm, mark or contact reducing it by 24, 16 or 8. There are $(3t-l)/2$ internal arms. In $u$ only internal contacts are counted twice.


For clarity, $p_v\le l_v$ uses Four108's local proof for $p_v\ge2$, and the four-deleted-pair test for $p_v=1,l_v=0$. Here $E=25\le30$; the mark upper bound does not use the higher energy of either earlier global search. There is no arm triangle by perimeter, no arm pentagon since each coordinate would have an odd number of nonconsecutive agreements (hence one), contradicting 25 agreements in 21 slots, and no arm square. Indeed the two diagonals of a square are sibling pairs at distance ten, so the squared norm of the sum of the four sign rows is zero. Hence each of 32 exterior rows has sum of distances 42 to the square, forcing one contact, too many.

Every degree-four vertex is the centre of an isolated four-arm star by Four108 Section 1, so $j\ge4f$ and $b\ge7f\ge0$. The arm degree sum is $42-b$, even, so $b$ is even and $e\ge0$ bounds it by eight. All arms lie in $W$, whence
$$
 \left\|\sum_W v\right\|^2\le 14\cdot34-12(42-b)=12b-28 .
$$
The profile count below uses only $i+j+k+t+f=14$, $j\ge4f$ and the indicated $b$. File COUNTS lists every degree sequence in $(i,j,k,t,f)$ order, even when impossible by the norm test.

| $b$ | $e$ | degree lists | disposition |
|---:|---:|---:|---|
| 0 | 24 | 1 | negative norm cap |
| 2 | 18 | 2 | negative norm cap |
| 4 | 12 | 4 | energy-twelve proposition, db3aab58f40431f74b306a85ee8a42a3e80b1dd3 |
| 6 | 6 | 7 | below |
| 8 | 0 | 11 | zero-sum theorem, 7f0f774a341576bc33931bc511d77a67b1090d76 |

Both cited results use exactly the four deleted pairs, $K=68,E=25,h=22$ here. For $b=6$ we have $f=0$, $k=6-3i-2j$, $t=8+2i+j$ and $l\le j+2k=12-6i-3j$ with the same parity (lower-to-lower arms consume two incidences each).

| $(i,j,k,t,f)$ | maximum $l$ | disposition |
|---|---:|---|
| $(2,0,0,12,0)$ | 0 | negative $\|S\|^2$ cap |
| $(1,1,1,11,0),(0,3,0,11,0)$ | 3 | negative $\|S\|^2$ cap |
| $(1,0,3,10,0),(0,2,2,10,0)$ | 6 | Cauchy below |
| $(0,1,4,9,0)$ | 9 | one-leaf proposition, 2079ca940095880d70971c1e5c5a6490dc55897d |
| $(0,0,6,8,0)$ | 12 | six-external-arms proposition at db3aab58… and Sections 2–4 below |

Indeed at $t=10$ the cap on $\|S\|^2$ is $12-8c$, so $c\le1$ and $S\cdot a\ge100-24-52=24$. But $(S\cdot a)^2\le6\cdot12$. The one-leaf proposition covers both $l\le7$ and $l=9$. For $t=8$ the cited six-external-arms result gives **only** $l>6$. Thus in this last row all vertices of $W$ have degree two or three, and
$$
 (l,g)=(8,2),(10,1),(12,0),\qquad g=(12-l)/2
$$
where $g$ counts arms between two K-rows.

## 2. The old graph inputs and their scope

We recall the coverage, since transferring an old energy-specific conclusion alone would not be valid. There is no component of only K-rows since $g\le2$ and girth is at least six. Suppress K-chains to a cubic multigraph of eight vertices, with an edge label $m$ equal to the number of its internal K-rows. Then $\sum m=6$ and $\sum(m-1)_+=g$. A loop cannot reach length six. Parallel edges require their labels to sum to at least four and so use at least two units of $g$. Two separate double edges cannot fit. A triple edge would need all six K-rows and leave six cubics without K-rows, impossible: an edge between adjacent cubics has at least ten distinct vertices in its component by expanding two steps on both sides, since degrees are at least two and girth at least six. Without adjacent cubics, a component has at least four cubics (no loops or triples) and at least one K-row per compressed edge, so also has at least ten vertices. Thus the graph on fourteen vertices is connected. Bridges are permitted.

For $g=0,1$ the compressed graph is simple. Four84, 3101c24304c60ec369cbfba553f5e816e3ec5ddc Sections 4.1–4.2, uses cubic.py: discover neighbours successively among already discovered later vertices and a block of new ones, relabelled in discovery order. All identifications are actual relabellings. Decorate $g$ edges with label two and $6-2g$ others with label one, the rest zero. Every simple cycle of length three to five must have expanded length at least six. Calling cases(8,6,g) gives the original 18 and 19 graphs, **before any energy or mark tests**.

For $g=2$ use af00762cddee21a3a46ffb9e8ba3449a57455060 Section 4, core.py, calling graphs(8,6,2) directly without the optional permitted filter. The extra possibility is one double pair: start with it chosen, its two vertices each needing one more incidence. Distribute two excess units as a multiset of edges, giving each used edge one plus its multiplicity; distribute the remaining single labels over other edges. Test the parallel cycle separately, using the shorter copy for the other cycle tests. The eleven graphs here are independent of any saturation claim.

In both cases an actual column, normalized to have bit zero at row zero by complementing the entire column if needed, has agreeing arm edges forming a matching: incident agreement five-sets are disjoint. The verifier directly tries all $2^{13}$ normalized columns. Require 21 columns in total, five agreements per arm and eleven agreements minus an individual slack per nonedge. Nonedge distances are ten, twelve or fourteen since $W$ omits H-endpoints and no distance-twenty pair remains, so slack is in $\{0,2,4\}$. A sibling pair always has slack zero. A separating integer price has nonnegative value on all allowed column and slack generators and negative value on the target; such a system is infeasible. No condition on $a$, specific mark counts, or contact-free vertices occurs in these tests.

## 3. The $l=8$ splice

Use only the first ten rows of prices from af00762c…, copied as prices10.txt. For graphs 0–9 these allow nonnegative slack everywhere except on siblings. The target products in order are
$$
 -2,-22,-4,-1,-22,-2,-42,-2,-2,-4 .
$$
Each minimum generator price over normalized cuts is zero. Do **not** transfer the previous graph-10 specialization: it would require extra saturated and contact-free vertices.

Instead check the exact eighteen-edge list of graph 10 against f41e929d5cb3e79fa289a9973dc5aafcd2e7c6f6 (same row names, undirected). There $Z$ need only have those fourteen arm rows and eleven other H-pairs. Its lower bound of **32 contacts** contradicts 25. In particular it does not require $p_v=l_v$ or a zero contact count on any K-row.

## 4. The $l=10,12$ splice

Use the old Four84 **column** proofs, not its original final contact threshold. For these 37 graphs, dual37.txt comprises zero-based rows 7–43 of that proof's decompressed dual.txt. The slacks are allowed even on siblings. On 35 graphs the target price is negative. On graphs 22 and 35 it vanishes, so every positive-priced generator must have multiplicity zero. The original verify.py uses rational elimination and iterates all free variables with literal column multiplicities in $0,\ldots,21$ and slacks in $\{0,2,4\}$. It tests all pivot variable domains and checks the distances in every reconstruction. The two faces have dimensions one and zero and yield respectively two and one actual $W$ lists. Their column order is immaterial, since a permutation or complementation of columns applies equally to all remaining rows.

The three outputs are compared word-for-word to the appropriate entries of the seven-list rows.txt. This file's SHA-256 is b275cc795418bc6faf9319183f16e3e5df8e7bb9a3ba65e9158114e0b55e803f, as recorded in Four84 STRUCTURE and in 3a954af496f951c4baf427a87509aa84fb370d62 Section 4. The latter tested a **larger** contact ceiling, 28. Its argument uses only the actual $W$ and eleven H-pairs, not $e=0$ or any energy identity:

* Encode an H-pair by its signed triple of common positions, the half-sum $r$ of its two sign rows. A row of $W$ mismatching in $m$ of those positions has distances summing to $18+2m$, so $m=0$ is impossible and $m=2$ costs one contact.
* For two H-pairs the four cross defects $(d-10)/2$ sum to $1-r\cdot r'$. Identical signed triples cannot recur. Even support intersection makes this sum odd and costs at least one contact, since cross distances are ten, twelve or fourteen. For equal supports with exactly two sign differences both endpoints mismatch twice, costing at least two contacts. All charges use disjoint edges when counted once per triple against $W$ and once per unordered pair of triples.
* Choose eleven distinct triples by their first selected member in current increasing cost order. Add that member's costs against later candidates, and re-sort. If the number still needed times the minimum remaining cost exceeds the budget, no continuation fits. The included Python replay matches the original TRIPLES.txt counts exactly.

| $l$ | graph | actual $W$ lists | $E_W$ | available here $25-E_W$ | tested $28-E_W$ | signed triples per list | nodes per list | hits |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 12 | 22 | 2 | 4 | 21 | 24 | 983 | 538 | 0 |
| 10 | 35 | 1 | 3 | 22 | 25 | 943 | 372 | 0 |

Thus every permitted actual assignment would be counted by the older, looser budget, not conversely. None fits. This finishes the specified $h=22$ case.

## Provenance

The scripts cubic.py and verify.py and the source for dual37.txt are from the fixed Four84 ZIP (SHA-256 d45167456ee37fb336ea397dd0e98076ddd85ea6e75d7af0876bd9e845624af3, decompressed dual.txt SHA-256 7a96c369f78c5dbbeb56af51f87b68985522a5df5e13b5e101f0354ccdd51ab8). The same cubic.py is used in af00762c…, from which core.py and prices10.txt come (full prices SHA-256 fa787dd2346ca0f1d2c99f9a48395a08d89aecc778c4a23e296a6f1bcdb58867). Files rows.txt and TRIPLES.txt are from 3a954af4…. No numerical solver, old aggregate search output, or external working files are used for this replay.

Reproduction archive: `binary-a21-k68-25-contacts-not-22-ends-20261213.zip`, SHA-256 `9af3802bfbc209ae28526a515cc094e78caad196cb999e99e6b9f745f8cc1248`.

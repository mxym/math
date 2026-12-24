# No two distinct physical Fano lines are orthogonal

Zhang, Yongxian

**Claim and scope.** In an SRG(99,14,1,2), one determinant-49 extension of the native field lattice contains at most one eligible Fano line. The two opposite vectors of one line count once. There is no hypothesis about Seidel rank, colored support, number of Hoffman cocliques, or cubic component count. The proof excludes the **two-line** case; it does not exclude a single line, no line, or the graph. The statements below contact only actual vertices of the hypothetical graph.

### The fixed signed core

Assume two such lines. Write their signed shores as four seven-sets; there is one sign corner $x=2i+j$ in each intersection, $i,j\in\{0,1\}$. These four corners and the four exclusive groups $P_1,N_1,P_2,N_2$ of five sites each constitute a 24-point set $C$. We use the [two-Fano site counts](https://github.com/mxym/math/commit/aa45aee59cbaf0e8d6159137510a91d78341b64e) and the [unconditional 24-site core determination](https://github.com/mxym/math/commit/647f6b20f2fc31ff2b67733dde8717c26a86f7f2). For clarity the checker recreates the complement-of-incidence adjacency $p\cdot n=1$ inside each signed pair. The unnamed cross-exclusive edges consist of four matchings of size two. Among the 16 named choices only mask 15 satisfies $|N_C(u)\cap N_C(v)|\le2-A_{uv}$ for all old $u\ne v$.

The remaining 75 sites have their following **exact** kinds (we name a blank shore by the signed Fano it *sees*, not the Fano it misses):
* $B_1,B_2$ of size 15 each, both independent. A site in $B_i$ sees exactly one exclusive in each of the two sign groups of Fano $i$, no other signed sites, three sites on the other blank shore and nine of the 45 remote sites.
* Each remote site sees one vertex of each of the four original sign shores (count common corners only once), three sites in each $B_i$, and $8-|M|$ other remote sites if $M=N(v)\cap C$. Exactly two remotes see two corners, with traces $(0,3),(1,2)$; six per corner see just that corner and one exclusive in each opposite sign group; the other **19** see no corner and have four exclusive contacts, one in each group. These facts follow from the [blank-shore and remote geometry](https://github.com/mxym/math/commit/af14dd40d9c10e8eccccbd094fb7e452bb317cab).

### Every graph yields one of 105,711 representative ledgers

Set $b_{uv}=2-A_{uv}-|N_C(u)\cap N_C(v)|$ for distinct core sites. At a corner $x$, three of the five exclusives on each opposite signed shore are adjacent to $x$. By the [six single-neighbor saturation lemma](https://github.com/mxym/math/commit/b0f7c190a4dfd24f8d3f1cc3a9e84ad7de2eeaf8), every single-corner remote at $x$ sees exactly one of these six adjacent sites, and its other exclusive neighbor is nonadjacent to $x$. Each of the three adjacent sites of either shore must occur exactly once; the two nonadjacent sites of the other shore occur with multiplicities given by $b_{xv}$, one and two. Try every matching of the three with this multiset, in both directions. For any proposed trace $M$, require $b_{uv}>0$ on pairs in $M$, and $|N_C(u)\cap M|+\mathbf1_{u\in M}\le2$ on all $u$. Exactly four possible lists of six survive per corner. Across four corners this gives $4^4=256$. Relabelings of the actually fixed 24-core reduce them to 43 orbit representatives. This only identifies names; a graph need not have a nonidentity automorphism.

A no-corner trace selects one of five sites from each exclusive group. The same individual bounds leave 298 of the $5^4$ possibilities. Two selected distinct remotes cannot share three signed neighbors, and in particular no trace can repeat. For a pair $u,v$ of exclusive sites in **different** Fanos, exactly $b_{uv}$ remote sites contain both, as no blank can. Subtract the fixed single-corner traces, whose residual demand sums to $19\cdot4=76$ across those 100 pairs. For the 50 opposite-sign pairs inside one Fano, impose only the upper bounds $b_{uv}$. Choose 19 distinct compatible traces with these exact marginal demands and upper bounds. The residual on each same-Fano pair $(p,n)$ is precisely the number of $B_i$ vertices with trace $(p,n)$; the single-corner and double-corner remotes never use such a pair. Thus **all 75 vertex traces** are determined by this ledger, up to relabeling indistinguishable blank sites. Multiple blank sites in one pair are retained as *distinct vertices*, not identified.

For coverage the enumeration picks one positive cross-pair deficit with $d=1$ or 2 and tries each $d$-subset of its still available traces. Every solution uniquely takes precisely such a subset. Zero capacity and forbidden overlaps discard only impossible traces; at size 19 all initial 76 cross incidences have been used. The unrestricted count is 105,711 summed over the 43 representatives, 421,662 when inflated by their configuration orbit sizes. These are named necessary ledgers, **not counts of isomorphism classes or of graphs**. No triangle-count veto is needed, and no restriction is imposed on the cubic component count.

### Preserving every possible real completion

Fix a ledger, and let $L\subseteq U$ denote symmetric edge bounds (certain versus still possible). Initially all edges touching $C$ are fixed by the ledger; same-blank-shore edges are forbidden. For every distinct $i,j$, seek
$$|N(i)\cap N(j)|+A_{ij}=2.$$
The corresponding expression on $L$ cannot exceed two, and the one on $U$ cannot be below two. If the first is two, each further common incidence or missing-but-possible $ij$ is forbidden; if the second is two, every still possible summand is forced. The checker's saturation rules either fix just such summands, or only those with one of their two edges already certain. Degree 14 and the three outside-kind quotas stated above are propagated in the same manner. Inability to converge after a bounded number of rounds never counts as a contradiction.

There is an additional exact per-row condition. For every exterior vertex $i$, put $M_i=N(i)\cap C$; the as-yet-selected exterior neighbors $Y_i$ must satisfy the 24 integer equations
$$\sum_{j\in Y_i}\mathbf1_{x\in M_j}=2-\mathbf1_{x\in M_i}-|N_C(x)\cap M_i|\qquad(x\in C),$$
and the exact three type counts on $B_1,B_2,R$. Additionally any two distinct $j,k\in Y_i$ already have $i$ as a common neighbor. If their already certain common neighbors *apart from $i$*, plus their certain adjacency, total at least two, they cannot both be selected. In the implementation the static collision mask may include $i$ only for a pair both already fixed to $i$; this mask is only applied to pairs at least one of which is not already fixed. Thus no such fixed pair is incorrectly rejected. An exterior adjacency is directly impossible when its two endpoints have two known core common neighbors.

The row search removes fixed contributions and branches on a required column, trying all subsets of eligible sites of the exact remaining size. All three type counts are included, so at zero residual a complete candidate neighbor row has been constructed. An empty exhaustive family is a contradiction. For small **fully exhausted** families only, all candidate intersections are forced edges and sites outside the family union are forbidden. The resulting restrictions are applied symmetrically. Stopping row enumeration at the cap discards **no edges** from that row. If stronger search were needed, branching over the actual exhaustive row family is likewise safe; an open ledger aborts the verifier and cannot produce a PASS. The test is solely on necessary integer constraints of (99,14,1,2).

**Reproduction.** Run `python -IBu verify.py` (standard library). For parallel cold replay use the half-open index ranges `0 34`, `34 41`, `41 42`, `42 43`. Per orbit the output gives the four local table indices, orbit size, number of incoming ledgers and unclosed cases. The heaviest orbit contains 44,002 ledgers. The program does not use floating point, linear programming, or a graph-automorphism package.

### From eligible roots to all physical Fano fields

Indeed no two distinct **physical** integral Fano lines can be perpendicular, at any Seidel rank. Let $f$ be an integral norm-14 negative-four eigenvector and set
$$b_f=\frac17\sum_i f_i u_i.$$
The [marked lattice construction](../../maximal-marked-lattice/README.md) has station Gram $3I-A+J/9$. As $Af=-4f$ and $\sum f_i=0$, this gives $(b_f,u_j)=f_j$ and $(b_f,b_g)=f\cdot g/7$. The integral evaluations on the generators $u_i-u_j$ and $3u_0$ put $b_f$ in $L^*$, and its norm squared is 2. Thus $[b_f]\in L^*/L$ has zero discriminant quadratic form, including when the class itself is zero. If $f\perp g$, also $(b_f,b_g)=0$, and their two classes span a totally isotropic subspace. Extend it by Witt decomposition to a maximal totally isotropic $H$. Its inverse image $U\subset L^*$ is exactly an even determinant-49 extension as in the cited construction, containing **both** roots $b_f,b_g$. Their evaluation vectors recover $f,g$, so the two lines are distinct in $U$, contradicting the theorem. The [old physical Fano contact list](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) consequently reduces to absolute products **1, 2, 4** for distinct lines.

At rank 42 the discriminant space is already an anisotropic plane, so every $[b_f]$ is zero and all these roots are in the one native lattice. There is thus at most **one** unoriented Fano line in the entire graph and at most **two** oriented norm-14 fields at rank 42. In any fixed extension there is at most one compatible pair of 22-cocliques meeting in fifteen sites: the difference is a Fano field, and its two signed seven-shores determine their shared fifteen-set as the full set of sites anticomplete to both. At rank 42 this bound applies to all 22-cocliques, by the same anisotropy, not only a selected compatible family. These consequences do not exclude any whole rank.

### Exhaustive output

All 43 representative runs ended in zero. Of the 105,711 ledgers, 98,224 fail a raw exterior row; 3,077 fail the first ordinary degree/common-neighbor propagation; 1,546 have an empty row after that propagation; 2,016 have mutually incompatible row requirements on the first domain pass. Another 838 fail ordinary propagation and seven fail row consistency after one domain pass. The final three fail ordinary propagation after two domain passes. No bounded-search hold, second solver, or branching over whole neighbor rows was needed.

| orbit | four choices | multiplicity | ledgers | left |
|---:|:---:|---:|---:|---:|
| 0 | `0000` | 1 | 0 | 0 |
| 1 | `0001` | 8 | 0 | 0 |
| 2 | `0003` | 4 | 8 | 0 |
| 3 | `0011` | 4 | 0 | 0 |
| 4 | `0012` | 8 | 8 | 0 |
| 5 | `0013` | 8 | 17 | 0 |
| 6 | `0022` | 4 | 4 | 0 |
| 7 | `0023` | 8 | 98 | 0 |
| 8 | `0033` | 4 | 272 | 0 |
| 9 | `0110` | 4 | 26 | 0 |
| 10 | `0111` | 8 | 11 | 0 |
| 11 | `0112` | 8 | 96 | 0 |
| 12 | `0113` | 8 | 182 | 0 |
| 13 | `0120` | 4 | 0 | 0 |
| 14 | `0121` | 8 | 34 | 0 |
| 15 | `0123` | 4 | 524 | 0 |
| 16 | `0130` | 8 | 89 | 0 |
| 17 | `0131` | 8 | 105 | 0 |
| 18 | `0132` | 8 | 865 | 0 |
| 19 | `0133` | 8 | 1871 | 0 |
| 20 | `0211` | 8 | 20 | 0 |
| 21 | `0213` | 4 | 46 | 0 |
| 22 | `0231` | 8 | 289 | 0 |
| 23 | `0232` | 8 | 172 | 0 |
| 24 | `0233` | 8 | 661 | 0 |
| 25 | `0330` | 2 | 1030 | 0 |
| 26 | `0331` | 8 | 2290 | 0 |
| 27 | `0333` | 4 | 5622 | 0 |
| 28 | `1111` | 2 | 66 | 0 |
| 29 | `1112` | 8 | 127 | 0 |
| 30 | `1113` | 8 | 462 | 0 |
| 31 | `1122` | 4 | 132 | 0 |
| 32 | `1123` | 8 | 1679 | 0 |
| 33 | `1133` | 4 | 5482 | 0 |
| 34 | `1213` | 8 | 496 | 0 |
| 35 | `1221` | 2 | 1206 | 0 |
| 36 | `1223` | 8 | 2493 | 0 |
| 37 | `1233` | 8 | 5953 | 0 |
| 38 | `1313` | 4 | 1547 | 0 |
| 39 | `1331` | 4 | 6870 | 0 |
| 40 | `1332` | 4 | 5017 | 0 |
| 41 | `1333` | 8 | 15839 | 0 |
| 42 | `3333` | 1 | 44002 | 0 |

Totals: configuration multiplicities 256; representative ledgers 105,711; multiplicity-weighted named ledgers 421,662; open 0.


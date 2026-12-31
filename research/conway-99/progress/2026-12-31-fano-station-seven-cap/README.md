# At most seven Fano supports through a station; at most 47 Fano axes

Zhang, Yongxian

Let a graph with parameters (99,14,1,2) have station rank 38 over F7. A station belongs to at most seven distinct genuine, unoriented Fano supports. There are at most 47 genuine Fano axes in the graph. There is no assumption on any other family. These are necessary bounds, not a rank-38 exclusion.

### Generate the whole rooted domain

Suppose eight distinct Fanos contain p; choose exactly eight and orient each positively there. No assumption is made about unselected Fanos. The fourteen terminals at p form seven mate edges. The other 84 stations are bijective with nonmate pairs of terminals, by the common-neighbor rule (the second common neighbor is the remote station). For field i its four negative terminals S_i belong to different mate pairs; its six other positives P_i are the six pairs contained in S_i. The remaining three negative roots N_i match the six terminals in the three untouched mate pairs, avoiding mates. Indeed each terminal in an untouched pair already sees positive p, must see one negative, and sees none at p or its mate. Each private negative is remote and sees two terminals. No such negative may be shared or positive for another selected label, since the only common roots are the aligned p, optionally one negative tip or a whole alternating square. See the [rooted four-pencil argument](https://github.com/mxym/math/commit/6786eef540ad554175ca063d707bd6d9d9ea8020); no ten-field or four-pencil size restriction is used here.

Pair i,j has product 1,2,4 for x=|S_i∩S_j| equal to 0,1,2, respectively. Three fields cannot have two common tips by the [two-per-square theorem](https://github.com/mxym/math/commit/e395b2c3). Through one common terminal their three pairs cannot all have product two, by the rooted triangle obstruction of the four-pencil argument. When x=1 there is at least one mate across the exclusive triples. Otherwise each of j's three exclusive tips requires a private negative of i (the tip is bright by p and sees no negative terminal of i). A private negative cannot serve two such tips, since that remote site would be positive for j. This would require all three although one negative of i is blind to j. See the [endpoint table](../2026-12-30-fano-anypair-native/).

Let n be the maximum number of selected labels on any terminal. Since there are 32 incidences, n≥3, and the [seven-on-an-edge exclusion](https://github.com/mxym/math/commit/1deff83b6d9bf47c66f531dc9593a9287ff5db1f) gives n≤6. Fix one maximum terminal, numbered 13, with mate 12. Construct its n-label pencil from all triangle-free graphs on n labels: an edge means product two; a nonedge means four, assigning one dedicated second terminal to its two labels. These second terminals are distinct by the square cap. Thus every terminal besides 13 and 12 has a column of size zero, one or two in this pencil. Fill the remaining positions with the required singletons (four tips per field), then empty columns (twelve positions). Try every matching of these twelve columns, with disjoint labels at opposite ends and with the exclusive-triple mate test. Equivalent paired multisets under pencil-label permutations can be deduplicated: their keys are the actual unordered pairs of incidence columns, sorted under an actual permutation. This is relabeling of an enumerated description, not a graph-automorphism assumption. The graph generator adds every possible legal neighborhood at each size, canonicalizing by actual vertex permutations. It gives respectively 27,187,492,353 rooted paired pencils for n=3,4,5,6.

Complete by choosing every increasing list of the other 8−n four-sets not using terminal 13, of distinct mate groups, subject to the same pair/triple restrictions and the terminal occupancy upper bound n. The Gram of the signed fields has diagonal 14, off-diagonal 1,2,4. At rank 38 every partial Gram embeds over F7 in the [six-dimensional square-determinant residue space](../2026-12-21-rank38-016-root-budget/): discard rank >6 and nonsquare determinant at rank 6. All lower ranks are kept. Congruence elimination uses a simultaneous row and column addition if only an off-diagonal pivot is available; all nonzero pivots are multiplied for the determinant class. Memoization is keyed by the complete sequence of off-diagonal products (base four in the intersection sizes with a leading one; at most 57 bits). Next precompute the eight possible N_i: choose the endpoint of the first and second missed mate pairs for their mutual edge, then the endpoint of the third pair connected to the remaining first endpoint. The last edge is forced. Require options disjoint from all selected P's and an actual choice with disjoint private negatives at size eight. At the key-reduction step the sorted seven pairs of eight-bit incidence columns again fully encode the family up to relabeling. From each such key try *all* legal choices of the three negative stations for every field. No equivalence between the resulting signed charts is required.

### Physical adjacency and blind sets

For each field the shores are independent; each root sees four opposite roots; two same-shore roots have their two common neighbors in the opposite shore. A nonroot is either blind (no support neighbors) or bright (one on each shore). These are the [Fano endpoint identities](../2026-12-29-hoffman-fano-pair/). A remote positive e in P_i already sees the two negative terminals of e and therefore two of the three private negatives. At each of the four tips, the three P_i labels incident to that tip must omit distinct private negatives: otherwise two of them have the same two private negatives plus the tip as common neighbors. Thus each omitted-negative color is one perfect matching of the six edges of the complete graph on those four tips, meaning a pair of disjoint edges. The three colors permute the three opposite-edge pairs. The checker tries all six permutations for each field. On a remote private negative all four opposite neighbors are remote positives.

Write A_uv for an unknown adjacency on the 84 remote sites; label a site by the set u of its two terminals. Exact equations used include
~~~
Σ_{v:t∈v} A_uv = 2−[t∈u]−[mate(t)∈u],
Σ_v A_uv A_wv + A_uw = 2−|u∩w|             (u≠w).
~~~
The first removes the known mate from the (u,t) codegree. The second removes shared terminals from the (u,w) codegree. Remote degree is twelve. For a remote nonroot, having exactly one terminal in S_i forces bright, one remote positive neighbor and zero private negative neighbors. With no such terminal, the two remote-shore neighbor counts are both zero or both one. These equalities also forbid a private negative edge to a site with exactly one of its field's terminals.

Let W_i be the fifteen blind points, all remote since every nonroot terminal sees p. With s_i the support indicator,
~~~
A 1_{W_i} = 3(1−s_i−1_{W_i}).
~~~
In terminal coordinates W_i is a cubic simple graph on the ten terminals outside S_i, using no mate pairs or private negatives of i. In order (W_i∩P_j,W_i∩N_j,W_i∩W_j), the cardinalities are (3,0,3) for x=0; (1,1,2) for x=1; (e,e,5e), e=0 or 1, for x=2, with common type in both directions. The [full table](../2026-12-30-fano-anypair-native/) fixes the order in the first case because both labels are positive at the shared p; none of the terminal roots is blind.

The finite check maintains required/possible neighbors and blind memberships. In a sum of unknown binary indicators with prescribed cardinality, reject if the lower bound exceeds it or the upper bound falls short. Equality forces the appropriate remaining indicators. The same rule applies to codegrees: when the lower bound is reached a still-optional neighbor of one site cannot be a neighbor already required at the other; when the upper bound is reached all possible common neighbors are required at both. Impose symmetric undirected updates. A template is removed only upon conflict with a required or impossible edge; common literals of remaining templates are forced. Branching on one template explores every remaining option unless the chart is retained on a cutoff. The second check, at fixed templates, enumerates a row by the remaining fourteen terminal sums, also imposing the signed-field row counts and the second equation against all other required/possible rows. At a completed row, the intersection/union of legal choices gives required/possible edges; if its budget is used, make no inference from this row. Continuing propagation for only finitely many rounds also relaxes, not tightens, the test.

The third check further propagates the blind-neighbor identity and then enumerates potential W_i by filling degrees on the ten terminals, enforcing the exact cross-shore counts above. Choose sets simultaneously with their required intersection counts. If an individual enumeration is incomplete it is *omitted*, not regarded as empty. An exhausted joint budget retains the chart. The final filter is a further template/row pass with the blind-neighbor equation. Thus no resource limit is evidence of exclusion. All tests are exact integer operations. The filters use necessary conditions, not an assumption that a surviving diagram is a graph.

### From a local cap to the global bound

Let t count Fano supports through each point and w count blind sets. Each Fano has 14 roots and 15 blind points; At=2F·1+2t−2w. The local cap gives F≤floor(693/14)=49. Write δ=7·1−t, so δ has entries in [0,7], sum Δ=693−14F, and Aδ is even. Any nonempty set where δ is odd has size at least eight: all fourteen neighbors of any member must touch a second member, each such member accounting for at most two neighbors. Since Δ is odd, it actually has at least nine points. This excludes F=49 (Δ=7).

Suppose F=48, Δ=21. Even after retaining just nine odd entries of minimum one, the extra twelve units give D=Σδ²≤2·7²+7=105 by convexity (for a maximizing allocation it is advantageous to fill the initially positive entries first). Set E=δᵀAδ/2≥0. Since w=6·1−δ+Aδ/2, direct multiplication gives tᵀw=4914+D−E and tᵀt=4557+D. Let a,b,c,d count the unordered pairs with absolute products 1,2,4,4, the last two types distinguished by blind overlap 0,5; h=c+d. These exhaust all pairs by [all-rank nonorthogonality](../2026-12-24-no-orthogonal-fano/). Their support overlaps are 1,2,4,4; the number of blind points of one on the other's entire support is 3,2,0,2. Thus
~~~
tᵀw = 6a+4b+4d = 4512+2a−4h+4d,
tᵀt = 672+2a+4b+8h = 5184−2a+4h.
~~~
Adding gives 4d=2D−E−225, impossible. Hence F≤47.

### Replay

Run `python3 -IBu replay.py` in this directory with Python 3.10+ and a C++17 compiler supporting 128-bit unsigned integers and the GNU standard library headers. It builds in a temporary directory, regenerates all pencils and extensions, decodes the keys and instantiates every physical signed chart. Individual domains may instead be run as `python3 -IBu replay.py 3` (or 4,5,6). Splitting across domains changes neither the inputs nor the acceptance rule.

Complete counts (the last row is a sum over the disjoint maximum-occupancy domains):

|n|pencils|raw paired completions|paired keys|signed charts|after template pass|after row pass|after blind pass|
|--:|--:|--:|--:|--:|--:|--:|--:|
|3|27|73,479|3,443|23,238|44|2|0|
|4|187|323,522|86,902|872,582|3,218|163|0|
|5|492|39,365|30,280|322,184|682|0|0|
|6|353|1,703|1,223|12,080|4|0|0|
|total|1,059|438,069|121,848|1,230,084|3,948|165|0|

No chart reaches the optional final strengthening pass.

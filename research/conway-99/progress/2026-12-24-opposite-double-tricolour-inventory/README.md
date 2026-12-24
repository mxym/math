# Opposite nonadjacent doubles on 028, 030 and 032: a shared, root-marked tricolour inventory

Zhang, Yongxian

All statements are rank-free. Let F,D,N count the **unoriented** genuine signed-unit neutral fields of costs 14,16,18, respectively. There are precisely **21F,32D,45N** unoriented fields of costs 28,30,32, respectively, containing nonadjacent opposite doubles. The three shelves have different costs, but a decomposition on them must not be treated as three independently available witnessing triples.

For nonadjacent roots p,t let d=d_t−d_p, with d_v=3e_v−Ae_v. It has norm 42 and h·d=7(h_t−h_p) on every neutral field. For a short signed f oriented to have f_p=−1, f_t=1, the map f↦d−f has cost 14+|f|² and opposite doubles at p,t only. Indeed d is +1 in the exclusive p-neighborhood, −1 in the exclusive t-neighborhood, zero on both common neighbors and all remote sites. The two shores of f are independent (each support point sees four on the opposite shore), excluding another double. Conversely orient any such output h by h_p=−2,h_t=2. Its inverse d−h has cost |h|²−14, hence is a genuine signed-unit short field by the actual short-shell classification. The forward description shows that no extra double can occur, so the unoriented root pair is intrinsic. Simultaneously changing all signs exchanges p,t and does not give another inverse. A field with sign shore size n=7,8,9 has n(n−4) opposite nonedges. This proves the counts, with no implicit ordered-root factor.

A split d−f=g+h into two small fields is equivalent to an actual unordered triple of distinct signed short fields summing to d, all −1 at p and +1 at t. No two summands may coincide up to sign: the exclusive near sites of each root split into three disjoint four-sets; equality up to sign is impossible there or at p. For each triple and each constituent field f there is **one** rooted decomposition on its cost-(14+|f|²) shelf. The inverse is recovered from either rooted decomposition. In particular a triple with repeated *cost* contributes once for each constituent of that cost, not once per permutation. A nonedge can lie in opposite shores of at most one Fano line by the [actual Fano nonedge theorem](https://github.com/mxym/math/commit/070deb2f082a755dd3ac874e8966baa045cccfd6). Thus every triple with at least two Fano constituents is impossible.

**No (014,016,018) triple is possible either.** In particular none of the 45N marked 032s accepts a 014+016 decomposition (or 014+014); none of the 32D marked 030s accepts a 014+018 decomposition; none of the 21F marked 028s accepts a 016+018 decomposition. Consequently, if S_s^{a,b} counts decompositions from the indicated distinct unordered cost types using signs up to simultaneous reversal, then
$S_{32}^{14,14}+S_{32}^{14,16}\le L_{32}-45N.$
Here these Fano-containing splits admit no other competitor from these two classes, by the [joint high-shelf uniqueness table](https://github.com/mxym/math/commit/a7d3eb1f179a7f067168a126315fab877831d3c7). This is **not** a deduction that all 45N are unusable by all pairs.

### True station counts and the exact certificate
Let the sorted costs be s_0,s_1,s_2. Outside p,t and their neighborhoods a station is either all zero, or has precisely one positive colour i and one negative colour j; write m_ij for this count. Each field i has s_i−10 remote sites, half of each sign. Thus K_ij=m_ij+m_ji=(s_i+s_j−s_k−10)/2, and the three cyclic differences m_01−m_10=m_12−m_21=m_20−m_02 agree. Put k=m_01; global sign reversal lets us assume 0≤k≤floor(K_01/2).

Partition the graph into 16 classes: p,t; three positive exclusive p-neighbor classes and three negative exclusive t-neighbor classes of size four; the two common neighbors (both all-zero); six remote directed classes; and the remaining zero class. Common roots' neighbors cannot be adjacent to one another: otherwise they would share both p and t despite adjacency. The script enumerates every possible vector a of numbers of neighbors in these classes for each station class i, allowing unused possibilities. For stations other than the roots: their incidences at p,t are fixed by class; their total neighbors in each of N(p),N(t) is 1 or 2 according as adjacent or not. Their degree is 14. On a nonzero color, no neighbor has the same sign, and four have opposite sign. On a zero color, both sign counts agree and are at most 1,2,3 respectively for 014,016,018 (two Fano same-shore points already have two common neighbors within the Fano support; for the other two shores any h selected rows of the opposite 4-regular incidence graph have at most one common internal neighbor per pair, so h=3 at size 8 or h=4 at size 9 would give at least 4h−n common-neighbor incidences, exceeding h(h−1)/2). The two roots get their actual prescribed class row. We use only necessity. For each station word take one nonnegative variable for its multiplicity. The rows state class populations, edge symmetry, and for all j≥l:
$\sum_v a_j(v)(a_l(v)-[j=l])+\sum_{v\in j}a_l(v)=2n_j(n_l-[j=l]).$
This is precisely the off-diagonal common-neighbor rule 2−A on the indicated ordered station pairs. Every stored integer row price is ≥0 on every eligible word but has negative weighted right side. Run `python3 -I verify.py` (standard library only, no numerical solver).

| sorted costs | k excluded up to reversal | only k remaining (not a construction) |
|---|---:|---:|
|14,16,16|0|1|
|14,16,18|0|none|
|14,18,18|0|1|
|16,16,16|0|1|
|16,16,18|0|1|
|16,18,18|0|1|
|18,18,18|0,1|2|

The 018-only case can therefore use only six remote color cells of size **two each**. The eight exact column counts are 100,195,187,107,337,279,213,975; their right sides are −98866,−95234,−97970,−98941,−98629,−97444,−98941,−98090. The remaining balanced triple geometries and existence of a Conway graph are open.
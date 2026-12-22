# No four Hoffman cocliques pairwise intersect in eleven vertices

Zhang, Yongxian

**Theorem.** In any strongly regular graph with parameters (99,14,1,2), three distinct 22-cocliques which pairwise intersect in eleven vertices have exactly seven vertices in common. No four distinct 22-cocliques pairwise intersect in eleven vertices. There are no rank, field, marking or automorphism hypotheses.

### The exact exchange picture

Every vertex off a 22-coclique sees precisely four members (Hoffman equality for the least eigenvalue −4). Fix two such cocliques C,D with eleven common vertices, and call their differences A and B. Each difference has eleven points and the cross graph is 4-regular. On the remaining 77 vertices the two difference degrees are equal: this follows from the difference of the Hoffman equations. If the common degree is h, its sum is 110 and its second binomial moment is 44: of the 2 binom(11,2)=110 common neighbors of unordered A-pairs, the eleven vertices in B use 11 binom(4,2)=66 slots. In particular
$
n_0=77-110+44-\sum_{h\ge3}\binom{h-1}{2}n_h.
$
The eleven common vertices already have degree zero. They are all the blind vertices, and all other exterior degrees are 1 or 2.

Consider the 77 four-element C-neighborhood blocks indexed by vertices outside C (indices, not just point sets, are counted). Against the half A, they have size 4 exactly at the eleven vertices in B; all others have size 1 or 2. If E is another coclique meeting C in eleven, set a=|(C−D)∩(C−E)|=|C∩D∩E|; the equality is complementation in C. Write s=|D∩E|. Among the eleven B-blocks, exactly s−a are contained in C−E: their indexing vertices are precisely (D∩E)−C. The sum of their intersection sizes with C−E is 4a, since all eleven B-blocks lie in C−D and the cross graph is 4-regular. Therefore the counts of sizes 1 and 2 are
$
n_1=22+2s-6a,\qquad n_2=7a-11-3s .
$
For s=11, nonnegativity forces a=7.

### Four-block obstruction: five short exact certificates

Suppose four cocliques are pairwise eleven. If t is their total intersection, each triple cuts the same eleven-element pair in two seven-subsets, whence 3≤t≤7. By inclusion–exclusion the size of **each** exact membership mask of weight 0,1,2,3,4 is respectively
$
49+t,quad10-t,quad t-3,quad7-t,quad t .
$
For a root with mask m let p_i count neighbors of mask i. Enumerate nonnegative integer p_i with sum 14, bounded by the sizes of the classes excluding the root itself, and zero when i,m share a bit. For each missing mark, its sum is 4. Moreover, for any *two* missing marks the sum over neighbors bearing both bits is either 2 or 3: the common degree into either difference of the two 22-cocliques is 1 or 2 by the preceding lemma, and the degree into the entire coclique is 4. These conditions are necessary, and no adjacency realization of a profile is assumed.

For each (m,p) column take an unknown nonnegative multiplicity. The root-count rows have totals N_m. The edge-balance rows equate the two directions for each pair of distinct disjoint masks. For distinct masks i,j, sum p_i p_j over all roots and add the number of i--j edges to get 2N_iN_j (μ=2, λ=1); read edges only from the smaller numbered mask. For equal masks i=j, sum binom(p_i,2) and add the internal edge count, to obtain N_i(N_i−1). Here the internal edge count is half the total internal degree. The verifier uses twice all rows. A multiplier specified by mask weights and intersection weight is merely shorthand for the corresponding sum of the explicitly counted rows; it does not assume automorphisms of the graph.

Run `python3 verify.py` (standard library; no inputs). In t=3,4,5,6,7 order there are 29,225,249,203,60 columns. On every column the signed row sum is a nonnegative integer, but on the right side it is respectively −19,998,120; −19,997,592; −19,995,832; −19,998,824; −19,996,572. This contradicts the proposed multiplicities in every case.

### An actual 337-to-569 application (terminal slice only)

Assume the rank-38 terminal six-type face, global G014=0. Fix a signed field w=b−1_C, where C is a 22-coclique and b a genuine positive-charge 337 with b(C)=−5. Its k negative-double sites form an independent set X present in every inverse C; k=5+p where p is the number (0,1,2) of old positive b-sites in C. Each C recovers b uniquely. Distinct C,D meet in at most eleven by [the coclique exchange gap](../2026-12-21-337-fano-switch-fibres.md) (7 or ≥11 swapped sites, seven prohibited by G014=0). Intersections nine and ten would yield an actual forbidden unit 026 or 024 by subtraction of their indicators. Thus any two inverses meet in at most eight unless they meet in eleven. Moreover any set of inverses belonging to one totally singular original residual subspace has size at most two: orthogonal isotropic C,D have intersection 1 mod 7, so here all intersections would be eight, but three such cocliques have triple intersection only 3 or 4 by the all-rank pairwise-eight theorem (commit 55c2219), whereas X has at least five points.

Globally an X-avoiding-neighbors count allows at most 8,5,3 preimages respectively for k=5,6,7. In fact the pool outside X available to any C−X has size v≤99−k−14k+2 binom(k,2)=99−16k+k² by the common-neighbor bound and union bound. For m inverses put l=22−k, and let e count intersection-eleven pairs. Their graph is K4-free by the theorem, hence e≤floor(m²/3) by Turán. If a_z counts the C−X containing z, the second moment gives
$
(lm)^2/v\ \le\ \sum_z a_z^2\ \le\ lm+2(8-k)\binom{m}{2}+6e .
$
For k=5 (v≤44) this fails already at m=9; k=6 (v≤39) it fails at m=6; k=7 (v≤36) it fails at m=5. Larger m are excluded by taking a subset. For k=7, a central inverse meeting two others in eleven gives a≥7; the formula for n_1 above forces the intersection of the other two to be ≥10, hence eleven. Thus its intersection-eleven graph is a union of cliques of size ≤3, and at m=4 one has e≤3, contrary to the same second moment. This yields the claimed 8,5,3. In particular, all the actual favorable b(C)=−5 incidences of the quasi-40 bound require at least ceil(3411 G222/8) distinct positive-charge 569 fields if every 22-coclique is non-original-native; their 5–7 doubles are independent. For example, if the actual count G222 is at least 88, the demand is at least 37,521 distinct 569 fields. This is an inventory demand, not a graph exclusion.


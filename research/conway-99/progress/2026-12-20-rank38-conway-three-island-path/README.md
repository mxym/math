# The degree-two double-site branch in a uniform three-island configuration

Research: Zhang, Yongxian.

This package tests the possibility of an induced path of length two among the seven double sites of the **three uniform seven-island** configuration. Inputs and the two-edge bound are as in the [predecessor uniform-island results](../2026-12-20-conway-three-island-e3-closed/README.md); nothing here forces these islands to occur. The Gram matrix tested is M=3I−A+4J over F7, not a differently shifted adjacency matrix. A partial graph that exceeds rank 38 cannot extend at rank 38, even though it need not violate the real local graph axioms. The unconditional exclusion of three D edges is separate.

## Reduction of all labelled path rows

The prescribed island 0..6 has edge set 01,02,03,04,12,34,56,15,35,26,46. The three highs (site 0) are a triangle and no other between-island edges occur. The 60 singles each see one site in each island; the seven doubles each see two and the eleven zeros none. The seven double contacts in each island run through H=(14,15,23,26,35,46,56); use lexicographically indexed permutations p,q for the last two islands. The predecessor uniform28.cpp generates all 2,704 normalized two-edge rows. Exactly 15 are paths rather than matchings. Here one needs no preceding computational filters except the raw 28-site generator.

Write a_i=degree_D(i), b_s=degree_D(s), c_z=degree_D(z). From the known two uniform-island moments for a two-edge path,
    
    sum_S binom(b_s,2) + sum_Z (c_z−1)(c_z−2)/2 = 2 .

In particular every single sees at most two doubles. A double d has a=a_d, 2+a neighbors in Z and 6−2a in S. The number of its single neighbors in wing W_i (the open neighborhood of high i outside the high triangle) equals its number of low (5/6) contacts on island i, by the two common neighbors with high i. Also a≤h, where h is the number of its island contact pairs that are actual edges. Indeed adjacent doubles have disjoint contact pairs: on an island together with both doubles there are 9 sites/16 edges, so a shared contact would have degree five, forbidden by the earlier nine-site bound. In N(d) the 6−2h not-yet-matched island sites must be matched to distinct single neighbors, since they cannot match an adjacent double, zero or another island site. This excludes 4 raw path rows.

A further 3 rows have p=94,q=125. In each the residual common-neighbor deficit between isolated D label 0 and labels 3,4,6 is two apiece, and pairs among 3,4,6 have zero residual. Therefore these six witnesses outside the old 28 sites are distinct. Of the six at most two are Z (the Z degree of label 0). The remaining at least four are singles of D-degree at least two, impossible by the moment above. scope.py checks these integer assertions and the identities of the remaining **eight** rows. These are precharts, not graphs.

## Four forced zero labels

Let d be the degree-two centre with D neighbors e,f. It has only two single neighbors. The centre has at most two low contacts since its single neighbors in the three distinct high wings are exactly as numerous as those contacts. It has two true island edges by a≤h, hence exactly two mixed mid–low arms and a third 14 or 23 arm (two nonadjacent mids). Both single neighbors are near, one in each mixed wing, and they match those two last mids. The residual number of common neighbors with the other six D sites, summed over pairs (d,i), is
     
    12−a_d−(6+number of low contacts)−sum_(i~d in D) (a_i−1) = 2 .

Here 6+number of lows is the total multiplicity of shared island contacts (each mid is in two of the seven H pairs, each low in three). Both units are already required by the edges de and df: their island contacts are disjoint and the path has no triangle. The associated caps must be distinct zeros, since both single neighbors in N(d) have a different mate. Thus four known zeros z0,z1,z2,z3 have D contact sets {d,e},{d,f},{d},{d}; their only mutual edge is z2z3. Indeed z2,z3 are the last unused pair in N(d), while z0,z1 already have mates e,f. No S adjacent to d can meet another D.

On the two p=127,q=4488 charts verify_path_duals.py gives an integer linear contradiction without any rank assumption: on every eligible single contact row on these 32 sites its corresponding displayed integral linear form is nonnegative, but the prescribed pair/single marginals sum to −1. The 3,718 rows of each chart have coefficient histogram (3110,608) at (0,1). Exact marginals with an island point have no further Z contributions. The bound on the number of Z incidences of a single is 1 + [touches high] + b_s: summing the three islands, put f=(A−3I)1_(B0+B1+B2). Then f=3 at all three highs (internal union degree 6), 0 at other island sites, 0,3,6 at Z,S,D. On a single, (A+4I)f=42, so 3*[touches a high]+3*degree_S+6*b_s=30. With degree_S+b_s+degree_Z=11 this gives the claimed degree_Z=1+[touches a high]+b_s.

## Six high-wing joint rank tests

For each of the other six charts, complete two entire high wings on the old 28 labels, sorting new rows only along the pivot on which they are selected. The earlier two-wing test gives the full rule. The eight singles in each W form 4K2; the unique opposite-wing neighbor of a single is already occupied when it meets an opposing mid, and is freely assigned among the opposite eligible singles when it meets a low. All old common-neighbor quotas with the high are filled exactly. Intersections of previously named old sites or single rows are bounded by common + [adjacent] ≤ 2. A repeated row is impossible since its three island contacts would coincide. Here a single may meet up to two D but the sum of binom(b_s,2) over all selected rows is at most two. If it meets the path centre then it must be a near single and its contact on the third arm must be one of the marked mids as proved above. No completions are skipped by these necessary conditions. Each completed 44-point graph is fully specified, not a choice in which still unknown edges are set to zero.

For an old 44 graph of mod-7 rank r≤38, consider each mandatory zero. Its island contacts are empty, its D contact set prescribed; it chooses two of the eight singles on each high wing (the two common neighbors of the zero and that high). These are exactly 28²=784 possibilities per zero type. A candidate contact vector u must obey the original common-neighbor upper bounds on 45 points. For b=4·1−u, if r≥37, b must lie in the old M-column space (otherwise adjoining the row and column raises symmetric rank by two). If r=38, with Mx=b we must additionally have b^T x=0 since the new diagonal is 0 mod 7. These are necessary, not sufficient, extension rules. The code optionally joins all four zero labels with their exact mutual edges, checks 48-site pair bounds and full rank, if all types are individually nonempty. In four of the six rows an empty individual type suffices. On each of the label-symmetric second and third rows, five of the rank-admissible 44-site diagrams have all three individual types nonempty; none has a joint four-zero extension. These five require the final joint stage, not just testing three individual bins.

### Reproduce

    python3 scope.py double14-A2uni28.tsv
    python3 verify_path_duals.py
    python3 replay.py > new.log

The first TSV is generated by the [earlier uniform28.cpp](../2026-12-20-conway-three-island-low-cap/uniform28.cpp) alone. replay.py compiles GCC C++17; no solver or external math library is used for the primary proof. Each of the six rows can be reproduced separately with e.g. replay.py 3. The only source rank modulus used here is 7 (the unused higher-site rank branch is never invoked on 44 points). A secondary check with NumPy recomputes, by an independently coded augmented matrix RREF rather than principal-minor inversion, all 784 words for each type on each of the **74** rank-passing old diagrams of chart 3:

    OPENBLAS_NUM_THREADS=1 python3 pathz_numpy.py 94 4368 <control44.log

The 74 diagrams can be regenerated using DUMP44=1 on row four of epath8.in with join.cpp compiled and arguments '2 0 012 1'. This second implementation validates only those 74 diagrams, not the entire six-chart enumeration. Counts are partial-graph/label counts, not numbers of graph completions.

### Result and the five joint boundary diagrams

Together the seven elementary obstructions, the two integral certificates and the six complete two-wing tests rule out all 15 induced two-edge paths. Since three or more double-site edges were ruled out separately without a rank assumption, at mod-seven Seidel rank 38 the seven doubles in this particular three-uniform-island configuration span **a matching of size at most two**. This does not force the configuration to occur.

The two labelled rows 1 and 2 were both exhausted, using orders 120 and 021 respectively; symmetry.py independently checks every fixed adjacency and every labelled partition of their 28-site isomorphism. In each row, of the 4,044,450 physical 44-site diagrams only 12,079 have rank at most 38 and exactly five have all three individual zero types nonempty. The complete counts are in results.log.

The five representatives from row 1 are listed with all their adjacencies in five-boundary44.log (for row 2 transport via the stated isomorphism). On four, the third type admits only a single mask: two different adjacent zeros of that type cannot use the same four single contacts, since then they would already share those four neighbors besides their common double. On the remaining diagram the only possible ordered first-two masks and unordered last-two masks are 4450,2484,5012,0a50 (hexadecimal, first wing in the low eight bits). The resulting sites 23 and 32 have common-neighbor count plus their edge indicator equal to four, above two. An independent full augmented-matrix RREF computes the masks rather than taking them on faith:

    OPENBLAS_NUM_THREADS=1 python3 pathz_numpy.py 86 4387 <five-boundary44.log

The complete output for this independent check is boundary.log. To regenerate the five inputs: compile join.cpp and run its program with arguments `2 0 120 1`, reading the second row of epath8.in and with DUMPJOINT=1; retain only the G44 lines. Full coverage of row 2 relies neither on symmetry nor on the secondary numerical checker.

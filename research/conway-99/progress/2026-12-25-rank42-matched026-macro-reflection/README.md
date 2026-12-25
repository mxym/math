# Actual 026 matching matrices, and the three-edge 234 reflection

Zhang, Yongxian

This is a **necessary projection**, not the exclusion of the common-center interface or of rank 42. Use the selected rank-42 determinant-49 no-Fano N=412 endpoint, (M,S)=(0,1), one extra 123 and no 222. Write d_i=3e_i−1_{N(i)}, D_T=Σ_{i∈T}d_i. A charge-a vector g has Σg_i=−11a and d_i·g=7g_i+2a. The notation abc means charge a, square bc, after folding charge into [−4,4] by an integral all-ones shift and orienting. We use the [short shells and 022/026 geometry](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac) and [the actual four-matching partition](https://github.com/mxym/math/commit/cee398188a23170fe58f83035c2eaa88d5efc7a5). In the matrix enumeration assume a genuine signed 026 z, its blank center x, and m=1,2,3,4 edges in each shore matching. (For m=0 the matrix is empty.) The last table additionally assumes the common-centered, two-equals-two 022 interface z=q−w with positive/negative overlaps 4/5.

## Edge-pair submatrices

Let B_ij count the actual cross edges between the endpoints of positive matching edge i and negative matching edge j. The 2×2 graph on those four physical sites has at most two cross edges by λ=1. Thus B_ij is 0,1,2; its row/column sums are degrees of *pairs*, not degrees of vertices. For h positive and h negative chosen edges take their endpoint unions R',S' and c=E(R',S'). The true neutral W'=D_R'−D_S'−hz has square 14c+56h−30h². Its short-shell exclusions give **c≥3 for every 2×2 submatrix, ≥10 for every 3×3**, and ≥21 for 4×4. In the 4/5 interface let b count the selected endpoints in the q-positive-exclusive set X or q-negative-exclusive Y combined. Since W'·q=7b−13h and W'·w=7b−15h, W'−q and W'+w give the further restrictions c≥1 for h=1,b=0 or 4; c≥2+|b−4| for h=2; c≥8+|b−6| for h=3; c≥20+|b−8| for h=4.

For m=4 write R,S for the full sets of eight matching endpoints, α=ΣB, W=D_R−D_S−4z and U=−D_R−D_S−2·1. Every row and every column has its sum t in [α−22,α−14]. Indeed for a positive pair A, W−D_A has charge −2 and square 14(α−t)−164, at least 28; likewise for negative A use W+D_A. The true charge-four U+D_A has square 368−14α+14t. At x its value is −2. If square 46, the identity Σg_i(g_i+1)=2 leaves no positive coordinates after the −2 at x. Yet on the five isolates of A's own shore U+D_A has sum 30−α>0: U there is the opposite-endpoint degree minus 2, and D_A vanishes there. Smaller possibilities cost at most 32, also impossible. This proves the claim.

## Exact ordinary independent reordering of the matched edges

Choose an ordering of rows and columns independently, not identifying a matrix with its transpose. Enumerate all weakly increasing lists of m base-3 row words; keep the least sorted list over column permutations. Apply the submatrix cuts, the preceding m=4 row/column bounds and 21≤α≤27 from the cited centered theorem. The resulting table is:

| m | row-ordered matrices | after elementary cuts, before column quotient | canonical | after genuine-field witnesses |
|--:|--:|--:|--:|--:|
|1|3|3|3|3|
|2|45|36|21|21|
|3|3,654|1,180|244|208|
|4|1,929,501|83,326|4,281|2,460|

At m=4, α=21,...,27, the final counts are **401,617,619,461,236,99,27**. A retained matrix need not have any actual graph extension. Each of the 1,857 excluded matrices has an explicit integer witness in excluded.txt (zero-based index in matchingmacro output, square, t_1,...,t_m,v_1,...,v_m,k,c,l). Independently of the search, verify.py verifies every witness over the integers.

For the witness use F=Σ_i t_i D_{R_i}+Σ_j v_j D_{S_j}+kz+c d_x+l·1. Write T=Σt,V=Σv, L=T+V, a0=2L+c so charge a=a0−9l. Its cost is
```
8L²+28(Σt_i²+Σv_j²)−14 tᵀBv+26k²+28k(T−V)
+23c²+8cL−22a0l+99l².
```
On each paired edge the sums are 4t_i−(Bv)_i+2(k+l), 4v_j−(Bᵀt)_j+2(−k+l); on the complete 13-shores they are 4T−10V+13(k+l) and 4V−10T+13(−k+l). At x the value is 3c+l; on its fourteen neighbors the sum is −4L−14c+14l (each remote endpoint has exactly two neighbors of x). The residual 58 coordinates, the unpaired isolates and, when m=4, the 30 low and 42 high sites are all genuine sites: sum on the low layer is −Σ_i rowsum_i t_i−Σ_j colsum_j v_j−2c+30l by the physical incidence theorem cited above. For n integer entries of total s=nq+r, 0≤r<n, the least square sum is (n−r)q²+r(q+1)².

The test orients charge nonnegative. It checks the cited minimum squares (0,23,28,33,46), absence of 024,125,127,335,337, nonzero neutral minimum 22, shifts by ±d_i for each candidate site value, and the individual coordinate/distance energy bound. The 228/230/234 are unit, 333 uses only −1/0, and 339/446 use only −2,−1,0,1: for 339 the extreme +2 and −3 would give respectively charge-two square 22 and charge-four square 32 on a single station shift, and for 446 use ΣF_i(F_i+1)=2. Actual 123s are stations or the unique extra with six independent positives; the +3 station forces a −1 at its neighbor. The three positives of an actual 228 are independent. Thus the paired endpoints must admit two adjacent-site values consistent with those statements, not just the unrestricted energy bound. The script may keep fields/sums it cannot reject; it cannot infer existence from survival.

## Placing the exclusive tags, without a prescribed macro histogram

For z=q−w write positive shore X∪V (sizes 7,6) and negative U∪Y (7,6). Each positive matching edge has tag 0,1,2 counting its X endpoints, each negative one likewise counts Y. At most two edges are entirely in any one part because each corresponding 022 shore induces at most two edges. All tag histograms obeying these constraints and the displayed sizes are generated; the placements on a canonical matrix are **not quotiented by its stabilizer**. For any h positive and k negative matching edges, form their unions R',S' and C=E(R',S'). For signs σ=±1 use F=D_R'+σD_S'+u q+v w+c d_x+l·1 with |u|,|v|≤10, |c|≤2 and l folding the charge. Costs and aggregate coordinates are directly obtained from the station products above (see macrorect.cpp). At a selected positive endpoint the part excluding q,w,c,l is 2−σd, where d counts its actual neighbors in S'; each selected negative endpoint has 2σ−d' for its count into R'. Both opposite counts total C, and each lies between zero and min(5,opposite selected size). Test these true integer domains, min-max sums and the disjoint coordinate square budgets. The result:

|m|placed on surviving matrices|retained placements|distinct allowed histograms with some surviving placement|
|--:|--:|--:|--:|
|1|27|25|9 of 9|
|2|1,701|1,087|36 of 36|
|3|130,000|55,798|64 of 64|
|4|9,763,740|2,328,842|81 of 81|

None of those histogram classes is completely excluded here.

## The genuine 234 behind a two-zero row, its 228, and the three inverse centers

For a positive matched pair A of z, g=D_A−z is unit 234, with six positives P_g: A itself plus the **four** negative-shore vertices not adjacent to either endpoint of A (five neighbors per endpoint, exactly one in common). There are no edges between A and those four. In particular each zero B_ij represents precisely another positive edge of g, and at most two zeros can occur in a row. Conversely subtracting g from D_B at any actual positive edge B of g gives signed 026 (unit by the missing 121); its two shores are matchings with capped edges by translating these very 234s, or by the cited two-axis proof. The following argument is independent of the matrix search.

If a row has **two zeros**, P_g is three induced disjoint edges A,B,C. All three inverse fields z_A=D_A−g, z_B=D_B−g, z_C=D_C−g are genuine. H=D_{P_g}−2g has charge 2 and square 28 (D_P²=156, D_P·g=66). H vanishes on P_g. On the 28 g-negative sites H is 2−d_P; on the 65 g-zero sites it is −d_P. Since H is unit, every g-negative meets P_g in 1,2 or 3 neighbors; every g-zero meets it in at most one. Each positive of g has one positive and nine negative neighbors (A_graph g=−4g−4·1), giving 54 positive-negative incidences. All pair-common-tip incidences of P are on g-negatives: three matched pairs use one each and twelve other pairs use two each. Thus of the 28 negatives exactly **3,24,1** have heights 1,2,3. Exactly 24 zeros have height one, four neighbors at each P site. These are equality counts, not sample statistics.

The unique height-three negative u takes one endpoint of each of A,B,C. If it took both ends of A and an endpoint of B, then in z_A it is negative (D_A(u)=−2), and that B endpoint would have two negative neighbors (u and its B mate), impossible. Write J for the resulting transversal. At any p∈P the five pair-common-tip counts sum to 1+4×2=9, also its exact number of negative neighbors. A triple footprint at p∈J contributes twice to these pair counts and once to the neighbor count, so each p∈J needs **one** singleton negative; all other p need zero. These three singletons are **precisely the actual three positive sites of H**. For each unordered pair of P sites the number of exactly-two negative footprints is 1 if matched, 2 if nonmatched, minus 1 if both belong to J.

Going back to z_A, the 11 positive-shore sites outside A are g-negative, with no A adjacency. Their total incidences with B∪C are 20 (four matched B,C endpoints with five opposite neighbors each; A meets neither). No such site can be the unique triple, by transversality. Exactly two of the eleven have one B/C incidence, nine have two. Each other macro row ℓ has B_{ℓB}+B_{ℓC} in {3,4}: lower 3 also follows from the 2×2 submatrix inequality. At most two other rows have sum 3. In m=4 these two columns together therefore total at least 10.

Finally **no vertex is blank for all three inverse 026s**. Indeed if x is a blank of z_A then all six P_g sites are remote from x: they lie in its signed support. At the fourteen neighbors of x the field g equals D_A, negative precisely at the four labels hit by A, since each endpoint at distance two hits two labels and the unique cap of A is in the remote support. If x is also blank for z_B, the two distinct pairs A,B hit the **same four labels**. Each such label therefore meets A and B. At most one can meet C too, by the unique negative triple. If z_C were blank there as well, all four would meet C, a contradiction. This says at most two of the three can share a particular blank; it neither guarantees a blank for every inverse nor rules out two sharing one.

Run `python3 -I -B verify.py` with Python 3 and g++ supporting C++17. No graph samples, precomputed solver output, network access, or numerical rejection is needed. No previously passed formal projection is being asserted to be realizable.

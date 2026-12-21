# An actual low-contact 020 or 022 difference has at most one realization at fixed 337 roots

Zhang, Yongxian

Work in a hypothetical SRG(99,14,1,2). Fix two nonadjacent positive roots P={p,q}, and assume no unit026 (more narrowly it suffices that both common neighbors are negative in every 337 used). Consider actual signed unit 337 pairs with precisely these positive roots. Fix their physical difference line f=1_S−1_R with |S|=|R|=r=10 or 11. A zero of f has height h_f(v)=|N(v)∩S|=|N(v)∩R|. If h_f(p)+h_f(q)≤1, there is at most **one unordered realization** of this difference at P. In particular this holds if both exclusive shores are independent, as on the no228/no230 final six-type face. The certified profiles below permit nonzero same-shore degrees as well. The result does not prohibit a single realization, nor compare different positive pairs.

## A direct recovery when r=10, h_f(p)=h_f(q)=0 and the shores are independent

Orient so b is negative on S and b'=b+f. Put D=3I−A and c=b−A1_S+3 1_R+1. The [symmetric common-pair midpoint](../2026-12-20-conway-337-common-pair-midpoint/README.md) has charge 4 and cost 60; c(p)=c(q)=2. Using D_x·c=7c(x)+2charge(c) and (D_p+D_q)^2=50, the field w=c−D_p−D_q has charge two and cost 22. Thus w=−1_K for a 22-set K; the field equation shows that K is independent and every outsider has four neighbors in K. Both roots are in K. The set K misses S and R: their midpoint value is zero by shore independence and they miss both roots. Its other 20 sites are far from both roots.

At a far site outside S,R the identity is −1_K=b+1−h_f, so h_f≤2 on K and h_f≤1 off K. The sum of h_f over K is 4r=40 since every point of S lies outside K, and the two root heights vanish. Consequently the 20 other sites are *precisely* the far f-zero sites of height two, recovering K from f and P. The displayed identities now recover c,w and b,b' uniquely. No finite calculation is needed here.

## Why a repetition gives a genuine rectangle

Orient f once. For two different realizations both start fields are −1 on S and zero on R; their endpoints take the reverse values. Their starting fields differ by g=1_X−1_Y, whose support is disjoint from S∪R and which vanishes on P. The four genuine fields are b, b+f, b+g, b+f+g; no postulated switches or common extension are needed. Put M=S∪R, U=X∪Y, C=the negatives in all four, O=the common zeros. Write s=|X|=|Y|. Then |C|=35−r−s. The eigenfield g is nonzero, so its cost 2s≥14 by the neutral shell floor. Each root has ten negative and four zero neighbors. Its two common neighbors with the other root are in C. The f and g changes can jointly add at most the four zeros at that root, hence h_f(x)+h_g(x)≤4 at x=p,q. Set H=h_f(p)+h_f(q) and K=h_g(p)+h_g(q). Counting C in the two root neighborhoods gives 18−H−K distinct sites. Therefore the far common negative count is 17−r−s+H+K≥0, and H+K≤8 gives s≤25−r.

## Exact site census

The coarse classes are (P,M,U,C,O) of sizes (2,2r,2s,35−r−s,62−r−s). At a site x write η=|N(x)∩P| and d_i for its class neighbor counts. If x∉M let a=h_f(x); if x∈M let a be its same-sign degree within M. Define b analogously for U,g. The −4 equation gives d_M=2a+4[x∈M], d_U=2b+4[x∈U]. Outside M one has 5a≤2r: sum the S-neighbor counts along N(x), which equals 2r−a by A²=12I−A+2J; the a neighbors in R each have at least four S-neighbors. Analogously 5b≤2s outside U. Every M- or U-site can be made negative by selecting a corner. Such a point has η≤1 since the two common root neighbors are fixed negative. In that corner it has exactly 2+η negative neighbors, so its own same-sign degree in its changing shore is ≤3. This covers **all** actual g, whether or not its shores are independent.

For a root, the common negative count is d_C=10−a−b. At any other site, choose a corner making it negative if possible: then
```
d_C=(6 if x∈O else 2)+η−a−b .
```
Indeed in this corner a,b count chosen same-sign negative neighbors in M,U, and a negative (resp. zero) site has 2+η (resp. 6+η) negatives. The rest of the degree 14 is d_O. The only η=2 sites lie in C. Enumerate every integer profile satisfying these necessities; aggregate 2H and 2K as the root-to-moving-support incidence sums.

For any partition into classes of size n_i:
```
∑ [x∈i]=n_i;
∑ ([x∈i]d_j−[x∈j]d_i)=0;
∑ (d_i(d_j−[i=j])+[x∈i]d_j)=2n_i(n_j−[i=j]).
```
The last two are edge and ordered two-step counting. A class profile is thus a column and any graph must be a nonnegative integer (indeed real) combination attaining the given right side.

Among the 135 coarse parameter cases r=10,11; H=0,1; 7≤s≤25−r; max(0,r+s−17−H)≤K≤min(8−H,2 floor(2s/5)), only (r,H)=(11,1) needs refinement: (s,K)=(8,3),(8,4),(8,5),(9,2),(9,3),(9,4),(9,5). Label p blind, q of f-height one. Split the classes into p,q,the two common neighbors, and the intersections of M,U,C,O with p-private, q-private, and far. If the two root g-heights are c,d, take every c+d=K with 0≤c≤min(4,floor(2s/5)), 0≤d≤min(3,floor(2s/5)). In one root-private cell with f-height a and g-height c the four counts are (2a,2c,8−a−c,4−a−c). The remaining four far counts follow by subtraction. For an ordinary site with z common-root-neighbors, its p-private count is 2−[x~p]−z by SRG, similarly for q. Distinct common-root-neighbors cannot be adjacent (they already share p and q). The verifier tests all splits among four roles on each private deck and the forced balances on the far deck, then uses exactly the same class edge/two-step equations. No private matching, forest, spectral tolerance or numerical infeasibility claim is needed.

## Replay and scope

Run `python3 verify.py` in this folder (Python and NumPy only). The 11 signed integer rows in rays.json verify 128 coarse cases and all 21 fine installations covering the other seven: 149 finite cases, 42,206 candidate columns in total, all with nonnegative weighted column values and strictly negative required totals (minimum gap 4,243). The verifier reconstructs the parameter ranges and demands exact coverage. It does not call an optimizer. A positive sign line is counted at most once at each fixed P under H≤1; no bound here is an unrestricted graphwide multiplicity or an exclusion of a rank or a 337 field.
Independent replay gave 11 integer rays, 149 exact cases (128 coarse and 21 refined), 42,206 columns and minimum positive gap 4,243.

# The obligatory cap loss of every original 446

Zhang, Yongxian.

Consider rank 38, with no genuine original 123 (T=0) and no original Hoffman 22-set (H=0). “Original” means zero residue; it does not mean every field in the graph. Use the [original-137 double-defect ledger](../2027-01-02-native137-double-defect/README.md): Q counts genuine original 446, I genuine original 339 with independent positive triple, K genuine original 236, and U unoriented genuine original 028. Let R=693a486, V=8316a2837, and
```
d=3K+9I+6Q−R,   M=3I+Q−V,   Δ=C137−28U−K=G137+2d−M.
```
Thus 0≤M≤d≤Δ. The exact edge loss d is over K genuine 236 and 3I+2Q one-negative-double 236; their positive-single graphs are matchings with at most three edges.

**Even a fully paired 446 precursor costs two.** Let X be a genuine 446 and t its unique positive. Its other 45 support points are negative. At t, Adj X=−4X−8 is −12; hence twelve neighbors are negative and two are zero, say u,v. The genuine/original 446 classification at T=0 gives u not adjacent to v (the adjacent-pair count is at most T+E with E≤T). Put Z=X−d_t, where d_t=3e_t−Adj e_t. Its positive sites are u,v and its single negative double is t. In Y=Z−d_u the six positive singles are v and the five Z-zero neighbors of u, by the one-negative-double 236 census. The unique triangle partner s of tu is different from v; s is an X negative, a Z zero and a Y positive. Inside N(u) its sole neighbor is t (since N(u) is seven disjoint edges), which is not a Y positive. It is not adjacent to v, because its sole neighbor in N(t) is u. Thus s is an isolated Y positive. An even matching on six vertices with one isolated has at most two edges. Interchanging u,v proves the same for the other shift. The double in each Y recovers the pivot u or v, and Z then recovers X by the single double t, so these losses are charged on two distinct fields per X, disjoint from the K and 3I classes. In particular **d≥2Q**, regardless of the number of missing positive pairs.

Let g_j denote the genuine 339 counts with j missing pairs (j=1,2,3), q the number of 446 precursors with their single pair missing, g their genuine total, and c=2g1+3g2+3g3+2q. A missing pair forces losses in both of its shifted endpoints; two or three missing pairs force all three. Hence the new mandatory cost is c′=c+2(Q−q), not c+2Q. The genuine complete-pair fields are partitioned into fixed-point-free reciprocal pairs. For each failed pair at least one field consumes a loss outside c′; the old one-negative-double 137 receipts also bound the number of genuine failed fields by Δ−M. Thus, writing B for the number of double-fully-matched pairs,
```
 I ≤ 2B+g+min(Δ−M,2(d−c′)).
```
Also I−2B≤2(d−2Q): the incomplete genuine fields lose at least two units each, while each failed complete pair contains two genuine fields and loses at least one. These are alternative charges, not extra disjoint payments. For Δ=0 one gets d=M=Q=0 and I=0 in the seven-frame setting, as there is no missing-pair receipt to support any B. No claim is made that a zero-defect parameter row is a graph.

**Original 221 projections.** In addition assume no ordinary 016 and no genuine 026,121,230. N and F are the numbers of actual unoriented 018 and Fano axes respectively. Two certificates on the original 221 coordinates give
```
 I+Q ≥ 3023/77+(453/539)(2−2F)−(340/539)(N−702)+(9/44)Δ,
 N ≥ 2419837/3000+(203/150)(2−2F)+(1127/3000)Δ
     −(2604457/735750)I−(109376521/35316000)Q.
```
These are global signed identities with nonnegative remaining rows. The verifier extracts the displayed slopes from the certifying multipliers; pinning N,F,I,Q in their discovery does not constrain their use. In particular at F≤1, T=H=0, Δ=0 one has **N≥807**.

**Integer application.** Use the fixed-missing-pair and genuine middle/leaf incidence capacity from the [two-prism census](../2027-01-02-native339-no-three-leaf-prisms/README.md). For each previous integer row enumerate all Q from q up to the smaller of the previous total-Q upper bound and q+floor((d−c)/2). For every integer B between zero and the local/global caps apply both bounds above and the 60-term plane, rounding upward only the combined I+Q. The first retained necessary N in order F=0,...,8 is
```
705 702 700 698 696 693 690 688 686.
```
These improve four domains, at F=0,2,3,4. In the presence of T or H the published path-surplus bounds are higher in each case and do not use the cap lemma. At F=1,N=702 exactly 32 projected bins remain: they all require U=323, a=g+q=14, B=17, and Δ=42 or 44 (20 and 12 bins). They represent allowable combinations in this census, not constructions; further prices may refine them.

**Reproduce.** Run `python3 -IB verify.py /path/to/rank38-four-families.zip ../2027-01-01-native236-odd-stock/rows.py` and `python3 -IB census.py /path/to/no-three-leaf-prisms/census.py ../2027-01-02-native339-gram-interval/census.py`. Python standard library only. Inputs are pinned by SHA-256. All coefficients of the 60- and 58-term identities are checked as exact fractions; the latter census does not run an LP. 

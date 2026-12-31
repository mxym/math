# Two upper-end four-contact counts are impossible for 32 Fano axes

Zhang, Yongxian

In a putative station-rank-38 SRG(99,14,1,2), if the family of genuine unoriented Fano axes has size exactly 32, the number h of pairs of absolute product four is at most **44**. This does not exclude 32 axes. Use the [five-per-site and h≤46 bounds](../2027-01-01-fano-five-at-a-vertex-33-total-510/), including the physical intersection table there.

For f let U_f be its support (14 sites) together with its blind set (15). At a site x let k,w count its axes of these two types, respectively, and let δ=5−k. Write d_f for the four-contact degree of axis f and G_d for the number of such axes of degree d. The starting identities are
```
Σδ=47,      D_f=Σ_{U_f}δ=7−2d_f,       Q=Σδ(k+w)=224−4h,
w=2−δ+(Aδ)/2.
```
In particular d_f≤3. The sum of the degree deficits is Σ(3−d)G_d=96−2h. Put D=Σδ². The defect-weight total of blind marks satisfies Σδw=D−11−4h. For the auxiliary integral field v=(A+4I)δ/2−4·1, we have Σv=27, Av=3v+3·1, and Σv(v−1)=14(D−h)−1090. Indeed 2Σ_{xy edge}δ_xδ_y=4D−210−8h, while (A+4I)²=7(A+4I)+2J. Since v=w+3δ−6, its minima on deficits 3, 4, 5 are respectively 3, 6, 9; their products with their predecessors are at least **6, 30, 72**. All other sites have nonnegative product since v is integral.

**Finite integer counts.** For a=1..5 enumerate positive-deficit site populations n_a with Σa n_a=47 and total blind marks W_a on those sites. Thus I_a=(5−a)n_a+W_a counts all U_f marks there. Keep ΣaW_a=D−11−4h. A given site can only appear in axes with D_f≥a, and has w≥max(0,2−a). For each cutoff j charge to axis f at most floor(D_f/j) sites and at most D_f units of deficit from sites of weight ≥j (none if D_f<j); every D_f=1 also needs one unit site. These are all inequalities, not existence assumptions.

Next let X_ab count oriented edges from class a to b; X is symmetric and its diagonal is twice the number of internal edges. Its weighted row totals are T_a=Σ_b b X_ab=2[(a−2)n_a+W_a]. Enumerate these rows from heaviest class to lightest with the simple-graph upper bounds. The odd-deficit site set O has all degrees into it even. From A²=12I+2J−A, |O|(|O|−8)−e(O) must be nonnegative and divisible by four. For each class B, the total common-neighbour count for its distinct pairs is 2 binom(|B|,2)−e(B): minimize the contributions from each receiving class (including the zero-deficit class) at its prescribed total degree by splitting as evenly as possible. Finally each row at each actual vertex in class a must admit a five-class neighbour-count tuple x of sum at most 14, with a nonnegative integer w=2−a+Σb x_b/2 and k+w no larger than the number of eligible axes. Enumerate multisets of n_a such tuples summing to the oriented row X_a; the rows for different classes need not glue for a table to survive. No station-type is discarded for a failure of a numerical solver.

**Terminal case.** For h=45 the 212 population profiles yield 16 aggregate edge tables and none passes the vertex check. For h=46 the corresponding counts are 38→5→1. There are just two unit-deficit sites p,q and nine weight-five sites Z, all others having deficit zero. There are thirty D_f=1 axes and two D_f=5 axes; the total blind uptake on Z is exactly two. A common neighbour of p,q cannot lie in Z: it would have Aδ=2+5 deg_Z=6+2w with 0≤w≤2, impossible. The SRG guarantees at least one common neighbour y, hence it has δ(y)=0 and w(y)=2+(Aδ)(y)/2≥3. But each of the thirty D_f=1 axes has its unique positive-deficit U_f site at p or q. Every neighbour of a blind site on a Fano axis is bright (outside U_f); thus none of those thirty axes can count towards w(y). Two remaining axes do not suffice.

**Reproduce:** `python3 -IB verify.py` (Python standard library only).

# Physical decompositions of a norm-56 difference: mixed rank-38 kernels

Zhang, Yongxian

At original rank 38 fix one sign of a neutral field h of squared norm 56. A receipt is b−c=h, with b,c actual positive-charge 337 fields (two positive and 35 negative unit sites). No absent original marking family is assumed. There are at most **663** unordered receipts for the underlying line; the full-sphere shortcut gives 726 without stratification. Neither bound counts all native norm-56 vectors as receipts. For a native h all receipts join equal original residues; no native assumption on h is needed for the upper bound itself.

**Real and finite spheres.** Write r=28 and let t=||b−b′||²/2 for distinct receipts. The global midpoint lemma in fcf4fe8f, “Whole-graph same-residue demand and native diagonal uniqueness”, gives t≤41−r=13 independently of doubles. The ordinary neutral minimum gives t≥7. Thus corrected endpoint labels u=ρ(b−3d_s) in the original nondegenerate minus-six-space are distinct: equality would make b−b′ native at cost at most 26, whereas the native neutral minimum is 28 at rank 38 (C014=0, not G014=0). For any two true 337 endpoints b,b′, the residue product is u·u′=26−t mod 7, by polarization from ||u||²=5 and ||b−b′||²=2t. For receipts of the same h the points b+1/3−h/2 have Gram H=12−t: their squared norms are 26−56/4=12 and their pairwise squared distances are 2t.

The minus space over F7 may be represented by the ordinary dot form on six coordinates: (−1)^3 times its determinant is nonsquare. Let X have the 16856 vectors of norm 5. Use the nine ordered-pair relations 0,…,6 (inner product mod 7 excluding equality and antipodes), 7 (equal), 8 (antipodal). For selected labels the corresponding t values are 12,11,10,9,8,7,13,0,10. Witt extension gives transitivity on X and transitivity on each relation from a fixed x: for the generic relations the correspondence from the ordered basis (x,y) to (x,y′) is an isometry of subspaces, also when the plane is singular. Equality/antipodes are singletons.

For any rational nine-entry vector k, consider K(u,v)=k[rel(u,v)]. Choose a base and a representative x_i of each cell. The companion builds the symmetric quotient D_ij=|cell i| Σ_{v in cell j}K(x_i,v), and tests exact PSD by rational Schur pivots (a zero pivot requires its entire residual row to vanish). This tests the whole 16856 by 16856 matrix, not only a necessary minor. Indeed the indicator vectors of the cells span the fixed space of the base-point stabilizer. If the symmetric kernel had a negative eigenvalue, its spectral projector, which commutes with the transitive orthogonal group, would have constant positive diagonal. Projecting the base delta therefore gives a nonzero negative eigenvector invariant under the stabilizer, contradicting PSD on the cell indicators.

For each radius R the companion contains two explicit rational vectors k0,k1. Both give positive semidefinite kernels. If H=R−t is positive semidefinite on the given receipts, the all-ones sum of J+K0+K1∘H is at least m² on m receipts, by the Schur product theorem. Every off-diagonal entry is checked nonpositive in all eight possibilities, so m²≤m times the diagonal and m≤floor(diagonal). For R=12 the diagonal is 1453/2, giving 726. Every finite matrix, rational coefficient, and sign is independently reproduced in the accompanying standard-library script.

**Site refinement.** Let α,β≤2 be the numbers of +2,−2 sites of h; d=α+β. For receipts with no common positive, the midpoint is −1_I/2 + 1_A − 1_W as in the cited midpoint lemma (I all singleton sites). On the positive singleton shore A has exactly 2−α sites, on the negative singleton shore exactly 2−β; W consists of 9+d common negative sites of the h-zero block. The three block sizes are n=28−3α−β, m=28−α−3β, z=43+3d, obtained by zero charge and cost 56. Subtract the constant mean of each block from 1_A−1_W. The resulting vectors have the same distances and squared radius
[
 R_0=13-(2-α)^2/n-(2-β)^2/m-(9+d)^2/z .
]
Any upper bound R≥R0 gives positive semidefinite R−t, by adding a constant dimension. For d=0,1,2,3,4 use respectively 65/6, 32/3, 21/2, 41/4, 41/4; all nine possibilities for α,β are checked exactly. The diagonals are 9933/16, 7889/13, 2387/4, 578, 578. Thus the disjoint-positive cap is 620, 606, 596, 578, 578.

A receipt with a common positive p necessarily has α,β≤1 and p lies among the z zero coordinates. At fixed p there is at most one: the common-positive diagonal bound r+t≤32 (dafd2260) would give t≤4 between two distinct receipts, below 7. Counting roots rather than receipts can only overestimate. Consequently the full caps are:

|positive/negative doubles up to sign|0,0|1,0|1,1|2,0|2,1|2,2|
|---|---:|---:|---:|---:|---:|---:|
|all receipts|663|652|645|596|578|578|

Fixing the opposite sign of h simply reverses every pair; these numbers are not to be doubled. They are per actual line, not global estimates for the number of lines. Run `python3 conway99-unrestricted-native056-mixed-kernels.py`; no solver or external packages are required.

Independent fresh Python replay completed, including all five exact two-kernel PSD and sign checks and all nine site-refined sphere bounds.


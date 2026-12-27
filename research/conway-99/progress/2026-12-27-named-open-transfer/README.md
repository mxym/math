# Named-endpoint open-pair transfer and quantitative four-shore budgets

Zhang, Yongxian.

**General theorem.** Let X be any vertex set of a putative SRG(99,14,1,2), O its complement, f an involutory automorphism of the induced graph on O (not necessarily extending to a permutation of the whole graph). Let Z⊆O be f-invariant and Y=X∪Z, W=O−Z. An open pair is a nonadjacent pair in Y with exactly one common neighbor inside Y. It has a unique outer witness in W. At z∈W bin its witnessed open pairs by their **exact subset of endpoints in Z**, retaining the names of the ordinary endpoints. The bins at z and f(z) agree under the natural permutation of their names.

Fix p∈X, C=N(p)∩O and F=f(C). If Z contains C∪F, write B for the support in W of neighbors of the symmetric difference C△F. Then
```
R_Y ≥ |W| + |B|.
```
This strictly strengthens the usual |W| bound whenever B is nonempty; it is not a generic two-full-stars assumption. If Y=X∪C∪F let I=C∩F and k=|C−F|. Denote the induced edge counts by e_X,e_Y,e_I, and put H_I=Σ_{i∈I}|N(i)∩X|. One has the checkable quantitative variant
```
R_Y + e_Y ≥ |W| + e_X + H_I + e_I + 29k − 3k².
```
**Selected t=4 application.** On the previously established rank-42, determinant-49, no-Fano N333=412, E=C=212, real (u,m,n,r)=(35,1,36,7) region, the only mixed cases up to the earlier signed full-star ladder have k=2,3,4. For these, respectively, the literal 42-, 43-, and 44-point unions Y must obey
```
R_Y+e_Y ≥ 226, 236, 240.
```
These are necessary conditions, not an exclusion of the nonnegative anchor cases, rank 42 or the graph. The case k=1 would give 41 sites supporting the signed field, a closed star and eight true −4 modes, excluded by the [signed closed-star ladder](https://github.com/mxym/math/commit/e2cb01d88992227b7ffa87258f5d6d17317d78f9) and [paired-fiber theorem](https://github.com/mxym/math/commit/9cc7654172ab091f3b26c4deaa71bd4bc8afac68). The equal-shore case k=0 is not addressed.

### Exact transport of the bins

Use the [ordinary orthogonal extension](https://github.com/mxym/math/commit/dfd01a4649180c373529e26c86bdbeefd6eb6cf0). It restricts on Y to an orthogonal U preserving the X subspace, permuting each e_i for i∈Z by f, fixing 1_Y and commuting with L=A[Y,Y]. Also Uv_z=v_f(z), where v_z is the 0-1 indicator of N(z)∩Y. Put a_z=1_X v_z (coordinate restriction to X, padded by zeros). For distinct members of N(z)∩Y, the entry of L² between them is zero for an adjacent pair: their only common neighbor is already z. For a nonedge that entry equals zero or one and is one exactly for an open pair. Hence bin counts for the empty set, singleton i∈Z and distinct two-element set {i,j}⊆Z are exactly
```
(a_zᵀ L² a_z − a_zᵀ L 1_Y)/2,
v_z(i) e_iᵀ L² a_z,
v_z(i) v_z(j) e_iᵀ L² e_j.
```
The subtracted diagonal is correct because a_z is binary and (L²)_xx=(L1_Y)_x. All three expressions transport under U; no identification of individual physical endpoints is made.

More generally set C₀=C−Z and A₀={z∈W−C₀ : N(z)∩C₀=∅}. Such z is not adjacent to p and its two common neighbors with p are in Y; they cannot be adjacent since both p and z are common to them. Thus z witnesses an open pair with named bin N(z)∩(C∩Z). At z∈f(A₀) the reflected forced bin is N(z)∩(F∩Z). Bins are distinct if z neighbors (C△F)∩Z. Consequently
```
R_Y ≥ |A₀ ∪ f(A₀)| + |{z∈A₀∩f(A₀): N(z)∩((C△F)∩Z)≠∅}|.
```
For a full star A₀=W, giving the first bound.

### Inclusion-exclusion cancels the unknown private edges

Take Y=X∪C∪F; D=(C−I)∪(F−I) has 2k private sites. Their total incidence into W is
```
28k − (e_Y−e_X) + H_I − e(D) + e_I.
```
For two C-private sites, their common-neighbor count on W is at most 1−[adjacent]: both already have p as a physical common neighbor. Two F-private sites obey the same bound by transporting ordinary common neighbors via f. A cross-private pair has at most 2−[adjacent] common neighbors in all. Summing these bounds over pairs gives 3k²−k−e(D). The two-term inclusion-exclusion lower bound for |N_W(D)| cancels the private edge counts exactly. This proves the quantitative variant above. A potentially sharper form uses the exact common-neighbor identity for all D-pairs:
```
|N_W(D)| ≥ (30k−4k²)−(e_Y−e_X)+H_I+e_I + Σ_{x∈Y} binom(d_D(x),2).
```

### Four-shore specialization and replay

Here |X|=36, |W|=59−k and |I|=4−k. Every site in C has h=|N(i)∩X|≥3: its footprint contains zero-residue p; h=1 would yield zero transfer (already excluded), while h=2 leaves a single nonzero exceptional residue, forbidden by the zero neighborhood residue sum. This is also the established degree floor in the [rank-seven disjoint three-shore proof](https://github.com/mxym/math/commit/8475bf2766d7e16b81c0017c17416d9ee576cbf0). Thus H_I≥3(4−k). For completeness e_X≥117: the [seven-mode coarse bound](https://github.com/mxym/math/commit/2719bdab8805e6d7369a50ac80a589ea624e69c1) gives e_X−T_X≥107 and T_X≤15. Seven matched pairs in N(p) imply at least 3 triangles at p for t=4, so we sweep e_X=110,…,116 with 3≤T_X≤min(15,e_X−107). The [two-sided spectral and joint-walk check](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) has only (116,3), with open count at most 10. However the ten X-neighbors U of p have at most four internal edges (ν=3+δ with δ≤1). Among their 45 pairs, at least 45−ν−(35−10)=20−ν≥16 are nonadjacent pairs without another physical common neighbor: each of the 25 remaining X sites (excluding p,U) has at most two U-neighbors, and a U-site has at most one by the matching. Each such pair is open. This contradiction proves the e_X floor. Substitution gives the three numerical bounds.

Run `python3 -I -B verify.py PATH_TO_2026-12-26-all-minus4-six-at-least33`. Besides the rank-seven finite arithmetic, the standard-library checker directly counts and transports every nonidentity ordinary involution on every 2–6 point physical subset of the 3×3 rook graph (also λ=1,μ=2); it verifies every named bin and every partial/full-star inequality. The fixture is an additional check, not the proof of generality.
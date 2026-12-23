# A common positive root and a common remote zero triangle: fourteen at distance at least 22

Zhang, Yongxian

Fix a vertex p and a triangle S entirely nonadjacent to p in a hypothetical rank-38 Conway graph. Take actual 337 fields b with b(p)=1 and S all zero and blind to both positive sites, pair radii r_ij=37−b_i·b_j. Whenever every distinct pair has r≥22, the bin has at most **14** fields. No absence assumption is used.

For m fields write v=Σb_i and E=Σ_{i<j}(r_ij−22)≥0. The four sites have v(p)=m and v|S=0. The other 95 sites split as 6 neighboring p and S, 8 neighboring just p, 30 neighboring just S, and 51 neighboring neither. Indeed an outside point can see at most one triangle site; each of the three triangle sites has two common neighbors with p, and twelve outside neighbors. The four sums of v in order are −a, a−10m, a−18m, −a−6m. The first two follow from the p eigenrow, the sum over the first and third from the three zero eigenrows, and the last from Σv=−33m. Since the first and second blocks lie in N(p), their entries for one field are zero or −1: 2m≤a≤6m. On any size-n integer block of sum ±t, the minimum squared norm is J(t,n)=nq²+(2q+1)(t−nq), q=floor(t/n), by integer balancing. Therefore
```
2E = 15m²+22m−||v||²
 ≤ 15m²+22m−m²− min_{2m≤a≤6m} [J(a,6)+J(10m−a,8)+J(18m−a,30)+J(6m+a,51)].
```
For m=15 the bound is E≤9 (the minima are a=72,…,78). For m=16 it gives E≤2; only m=15 is needed by heredity.

By 12de66fb the common center c=(15d_p+8D_S−8·1)/37 gives y_i=b_i−c with y_i·y_i=766/37, y_i·y_j=766/37−r_ij. Each 37y_i is an integral neutral −4 eigenvector, so rank38 bounds the mod-7 Gram rank by six; 37 is invertible. To recall the rank bound, the saturated integer −4 lattice has rank 44, and its reduction has dimension 44 by saturation. The columns (3I−A)z for z∈1^⊥ reduce into its radical since (3I−A) acts as 7 on −4. On 1^⊥ the graph's rank-38 Seidel matrix equals 2(3I−A) mod 7, while its all-ones eigenvalue is 70≡0; the 1 and 1^⊥ summands split since 99≡1. Every mod-7 zero-sum z lifts to an integral zero-sum z. This supplies radical dimension at least 38. In particular seven fields with all distances r=22 have Gram 22I−(48/37)J, whose determinant is nonzero mod 7 (J²=7J=0 and 22≡1). Hence the graph on the m fields with edges r>22 has independence number ≤6. It has at least β(m,6) edges by Turán, each costing at least one in E. At m=15 this gives 12>9. Thus m≤14. This exact computation can be reproduced with the three-line check:
```
J=lambda t,n: n*(t//n)**2+(2*(t//n)+1)*(t%n)
m=15
assert max((15*m*m+22*m-m*m-J(a,6)-J(10*m-a,8)-J(18*m-a,30)-J(6*m+a,51))//2 for a in range(2*m,6*m+1))==9
```

In 12de66fb, section “A graph-wide vertex-disjoint short matching with a common root AND a common remote triangle”, the ≤21 matching deletion bound used 16 per (p,S) bin. Every field is counted at both positive ends, and there are 99·140 bins. Substituting 14 gives Σ_remaining f_b≤97020 instead of 110880, hence 14 M21≥7B−T−97020. Here f_b counts actual zero triangles remote from both positives of the same b, T=Σt_b is the actual global number of marked negative triangles, and M21 is the maximum matching on the fields with r≤21 sharing a positive root **and** a remote zero triangle. This matching is not additive with an unmarked common-root matching. At T=0 one may directly apply 7(B−2M21)≤97020, so M21≥ceil((B−13860)/2). For instance, in the pure-337 face where B≥89407, this gives ≥37774 vertex-disjoint doubly marked pairs if T=0. No claim of a contradiction follows.

Independent arithmetic check: the m=15 minimum is attained for a=72,…,78 and gives E≤9; m=16 gives E≤2. The mod-seven rank argument restricts the actual neutral Gram, not a hypothetical real orthogonal representation. The value 37,774 is conditional on T=0 and the pure-337 lower B≥89,407.

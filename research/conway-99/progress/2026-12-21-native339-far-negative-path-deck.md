# What a native unit 339 can hide far from its positives

Zhang, Yongxian

Work on the final rank-38 face, in the original (native) lattice. Let (H) count native 222 Hoffman cocliques and (T=C_{1,23}-99) count the nonstation native 123 fields. Let (g) be a genuine charge-three field of cost 39, with three positive sites (P) and 36 negative sites (N), not a literal triangle station. Its positive-edge count (e) is zero or one: the native neutral field D_P−g has cost 42−14e; e=2 would give the absent native 014, while e=3 gives g=D_P. In the case (T=0), the positive-edge inventory implies (e=0). Its far-negative set is (B={x ∈ N:d_P(x)=0}). Each negative site has (2+d_P(x)) neighbors in (N), so (G[B]) has maximum degree two. The following are necessary restrictions, not a proof that no such (g) exists.

For (X ⊆ B), of size (r) and inducing (s) edges, take (D_U=Σ_{x ∈ U}D_x), where (D_x=3e_x-1_{N(x)}). For integer (m) let
```
 y=D_P-(m+1)g-D_X-m𝟙.
```
This is a native field, of charge (6m-r) and cost (2(r-6m)^2+42-14e+7r-14s). Expand using (D_x^2=23), (D_xD_z=2-7[x∼z]) for distinct sites, (D_xg=7g_x+6), (g^2=39), and (Σ D_x=-11). In particular (D_Pg=39, D_Xg=-r, D_PD_X=6r). At the four sorts of sites the values of (y) are:
* (2-2m-d_P) on (P);
* (d_X-2) on (X);
* (1+d_X-d_P) on (N ∖ X);
* (d_X-d_P-m) at zeros of (g).

No far triangle is possible: for such a triangle (R), (-𝟙-g-D_R) would be another raw native 339 (charge three, cost 39) with a negative double at each of the three old positive sites, contradicting the raw 339 defect bound (at most one negative double). For the other tests below take (m=1). Native neutral cost 14 is absent, charge-two cost 22 requires a Hoffman coclique, and the only nonunit original 123s are the station vectors.

If \(H=0, e=1\), four path sites give a native charge-two cost-22 field; hence there is neither (P_4) nor a longer path, nor a cycle of length at least four (if the four sites induce (C_4), the cost is eight). Two (P_3) components give neutral cost 14. Thus all far components are paths of at most three sites, at most one of size three.

If \(H=0, e=0\), (C_4) gives charge two, cost 22; (C_5) gives charge one, cost nine; an induced (P_6) gives neutral cost 14. Consequently the only possible long cycle is (C_6). A five-site path yields charge one, cost 23. If it is a single station (D_z), the path endpoints have field value (-1) and its interior has value zero, so (z ∉ X) and sees precisely the two ends in (X). No site in (P) has value three. If (z) were a zero site, its value would be (2-d_P(z)-1≤1). Hence (z ∈ N ∖ X), and (3=1+2-d_P(z)) forces (z) far. It completes the path to a six-cycle. The six-cycle is an entire negative component: its six vertices are far and each has only two negative neighbors.

For a far (C_6=X), (y=0) identically by the cost formula. Every other negative vertex then has (d_P=1). Since (P) is independent, for each opposite pair (p,q ∈ P), its two common neighbors must be zeros (neither positive nor negative). They are not adjacent: the two shared vertices already have two distinct common neighbors. These four sites make an induced square (R). The field (h=D_R-g) has charge one, cost (60+39-2(7·2+4·6)=23). At the two old zero sites (h=+1), so (h) is not a station and must be a genuine native 123. Different positive pairs in (P) yield different (h): (D_R) is (+1) precisely on its square, nonpositive elsewhere. This forces (T≥3).

In particular, when \(H=T=0\), every genuine nonliteral native 339 has independent positives and its far negatives are disjoint paths of at most four sites. Two four-site components would give (r=8,s=6), hence charge minus two, cost 22, impossible. Its far negatives contain at most one (P_4). Every pair of its positive sites has at most one common zero, by the same square test. This last restriction uses (T=0) only, not (H=0).

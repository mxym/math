# The last m=4 spectrum is impossible: open witnesses must agree under the ordinary involution

Zhang, Yongxian.

**Theorem.** On the selected rank-42, determinant-49, no-Fano N333=412, (M,S)=(0,1), E=C=212, u=35, m_native=1, real defect rank 7 case, an anchor p with exactly four ordinary neighbors cannot have negative sign. The [initial five negative-shore signatures](https://github.com/mxym/math/commit/7f42e54e68f23f1c2106af4b3c03ec7568fb562f) consisted of two m=2 signatures (subsequently excluded [here](https://github.com/mxym/math/commit/da40ec87a0bdeaf2af93189abb8067b9edf55aad) and [here](https://github.com/mxym/math/commit/5f8972fdf7e5961fd754f231c289a748d5368637)), two m=3 signatures ([both excluded](https://github.com/mxym/math/commit/da3a196bdeb7e63fe9a2251223a08c58299e0a34)), and the last m=4 signature considered below. Here m counts low neighbors on C, not copies of the native anchor. This is not a claim that the selected E212 class, rank 42, or the Conway graph itself is excluded.

Write X for the 36 physical sites, O for the 63 ordinary sites, C=N_O(p) and F=f(C), where f is the actual ordinary involution. On m=4 the disjoint four-sets C,F are independent; every C_i and F_i has exactly three neighbors in X, and `S(C_i)=N_X(C_i)={p,U_i,R_i}` with p~U_i but p not adjacent to R_i. The U's are distinct p-local sites, all R's are remote. A remote can occur at most twice since the nonedge p,R has two common neighbors. Let b be the number of disjoint doubled-R pairs: b=0,1,2 a priori. The [four-arm theorem](https://github.com/mxym/math/commit/dfa41d900b809ce218ed1ae0da3fa84dbcfee701) excludes all neutral repeats and shows that two positive repeats cannot coexist, hence **b≤1**. We give a single signed-topology-independent argument forcing **b≥2**, a contradiction. No separate z-local, v-local, k=3 or k=4 classification, numerical price, or assertion that f permutes X is needed in this final step.

**1. Localization of open pairs.** An open pair is a nonadjacent pair in X with exactly one common neighbor in X. It has a unique ordinary common neighbor, its witness. The preceding [28-open-pair bound](https://github.com/mxym/math/commit/b9f0ae5cc2d493f5eff2d710d94a3f95a3e0fa6d) applies on the entire m=4 signature. For o in O let ℓ(o) count the pairs it witnesses. Set L=A_X and v_o=1_{S(o)}. Adjacent members of S(o) already have their unique common neighbor o. Any nonadjacent pair in S(o) has at most one common neighbor in X. Consequently
```
2ℓ(o)=v_oᵀL²v_o−v_oᵀL1_X.
```
The [ordinary orthogonal extension](https://github.com/mxym/math/commit/dfd01a4649180c373529e26c86bdbeefd6eb6cf0) fixes 1_X, commutes with L, and sends v_o to v_f(o). Thus **ℓ(f(o))=ℓ(o)**. In particular, at most 28 ordinary sites can witness even one open pair, and their set must be f-invariant.

**2. A set already forced to witness.** Let c_x=|N(x)∩C|, d_x=|N(x)∩F|, and Z_C={o∈O:c_o=0}, Z_F={o∈O:d_o=0}=f(Z_C). For o∈O−C, the nonedge p,o has two common neighbors, of which c_o are ordinary and the other 2−c_o are in N_X(p). Exactly 6−b such o have c_o=2: each of the six unordered C-pairs shares p; the b pairs already sharing a remote have no further common neighbor, and each other pair has a unique further ordinary common neighbor (their physical footprints share only p). None of these 6−b common neighbors can serve two C-pairs since c_o≤2. The 59 ordinary sites outside C have total c-degree 44, as each of the four C-points has 11 ordinary neighbors and C is independent. Solving the two elementary counts, 21−b have c=0, 32+2b have c=1, and 6−b have c=2. All four C-points also have c=0, so |Z_C|=25−b.

Every one of those 21−b sites with c=0 outside C witnesses a pair of physical p-neighbors: its two physical common neighbors with p are not adjacent, since otherwise their edge would have both p and o as common neighbors. They form an open pair with physical center p, ordinary witness o. Moreover every C_i with unshared R_i witnesses (p,R_i), whose other common neighbor must be physical because R_i meets exactly one member of C. These 4−2b witnesses are distinct and lie in C. Put B equal to these sites together with the first 21−b sites; **B⊆Z_C, |B|=25−3b**. The only excluded members of Z_C are the 2b C-points of the repeated arms.

**3. The two counts disagree.** Write g=e(C,F), and let a=|Z_C−Z_F|=|Z_F−Z_C|. Because ℓ≥1 on B and f(B) and the total is at most 28, `|B−f(B)|≤28−(25−3b)=3+3b`. Every member of (Z_C−Z_F)∩B belongs to B−f(B). Of the 2b other Z_C sites, only those with an F-neighbor can belong to Z_C−Z_F; they are C-points, so at most min(2b,g) qualify. Therefore
```
a ≤ 3+3b+min(2b,g).
```
There are 38+b ordinary sites with c>0, so at least 38+b−a have both c,d positive. Each contributes at least one to their dot product. On the *whole graph*, symmetry and A²=12I−A+2J give exactly
```
Σ_x c_x d_x = 1_CᵀA²1_F = 32−g.
```
All terms are nonnegative. Combining the bounds yields `35−2b−min(2b,g)≤32−g`, or `3+g−min(2b,g)≤2b`. For b=0 or b=1 this is impossible, since its left side is at least 3. This completes the last signature and hence the stated selected negative-center theorem.

Run `python3 -I -B verify.py` for the finite inventory arithmetic and the two impossible b rows; the proof of the witness equality is algebraic as above and the exact spectral prerequisite has its own replay in the linked open-budget theorem.
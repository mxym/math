# An exact joint ledger for all mixed angle-eight and intersection-three pairs

Zhang, Yongxian

Assume the selected rank-42, determinant-49, no-Fano {026,228,230} face with G333=412, (M,S)=(0,1) and the same hypotheses as the [signed-sector transfer theorem](../2026-12-25-rank42-n412-022-333-sector-transfer/README.md). With the actual unoriented pair counts defined below one has
```
 56(C8+J3)+28(C1+J10)+14 C5+||V||_F² = 786576−224ab.
```
In particular **C8+J3 ≤ 14042−4ab** throughout this face. The count is not an equality after discarding terms and is not a nonexistence proof. It supersedes the much weaker sum of independent per-object caps as a global estimate; those caps remain useful locally. The separate C8 bound below serves as a check, not the strongest joint result.

## Actual inventories and signed versus unsigned sums

A mixed pair consists of one of the **110 unoriented** actual norm-22 axes q and one of the **412 actual sets** U. Let C_j count it once when |q·r_U|=j, where r_U=1/3·1−1_U. Reorienting an axis or residue for a calculation does not add another pair. Let J_k count unordered pairs of *different* true 333 sets whose intersection has size exactly k. Thus J3 and J19 are different; this argument never replaces them by their sum. Put n=(a,b,b,a), a+b=55, u=ab. Sector i contains n_i oriented representatives of unoriented 022 axes and s_i=n_i+24 true 333 sets in **each** of its two opposite signs. Write P_i for the sum of the actual r_U in the positive signed sector and N_i for the corresponding sum in the negative signed sector, without individually changing their 99-coordinate values. The i-th rows of F,T,V are the oriented axis sum, P_i−N_i and P_i+N_i respectively. The previously proved T=(2K−4I)F has symmetric K with K²=2I; on distinct nonperpendicular directions K_ij is the signed orientation of the residue ±2, and it is zero on equal or perpendicular directions.

Let B=Σ 2 n_i s_i=17380−8u, the number of same-projective-direction mixed pairs, and X=Σ s_i²=13634−4u, the number of opposite-signed same-direction unordered 333 pairs. Each of the latter has exactly one positive and one negative end and therefore requires no factor two. Physically normalized products of two equal oriented directions have residue 1, perpendicular 0, and all other direction pairs ±2 modulo seven. The mixed absolute product is at most eight. Therefore |q·r|=1,6,8 is possible *only* in the same projective direction. After orienting both factors into the positive direction its possible lifts are 1, −6, 8. Thus
```
 C1+C6+C8=B,              tr(F Tᵀ)=B+7(C8−C6).
```
Across nonperpendicular unequal directions, K_ij times the oriented mixed product takes only the values 2 and −5. Each mixed pair here has ordered *sector labels* (022 direction i, 333 direction j), not two physical orders. The number of these pairs is Σ_{K_ij≠0} 2 n_i s_j =16u+10560, so
```
 tr(K F Tᵀ)=32u+21120−7 C5.
```
Write S0=||F||_F² and D=tr(K F Fᵀ). By T=(2K−4I)F the two traces are 2D−4S0 and 4S0−4D. In particular S0−D=(32u+21120−7C5)/4. The true physical unsigned centroid norm ||V||_F², unlike S0, must not be silently replaced by zero.

For the actual opposite-signed same-direction 333 pairs, the product is −1 modulo seven and the full intersection spectrum implies precisely k=3,10,17. No other sector pair can have these k. Actual products are −8,−1,6 because r_U·r_W=k−11. Consequently
```
 J3+J10+J17=X,
 (||V||_F²−||T||_F²)/4 = Σ_i P_i·N_i = −X+7(J17−J3).
```
The latter is the elementary polarization identity on the actual positive and negative sums. These two identities give 56J3=24X−28J10+||T||²−||V||². Likewise from the mixed identities 56C8=24B−28C1+8D−16S0. As ||T||²=24S0−16D, addition gives
```
 56(C8+J3)=24(B+X)−28(C1+J10)+8(S0−D)−||V||².
```
Substitute the cross-sector trace and B+X to get exactly the displayed joint ledger.

## A positive price for the unsigned centroid

At any of the 99 graph sites x let m_i(x) count actual 333 memberships from either signed sector of direction i. The parity theorem in the cited transfer proof says that T_i(x) is even: the positive and negative populations are equal and their coverage difference is (up to sign) T_i(x). Hence the *sum* m_i(x) is even too and Σ_x m_i(x)=66s_i. Now V_i(x)=2(s_i/3−m_i(x)/2) with all m_i(x)/2 integral and each row centered. If 3∤s_i, a centered 99-vector with coordinates in 1/3+Z or 2/3+Z has squared norm at least 22: nearest integers under the prescribed sum give 66 values of absolute size 1/3 and 33 of size 2/3. More explicitly the minimum occurs with each two entries differing by at most one, since shifting an integral unit between more widely separated entries decreases their squared sum. Thus ||V_i||²≥88 in each such direction. As a+b=55, at least two directions qualify; more precisely ||V||²≥176([3∤a]+[3∤b]). Integrality of C8+J3 yields the asserted bound (and a further three units of saving if both a and b are nonmultiples of three).

A separate direct bound is C8≤floor(7436−24ab/7): write Q=2S0−D as the sum over the four unoriented nonperpendicular pairs of ||F_i−K_ijF_j||². The cited result proves each genuine neutral difference is nonzero of norm at least 22, so Q≥88. From the mixed trace, 7C8=3B−Q−7C1/2, yielding the claim. This is strictly a same-projective-direction estimate and includes both actual signs of 333.

Run `python3 -I -B verify.py` (standard library). It enumerates all residues and allowed absolute products, shows both signs of 333 are counted exactly once in each pool, checks all 56 populations, verifies the symbolic eliminations by coefficient arithmetic, and independently minimizes the 99-site centroid rounding cost. The physical signed-transfer identity is an input theorem, not asserted on the basis of this scalar replay.

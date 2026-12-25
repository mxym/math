# Exact physical transfer from the four signed 022 centroids to the 412 equitable 33-sets

Zhang, Yongxian

Assume the selected rank-42, determinant-49, no-Fano G333=412 endpoint with (M,S)=(0,1), no 222, unique extra 123, G335=G444=0 and the short-shell absences listed in the [two-axis statement](https://github.com/mxym/math/commit/ba3316cdac81b4405acae1c5889dda0530384fac). This concerns **all** its 110 genuine 022 lines and 412 actual equitable 33-sets; there is no angle-nine or common-blank hypothesis. It is not an exclusion of the endpoint.

In the signed 022 circle, orient each line once in the four auxiliary directions
```
c1=(1,2), c2=(1,5), c3=(2,1), c4=(2,6).
```
Let F_i be the sum of its oriented 022 fields in c_i. For a 33-set U use r_U=1/3·1−1_U, the centered version of its actual charge-three field −1_U. Let T_i be the sum of r_U with residue c_i **minus** the sum with residue −c_i. Thus the 333 centroids use actual signs, not independently chosen multiplicities; the constants cancel. Both r_U and q are real neutral −4 eigenvectors of square 22. The former are rational, not generally integral neutral fields. For distinct U,V, r_U·r_V=|U∩V|−11; q·r_U=−Σ_U q. Two distinct such U do not give the same ray: equality of the indicators forces the same set, and two r_U cannot be opposite by their coordinate values. No r_U is ± an integral q.

The [literal signed sector identity](https://github.com/mxym/math/commit/4e9f2e1081a3a3d8e1e36f8f0980f466936a93fb) assigns 022 oriented populations n=(a,b,b,a) in the four written directions, a+b=55. The 333 positive-charge populations in c_i **and separately in −c_i** are n_i+24: both circles use 6c²=2 (mod 7) and have the same primitive signed deviation, with respective means 27.5 and 51.5. In particular after orienting every ray to its chosen direction, the 333 line populations are m_i=2(n_i+24) and the combined populations 3n_i+48. Physically normalized products are congruent to 3c·d mod seven: centering subtracts 11 AB/9 from a physical product in charges A,B, exactly as in the [distance identity](https://github.com/mxym/math/commit/81df9236fd992ac2fcceac867f91ac3cab0d3abd). Here 6/9≡3. The [022 angle bound](https://github.com/mxym/math/commit/1028e5e7a0436cc2499331d116bc52a230aa6dbe) is nine, the actual 333 intersections are in {3,4,5,6,9,10,11,12,13,16,17,18,19,20}, and the mixed absolute product cannot exceed eight: translate −1_U by ±q; absolute nine gives absent 337, ten gives absent 335, larger gives cost below 33.

## The literal 99-coordinate identity

With F,T regarded as four rows of 99 real coordinates,
```
        [ 0 −1 −1  0 ]
    K = [−1  0  0 −1 ],      K²=2I,
        [−1  0  0  1 ]
        [ 0 −1  1  0 ]

    T=(2K−4I)F.
```
Here K_ij records the sign of the residual product ±2 across the two perpendicular line pairs; the two perpendicular pairs are {1,4} and {2,3}. Every site belongs to an even number of actual 333 sets in **each** antipodal line; T_i(v) is an even difference of its two signed-sector coverage counts. The four 022 rows are not required to vanish. The homogeneous linear certificate has no further rational relations on their four coordinates considered alone.

### Physical coefficient certificate

Fix any of the 99 actual vertices v. Let L(A,t;c,j) count the actual fields g with charge A, square t, signed residual c and value j at v. Work with X=L(c,j)−L(−c,j); isotropic c=0 contributes zero without an assumption about the extra 123 at v. All nonzero-sector totals of opposite sign agree on this face, including in positive charge by the signed deviation theorem quoted above. Hence Σ_j X=0. Neutral sign reversal gives F_i(v)=X(0,22;c_i,1); equal opposite 333 counts and their negative-indicator form give T_i(v)=−X(3,33;c_i,−1).

To identify equal actual counts use true translation by l d_v and the charge-folding shift e·1: e=floor((A+l+4)/9). The translated charge, square and coordinate are
```
A'=A+l−9e,  t'=t+23l²+2l(7j+2A)−22(A+l)e+99e²,  j'=j+3l+e.
```
Both translations preserve the auxiliary residue; global negation negates both coordinate and residue. Check l=−5,...,5, imposing the short-shell absences and the station inequalities (9j+A)²≤4(9t−11A²), t≥j²+min of the squared sum of the remaining 98 integers of sum −11A−j. Unit 022/026/228/230 and negative-indicator 333 obey their stated coordinate ranges. These are necessary conditions; using a finite translation radius only merges counts when there is a true bijection. At the three tested theta shells 9t−11A²≤378, so −5≤j≤5 covers the physical projection. The signed-antipodal involution on the translated keys gives 376 retained difference coordinates. A fixed orbit of the involution has zero difference.

We subtract the genuine shell-harmonic equations for auxiliary gluing g and −g using the same physical test direction. These two are both isometries of the anisotropic plane; no graph automorphism is assumed. In the known four-dimensional auxiliary shell data, put c=g((w_1+5w_2),(w_3+5w_4))/scale modulo seven, with scale=1 or 3 as in the [signed-sector certificate](https://github.com/mxym/math/commit/4e9f2e1081a3a3d8e1e36f8f0980f466936a93fb). The contribution of the test direction is (9j+A)Y+3(w·h)/scale with squared length 252Y²+9hᵀGram h, as in the [single station proof](https://github.com/mxym/math/commit/70c553e406f1aab7019c9c1766b3397bea71b05c). After subtraction its multiplicity is X(A,t;c,j) times the usual factor 1+[A≠0]. All rows used are genuine; they need not exhaust every possible test direction. Coefficients and row operations are integral. The independent-row totals after sector sums and degrees 2,4,6,8,10,14 are 116,172,236,308,352,360,360.

The supplied integer kernel has 376 rows and 16 columns. The checker multiplies the 360 original integer rows into it, obtaining zero exactly. A prime only certifies independence of these selected original rows. Hermite normal form of the kernel transpose is I_16, so its column parametrization has no missing integer points: an integral vector in the rational column span has integral parameter coordinates. Finally the checker multiplies each of the four physical F,T rows into this same kernel and verifies the displayed transfer, not just one numerical solution. All site assignments of an actual graph must satisfy it.

## Exact consequences for the three whole-graph angle inventories

Let D_j count distinct unordered 022 pairs at absolute angle j, C_j count mixed 022×333 pairs there (one of each), and Z_j count distinct unordered 333 pairs there. Put u=ab. Then
```
C5      = 16u−1760  + 8(D9−D5−D8+D6),
C6−C8   = 7260−8u   + 8(D8−D6) + 4(D5−D9),
Z8−Z6   = 9818−24u  +24(D8−D6) +16(D5−D9),
Z9−Z5   = 32u−27776 +24(D9−D5) −32(D8−D6).
```
Here Z8 counts precisely intersections 3 or 19, Z6 intersections 5 or 17, Z9 intersection 20, and Z5 intersections 6 or 16. Thus the formula connects to the [true intersection-three inverse stock](https://github.com/mxym/math/commit/f3d2e6620de62cde6ff6ed63f27bf8b3c60008ea) but does not silently identify three with nineteen. Every mixed angle eight translates its 333 by the correctly oriented 022 to a true 339, not necessarily injectively. The much larger 343 shell at mixed angle six is distinct.

For details let G=FFᵀ be its 4×4 Gram. Counting in equal oriented sectors (values 1,8,−6) or across nonperpendicular sectors (multiply by K_ij to get 2,9,−5) gives
```
tr G=8360−4u+14(D8−D6),     tr(KG)=16u+14(D9−D5).
```
For the mixed diagonal tr(FTᵀ), the unit baseline is Σn_i m_i=17380−8u and its adjustment is 7(C8−C6). For tr(KFTᵀ) the twice-per-pair baseline is 2(16u+10560), adjustment −7C5: the sum over ordered *sector indices* includes one term per mixed pair, not two orders of each actual pair. Correspondingly tr(TTᵀ) has baseline 63188−16u, adjustment 14(Z8−Z6); tr(KTTᵀ) baseline 64u+121344 and adjustment 14(Z9−Z5). Substituting T=(2K−4I)F and K²=2I gives the four identities.

In fact **at least 1,644 more actual mixed pairs have absolute angle six than eight**. Namely
```
7(C6−C8) = 17380−8u + 2 Σ_{i<j:K_ij≠0} ∥F_i−K_ij F_j∥² .
```
These are four genuine, integral neutral fields. Their residues are n_ic_i−K_ij n_jc_j. The two directions in each term are independent over F7, and n_i,n_j are a,b with a+b=55≠0 mod seven, so none of the four fields is zero. Each has square at least 22. As u≤756, the right side is at least 11508=7·1644. This is a lower bound on a true difference of whole-graph stocks and does not assert that equality or the endpoint occurs.

Run `python3 -I -B verify.py rank42-one-fano-rich.tar.gz` (Python, NumPy, SymPy). Use the [pinned source archive](https://github.com/mxym/math/blob/2b6a274df0a988b4701d0367b72dd661968ee9f5/research/conway-99/progress/2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz), SHA-256 7f02f4e96647a2794fee89326a8fa68d013add64c80161d0d456faf27cbd895b. No network or LP solver is used in the replay.

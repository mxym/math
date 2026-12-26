# At physical price 170, the N412 defect requires at least four real directions

Zhang, Yongxian

On the selected rank-42 determinant-49 {026,228,230}, no-Fano N333=412, (M,S)=(0,1) face with the established short-shell hypotheses, put F=QQᵀ for the 110 true 022 axes. Write D₀=3I−A and K=F²−112F+441D₀+49J. Its physical price is E=tr K, not merely the sum C of minimum prices of the site residues. We prove
```
 E=170  ⇒  rank_R K≥4.
```
Thus a graph at this price would require at least **four independent ordinary integral −4 eigenvectors** supported on the common defect sites. This is not exclusion of E=170, of C=170, of the selected face, or of the graph. Rank two is already excluded by the [binary theorem](https://github.com/mxym/math/commit/587a3c7630e0891268ab0cbca1b90d3e18138ab1); here we exclude all real rank three.

## Physical inputs and the ternary spectrum

Suppose W=(im_Q K)∩Z⁹⁹ has rank three and H is an integral basis matrix. Use the binary theorem's saturated-plane argument in three columns: there is an integer left inverse of H; G=HᵀH is positive integral even with minimum 22 and no vector of square 24; K=HLHᵀ for an integral symmetric even-diagonal L. In this basis the integral G-self-adjoint B=(F−56I)|W obeys B²−49I=LG. The complement of W in the real 44-dimensional −4 space has B eigenvalues ±7. Therefore for h=tr B, q the second characteristic coefficient and z=det B,
```
 tr B²=170+3·49=317,    q=(h²−317)/2,
 |h|≤√951,   (h+44)/7 is an odd integer,   |z|≤(317/3)^(3/2).
```
Here tr(F−56I) on the full 44-space is −44. Write f(t)=t³−ht²+qt−z; f has three real roots and det(LG)=f(7)f(−7)≠0.

The modular plane P=im Φ is nondegenerate with ΦᵀΦ=I. It is contained in W mod 7 because K≡ΦΦᵀ. The restriction of the physical dot product to W mod 7 has rank **exactly two**: every neutral integral field has a native two-dimensional residue, with all dot products congruent to the normalized residue pairings by the [saturation and frame theorem](../2026-12-25-rank42-n412-global-022-angular-frame/); P accounts for both dimensions. Hence W mod 7 is the direct sum of P and its one-dimensional radical. B is −I on P and zero on this radical: it preserves both summands, B²≡K acts as zero on the radical, whose dimension is one. In particular B+I has image the radical and acts identically on it. Thus z≡0 mod 7 and 1+h+q+z=det(I+B)≡0 mod 49. The last divisibility follows from reduction of I+B having rank one. Both det G and det L are divisible by 14: modulo two these odd-order even forms are alternating, and modulo seven both have rank two (for L use K=HLHᵀ and the split injection H). All this is necessary; no converse or graph symmetry is assumed.

## Exhaustive reduced integral Gram domain

Choose a shortest vector of W, of square a, as first basis element. It is primitive. Project W orthogonally along it and Gauss-reduce the resulting binary lattice. Lift the two projected basis vectors by nearest multiples of the first and choose their signs to make 0≤f,e≤a/2. Write
```
 G = [[a,f,e],[f,b,d],[e,d,c]],      D=det G,      u=ab−f².
```
Then a≤b,c; the projected squares are α=u/a and γ=c−e²/a≥α, with twice the absolute projected product at most α. Consequently
```
  2|ad−ef|≤u,    4aD≥3u²,    64D≥27a³,
  (ab−f²)c=D+ad²+be²−2fed .
```
Indeed D≥3aαγ/4≥3aα²/4 and α≥3a/4. These give a complete finite domain for each positive divisor D of |f(7)f(−7)|; here f(t) denotes the characteristic polynomial, not the Gram entry. Test even diagonals, the minimum and square-24 exclusions on the indicated finite subset of short basis combinations. The normalized rank-two quotient over F₇ is anisotropic, hence the quadratic form has exactly one projective isotropic point, its radical r. The checker verifies the whole 57-point projective domain. It retains 99 choices of spectrum and determinant, 85 distinct determinants, **1,519 reduced Gram candidates**, or **1,608 spectrum-labelled entries**. Multiple representatives can be retained without affecting coverage.

## All possible operators in those bases

For the j-th column v of B, G-self-adjointness gives vᵀGv≤317 G_jj (the largest squared real eigenvalue is at most tr B²). This implies v_i²≤317 G_jj adj(G)_ii/D. Modulo seven v+e_j must be a multiple of the computed radical r. Enumerate all such first and second columns, imposing (Gv₁)₂=(Gv₂)₁. Then tr B prescribes the last diagonal entry. Two independent linear equations from self-adjointness prescribe the other entries of its third column, with denominator u>0. Keep only integral solutions, the specified square trace and determinant, (B+I)r=r mod seven, and an integral symmetric even L=(B²−49I)G⁻¹. The sole spectrum/determinant left is
```
 (h,q,z,det(LG),D)=(5,−146,−448,−419832,14994).
```
Just two basis entries remain. Both have (a,b,c,f,e)=(22,30,36,11,9); their d values are −6 and 15. For the former L has rows (6,−1,−2),(−1,2,3),(−2,3,2); for the latter (6,−1,1),(−1,2,−3),(1,−3,2).

## The actual 99-row contradiction

For a physical basis row xᵀ=(x₁,x₂,x₃), the projection bound is xᵀG⁻¹x≤4/9: W lies in the real −4 eigenspace with orthoprojector (3I−A+J/9)/7 and all its diagonal entries are 4/9. In particular |x_i|≤sqrt(4G_ii/9). Its actual diagonal e_x=xᵀLx equals its minimum radial price c_(e_x mod 7), where c=(0,8,16,10,18,12,6). This uses [C≥170 and E≥C](https://github.com/mxym/math/commit/1b0c07f6f256d866e063ad2b587a865c6b1ff456), so it is valid at the entire **physical** E=170.

For each tested nonzero coefficient t, Ht has neutral square tᵀGt and site value t·x. A suitable signed station translation has charge ±1 and square tᵀGt+23−14|t·x|, which cannot be below 23 or equal to 25,27. Neutral fields of squares 22,26,30,32 are unit by this same station translation and the stated raw absences (and the charge-one 21 absence). The verifier uses only the 124 nonzero t in {−2,…,2}³ and tests all possible site rows up to simultaneous sign. Exactly nine nonzero rows survive for each basis.

For d=−6 put y=(0,4,−1,−4,2,−3), and for d=15 put y=(0,4,−1,−4,−1,3). On every surviving row, including zero, the dot product with (x₁²,x₂²,x₃²,x₁x₂,x₁x₃,x₂x₃) is ≤0. Summing over physical rows instead gives y·(a,b,c,f,e,d)=**76** in either case. This strictly excludes both remaining entries.

Run `python -I -B verify.py` (NumPy; integer arithmetic throughout). No optimizer, graph sample, spectral tolerance or preclassified ternary lattice list is used.

Independent cold replay: PASS, 99 determinant/spectrum entries, 1,519 Grams, 1,608 spectrum-labelled tests, two final matrices and strict margin 76 for both. A separate integer range audit of the enumerated input domain bounds the largest Gram entry by 94 and conservative intermediate products/sums by 596,289,143,808 (<2^63), including the provisional third-column solve.

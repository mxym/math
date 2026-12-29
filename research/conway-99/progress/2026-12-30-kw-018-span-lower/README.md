# The genuine 018 span has at least 27 real dimensions on the mixed kw support

Zhang, Yongxian

Consider a hypothetical rank-38 SRG(99,14,1,2) on the mixed four-family support **kw** (genuine 018,024,026,230; no other family among the twelve tested markers). Let N,T count unoriented genuine 018,026, and J count the original-native Hoffman 22-cocliques. Then the **genuine 018 lines span at least 27 dimensions** in the real 44-dimensional eigenframe. Every centered native coclique is orthogonal to every 018 on this support (no 226), so their real span has dimension **at most 17**. Together with the published [lower dimension eleven](https://github.com/mxym/math/commit/83eb481c7448ca8763dbf3bf4c00fa72cbc231c6), the same exact kernels improve the numerical windows to N≤2798 and T≥53727. This is not an exclusion of kw.

**Two exact signed finite kernels.** The [rank-38 neutral quotient](../2026-12-21-rank38-016-root-budget/README.md) is the nondegenerate dimension-six square-determinant form over F7. Model it as the ordinary dot product. Each signed genuine 018 reduces to a norm-four vector, since 18≡4. For two such vectors the relation j is their scalar product modulo seven unless they coincide (j=7) or are opposite (j=8). Orthogonal transformations act transitively on each ordered relation: for the two dependent cases extend the isometry of the one-space, otherwise the one between the two ordered spans, using Witt extension also in the degenerate two-space cases. This is not an injectivity assertion for the physical lines.

On the full 16,856-point sphere put W_xy=w[j(x,y)] where the two possible integer w are
~~~
[0,0,417,208,−208,−417,0,10000,−10000]
[0,283,0,−200,200,0,−283,10000,−10000].
~~~
W is symmetric and odd in either argument. Thus W² is positive semidefinite, constant on the nine relations and odd as well. Summation over all 16,856 possible middle points for one representative of each relation gives the exact primitive rows (divide all entries by their common positive gcd):
~~~
[0,0,25534161,12767089,−12767089,−25534161,0,612820528,−612820528]
[0,226400,0,−160089,160089,0,−226400,8004450,−8004450].
~~~
Use these normalized at j=7, and also the constant kernel 1. No numerical claim about eigenvalues is used. Pullback of a PSD kernel under any map is PSD, even with repeated and opposite images.

**Real kernels and actual counting.** On the real norm-18 fields in a span of dimension at most D, use the normalized zonal spherical harmonic kernel P_m on the sphere of dimension D−1 (embedding by zeros is allowed). It has P_0=1, P_1(x)=x, and (m+D−2)P_(m+1)=(2m+D−2)xP_m−mP_(m−1), with positive normalization P_m(1)=1. Its positive semidefiniteness follows from the sum of products of an orthonormal basis of degree-m spherical harmonics (addition formula). The entrywise product with the finite kernel K is PSD. Match the harmonic parity to K, so that reversing an actual 018 changes neither the pair value nor the bound. Orient each individual pair at nonnegative product i only for evaluating this sign-invariant value. With a_i counting all unordered distinct physical pairs at absolute scalar product i, and c_i the collinear-residue subcount in that class, the all-ones quadratic form is
~~~
N + 2 Σ_i P_m(i/18) K[i mod 7] a_i
  + 2 Σ_(i∈{3,4,10}) P_m(i/18) (K[σ_i]−K[i mod 7]) c_i ≥ 0,
σ_i = 7 if i≡4; otherwise 8.
~~~
These are precisely the existing original-coordinate same/opposite corrections (see the lift in [three-stock whole rank](../2026-12-26-rank38-three-stock-whole-rank/check.py)). Products above ten and the absent angles are not new variables. The i=3 and 10 opposite-residue cases are *not* conflated with i=4. Distinct physical parents with the same residue are retained in full.

**Exact contradiction.** Suppose the real dimension of the actual 018 span is ≤26. Four added rows suffice: D=26, first and second finite kernels times P_1, and the constant times P_2 and P_4. The 170-term rational certificate yields −1 as a sum of nonnegative multiples of established inequalities and signed multiples of equalities. In addition to the complete kw model from the cited dimension-eleven proof it uses the [024 two-ruling face](https://github.com/mxym/math/commit/c85d3f548fd0cd5298e79d1b6a7ff349c81ab998): for each unit 024 axis with m splittings and within-axis pair counts y,z, the face −21m+2y+9z≤0 holds. Summing over actual axes gives 21a6−2Y−27Z≥0 (a three-equal-root box contributes three). The finite fiber enumeration, including m=8, is in that proof. No lower bound on the native dimension is needed for the 26-dimensional contradiction itself.

Conversely the previously established native eleven-space puts the genuine 018s in at most 33 real dimensions. Three independent rational certificates at D=33 give J>13.437, N<2798.142, T>53726.431, respectively; use integer axis counts. No global dimension equality, assertion about every 27-element subset, or construction is intended.

Run `python3 -IBu verify.py` in the full repository (or pass the six paths specified in the native dimension-eleven proof). The separate finite arithmetic check is `python3 -IBu finite.py`. Python standard library only.

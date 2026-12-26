# Every 35-site seven-mode support has at least 115 more edges than triangles

Zhang, Yongxian

Let S be *any* 35-vertex subset of a hypothetical SRG(99,14,1,2) supporting seven independent real −4 eigenfields. Write e,T for its internal edge and triangle counts. Then
```
115+T ≤ e ≤119.
```
In particular T≤4. There is no rank, automorphism, frame, residue, or Fano hypothesis. This excludes the entire former e−T=114 boundary; it does not rule out the 35-vertex support or solve existence.

**1. Square-defect variation (general graph lemma).** Put d_x=deg_S(x), M=Σ_x d_x² and C the number of unrooted unoriented 4-cycles in S. Consider the non-triangular unordered two-edge paths with specified middle vertex. Each of their end pairs is nonadjacent and has exactly two distinct common neighbors in the whole graph. Its other common neighbor either closes a 4-cycle in S or lies outside S. The number of paths in the latter case is
```
m=(M−2e−6T)/2−4C .
```
Indeed a triangle discards three centered wedges and each 4-cycle consumes four. No 4-cycle has a diagonal, because its diagonal endpoints would be adjacent with two common neighbors. On an edge xy let t_xy∈{0,1} indicate an internal triangle, c_xy count internal 4-cycles through that edge, and m_xy count the missing paths using it. On the x and y ends of this edge, the numbers of nontriangular edge extensions are d_x−1−t_xy and d_y−1−t_xy. The c_xy successful square extensions on either side are in bijection; each extension supports at most one square. Therefore
```
m_xy=d_x+d_y−2−2t_xy−2c_xy ≥ |d_x−d_y|,
Σ_{xy edge}|d_x−d_y| ≤ 2m.
```
More precisely the degree-parity cut, as an F2 edge set, is the symmetric difference of the edge pairs of the m missing paths. The integer inequality is stronger here.

**2. Every physical degree cut has a spectral price.** For a subset U⊆S put b=|U|, q=Σ_U d_i, w=q−3b and n=|S|. Its edge cut h inside S has parity q. The graph matrix 3I−A+J/9 is positive semidefinite (its eigenvalues are 0 on the constant and +3 spaces, 7 on the −4 space). Substitute the vector which equals 1_U+s1_S on S and zero elsewhere. Writing D=n²−9(2e−3n)>0, positivity of the resulting quadratic for every real s gives
```
h ≥ w−b²/9 + (9w−nb)²/(9D).
```
Take its maximum with zero, the ceiling, and then round up to the parity of q. Do this for every U_j={x∈S : d_x≥j}. The sum of the cut sizes h_j is exactly Σ_edges |d_x−d_y|, since an edge crosses precisely that many integer degree thresholds. Thus the sum of the rounded lower bounds must not exceed 2m. The optimization over s is analytic; only integers are used in the checker.

**3. Complete old boundary.** The [35-site theorem](https://github.com/mxym/math/commit/6f0a29b7feabeef250583bca15b8663e4cc6a8af) already forces 114+T≤e≤119. At equality set e=114+T, T=0,...,5. Run the [old whole-domain two-sided centered four-walk verifier](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) for each of those exact six edge counts at n=35,k=7. Of the 2,134 moment tuples on the whole old domain, exactly 191 lie on this boundary (19,30,40,44,37,21 in order of T). The boundary-only run reproduces these directly, without relying on a stored list. For each tuple generate every histogram of 35 integers d∈[0,min(14,7+T)] with sum 2e and square sum M. Since the neighborhood of each vertex is a matching of seven edges, sum_i max(0,d_i−7)≤3T. The recursion only prunes by this and elementary exact extrema of first/second moments on the remaining bounded interval: for a fixed integer sum the minimum square sum is attained at values differing by at most one, and d²≤(a+b)d−ab on [a,b]. In every possible case the threshold-cut sum exceeds 2m; the 8,620 degree histograms have least differences 40,36,28,26,14,8 by T. This proof does not rely on any numerical separator, candidate graph enumeration or single-vertex deletion compatibility.

**Reproduction.** Use the original rank-free [six-mode support verifier](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) (the directory whose verify.py defines both() and walkcut()). `python3 -IB verify.py PATH_TO_SIXMODE` uses only the Python standard library.

Independent cold replay reproduced the 191 boundary moment rows, all 8,620 degree histograms, and minimum strict integer gaps (40,36,28,26,14,8). The two-dimensional PSD cut bound was checked analytically.

# Rank-42 N412: the real two-dimensional station inventory has at least twenty occupied sites and costs at least 156

Zhang, Yongxian

Work on the selected rank-42 determinant-49 N333=412, (M,S)=(0,1) no-Fano face of the [actual 022 station-frame theorem](../2026-12-25-rank42-n412-global-022-angular-frame/), with its complete raw short-shell assumptions and no 335 or 444. Use its normalized ordinary dot-product chart for the two-dimensional residual space. At the 99 physical sites its Φ=QRᵀ has rows v_x in F₇² and ΦᵀΦ=I. Define u=#{x:v_x≠0}. For each nonzero t, the physical scalar field h_t=Φt lifts integrally to a −4 eigenfield; its square modulo seven is t·t≠0. The [whole-graph short-field theorem](../2026-12-26-rankfree-mod7-support16/) therefore gives weight at least 16, u≥19 and an actual station-price floor 128. Here we establish both:
```
u ≥ 20,
sum_x ( ||Δ_x||²−23 ) ≥ 156,  where Δ_x=F e_x−8d_x−1.
```
These are different restrictions: the first prices the number of nonzero site residues, the second the actual charge-one fields of the frame. Consequently its weighted angular price is 3D5+5D6+7D7+9D8+11D9 ≥ 5442−2ab ≥ 3930. Neither the complete 412 face nor rank 42 is excluded.

## 1. Joint integer use of both real eigenspaces

If a nonzero modular eigenfield h has an integral −4 lift H, take **any** integer w lifting c h, c≠0, with Σw=7a (positive or negative and not necessarily zero). The two physical integer vectors
```
 z=(A+4I)w/7,    y=w−z,
```
satisfy Az=3z+2a1, Ay=−4y−2a1, Σz=18a, Σy=−11a, and y·z=−2a² by orthogonality after centering. Hence y²+z²=w²+4a², writing v²=v·v. Also z=(A+4I)(w−cH)/7, so z·H=0; reducing w·z=z²−2a² modulo seven gives z²≡2a², y²≡w²+2a². The square parity equals the sum parity for each integer field.

For y use the [physical integral-field saturation theorem](../2026-12-25-rank42-integral-field-saturation/). Fold a to p=a−9d, −4≤p≤4, replacing y by y+d1 with square y²−22ad+99d². This field cannot be constant because its pairing with H is congruent to c H²≠0. On this face the lower bounds at |p|=0,1,2,3,4 are respectively 22,23,28,33,46, and the named forbidden raw norms (particularly 125,127,335,337) are removed. Every implemented shift and floor is only a necessary condition. For z the checker uses Σz²≥|18a| and 99Σz²≥(18a)², evenness and z²≡2a² mod 7. These give explicit lower bounds l_y(a,w² mod 7), l_z(a) and a finite list of y² values in steps of 14, with z² fixed by their sum.

Use the ordinary least signed residue representatives of ch with c=1,2,3. At a site of center value w_p and six-class neighbor-count profile q, z_p=(Σ_{neighbors}w+4w_p)/7 and y_p=w_p−z_p are known. Translating w by −7k e_p translates z by −k(A+4I)e_p (square 30, pairing 7z_p+2a) and y by −k(3I−A)e_p (square 23, pairing 7y_p+2a). Apply the same floors at a−k for k=−2,−1,1,2. This filters actual physical rows without any hypothesis about which neighbor graph was chosen. For each joint triple of squared norms, enforce all three row filters at once and add the three equations summing y_p² over the 99 sites.

## 2. Exact scalar cover

Use the complete six-color enumeration, iterated local filters and genuine global degree / common-neighbor row system explained in the [rank-free package](https://github.com/mxym/math/commit/75e65d68a3f7edcf25c0db77473a641bd07f44e5). The input table n=(n1,…,n6) is taken up to multiplication of labels by a nonzero scalar; all orientations must be restored for the plane. After removing isotropic fields and the already impossible local types, the following are the only histograms not excluded:

* Weight 16: **143341**, **233332**. The six digits are counts in label order 1 through 6, not vertex labels. They have square-class and nonsquare-class dot norm, respectively.
* Weight 17: **023552, 024443, 034244, 044432, 113543, 123344, 133451, 134342, 155222, 223523, 224333**.

For weight 16, 417 other active histograms are checked: 407 by the original row system, 10 by the joint norm extension (175 strict price vectors plus automatically empty branches). For 17 the counts are 526, 503, 23, 276. For each norm triple with no color of positive population missing all its columns, authenticate an integer y with Eᵀy≤0 and bᵀy>0. These inequalities are checked on every surviving column. Nothing is inferred from a numerical infeasibility status. Neither enumerator claims the listed surviving histograms are attained.

## 3. Exact 19-point plane inventory

A projective direction t has exactly k_t=u−weight(h_t) of the nonzero vector rows v_x in its kernel. Each such row belongs to exactly one of the eight kernels; Σ_t k_t=u. At u=19, 0≤k_t≤3 and at most two k_t are at most one (with three such entries the other five reach only 15, total ≤18). At least six of the eight full directional histograms are therefore known up to the finite lists above. Within a fixed direction normalize by Σ j² n_j ≡ t·t mod seven. In particular at weight 16 and fixed t the full histogram is unique.

Here is the integer inverse enumeration, including signs and longer directions. For an unknown 49-cell plane table N(V) of total 19, with N(0)=0, and its eight scalar Radon marginals p_t(j), one has
```
7 N(V) = Σ_t p_t(t·V)−19.
```
Indeed any different cell shares precisely one projected value and a cell shares all eight with itself. Enumerate every ordered eight-tuple k and the possible signed histograms on six smallest-option known directions. Treat the other two independent directions as coordinates (i,j). Define C_ij=19−Σ_known p_t(t·V). Integrality demands p(i)+q(j)≡C_ij mod 7. Their zero-bin masses are the prescribed k's; the first row and column determine every entry mod seven. The checker tests all 49 congruences and lifts by all possible nonnegative multiples of seven with marginal sums 19 and the fixed zero bins. Any remaining prescribed 16/17 marginal, nonnegative reconstructed cell counts, and N(0)=0 are all actually checked.

Exactly 40 labeled tables remain under this relaxation, **not** 40 graphs: 24 with kernel occupancies 0,1,3,3,3,3,3,3 and 16 with 1,1,2,3,3,3,3,3. Their directions of weight 18 or 19 yield just six normalized longer histograms. Five are excluded:
```
(0,1,2,8,5,2)    (0,2,4,4,9,0)    (0,2,4,11,2,0)
(1,1,2,7,2,5)    (0,2,4,4,2,7).
```
Four ordinary and 30 lifted strict prices replay against their full domains. The sixth, (1,3,5,5,3,1), is **not** declared impossible. Rather, the checker verifies that each of the 40 full tables has at least one direction among the five excluded histograms. This excludes u=19 without deleting a putatively feasible longer direction by itself.

## 4. The independent physical price

On a nonzero row v the minimum allowed excess above squared cost 23 for Δ_x is determined by v·v=r. The excess is even, congruent to r mod 7, and cannot be 2 or 4. In order r=1,2,3,4,5,6 the resulting costs are 8,16,10,18,12,6. Let C be their sum over nonzero rows. The full physical excess is at least C. The trace ΦᵀΦ=I gives C≡2 mod seven, and C is even, so possible totals are congruent to 2 mod 14. As in the earlier graph-wide support argument, line capacity u−16 and the four nonsquare lines give C≥6u+2 max(0,64−3u)≥128. Therefore it suffices to rule out the levels 128 and 142 to obtain the bound 156.

The program first enumerates every sextuple m_r of nonnegative radial masses with Σm_r=u≥20 and Σc_r m_r=C. In each of the two projective norm types, choose the four distinct antipodal directions with t²=1 or 6. For any fixed row v of norm r the counts of |t·v|=0,1,2,3 across those four depend only on r (the absolute value is in least signed representatives). Thus each norm type must split its four combined histograms into four possible individual histograms. At 16/17 use the certified lists; at larger weights permit *every* absolute histogram with the required mod-seven squared sum. At cost 128 no such radial masses survive. At 142 only seven survive. For each surviving radial tuple distribute the m_r among the four antipodal cells of norm r in all ways, retaining the full Gram I mod seven and all eight individual bounds / short weight spectra. None survive. This unsigned lift is a relaxation of actual signed stations, so the conclusion requires no orientation assumption. Cost 156 is a lower bound; no 156-cost graph is produced or excluded here.

## Reproduction

Run from this directory (Python 3.10+, NumPy only for scalar integer matrix products):
```sh
python -I -B scalar.py
python -I -B plane.py
python -I -B radial.py
```
The three prices*.b64 files are ordinary gzip-compressed, Base64-encoded JSON dictionaries of **integer** dual vectors; all tested physical rows are regenerated independently in scalar.py. The explicit integer overflow check bounds every NumPy dot before it is used. The plane and radial checkers are standard-library only. No numerical optimizer is needed for verification.

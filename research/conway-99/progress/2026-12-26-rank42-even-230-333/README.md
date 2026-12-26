# Three even-character transfers between all 1,744 actual 230 fields and all 412 equitable sets

Zhang, Yongxian

Work only at the selected rank-42 determinant-49, no-Fano, N333=412 endpoint of [the physical signed-sector theorem](../2026-12-25-rank42-n412-022-333-sector-transfer/), with its full hypotheses, including (M,S)=(0,1), no 222, unique extra 123, no 335 or 444 and its stated short-shell absences. All results are necessary conditions; no endpoint is declared impossible. The [five-shell frame](../2026-12-25-rank42-five-shell-tight-frame/) gives G230=1744 on this face.

Let c1=(1,2), c2=(1,5), c3=(2,1), c4=(2,6) in the fixed residue coordinates. Both shells lie on their eight signed directions (9t−11a² ≡ 6 c·c mod 7). Define W_i as the sum of g+(2/9)1 over *all positive-charge* 230 fields with residue +c_i or −c_i; a field g has entries in {−1,0,1}, sum −22. Define V_i as the sum of (1/3)1−1_U over all actual 333 sets in either of these same two directions. These are unsigned sector centroids, not the differences of sectors in the signed-sector theorem. Each column is neutral.

Every physical site satisfies the following vector identities:
```
2(W1−W4)=−(V1−V4),     2(W3−W2)=−(V3−V2),
W1+W4−W2−W3=−3(V1+V4−V2−V3).
```
In particular these impose three independent contrasts tying the signed-coordinate balances of 1,744 genuine unit 230 fields to the *ordinary* unsigned memberships of all 412 equitable sets.

## Exact proof

For raw sector (a,t,c), let L_x(j) be the count with field coordinate j at a graph site x. Fix x,y and apply the station harmonic identities to the differences L_x−L_y. The sum over j is zero in each sector, as site-independent populations cancel. Station shift by l and complete sign reversal canonically identify entries as in the signed-sector proof. Replacing the rank-two gluing by any orthogonal orientation gives genuine equations for the same physical counts. In particular the full equation family is stable under R(i,j)=(2i−2j,2i+2j) mod 7, an orthogonal rotation of order eight. This is covariance of the necessary gluing equations, **not** an automorphism hypothesis on the graph.

Project the site differences to the two nontrivial even real modes of the rotation. For clarity take the alternating sum of the eight rotations (mode 2), or the combination 1−R²+R⁴−R⁶ and its one-step rotate (mode 4). All projected arrays still satisfy the entire homogeneous station system because every rotated gluing is allowed. Both projections are invariant under R⁴=−I, so they forget the choice of residue sign but not the sign of the actual field. In the alternating projection a one-step rotation changes sign; in mode 4 a two-step rotation changes sign, with two independent coordinate slots for the adjacent phases. Their fixed-orbit cancellations and signs are exactly the small quotient built by the checker. Residue-zero fields have zero nontrivial projection.

Using the literal archived projections and zonal harmonic shell equations of degrees 2,4,6,8,10,14, the site-difference system yields the following exact row consequences (H = projected L_333(−1), W = projected L_230(+1)−L_230(−1)):
```
mode          coordinates   independent rows   kernel columns   consequence
alternating       108              102                 6          W = 3H
opposite-pair     216              206                10          2W = H
```
Each row is either a sector total or a literal harmonic equation. A modular pivot is used only to choose provably independent rational rows. The included integer columns annihilate those rows over Z and have an observed nonzero diagonal minor, so they span the *entire rational* kernel of that selected subsystem. The last identities are verified on all kernel columns in each of the four directions. Not all harmonic rows are needed: a consequence of a necessary subsystem is necessary. There is no nullspace saturation, real ILP, or numerical tolerance assumption.

In projective directions the cyclic order of R is (1,3,4,2). Thus the opposite-pair projection takes differences 1−4 and 3−2 (and sign-residue pairs have already been summed); the alternating projection takes the difference of the two perpendicular pairs. Raw 333 coordinates −1 count actual memberships, hence H is the negative of the corresponding centered V contrast in site differences; similarly W is the centered 230 contrast in site differences. Every coordinate relation is valid for x−y, independently of x and y. Since all the target contrast vectors are neutral, their constant parts vanish. This proves the asserted vector equations.

## Physical inventory consequence

Set D=W1+W4−W2−W3 and let f=34·1−(Σ_U 1_U)/4 be the native quarter-center, centered as f'=f+(1/3)1. Then Σ_i V_i=4f'. The four-sector orthogonal contrast decomposition gives
```
Σ_i ||V_i||² = 4(||f||²−11)
  +2( ||W1−W4||² + ||W3−W2||² ) + ||D||²/36.
```
Hence in the [whole mixed/pure ledger](https://github.com/mxym/math/commit/e51b9954626585b78d4d14c7a21e3ba9293e31fb) the *entire* unpriced four-centroid energy can be replaced by the right hand side above. This is a pointwise physical linkage, not evidence that a necessary lower bound already exceeds the positive inventory.

## Reproduction

Use NumPy, SymPy and Python 3.10+:
```sh
a=../2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz
python -I -B verify.py "$a" 2
python -I -B verify.py "$a" 4
```
The source archive is pinned internally by SHA-256 and its two older harmonic helper modules are reloaded directly. The two tiny kernel files are certificates, not precomputed theorem assertions.

Independent cold replay used the complete pinned archive at commit `2b6a274df0a988b4701d0367b72dd661968ee9f5`, verified SHA-256, and returned PASS for both modes.

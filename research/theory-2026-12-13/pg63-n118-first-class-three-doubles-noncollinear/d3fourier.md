# Three doubled sites: a Fourier test and a parallel-line obstruction

Author: Zhang, Yongxian.

Use the first marked case and hypotheses of mxym/math 4e255aa0777121b62197995cb892a11e0e1da05d. Thus X is a 118-cap in PG(6,3), every four-space has at most 19 points, and every 19-pencil has widths 46,43,43,43. The infinity section H is the 46-point model (0,21201328,55), or one of the eight marked presentations transported there. In these coordinates the exterior labels x have sum a=010120 and sum of outer products zero. At every 18-cut in H with normal s such that s(a)≠0 the companion widths are at most 43. Project by R with rows 000001,000110,012122,101002.

Suppose there are exactly three doubled sites D among the 72 coarse labels R x. There are no higher multiplicities, so the missing set E has size 12.

* If D is collinear, **some** quotient direction cutting H in 16 points has a layer of 27 points with one double and one missing site.
* If D is not collinear, **for each pair of D** some such direction separates the pair and has a layer of 27 points with either one double and one missing site, or two doubles and two missing sites. In the latter case the layer contains exactly one of the chosen pair.

These alternatives are necessary conditions. No entire three-double case is excluded here.

## Proof

Write σ=1_E−1_D in V=F₃⁴. Its total is nine and its first two moments vanish modulo three, since it is the difference between the uniform multiplicity one and the projection. These moment properties survive common translation. For any nonzero linear form h, let t_j sum σ over h=j. Each t_j is divisible by three, by summing the indicator 1−(h−j)² modulo three. Actual counts are 27−t_j. The lower bound in general is **−3**, not zero. However, if h separates a chosen pair of D, no layer contains all three doubles. Then t_j≥−2, hence t_j≥0. Unbalanced directions of this kind have some t_j=0: otherwise all three entries must be three.

We use the actual cut sizes of H from 8ce9f4a89384a5cdba085ae7f554b3449b58caab: among the 40 projective directions h, eight physical pullbacks Rᵀh cut H in 19 points, thirty in 16 and two in 10. The 19-cuts are balanced (exterior counts 24,24,24). A simple full layer (27 distinct sites, each occupied once) is impossible at any 16-cut: the earlier single-layer arguments use injectivity only within that layer. The final two zero-residue cases in 91ee3a26fee9ece670d3849306d8f116a54c12aa force at least 16 missing sites outside, more than the current 12. That proof also excludes two simple full layers on the same 10-cut. Apply these facts at the original physical residues, undoing any auxiliary translation.

Center the chosen pair at ±δ, choose V=U⊕⟨δ⟩ and let ω be a primitive cube root of unity. Define

    F(y) = Σ_{t∈F₃} σ(y+tδ) ω^t,    y∈U.

For h(δ)=1, its Fourier coefficient at h restricted to U is Σ_j t_j ω^j, which vanishes exactly when h is balanced. Every projective direction separating the pair has exactly one such normalization. If F≠0 and has support less than 18, at least three coefficients must be nonzero: by Fourier inversion a sum of two distinct characters with nonzero coefficients can cancel on at most nine points of U, and one nonzero character vanishes nowhere.

For noncollinear D the third double is on a different fiber over U, so F(0)=1_E(0)+1≠0 and support is at most 12+2. For collinear D all three doubles lie in the same fiber and cancel in F, leaving support at most 12. Whenever F≠0 we therefore obtain at least three separating unbalanced directions. At least one is a 16-cut. Its zero-deficit layer cannot be simple full, so has one or two doubles, each offset by a missing site. For collinear D the three doubles are separated into three different layers, forcing exactly one.

Finally suppose D is collinear and F vanishes identically. The holes in each fiber over U must occupy all three positions or none, since a sum of distinct cube roots of unity can vanish only when empty or complete. Hence E consists of four parallel lines lying above four distinct nonzero points of U. If those points do not span U, a nonzero form annihilating them gives two simple full layers, impossible for any of the three cut sizes. Otherwise take three of them as basis and denote the fourth by w≠0. Of the seven nonzero binary-coordinate forms on that basis, at most four evaluate to 2 on w: fix the two bits outside a nonzero coordinate of w, leaving at most one choice of the last bit. At least three distinct projective directions therefore miss value 2 on all four sites. Pulled back to V, each has a simple full layer at residue 2, because the double line maps to zero. Only the two 10-cut directions could support this, a contradiction.

The previous one-double layer computation for the **two**-double problem allowed at most ten missing sites outside a layer with one hole. Here the outside allowance is eleven. That computation is not imported to remove the one-double alternative.

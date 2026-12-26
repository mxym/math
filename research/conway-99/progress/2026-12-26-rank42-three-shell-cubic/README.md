# An exact zero cubic tensor over three physical shells and a triple-incidence parity test

Zhang, Yongxian

Assume the selected rank-42 determinant-49, no-Fano N333=412, (M,S)=(0,1) face, with the complete hypotheses of [the physical sector theorem](../2026-12-25-rank42-n412-022-333-sector-transfer/). For each genuine positive-charge shell (a,t) center the actual field as g'=g+(a/9)1. For 333, g=−1_U for a true equitable 33-set U. All three shells 131,230,333 use the same residue circle: start at c=(1,2), rotate by R(u,v)=(2u−2v,2u+2v) mod 7 and put χ(R^j c)=(−1)^j. Define ΔK_at=Σ_g χ(ρ(g)) g'⊗g'⊗g'. These are entire real symmetric tensors on the 99 physical sites, not scalars averaged over sites.

**Theorem.** The complete tensor, not merely its harmonic projection, vanishes:
```
                    ΔK131 + 5 ΔK230 + 9 ΔK333 = 0.
```
Thus every ordered triple of actual sites or test directions, with repeats allowed, constrains real three-point correlations. This is not a claim that the N412 face is empty.

## Proof

Use the [native harmonic shell setup](../2026-12-25-rank42-five-shell-tight-frame/) with its pinned original archive. Test the genuine identities in a combined physical and auxiliary direction (Yz,h), where z is any vector in the complexified 44-dimensional physical space with z·z=0 (bilinear dot). Polynomial identities valid over the reals still hold after complexification. The squared test norm has no physical Y² term. The Y³ coefficient of a zonal harmonic shell weight is a common scale times (z·g')³ H_d'''(s,V,2n), with the three derivatives in the scalar inner-product variable and V=9hᵀΓh, s=3w·h/scale. Thus no lower physical derivative or tensor trace has been inadvertently retained. At positive charges, reflection of both physical and auxiliary lattice components gives the usual multiplicity two: d is even, H''' is odd and so is the physical cubic. In a neutral shell the character is invariant under residue negation but the physical cubic changes sign, so its projected physical moment vanishes. Isotropic residue shells vanish in the nontrivial rotation contrast. Averaging genuine equations with this character never assumes a graph automorphism.

For degrees 2,4,6,8,10,14 the actual rank progression on the 29 retained shell variables is 0,4,12,20,24,24. A prime selects independent *original* rows, then exact rational reduction proves that the vector giving coefficient 1 on 131, 5 on 230, 9 on 333 and zero elsewhere is in their row span. Hence the cubic polynomial Q(z) of the claimed tensor vanishes for all isotropic z. The nondegenerate quadric in 44 dimensions is irreducible over the complexes; a homogeneous cubic vanishing on this quadric is (z·z) times a linear form. Equivalently its harmonic cubic component is zero.

It remains essential to remove that possible trace. Let D_at be the alternating sum of centered first moments for the same χ. The [even first-moment checker](../2026-12-26-rank42-even-230-333/) gives D230=−3D333. In its *same certified rational kernel* the checker below tests the additional full centroid D131=6D333, by summing j times every genuine bin at 131 (not by assuming it unit). These are identities in site differences first; all vectors are centered, so the constants vanish. Contracting any two indices of each cubic gives (t−11a²/9)D_at. Therefore the trace of the combined cubic is
```
  [6·(268/9) −15·(226/9) +9·22] D333 = 0.
```
A multiple of z·z times a linear form has zero trace only if that form is zero: its Laplacian is 2(44+2) times the form. This proves Q=0, and polarization yields the entire tensor identity on the physical space, hence on all actual coordinate triples.

## A real inventory consequence involving every triple

All denominators in the centered entries divide nine, so reduction modulo two is valid (one can first clear 9³). Signs χ disappear, all three coefficients become odd. For any not necessarily distinct x,y,z:
```
number of genuine 333 sets avoiding x,y,z
  ≡ number of 131 fields even at x,y,z
    + number of 230 fields odd at x,y,z                         (mod 2).
```
Indeed 131 contributes g+1 mod 2, 230 contributes g mod 2, 333 contributes the indicator of the complement of U. Equivalently the concatenated binary rows on the three specified real shell lists have even simultaneous support at every triple.

This implies a shell-only price at **each individual site**, not apparent by just inserting a repeated triple. For the parity incidence columns just used, a 131 column has weight a multiple of four: the number of odd entries of a field equals its squared norm modulo four, and 99−31≡0. Every 230 column has weight 30 and every 333 complement has weight 66. Fix x and sum the triple parity over all unordered distinct y,z (including pairs containing x). The multiplicity for a column incident to x is binom(weight,2), hence is even on 131, odd on 230 and 333. The number of 333s avoiding x is even by the [fourfold actual-site theorem](../2026-12-25-rank42-fourfold-333-site-incidence/). **Every site is therefore in the support of an even number of genuine 230s.** The triple (x,x,x) now shows that an even number of 131 fields are even at x. This is stronger than the parity of total shell size. The prior five-shell diagonal parity then also gives even support incidence of the unoriented 032s at each site.

## Reproduce

Place beside the published earlier first-moment package and use Python, NumPy and SymPy:
```sh
python -I -B verify.py ../2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz
```
The checker rebuilds the authentic harmonic coefficients for degree three and uses the neighboring first-moment checker's certified mode-2 kernel for the trace. All ranks, target reductions, centroid ratios and norm constants are checked separately.

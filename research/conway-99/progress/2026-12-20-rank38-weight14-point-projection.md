# Two point-projection obstructions for the original rank-38 minroot shell

Research: Zhang, Yongxian.

Under precisely the rank-38 assumptions of [no A3](https://github.com/mxym/math/commit/471fa642352db6c8db1956ea5f60eb87b80247ad), the signed true +3 roots of squared norm 14 number at most **108** (at most 54 projective directions). The theorem does not require a root to exist. It improves the previous 112; it does not classify the remaining A2's.

Let a and b denote the numbers of orthogonal A1 and A2 components. They consume d=a+2b≤38 dimensions in the original nondegenerate F7 column space and contain 2a+6b signed roots. For a site x let p,q be its numbers of active A1 and A2 components. Each A1 is active on 14 sites, each A2 on its 21-site union. Thus Σp=14a and Σq=21b. The real +3 projector is (4I+A−2J/11)/7 and has diagonal 6/11. A site in an A1 contributes 1/14 to this diagonal. An A2 simple basis has normalized Cartan [[2,−1],[−1,2]], and its coordinate row at an active site is, up to sign, (1,0),(0,1), or (1,−1); it contributes (2/3)/7. Bessel gives 3p+4q≤22, particularly q≤5.

Use the original mod-7 Gram G=J−I−2A with zero diagonal, off-diagonal ±1, determinant character +1 at full rank 38. As proved in [the virtual-Gram input](https://github.com/mxym/math/commit/9ec43886fc915f10641bbcf1177186967a850a2d), a virtual simple-root block has Gram −Cartan/9 and pairings with the physical site equal to the integer root entries. Orthogonal projection onto all simple roots and subtraction from G therefore leaves self-norm
r=9(p/2+2q/3)=p−q in F7.
Each A1 block has nonsquare determinant −2/9=−1 mod 7; each A2 block has nonsquare determinant 3/81. Their determinants multiply. The residual dimension is 38−d, and its determinant character is (−1)^(a+b). If two distinct physical sites share no active component, the projected mutual pairing is zero, hence their residual pairing must equal their physical value ±1.

1. If d=38 then r=0 for all x. Thus q≡p mod 7 and, since q≤5, q≤p. Summation gives 21b≤14a, so b≤10. In particular (a,b)=(2,18) is excluded.
2. The only possibility with 110 roots after this argument and the earlier 112 bound is (a,b)=(1,18). Here the residual is a nonsquare line, so r belongs to {0,3,5,6}. For the 85 sites outside the sole A1, p=0, q∈{0,1,2,4}. On its 14 sites p=1, q∈{1,2,3}; 5 is excluded by 3p+4q≤22. The largest possible total of q is therefore 382; the true total is 378. A site outside the A1 with q<4 loses at least two, so at least 83 sites have p=0,q=4. At those sites r=3. Two of them without common A2 support would have residual pairing ±1. But in a line the square of their pairing must be the product of their self-norms, here 3·3=2≠1 mod 7. Thus each of these at least 83 sites must share an active A2 with each of the others. Its four 21-site components cover at most 80 other sites, less than 82. Contradiction.

All root counts are even, so 108 is an upper bound. The determinant and projection formulas only concern the original rank-38 space, not a claim about the number of such fields in another rank.

[Residual nonvanishing and the last line case](2026-12-20-rank38-weight14-point-projection-residual.md) show that attaining 108 would require exactly eighteen A₂ components and a nonsplit two-dimensional residual.

[The remaining plane case](2026-12-20-rank38-weight14-point-projection-plane.md) is excluded by a spectral remainder row budget. The improved bound is 53 projective directions (106 signed roots).

# A physical rank-two frame defect forces cost at least 240, with just two plane shapes below 296

Zhang, Yongxian

Throughout use the selected rank-42 determinant-49, no-Fano N333=412, (M,S)=(0,1) face with its stipulated short shells and the 110 true 022 axes. Let D=3I−A, F=QQᵀ, Δ=F−8D−J and K=Δ²−D². The price here is **physical** E=tr K=Σ(||Δ_x||²−23); the radial lower bound C alone is not a hypothesis about K. The [previous whole-price theorem](https://github.com/mxym/math/commit/1b0c07f6f256d866e063ad2b587a865c6b1ff456) gives E≥170, E≡2 (mod 14). The modular rank of K is two, but its ordinary real rank need not be two.

**Theorem.** If rank_R K=2 and E<296, then E=240. At this one price the saturated integral defect plane has, up to an integral change of basis, only the two possible Grams diag(30,60) or diag(60,60). No realization is claimed. Consequently at E=170,184,198,212,226,254,268,282 the actual frame defect has **at least three independent ordinary integral −4 directions**. In particular this is stronger than the modular rank two test. It does not exclude an entire physical price, the whole selected face, or a graph.

## Primitive plane and its endomorphism

K=F²−112F+441D+49J, and its image is in the real −4 space. There D=7I, J=0; hence on that space K=(F−56I)²−49I. Modulo seven K=ΦΦᵀ with Φ=QRᵀ, ΦᵀΦ=I₂. These identities follow without a physical-price restriction from the [actual station-frame formulas](https://github.com/mxym/math/commit/bb000d298c7b027eb0dce2bca97149687f79956a). Also FΦ=Φ(RRᵀ)=−Φ from QᵀQ=RᵀR, RRᵀ=55I=−I modulo seven, proved in the [physical angular frame](../2026-12-25-rank42-n412-global-022-angular-frame/).

Assume real rank two. Take columns of H to be an integral basis of the primitive plane W=(im_Q K)∩Z⁹⁹. Saturation and Smith normal form give an integer left inverse J₀H=I₂. In particular H has full column rank modulo every prime. Reduction of W modulo seven contains the image of K (its columns are in W), hence equals im Φ. Its Gram G=HᵀH therefore has nonzero square determinant modulo seven. Every nonzero member of W is a neutral integral −4 field, of even square (its coordinate sum is zero) and square at least 22 by [physical saturation](../2026-12-25-rank42-integral-field-saturation/). Square 24 is absent there. Since F commutes with K and preserves W, write B=(F−56I)|_W in the H basis. Then B≡−I modulo seven and T=(B+I)/7 is an integer G-self-adjoint operator. In these coordinates K acts by M=B²−49I, with tr B²=E+98. There is an integer symmetric L such that K=HLHᵀ: take L=J₀KJ₀ᵀ and use that HJ₀ acts identically on the columns of the symmetric K. Thus M=LG. Moreover L has even diagonal: the 99 numbers K_xx are even, so modulo two H·diag L=0 and H is injective. This also shows det G divides det M≠0.

## The first price without an enumeration

At E=170 we have tr B²=268 and 49 divides tr(B+I)²=270+2 tr B. By Cauchy |tr B|≤√536, so tr B=12. Thus B has eigenvalues 6±7√2 and K on its image has eigenvalues 85±84√2. Their product is −6887=−71·97. Of the positive divisors 1,71,97,6887, only 1,71 are squares modulo seven. But binary Gauss reduction and the minimum 22 give det G≥3·22²/4=363. Contradiction.

Equivalently every two-site principal minor K[ii]K[jj]−K[ij]² is det(L) times the square of the indicated 2×2 minor of H. Their sum is −6887 by Cauchy–Binet. For a pair noncollinear in Φ the minor is a nonzero square modulo seven. Since det L<0, the square-free absolute factor of det L must be either 97 or 6887. There are at least 16u/2≥160 such pairs: each nonzero physical residue row has at least 16 others outside its projective line by the [weight theorem](https://github.com/mxym/math/commit/9ac2d6efee74205e1aabaacff5589528c512ca69). Their minimum total absolute value 160·97>6887 gives an independent final contradiction.

## Remaining low prices: a finite integral binary calculation

Write h=tr B, p=det B=(h²−E−98)/2, σ=tr T=(h+2)/7, β=det T=(p+h+1)/49. Require |h|²≤2(E+98) and σ,β integral. The nonzero determinant det M=(p+49)²−49h². For each admissible positive divisor d of |det M| with d≥363 and d a nonzero square mod seven, enumerate all Gauss-reduced even Grams G=[[a,b],[b,c]], 22≤a≤c, 0≤2b≤a, ac−b²=d. Changing the sign of a basis vector permits b≥0 without changing coverage. Hence 3a²≤4d and c is fixed. Exclude any tested vector of square 24.

For completeness we do not guess T. Put δ=σ²−4β≥0 and write its first column (m,k). As T is G-self-adjoint and (2T−σI)²=δI,
```
[a(2m−σ)+2bk]²+4dk²=δa² .
```
This bounds k and determines m by the two signs of an exact square. The remaining diagonal entry is ν=σ−m; self-adjointness gives the upper-right entry l=[b(m−ν)+ck]/a. Test integrality and mν−lk=β. Finally M=(49σ−14)T−(49β+48)I. Test all four entries of L=MG⁻¹ integral and its two diagonal entries even. Thus the checker uses only necessary conditions and covers every admissible basis; it invokes no LP or floating point.

The only physical price below 296 passing this test is 240. It has B=13I, M=120I and four reduced Grams (a,b,c)=(30,0,30),(32,8,32),(30,0,60),(60,0,60). The first two are not physical. Both basis fields there are signed unit: a double in a neutral field of square 30 or 32 translates by a station to charge one and square 25 or 27, absent, and larger entries violate the floor. In either case L=120G⁻¹ has both diagonal entries four. At a site where exactly one basis field is nonzero the true K_xx would be four, impossible (positive nonzero modular residues cost at least six). Hence both unit fields have identical support. The difference of these two fields is nonzero modulo seven, of weight (a−b)/2=15 or 12 respectively, contradicting the physical minimum 16. The last two Grams are only necessary possibilities.

Run `python -I -B verify.py` (standard library).

Independent exact integer enumeration confirms only E=240, with the four numerical Gram candidates listed; the physical support argument removes the first two.

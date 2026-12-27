# Two complete inertia exclusions by the integer transfer spectrum

Zhang, Yongxian

**Scope.** In the selected determinant-49 rank-42, no-Fano, N333=412, (M,S)=(0,1), E=C212, u=35, m_anchor=1, true rank-seven stratum, the only remaining possibilities for (k,m)=(number of positive directions of the defect K, |det L|/33614) are **(2,1) and (3,2)**. This excludes the whole (2,2) and (3,3) strata, independently of the central anchor and intersection. It does not close the two surviving formal possibilities, all of rank 42, or the Conway problem.

## Inputs and coefficient bounds

The [36-site inertia reduction](https://github.com/mxym/math/commit/6d0509ef8f07de342ae64ffed45e791cb8574a7b) leaves the four pairs (2,1),(2,2),(3,2),(3,3). In its notation B is integral and self-adjoint for the positive definite Gram G, tr(B²)=555, B²−49I=LG, D=det G≥132482994, and 33614 divides D. The [trace restriction](https://github.com/mxym/math/commit/95b4d03b1f70ba077e40be6f6c8742d025e1c4a4) gives h=tr B=14b−303 with 19≤b≤25. Thus e₂=(h²−555)/2 is odd. B has mod-seven rank two, with a −1 identity block on the two-dimensional nondegenerate part and zero on the five-dimensional radical, so 49 divides det(B+I). In particular 7 divides the third elementary coefficient e₃. No B-root equals ±7. For r=rank B and d=7−r let J be the primitive zero-kernel Gram of that reduction. The product b_r of nonzero absolute B-roots equals c_r det J with 7^(r−2) dividing c_r. The even positive Gram J has minimum ≥4 and any independent norm-four pair has absolute inner product at most one.

In d=0…5 take determinants ≥1,4,15,32,80,128, respectively. The d=4 bound and the ordinary Hermite floors are proved in the linked reduction. For d=2 with a norm-four shortest vector, a reduced binary basis has leading entry 4, other diagonal b≥4 even and |a|≤2. If b=4 then |a|≤1, giving det≥15; if b≥6 then det≥20. Minimum ≥6 instead gives det≥27 by Hermite. Rank two is impossible since the rank-five even J has even determinant while e₂ is odd.

Write σ for the sum of squared small roots (|root|<7), and set
```
cap(k,σ)=(49−σ/(7−k))^(7−k) ((555−49k−σ)/k)^k .
```
This decreases on the physical interval and bounds 33614 mD from above. Comparing the lower bound on D gives σ<3 in (3,3) and σ<20 in (2,2). For each r≥5 the square of 7^(r−2) det J exceeds (555/k)^k (S/(r−k))^(r−k), with S=3,20 respectively (exact rational comparisons in verifier). By AM–GM the latter bounds b_r², so only r=3,4 are left.

* k=3,r=3: |e₃|≤(555/3)^(3/2)<2520.
* k=3,r=4: |e₄|≤(555/3)^(3/2)√3<4410, and 98 divides e₄ because a rank-three even kernel has even determinant. Also |e₃|≤(555/3)^(3/2)+555√3<7000, using sum of pair-products in magnitude of three large roots ≤555.
* k=2,r=3: 7·80≤|e₃|≤(555/2)√20<1246.
* k=2,r=4: |e₃|≤(555/2)√40+10√1110<2506 and |e₄|≤(555/2)·10=2775. Here d=3 and det J≤56. The successive squared minima satisfy λ₁λ₂λ₃≤2 det J by the same Hermite flag argument as the predecessor, so λ₁=λ₂=4 (4·6·6>112). Two such generators span a primitive plane: their Gram determinant is 15 or 16, whereas a proper saturation would have determinant at most 4, impossible for minimum four. Complete to a primitive quotient generator. Its component orthogonal to that plane has square det J/det(plane)≤56/15; subtracting nearest integers along the two Gram–Schmidt vectors in reverse order makes the squared component within the plane ≤(4+4)/4=2. The reduced third basis vector therefore has even squared norm <6, hence four. Enumerating the 27 choices of off-diagonals 0,±1 in this 3×3 basis gives only 50,54,56 for det J≤56. Since 2775<2·49·50, |e₄|=49 det J.

## Exhaustive finite arithmetic

For each allowed h and r, the complete domains above give the nonzero factor Q(x)=x³−hx²+e₂x−e₃ or Q(x)=x⁴−hx³+e₂x²−e₃x+e₄. The integer
```
V=(−1)^(7−k) (−49)^(7−r) Q(7)Q(−7) = |det(B²−49I)| = 33614 m D
```
must be positive, at least 33614 m·132482994, at most cap(k,0), and divisible by 33614² m. Also 49 divides Q(−1). For real-rooted Q with no roots ±7, the sum of sign variations for Q(x+7) and Q(−x−7) gives exactly the number of roots outside [−7,7]. This is exact for a real-rooted polynomial with nonzero constant: Descartes gives lower bounds on sign variations for positive and negative roots, and the two variations sum to at most the degree, while the two root counts sum to the degree. Separately, real roots require the Newton-sum matrix (s_(i+j)) for 0≤i,j<r to be positive semidefinite: for real roots it is the sum of the degree-vector outer products over all roots. The verifier checks all principal minors by integers; it needs no approximate root finding.

For (3,3) the first arithmetic filters leave 1 cubic and 290 quartics; the variation and Hermite conditions remove them all. For (2,2) they leave 5 cubics and 49 quartics; after those two tests only the four cubics with (h,e₃)=(−9,637),(−9,833),(5,−917),(5,−721) remain. Each forces det J = |e₃|/7, since det J≥80 divides that number and it is <160. Those four determinants are 91,119,131,103, respectively: all are 3 modulo 4. But the determinant of a 4×4 even integral Gram is congruent modulo 4 to (a₁₂a₃₄−a₁₃a₂₄+a₁₄a₂₃)², hence is 0 or 1. This identity follows by direct determinant expansion: fixed-point terms vanish mod four and the inter-pair signs with coefficient two agree mod four. This closes the four cubics.

Run `python3 -IB verify.py` (Python standard library). This is a proof by necessary arithmetic constraints on the unknown graph; finding or enumerating actual graphs is not asserted.
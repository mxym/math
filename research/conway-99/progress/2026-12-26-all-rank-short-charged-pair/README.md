# Short charged fields are signed-unit: a self-contained forbidden shell-pair table

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2), and let d_i=(3I−A)e_i. For an integral graph field of charge a we use the station identities

    sum x = −11a,      Ax = −4x−2a·1,      x·d_i=7x_i+2a.

They follow from A²=12I−A+2J; a station d_i has charge one, square 23, and (d_i)_i=3. A unit field here means a field with all entries in {−1,0,1}, not a vector of norm one. None of the following uses a rank, support or automorphism assumption.

**1. Nonzero neutral fields have squared norm at least 14.** Suppose x²≤12. If |x_i|≥2, subtract sign(x_i)d_i: the resulting field has charge ±1 and square at most 12+23−28=7, impossible since the squared norm of any integral vector is at least the absolute value of its coordinate sum, here 11. Otherwise x has m≤6 positive and m negative unit sites. At each positive vertex the equation Ax=−4x gives at least four negative neighbors. Count unordered negative pairs with a common positive neighbor. There are at least 6m and at most 2 binom(m,2), since any distinct two vertices have at most two common neighbors. This requires m≥7 (m>0). Parity of square and sum rules out square 13.

**2. Every charge-one field has squared norm at least 21.** If x²≤19 and x_i≥2 then x−d_i has squared norm at most 19+23−2(14+2)=10, contradicting (1): it cannot be zero since d_i²=23. If x_i≤−2 then x+d_i has charge two and square at most 19+23+2(−14+2)=18<22. Thus x is unit with p≤4 positive sites and p+11 negative ones. At a negative vertex Ax=2, so it has at least two positive neighbors. Counting positive pairs through negative common neighbors gives p+11≤2 binom(p,2), false for 0≤p≤4. Since x² is odd, this proves the claim.

**3. Every charge-two field of square at most 30 is signed-unit.** At x_i≥2, x−d_i has charge one and square at most 30+23−2(14+4)=17, impossible by (2). At x_i≤−3 the field x+d_i has charge three but square at most 30+23+2(−21+4)=19<33. At x_i=−2 it has square at most 33 and sum −33. Equality would force all coordinates to belong to {0,−1}, whereas its i-coordinate equals +1. This exhausts all nonunit values. In particular for this charge and cost, absence of the genuine 230 is equivalent to absence of the whole raw charge-two norm-30 shell; this need not hold for other charges or larger square.

For any two actual charge-one fields u,v of squares s,t (not necessarily unit, and not necessarily in the same class), u+v has charge two and square s+t+2u·v. Thus if genuine 230 is absent, the matrix of *forbidden ordinary inner products* between three common charge-one shells is

| |121|125|127|
|---|---:|---:|---:|
|121|−6|−8|−9|
|125|−8|−10|−11|
|127|−9|−11|−12|

The same rule (q−s−t)/2 applies to any missing genuine charge-two shell q≤30. These are ordinary, not centered or finite-field products. For two true 121s, in particular, an actual value −6 forces a genuine 230. No such value can come from a field paired with itself (its square is positive). The table by itself does not exclude a support or a rank.


Independent review of the mass and common-neighbor inequalities and exact arithmetic replay confirmed the stated floors and the complete forbidden-product table.

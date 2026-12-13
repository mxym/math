# A 56-member at size 117 forces a marked companion

Author: Zhang, Yongxian.

Let H be any width-56 hyperplane of a 117-cap in PG(6,3). At least one of the following must hold:

* Some Delta 20-cut of H has a companion of width **at least 43** containing at least nine points in a solid.
* Some Gamma 20-cut of H has a companion of width **at least 44** containing at least nine points in a solid.

Here a companion is a second hyperplane containing the same projective four-space cut. The marked solid need not lie in that cut. This conclusion does not exclude H or give a new ambient upper bound. In particular width 43 on a Gamma cut is allowed even when unmarked.

Suppose neither occurs. By the Delta implication at mxym/math commit 872bed1dfa2063144496b8064a36f6eca3051700 and the Gamma proof in README.md, the three companions have width at most 42 on every Delta 20-cut and at most 43 on every Gamma 20-cut. These are the only companion bounds needed. We spell out the arithmetic because replacing 118 by 117 in the earlier energy argument alone is insufficient.

Use H at infinity. There are n=61 distinct outside affine vectors X in F₃⁶. Choose one common translation making Σx=0, possible since n is 1 modulo 3. Let a range once over the projective normals of H; define n_i by a·x=i. The two types of parent cuts of size 20 occur 252 (Delta) and 56 (Gamma) times. The 56 other normals give cuts of size 11. This small Hill census is given for example by geometry.py at 4294abf3e812cdc4b22f3ba5e1676cc9e00a47da. The companion bounds give bucket caps c=22 on Delta and c=23 on Gamma.

For ω a primitive cube root of unity write E(a)=|Σ_{x∈X}ω^(a·x)|²=(3Σ_i n_i²−61²)/2. Let E20 and E11 be the sums on the respective sections. The signed representatives of H form a set D of 112 vectors with Fourier coefficients 3j−56 on normals of section size j. No difference in X belongs to D since every point of H's cap is present. Parseval and inversion therefore give

    E20+E11 = 61(729−61)/2 = 20,374,
    112·61²+8 E20−46 E11=0,
    E20=9,638.

Write Q(a)=Σ(a·x)² over F₃. Then n₁≡n₂ and n₁+n₂≡Q(a) modulo 3. For each cap c above and each q=0,1,2 enumerate i,j=0,…,c; put k=61−i−j; keep 0≤k≤c with j≡k and j+k≡q modulo 3. The largest (3(i²+j²+k²)−61²)/2 is

| c | q=0 | q=1 | q=2 |
|---|---:|---:|---:|
| 22 | 13 | 1 | 25 |
| 23 | 13 | 64 | 43 |

Even using only the row maxima gives a ceiling 252·25+56·64=9,884. The total slack is 246, and every Delta normal with Q≠2 consumes at least 12. Thus at least 232 projective normals have Q=2. If the rank of Q were at least two, diagonalize over F₃ and hold the last four coordinates fixed, taking the first two coefficients nonzero. For each right side, the first two squares with nonzero coefficients give at most five of the nine ordered pairs (by direct inspection of 0,1,1 as square values). This permits at most floor(5·81/2)=202 projective normals with Q=2, a contradiction. A form of rank zero or a single positive square never takes the value 2. A single negative square never takes the value 1, costing at least 21 on **each** of the 56 Gamma normals. This too contradicts the slack. Hence a marked companion as stated is necessary.

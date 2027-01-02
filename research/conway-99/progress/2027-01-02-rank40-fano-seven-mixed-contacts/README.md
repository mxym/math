# At rank 40, 98 ordinary axes require seven mixed three-contacts per Fano

Zhang, Yongxian

Consider an SRG(99,14,1,2) at station rank 40, without any assumption on the palette. If the [maximum candidate count](../2027-01-02-rank40-ordinary-inertia/) D=98 holds, every genuine Fano f has nonzero residue and has **at least seven distinct ordinary residue directions on which every actual ordinary representative has absolute product three with f**. Consequently M₃≥7F and the [all-rank five-bank inequality](../2027-01-01-global-024-fano018-fifth-bank/) gives
~~~
L24 ≥ b₄ + m₁ + m₂ + 7F + H.
~~~
H counts Fano/018 four-contacts and F counts unoriented Fano lines. In particular if L24=0 and any Fano exists, D≤97. No claim is made that 98 occurs or that a subset with seven exceptional directions exists.

**Why equality in the inertia bound matters.** Write C for the full signed 175-direction ordinary matrix K+14I. It has positive index 75, negative index 100, and has no zero eigenvalues. Let r be the number of occupied directions and s the number occurring just once. The inequalities in the previous note, with D=98, force r=75 (and s≥52). If f has zero residue, its ordinary products are multiples of seven of absolute value at most four, hence zero; the available dimension in that note is then 43 instead of 44, which prohibits 98 by the same integer check. We henceforth assume f has nonzero isotropic residue e. A single isometry of the finite bilinear space takes e to (1,0,0,0) in the model B(u,v)=u₀v₁+u₁v₀+u₂v₂+u₃v₃. Indeed split off a hyperbolic partner of e; the remaining plane is the usual anisotropic binary plane over F₇, whose isometry type is unique. This is a coordinate change, not a graph symmetry.

For every occupied direction choose an ordinary representative whose product with f does not have absolute value three if possible. Orient it on the selected norm-two representative of that direction. The bound of four on Fano/ordinary products is the [mixed-class exclusion](../2026-12-24-fano-mixed-class-excluded/) together with the [mixed angle-five exclusion](../2026-12-24-all-fano-016-mixed-sidon-and-wedge-inventory.md). Thus the canonical lift φ from the previous note recovers this Fano pairing except when the actual magnitude is three, rather than four. A direction at which the exception is unavoidable lies among the 49 directions with B(e,v)=±3. Orient these 49 directions, temporarily, to B(e,v)=3: then φ(3)=−4 and the exceptional value is +3. In this orientation they are indexed by (x,y)∈F₇² with v=((2−x²−y²)/6,3,x,y). For counting nonempty exceptional sets one may force (x,y)=(0,0) into the set: translations act on this chart by an isometry fixing e. Explicitly with t=(u₂,u₃), translate t to t+u₁b/3 and u₀ to u₀−(t·b)/3−u₁(b·b)/18, leaving u₁ unchanged.

**Completion at the 100 unused coordinates.** With H=C⁻¹ consider the full symmetric block [C a; aᵀ 14]. On the 75 occupied directions together with f its principal submatrix is the real positive semidefinite Gram, so the full matrix has a nonnegative coordinate subspace of dimension 76. As C has signature (75,100), its Schur complement S=14−aᵀHa must be nonnegative, for *every* choice of the vector a at the 100 unused coordinates. Denote this unknown set by U; it is disjoint from the chosen exceptional set. The spectrum of C gives H ≥ −I/7. Starting from the default a (φ everywhere with the selected flips), put g=Ha. Replacing a by a+7g on U (zero change elsewhere) increases its quadratic form aᵀHa by exactly
~~~
7||g_U||² + 7 g_Uᵀ(I+7H)g_U,
~~~
where g_U is extended by zero. In particular if that quantity exceeds S then the alleged exceptional set is impossible.

**Exact pricing.** The short Python front end recovers every entry of N=392H (diagonal −20; off-diagonal entries (0,4,1,−2,2,−1,−4) indexed by residue product) and checks CN=392I by full integer multiplication. The canonical vector has 56g indexed by B(e,v) as (0,20,12,4,−4,−12,−20), and canonical S=−21/2; both are verified from scratch. Each flipped index j of sign εⱼ (its preferred chart representative equals εⱼ times the stored representative) changes 56g by εⱼ times column j of N. The integer 4S starts at −42, gains 6 per flip and −εᵢεⱼNᵢⱼ per pair of flips. Write G=56g, P=I+7H. The required contradiction is
~~~
Σ_{i∈U} G_i² + G_Uᵀ P G_U > 112·(4S).
~~~
If 4S<0 there is nothing to check. Otherwise first drop the PSD term and take the 100 smallest squares outside the exceptional set. If insufficient, for any integer vector Y use
~~~
G_Uᵀ P G_U ≥ 2(Y/256)ᵀP G_U − (Y/256)ᵀ P(Y/256).
~~~
The right side plus the squared norm is additive over U up to a constant, so it is bounded below exactly by sorting all available coordinate prices. The source tries rational test vectors; it never uses an optimizer or assumes that the 100 actual unused directions came from a candidate vector. The comparisons use 64-bit integers (each |Gᵢ|≤44 for six flips off the flip set, ≤64 even at flips; |Yᵢ|≤16384; |(56P)ᵢⱼ|≤36). The maximum possible absolute intermediate sum is under 10¹⁵.

For k=1,…,6 unavoidable directions the ordered counts, after fixing one point of the set at the chart origin, are 1, 48, 1,128, 17,296, 194,580, 1,712,304. Respectively 0,0,0,8,19,540,659,592 have initially nonnegative Schur complement. Only 48 six-flip cases require the last inequality; every one has a strictly positive exact price. The zero-flip case already has S<0. This proves the conclusion even though the actual 75 occupied directions were never enumerated.

Run `python3 -IBu verify.py` with the standard library and a C++17 compiler. Only the proof of the 98 global bound and the separately cited ordinary/mixed angle and 024 bank facts are external.

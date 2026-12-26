# A true rank-five frame of price 212 needs at least 36 graph sites

Zhang, Yongxian

On the selected rank-42, determinant-49, no-Fano N333=412, (M,S)=(0,1) face of the hypothetical Conway graph, if the actual frame price is E=212 and the real defect space W has dimension five, the **union of the supports of W has size at least 36**. No assumption on the multiplicity of the exceptional field s, or on the separate radial price C, is used. This does not exclude E=212, N412, or rank 42.

## A simple integral eigenprojector

Use the primitive graph-coordinate basis H of W, G=HᵀH, the integral self-adjoint-for-G matrix B, and integral L with B²−49I=LG, as in the [rank-five setup](https://github.com/mxym/math/commit/34ac0110b318804d39e611603b3901d94affbc9a). If λ is a simple integer root of f=char(B), choose an integral primitive coefficient eigenvector v. Put a=gcd(Gv), n=vᵀGv and ρ=n/a. Then a divides |λ²−49| by the equation LGv=(λ²−49)v and primitivity. Put β(x)=f(x)/(x−λ). Self-adjointness gives

    β(B)=f′(λ) v(vᵀG)/n.

Since v and Gv/a are primitive integral vectors, the gcd of all entries in their outer product is one. Integrality of the polynomial matrix proves ρ divides f′(λ). The genuine Gram is induced by the anisotropic physical station plane in characteristic seven. Thus if 7 divides n then Gv≡0 (mod 7), whence (λ²−49)v≡0. If 7 does not divide λ, this contradicts primitivity of v, so ρ also cannot be divisible by seven.

We apply only λ=−1, and only when the part m of |f′(−1)| coprime to seven is at most 13. The exhaustive finite tests use a|48, ρ|m, n=aρ. For each n, |vᵢ|²≤n(G⁻¹)ᵢᵢ by Cauchy, so there is a literal finite five-coordinate box with no approximation. Check n=vᵀGv, gcd(v)=1, gcd(Gv)=a. If the root is absent, multiple, or gives m>13 the test is skipped, not counted as a rejection.

## Full 35-site mother and final strict separation

The [34-site theorem](https://github.com/mxym/math/commit/34ac0110b318804d39e611603b3901d94affbc9a) excludes all smaller supports. Thus a putative example here has 35 **nonzero** site rows. Reuse that proof's determinant ceiling 3,428,628, true 5D Gram prefix enumeration, inertia restrictions, shifted Smith divisibility checks and integer Newton/Hermite root test at tr(B²)=457. Use the wider [35-site geometric conditions](https://github.com/mxym/math/commit/e89e0e35704db85d6be83c09f91aa3cc5c16761b), not the 34-site filters: in particular 022s at absolute product nine are allowed and two 030 fields are not suppressed. These restrictions do not use the repeated-s assumption of the [previous 35-site pair theorem](https://github.com/mxym/math/commit/58e4a23897315abf4079ea4a4214d076e40bfafe).

There are 1,317 / 26,797 / 768,745 prefix forms on 1,456 determinants; 5,770,906 arithmetic quintics give 4,025 real-root cases and 101 compatible inertia cases on 48 determinants. The 4,818 supported labelled forms have 520 signed-permutation representatives. After shell and Smith tests 218 Gram/spectrum pairs remain, 207 with zero among the roots. Fifteen have a 028 pair at absolute product 14; a further 72 have nonmatching 022 absolute-eight pairs (both impossible [on 35 or fewer sites](https://github.com/mxym/math/commit/9c6744e6cab2f0cfc3ad81b81e0952b971485a65)); the simple-root projector discards a further 101 pairs, leaving 30.

For each enumerate station rows up to sign exactly as in the 34-site proof, with sum of outer products G and population 35. Row leverage is ≤4/9 by the full −4 projector; unit 022/026/030/032 columns have entries 0,±1; all tested fields of squared norm h have magnitude at most floor(h/14) here. A 028 difference at angle eight must be nonunit on this support, has one double coordinate, and distinct nonunit 028s have |dot|=7 (each equals, up to sign, dₚ−s with unique double at p). Actual 022 pairs at angle nine have unit 026 difference; their intersection therefore has size nine with no opposite sign in the aligned orientation and their union is all 35. An angle-eight pair has exactly one opposite station by its nonunit 028 difference. Every nonzero coefficient class mod 2 has weight at least eight by saturation and the graph-code minimum. These give integer equalities A y=b and inequalities U y≤d on nonnegative populations y. For all 30 forms a supplied integer price w, nonnegative on inequality coordinates, satisfies wᵀ[A;U]≥0 and wᵀ[b;d]<0 (minimum strict margin 6, largest absolute price 8). No floating-point solver is used by the verifier.

Run `python3 -I -B verify.py` (Python + NumPy). All initial data, checked full candidate counts, integral-eigenvector boxes, and terminal prices are included.
Independent cold replay: all 218 candidate real Gram/spectrum pairs accounted for; 15 actual A2, 72 matching, 101 exact integral projector contradictions and 30 strict integer populations. Minimum price margin 6. Exit status 0.

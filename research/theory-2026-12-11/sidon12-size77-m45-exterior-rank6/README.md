# Radical 45-section exteriors in the maximum-45 branch have polar rank at least six

**Zhang, Yongxian.** Research note, 2026-12-11.

Let S⊆F₂¹² be binary Sidon, |S|=77, with maximum affine eleven-section 45. Translate XOR(S)=0, and let an actual 45-side A have a radical normal w for the polar form of q_S(u)=k_S(u)/2 mod2. Denote its opposite 32-side by B. Then the exterior quadratic q_B has polar rank at least 6. This is necessary structure within the maximum-45 branch, not an upper bound of 76.

## 1. Fixed assumptions and the hypothetical rank four

Use the [standalone exterior moment theorem](https://github.com/mxym/math/commit/11af2f0af4544fbab6d1d69ff7dd45f7c7cb9bd3), which does not require pairing of other normals. The true width45 implies W_S(w)=+13, so A is on side zero and contains the centered ambient origin geometrically (not necessarily as a point of S). In common eleven-dimensional linear coordinates both A and B have zero XOR (B is translated by the transverse coordinate, which preserves its even XOR). Their physical difference sets ΔA and ΔB are disjoint. Here m=45, so the two signed lifts W_A±W_B both lie in {−11,−7,−3,1,5,9,13} off the single base principal. The allowed ordinary cells for a=W_A, b=|W_B| are exactly the necessary triangle table:
```
b 0   a −11,−7,−3,1,5,9,13
b 4   a −7,−3,1,5,9
b 8   a −3,1,5
b12   a 1
```
The true principal is (45,32). The earlier theorem leaves only rank4 with nonzero radical restriction below rank6. We now assume this type and obtain a contradiction.

The polar rank of ambient q_S in the actual m=45 branch is at least8 by the fixed polar-rank result used by the [previous m45/t20 proof](https://github.com/mxym/math/commit/795d3701d2476372b5045210da5c19eaa5d85efb). Since w is radical and q_S(w)=0, q_S descends with unchanged rank to base eleven-frequency space, where q_S=q_A+q_B. The frequency zeros and ranks here depend on the actual affine sections, not on auxiliary placed slots.

For rank4 of q_B and nontrivial radical restriction, fix physical U_B of dimension five, the annihilator of all frequency translations preserving q_B. Use q_B(z)=z₀z₁+z₂z₃+z₄ on its dual tags z∈F₂⁵. Indeed pick a symplectic four-basis and a radical variable on which q_B=1; adding the radical vector to selected basis vectors sets their individual q-values to zero without changing their polar pairings. The normalized inverse K_B has magnitudes 1/4 on the 16 physical directions with last coordinate one, and is zero elsewhere. On that affine hyperplane 4K_B is the sign (−1)^(x₀x₁+x₂x₃). Its affine group preserving that sign is transitive on the positive directions and on the negative directions. The standard-library verifier explicitly enumerates the 720 affine sign-preserving four-coordinate permutations and checks both orbits with labels 16 and 19. Each such affine map on the support extends to a linear map on U_B by (x,t)↦(Lx+tb,t), preserving the inverse on all of U_B and hence q_B after dualizing.

## 2. Exact necessary rows

There are N=2048 base frequencies and n=N/32=64 per tag. For every ordinary allowed (z,b,a) introduce a nonnegative frequency count. The principal is not a variable. On physical U_B introduce actual point indicator a₀(x) for A and its pair indicator η_A(x), pair indicator η_B(x) for B, and nonnegative actual A triple and quadruple counts τ_A(x),T_A(x) for distinct unordered subsets summing to x. The three indicators alone are required to be binary (the numbered proof tree branches on them only). Pair flags vanish at0, T_A(0)=0 by Sidon, and η_A+η_B≤1. The model intentionally uses no assumptions sufficient for realizability.

Every tag adds its size (principal removed only in tag0), B second-moment row 32+2η̂_B, and the four A normalized tag moments
```
â₀,    45+2η̂_A,    133 â₀+6τ̂_A,    5985+524η̂_A+24T̂_A.
```
Hats here are unnormalized on U_B. Multiplication by64 and removal of the appropriate power of the actual principal gives the ordinary-count rows. The weighted tuple repeats are exactly those in the earlier exterior proof. The B four-subset identity
```
T_B(x)=20−24δ₀(x)−16K_B(x)−6η_B(x)−4(K_B*η_B)(x)
```
adds T_B(0)=0 and T_B(x)≥0 on every other x∈U_B. We also impose 960≤wt(q_S)≤1088, which is the maximum weight deviation 64 from rank≥8 on eleven frequencies; expand as q_S=q_A+q_B on each tag, with principal contributing zero.

For the extra mixed rows let P=A+B be the actual sumset of the two base-coordinate point sets. Its 45·32=1440 sums are all distinct by ΔA∩ΔB=∅, and W_P=W_A W_B. For every physical x,
```
N⁻¹Σ_u (W_A W_B)²(u)(−1)^(u·x) = |P∩(P+x)|.
```
It equals 1440 at x=0, and lies between 832=2·1440−2048 and 1440 at any other site. A second mixed transform has exact interpretation
```
N⁻¹Σ_u W_A(u) W_B(u)² (−1)^(u·x) = |P∩(x+B)|.
```
This lies between 32a₀(x) and32, since if x∈A all 32 members of x+B lie in P. In either transform use x∈U_B so the Fourier sign is constant on each tag. The ordinary rows subtract true principal 45²·32² or 45·32² respectively. These are identities and bounds for every actual physical x, not estimates about possible joint tables.

## 3. Exact weight squeeze and the only possible profiles

Two positive integer combinations of the listed rows, checked by the standard-library verifier, imply
```
129344/105 ≤ wt(q_A) ≤ 7248/5.
```
Each dual coefficient on a nonnegative variable is checked to cover the desired objective coefficient; no LP solver executes during verification. The possible weights of a Boolean quadratic on eleven frequencies are 1024 if the restriction to the radical is nontrivial, or 1024±2^(10−r/2) if rank r and radical restriction zero; an identically zero form is allowed and q_A(0)=0 excludes the constant-one form. The only allowable weight strictly between1152 and1536 is1280. Hence q_A is elliptic rank4 and vanishes on its own radical.

The polar sum M_A+M_B has rank≥8; each summand has rank4, so the rank is exactly8 and their physical row spaces U_A and U_{B,0} are disjoint. In addition to U_{B,0}, q_B depends on one linear coordinate λ outside U_{B,0}, with U_B=U_{B,0}+⟨λ⟩. If λ is outside U_A+U_{B,0}, the intersection U_A∩U_B is zero. If λ is in that sum, the intersection is a line ⟨h⟩, with nonzero h∈λ+U_{B,0}=supp K_B. These two algebraic cases exhaust the full rank-four exterior assumption, regardless of ambient radical type.

For each B frequency tag z, let L_A(z) count a≡1 mod8 (q_A=1). The normalized average of the q_A sign over the tag retains exactly the Fourier coefficients of q_A supported in U_B. Elliptic q_A has K_A(0)=−1/4, so if intersection is zero every tag has L_A=64(1+1/4)/2=40. In the line case it retains K_A(h)=±1/4 as well. The tag average is −1/4+K_A(h)(−1)^(h·z), hence L_A is48 on one affine half and32 on the other. Using the two true K_B orbits of h, the four profiles are h∈{16,19} and choice of the bit value on the width48 side. This is an affine symmetry of the actual coordinate equations, not just a reordering of numerical rows.

## 4. Proof-producing checks

The uniform L_A=40 case is impossible by one exact positive integer row combination with RHS −1298472960. For the four half-profiles the included binary trees cover all assignments of the branched real indicators; unused indicators may remain fractional. At each terminal leaf a positive integer row combination has nonnegative coefficients in all variables and a negative RHS. The branches fix only a 0/1 coordinate with its two actual complementary values, from the point/pair indicators. Thus a certificate eliminates even the relaxed rows at each leaf. The distribution of leaves for the four half-profiles is 19,1,1,45 (66 terminal certificates in total); enumeration of the group and all these leaf checks are performed anew by the standard-library verifier without opaque solvers. Neither numeric LP nor MILP unsatisfiability claims are required inputs to this proof.

Run `sha256sum -c SHA256SUMS` then `python3 verify.py` (standard library). Its exact stdout is verification.txt.

## 5. Scoped implication, not a global 77 exclusion

In the m45/t21 subcase where every actual H45 containing a true C21 is radical, the exact incidence count in the [previous analytic note](https://github.com/mxym/math/commit/11af2f0af4544fbab6d1d69ff7dd45f7c7cb9bd3) forces some genuine radical exterior of rank at most6. Hence at least one of those real B32 has **exactly rank6**. If ambient q_S is nontrivial on its radical, the same count further forces at least one of rank6 with trivial radical restriction. There is no claim forbidding rank6, the other m45/t21 subcase, or all size77 sets.

See the [scoped independent audit](AUDIT.md) and the [verified output](verification.txt).

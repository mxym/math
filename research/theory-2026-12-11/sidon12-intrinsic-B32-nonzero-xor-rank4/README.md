# A nonzero-XOR binary Sidon 32-set with Walsh bound 12 has polar rank at least four

**Zhang, Yongxian.** December 12, 2026.

**Theorem.** Let B be a Sidon set of 32 points in F₂¹¹ (no four distinct elements XOR to zero). Assume g=XOR(B) is nonzero and |W_B(u)|≤12 for all u≠0, where W_B is the unnormalized Walsh transform of 1_B. Put h(u)=u·g and q_B(u)=binom((32−W_B(u))/2,2) mod 2. The polarization of q_B restricted to h=0 has rank at least four.

This theorem concerns B alone. It assumes no second bank, ambient 77-point set, maximum section, or ambient phase sign. It supplies a necessary condition for the appropriate sections in the twelve-dimensional Sidon problem, but does not decrease that problem's current upper bound. Because an alternating bilinear form has even rank, we need only rule out ranks zero and two.

## 1. Exact Fourier identities and the repeated-point count

The phase is quadratic because q_B(u)=Σ_{b<c}(u·b)(u·c), where the sum is over distinct actual B-points. The parity of (32−W_B(u))/2 is h(u). Write η, τ, T for the true unordered distinct-pair, distinct-triple, and distinct-quadruple sum counts. Let bar denote summing over each physical coset of ⟨g⟩. If K is the normalized inverse transform of (−1)^q₀ on the physical quotient, then
  bar T = 40 −24 δ₀ −16K −6 bar η −4K*bar η.
Indeed, on h=0 check the ordinary four Walsh magnitudes 0,4,8,12 in
  W_B^4=(112−48σ)W_B²−1152+1152σ+983040 δ_{u=0},  σ=(−1)^q_B.
Insert the genuine second and fourth moments W_B²=32+2 hatη and W_B⁴=3008+368 hatη+24 hatT. The principal term contributes 983040/(24·1024)=40. The hat denotes the unnormalized Walsh transform; the inverse kernels use normalization 1/1024 on the even frequency slice and on the odd frequency coset. Since T(0)=0 by Sidon, bar T(0)=T(g).

On h=1 check the signed palette σW_B∈{−10,−2,6}, giving W_B³=−6σW_B²+52W_B+120σ. The genuine third moment W_B³=94W_B+6 hatτ therefore gives
  τ(x)−τ(x+g) = −12 K_o(x)−2(K_o*η)(x)−7(1_B(x)−1_B(x+g)),
where K_o(x)=1024⁻¹ Σ_{h(u)=1}σ(u)(−1)^(u·x) and K_o(x+g)=−K_o(x). Since the two affine restrictions of q_B differ by an affine linear form, K_o is supported on exactly 2^r physical quotient cosets at magnitude 2^(−r/2), where r is the polar rank on h=0.

For completeness, on the ten-dimensional even frequency space let β be the polarization of the restricted phase a, and R its radical. The squared normalized inverse transform of (−1)^a at x is 2⁻¹⁰ Σ_{t∈R}(−1)^{a(t)+x·t}: in the square, change the two summation variables to y and y+t, then the sum over y vanishes unless t∈R. The character sum is either zero or 2^(-r), according as x does not or does agree with a on R. Thus the support is one affine coset of R's annihilator. The odd restriction is an affine-linear perturbation of a, so it has the same support direction and magnitude; its two true g-lifts have opposite signs.

For b∈B outside the K_o support with b+g∉B, there is no triple summing to b, and pairing each quotient pair d,d+g in the convolution bounds the signed contribution by 2^(r/2): each η(d)−η(d+g) is 0 or ±1. Thus τ(b+g)≥7−2·2^(r/2) for these points. At least 32−2ε−2^r points qualify, because the only possible doubled quotient fiber is the actual g-pair. Therefore for r=0,2,
  Σ_{b∈B}τ(b+g) ≥ (32−2ε−2^r)(7−2·2^(r/2)).

**The exact counting identity has a repeated-point term:**
  Σ_{b∈B}τ(b+g) = 4 T(g) + 30 ε.
When the triple does not contain b, the resulting quadruple has four distinct points and contributes once per choice of b. When the triple contains b, its other two points are the unique g-pair, so if that pair exists each of the other 30 choices of b contributes this genuine triple. This term is needed even though τ counts only distinct triples.

## 2. Rank zero, hyperbolic rank two, and all remaining rank two at ε=0

At rank zero K is a positive delta, so T(g)≤16−6ε. The upper bound for the sum is 64+6ε, whereas the lower bound is 5(31−2ε), a strict contradiction for ε=0 or1. At hyperbolic rank two with zero radical restriction, K(0)=+1/2 and K has three positive signs and one negative sign, all absolute 1/2. Since barη≤2, the convolution at0 is at least −1; the upper bound is T(g)≤12−6ε, hence 4T(g)+30ε≤48+6ε. The lower bound is 3(28−2ε), again strictly larger for ε=0 or1.

At rank two with nonzero radical restriction K is supported away from zero, still with one negative entry of magnitude 1/2 and three positives (its total mass is 1). Consequently T(g)≤20−6ε. For ε=0 the lower bound84 beats80. No contradiction is inferred from this inequality at ε=1.

For elliptic rank two with zero radical restriction and ε=0, let U be the inverse-transform support, a linear two-space in the quotient, with K(0)=−1/2 and all other values +1/2. Put k=Σ_{U\{0}}barη. The even formula gives T(g)=24−2k; 4T(g)≥84 gives k≤1. Let W be the actual inverse image of U in the eleven-dimensional physical space. The support coset of K_o is a real coset of W. The total number of genuine B-pairs with difference in W is k, so this support coset can contain at most two points of B. Thus at least 30 points contribute at least3 to the sum, forcing T(g)≥23 and hence k=0, T(g)=24 exactly. B projects injectively modulo W.

Translate B so the support coset is W, taking its sole B point as the new origin if it contains one; B even retains its XOR and true pair/quadruple counts. In the odd phase this translation moves K_o by the same t because the sign of W_B and its binomial phase are changed together. The even kernel is unchanged. If the B projection avoids zero, the odd formula at each b gives τ(b+g)=7+2(K_o*η)(b). In the sum over b, any nonzero convolution contribution is from a true triple of distinct B points with three different nonzero quotient points summing to zero. The triples are counted exactly three times with the same K_o value. Twice that value is an integer, so the total is 32·7≡2 (mod 3), whereas its exact value is 4T(g)=96≡0. If the projection contains zero, B∩W={0}. No B pair difference lies in W, so (K_o*η)(0)=0 and τ(g)=7+12K_o(0), either 1 or 13. The other 31 contributions are at least 31·3, forcing τ(g)=1 and K_o(0)=−1/2. For each b≠0 the unique pair {0,b} contributes 2K_o(0)=−1. All other nonzero contributions again run over genuine triples of distinct nonzero quotient points and count three times. Thus the sum over b≠0 is congruent to 31(7−1)≡0 (mod 3), whereas it equals 96−1=95, impossible.

## 3. A true g-pair: rank two with nonzero radical restriction

Use the even and odd identities from Section 1, now with ε=1 and nonzero radical restriction. Let \(K\) be the even inverse kernel on \(F_2^{11}/\langle g\rangle\), and \(K_o\) the odd inverse kernel on the true \(F_2^{11}\). Each is supported on four quotient labels forming one affine coset of the same two-dimensional polar image \(U\); for \(K\) its coset misses zero. Each value has magnitude \(1/2\). The even \(K\) has three positives and one negative, because its total mass is 1. With the projected pair flag \(\bar\eta\in\{0,1,2\}\), the even identity gives
\[
T(g)=10-4(K*\bar\eta)(0)\le14,
\]
and this number is even since the convolution is half-integral. Translate B so its genuine \(g\)-pair is \(\{0,g\}\), and put \(D=B\setminus\{0,g\}\). For each \(b\in D\), \(b+g\notin B\) and \(\tau(b+g)\ge1\) from the true triple \(\{b,0,g\}\). Outside the odd support, the odd cubic identity gives \(\tau(b+g)\ge3\): each of four projected label differences contributes at most \(1/2\) in absolute value to the convolution. Let \(s\) count D-points in the odd support, so \(s\le4\). The endpoint targets are in B and contribute zero. The corrected count gives
\[
4T(g)+30=\sum_{b\in D}\tau(b+g)\ge90-2s\ge82.
\]
Thus the even \(T(g)\) is 14 and the sum is 86, in particular \(s\ge2\). A positive-support point \(b\in D\) would give \(\tau(b+g)\ge7+6-4=9\) instead of baseline 1. This adds 8 and gives at least \(98-2s\ge90\), impossible. All \(s\) occupied support points therefore have value \(-1/2\).

The following shared identity does not require a radical-type assumption. Write \(L=\sum_{b\in D}K_o(b)\). The odd identity gives total \(210+12L+2\sum_{b\in D}(K_o*\eta)(b)\). In the convolution sum one may include both endpoints as arguments: \(K_o*\eta\) is antisymmetric under \(g\), so the two added contributions cancel. Expanding over all b and the true pairs \(\{y,z\}\subset B\), repeated-b terms contribute \(31L\), since each point is the residual term for exactly 31 choices of the other point and \(K_o(0)+K_o(g)=0\). Every unordered triple of distinct points then contributes three times. Among these triples, those with exactly one endpoint cancel in pairs by swapping endpoints. Those with both endpoints give \(\sum_{y\in D}K_o(0+g+y)=-L\) before the factor three. Thus the coefficient \(12+2\cdot31=74\) drops by \(2\cdot3=6\), giving the exact formula
\[
86=210+68L+6\sum_{\{b,y,z\}\subset D}K_o(b+y+z).
\]
Each odd kernel value is half-integral, so modulo 3 the right is \(2L=-s\). Hence \(s\equiv1\pmod3\), and \(2\le s\le4\) forces \(s=4\).

Let \(Q\) be the four negative odd-support points and \(Y\) the other 26 in D. The projected Q is the entire affine 2-plane parallel to U, so the XOR of the four actual Q points belongs to \(\{0,g\}\). Sidonicity excludes zero, hence their XOR is \(g\). The six true Q pairs occupy both lifts of each nonzero U label: each such projected difference occurs for two Q pairs, whose actual differences are distinct by Sidon.

For \(b\in Q\), the only pair sums contributing to \((K_o*\eta)(b)\) lie above U. Both lifts of each nonzero label cancel, leaving the genuine \(g\)-pair's term \(-K_o(b)\). Hence its target has \(\tau(b+g)=2\). The sum 86 now forces each of the 26 Y targets to have \(\tau(b+g)=3\), exactly its lower bound. For each \(b\in Y\) this makes the odd convolution equal \(-2\), so each of its four contributing projected pair labels has exactly one nonzero lift, at the sign giving \(-1/2\). The actual four pairs \(\{b,q\}\), \(q\in Q\), already realize these four labels and signs, since the evaluation is \(K_o(b+b+q)=K_o(q)\). Thus no other pair can have one of those projected labels.

A true \(g\)-quadruple cannot contain one endpoint of the original \(g\)-pair, because swapping it for the other endpoint gives a forbidden four-distinct zero sum; it cannot contain both, because the other two points would need to sum to zero. A true \(g\)-quad with one Q and three Y violates the just proved projected-label saturation, comparing the pair with that Q and one Y to the pair of the two other Y. Two Q and two Y would give a Y-pair sum over U; every nonzero U label already has both lifts used, and the zero label cannot occur for distinct Y-points in distinct \(g\)-fibers. Three Q and one Y would put the Y projection in the full projected Q support, also impossible. Thus Q itself is the only true \(g\)-quad containing any Q-point.

There are consequently 13 true \(g\)-quadruples on Y alone. Each \(b\in Y\) has three actual triple representations of \(b+g\); one is the repeated-b triple \(\{b,0,g\}\), the other two give two actual quadruples containing b. XORing the 13 quadruple equations gives 0 on the point side (each b occurs twice) and \(13g=g\ne0\) on the right. Contradiction.

## 4. A true g-pair: elliptic rank two

Use the elliptic K and its support U from Section 2, but with ε=1. Writing k for the actual number of pair sums with nonzero projected label in U gives T(g)=20−2k. Let D be B without the two g endpoints, let s count its hits in the odd support, and let z=2Σ_{b∈D}K_o(b) count positive minus negative hits. The same shared identity in Section 3 gives z≡2+k modulo 3. The genuine target sum 110−8k is at least 90+2s+4z by the lower bounds 3, 1 and 9 at off-support, negative and positive points. Thus k≤3, and binom(s,2)≤k because each pair of distinct support hits has a genuine nonzero projected label in U. These constraints and z≡s modulo 2, −s≤z≤s≤4 leave four shapes (k,s,z): (0,1,−1), (1,0,0), (1,2,0), (2,2,−2).

The remaining two odd couplings and all four shapes are excluded by the exact integer combinations in `verify.py`. See [the elliptic certificate proof](elliptic-epsilon1.md) for the precise coordinate normalization and the proof of every row family. Its variables count true quantities from B, not from a projection presumed Sidon or from a hypothetical second bank. Each of the eight positive combinations has all variable coefficients nonnegative and a strictly negative right side. This completes the proof.

## Reproduce

Run `sha256sum -c SHA256SUMS` and `python3 -B -S verify.py`. The verifier uses only the Python standard library and checks the finite elliptic certificate step; Sections 1–3 are analytic. No external catalogue or earlier mixed certificate is needed. `VERIFICATION.txt` records a replay of the fixed bytes.

See the [scoped independent audit](AUDIT.md).

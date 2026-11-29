# Product-weighted modular phases and digit-Fourier gauges of cyclic stabilizers

There are two separate conclusions.

1. For fixed \(m,D\), a unit-modulus degree-\(D\) integer phase modulo \(m\), multiplied by **arbitrary complex one-site factors in the unit disk**, has a deterministic quasipolynomial additive estimator on any explicitly given independent finite-alphabet input (the polynomial acts on the specified binary symbol encodings). The algorithm also approximates every fiber of an arbitrary finite abelian additive label at once, as a sparse table. Unlike [the unweighted layer PRG](FactorLayeredProductPRG.md), the local factors need not be roots of bounded order, and need not have nearly uniform magnitudes.
2. Fix a cyclic qudit dimension \(d\). The complex overlap of **any** phase-specified pure cyclic Weyl stabilizer state with a normalized product bra has a uniform deterministic quasipolynomial additive estimator. The label module need not be free. The additional gauge uses local Fourier transforms on **radix digit blocks**, not necessarily cyclic Clifford gates. There is an explicit nonfree ququart example in which this gauge has a genuine third-order phase interaction, so the [free-module pair-phase FPTAS](FactorRobustModularPairFPTAS.md) does not just carry over to this gauge.

Write \(N\) for the bit length of the specified input, \(\varepsilon\in(0,1)\) for absolute error and \(J=2+\log((N+2)/\varepsilon)\). The time bound is
\[
  2^{O_{m,D}(J^{\,\omega(m)+1}(\log J)^2)}
\tag{1}
\]
with \(\omega(m)\) replaced by \(\omega(2m)\) if \(m\) is odd; \(\omega\) counts **distinct** prime divisors. The quantum consequence has \(m=2d\), \(D\) a constant depending only on \(d\), and hence time \(2^{O_d(J^{\,\omega(2d)+1}(\log J)^2)}\), including \(2^{O_d(J^2(\log J)^2)}\) for powers of two. These statements do not decide \(\mathsf P\) versus \(\mathsf{BQP}\), estimate a general Clifford product-to-product amplitude, or give precision relative to an exponentially small overlap.

## 1. Smoothing a derivative-closed class with arbitrary product factors

For a finite product torus \(T=(\mathbb Z_r)^n\), put \(U\) for its uniform law. Let the tests be bounded by one. Suppose that for every test \(f\) in a class \(\mathcal C_t\) and all fixed \(a,b\in T\), the function \(x\mapsto f(x+a)\overline{f(x+b)}\) belongs to \(\mathcal C_{t-1}\). If \(X\) fools \(\mathcal C_{t-1}\) with mean error \(\eta\) and \(L\) is an independent \(\delta\)-biased distribution on \(T\), then \(X+L\) fools \(\mathcal C_t\) with error at most
\[
                     \sqrt{\delta^2+4\eta}.
\tag{2}
\]
Indeed for \(\sigma=L-U\) let \(h(x)=\mathbb E_{y\sim L}f(x+y)-\mathbb E_U f\). The squared error is at most \(\mathbb E_X|h|^2\). Expand the square with signed weight \(\sigma(a)\sigma(b)\), whose total absolute weight is at most \(4\); this costs at most \(4\eta\) compared with \(\mathbb E_U|h|^2\). Parseval and the bias bound give \(\mathbb E_U|h|^2\le \delta^2\mathbb E_U|f|^2\le\delta^2\). This is the usual sum-of-small-bias argument, written for bounded complex tests and an arbitrary base class.

The product of one-site functions belongs to the same product class under the operation
\[
  \left(\prod_i u_i(x_i+a_i)\right)
  \overline{\left(\prod_i u_i(x_i+b_i)\right)}
       =\prod_i\big(u_i(x_i+a_i)\overline{u_i(x_i+b_i)}\big).
\tag{3}
\]
Thus such factors can ride unchanged in type, though not pointwise in value, through a derivative-graded phase argument. At modulus \(1\) the required base generator is the [Gopalan–Kane–Meka Fourier-shape generator](https://arxiv.org/abs/1506.04350), Theorem 1.1: it fools every \(\prod_i u_i(x_i)\) on any fixed uniform alphabet \([r]^n\) with seed \(O(\log(n/\eta)(1+\log\log(n/\eta))^2)\). It is important to start with this base, not to assume that arbitrary complex unary factors satisfy the bounded Fourier growth theorem for finite-order phases. For example the Fourier mass at level one of \(\exp(i n^{-1/2}\sum_i(-1)^{x_i})\) grows on the order of \(\sqrt n\).

## 2. Modular descent and alphabet enlargement

For a modulus \(m>1\) let \(p\) be its least prime divisor and \(p^a\Vert m\). In this section \([r]=\{0,\ldots,r-1\}\), with \(2\le r\le p\). The uniform test class is
\[
 x\longmapsto e_m(P(x))\prod_i u_i(x_i),\qquad x\in [r]^n,
\]
where \(P\) is an integer polynomial of degree at most \(D\). A constant unit scalar is harmless.

First take \(r=p\). Use the derivative grading of [Lee–Lovett–Nareddy–Viola](https://eccc.weizmann.ac.il/report/2026/251/), Lemma 2.5; the same elementary grading below also covers the prime terminal step. By CRT lift the phase to the product of a \(p^a\)-phase polynomial of degree at most \(D\) and an \((m/p)\)-phase which is a sum of functions each depending on at most \(D\) coordinates. For the latter class use arbitrary such junta tables, which are closed under shifts in \((\mathbb Z_p)^n\) and differences. Under \(x\mapsto x+z\bmod p\) write the representative of each coordinate as \(x_i+z_i-p\,c_i(x_i,z_i)\), where \(c_i\) is a one-site carry. The difference of the ordinary shifts cancels the highest degree, and all remaining carry terms are divisible by \(p\) and still touch at most \(D\) coordinates. Multiplication of the phase exponent by \(p\) changes its modulus from \(p^a\) to \(p^{a-1}\), embedded into \(m/p\). Thus a difference lowers the degree of the \(p^a\)-part by one while retaining the junta-size bound of the lower-modulus part. At degree zero the \(p^a\)-phase is constant. Every lower-modulus \(D\)-junta table over \([p]\) interpolates as a polynomial of degree at most \(D(p-1)\) over \(\mathbb Z_{m/p}\): the local Vandermonde determinants have factors only \(1,\ldots,p-1\), all units. At \(m=p\) this lower-modulus phase is identically one. Throughout, product factors are preserved by (3).

Induct on the number of prime factors counted with multiplicity. Use a generator for modulus \(m/p\) on \([p]^n\) at increased fixed degree as the base, then append \(D\) independent small-bias shifts by (2). Small-bias spaces of seed \(O(\log(n/\delta))\) on fixed \((\mathbb Z_p)^n\) are standard (e.g. the [same modular PRG paper](https://eccc.weizmann.ac.il/report/2026/251/) Lemma 4.1); alternately one can use the polynomial-evaluation character construction in a field extension of \(\mathbb F_p\). Having final error \(\eta\) requires base and shift accuracies powers of \(\eta\) of fixed exponents. For example in one inductive step pick previous accuracy \(\eta^2/8\) and bias \(\eta/2\). Therefore each modulus descent costs \(O_{m,D}(\log(n/\eta))\) **additional** seed bits and a fixed change to the degree and accuracy exponents.

For \(r<p\), take \(s\) independent full uniform vectors on \([p]^n\), reduce each coordinate mod \(r\), and sum mod \(r\). For a single coordinate the nontrivial character magnitudes of the reduced uniform law are at most \(1/2\): writing \(p=qr+b\), full periods vanish and the incomplete sum has modulus at most \(\min(b,r-b)\le p/2\) before normalization. After \(s\) steps Fourier inversion therefore makes the product law \(O(nr\,2^{-s})\)-close in total variation to \(U_r\). Use \(s=O(\log(n/\eta))\) to spend at most \(\eta/2\) mean error. Replace each uniform \([p]\) vector in turn by an independent \([p]\) generator at error \(\eta/(2s)\) while fixing all other samples; the local maps are \(x_i\mapsto (x_i+w_i)\bmod r\), valid also when an argument was first reduced. Their substitution keeps the arbitrary unary weights unary and interpolates the modular input in degree at most \(p-1\) on \([p]\). The test degree rises to at most \(D(p-1)\). Thus a **strict** alphabet enlargement multiplies seed length by \(s\), not the alphabet size. This uses the coordinatewise hybrid from modular PRGs, but uses full-product TV instead of a finite-order Fourier growth assertion for the product-weighted test.

Start on uniform bits. The alphabets in this recursion only increase to successive least primes, and repeated removal of the same prime incurs no alphabet cost. There are at most \(\omega(m)\) strict enlargements, including the initial jump from \(2\) if \(m\) is odd, and at most \(\omega(m)-1\) if \(m\) is even. Each base precision and \(\log(n/\eta)\) under the fixed-depth recurrence are within a fixed multiplicative factor of the initial \(1+\log(n/\eta)\). With \(h\) the number of enlargements, this yields seed
\[
 O_{m,D}\left((1+\log(n/\eta))^{1+h}
          (1+\log(1+\log(n/\eta)))^2\right).
\tag{4}
\]
In particular for even \(m\), \(1+h\le\omega(m)\). For odd \(m\), \(1+h\le 1+\omega(m)\); equivalently use the even-modulus bound with \(2m\). Accordingly the time bound (1) is stated for even \(m\); for odd \(m\) use the same formula with \(\omega(2m)\) in place of \(\omega(m)\). This includes all the quantum uses. All added shifts and hybrid generator copies have independent seeds; no statistical independence of the designated output bits of one short generator is assumed.

## 3. Product laws, continuous unary phases, and fiber output

For each independent symbol use its inverse-CDF sampler with \(k=O(\log((N+2)/\varepsilon))\) independent fair bits. Round cumulative probabilities dyadically so the chance of any changed symbol under the joint coupling is \(O(\varepsilon)\); the required \(k\) depends only on the sum of alphabet sizes and precision. Arrange the fair bits in \(k\) layers, one bit per site. Fixing all other layers, a symbol takes one of two fixed values according to the current bit. Consequently every encoding entry is affine in that bit, every arbitrary unary complex factor becomes a unit-disk one-bit table, and the integer phase remains of degree at most \(D\) **in the current layer**. Use (4) independently on each layer with accuracy \(O(\varepsilon/k)\). Replacing one layer at a time and conditioning on all other layers bounds the total mean error by \(O(\varepsilon)\) with chosen constants. There is one extra factor \(k\) in the seed, giving (1) for even \(m\) and its specified odd-modulus version. The full composed test need not have low degree in all layers together.

If a label is a sum of one-site values in an explicitly represented finite abelian group, each character of it is another unit unary product. Therefore the uniform error of the very same seed distribution holds for the phased expectation twisted by any output character. Fourier inversion of a point indicator is an average with total coefficient magnitude one, proving the error on **every** fiber. Enumerate seeds only, adding each weighted sample to its one observed label; do not enumerate output group elements or characters. With rational site laws and rational complex weights (or requested dyadic approximations of efficiently given local constants), the sample contributions have polynomial bit length or are rounded to a controlled additive error. Rounding a unit-disk factor to accuracy \(O(\varepsilon/n)\), with rescaling inside the disk if necessary, changes the product by at most \(O(\varepsilon)\). Root phases lie in fixed degree. This is a uniform bit algorithm, independent of the number of possible outputs.

## 4. A mixed-radix information set for any cyclic support

Let \(q=p^a\). For a submodule \(A\subseteq(\mathbb Z_q)^n\), recursively choose a site and a vector \(g_j\in A\) of **least** \(p\)-valuation among all nonzero entries in the still current kernel. If that valuation is \(v_j<a\), normalize the selected coordinate of \(g_j\) to \(p^{v_j}\) by a unit scalar. Every entry of every vector in that kernel is divisible by \(p^{v_j}\). Thus \(g_j\) has order exactly \(p^{a-v_j}\) and splits the projection onto the chosen coordinate: subtract its unique multiple modulo \(p^{a-v_j}\) to clear that coordinate. Continue in that coordinate kernel, clearing the chosen coordinate of each remaining generator. This is elementary row elimination over a chain ring and uses only polynomially many fixed-modulus operations. It terminates with a bijection
\[
   (t_j)_j\in \prod_j \mathbb Z_{p^{a-v_j}}
       \longmapsto c+\sum_j t_j g_j
\tag{5}
\]
onto any translate \(c+A\). When computing generator matrices, keep each \(g_j\)'s expression in the input generators. The valuations are nondecreasing, and \(g_j\) is zero at all earlier selected sites. Order physical sites by the selected order, and append unselected sites with \(v_i=a\).

For each site \(i\) write its physical label
\[
                        x_i=\ell_i+p^{v_i}h_i
\]
by standard radix, \(0\le\ell_i<p^{v_i}\), \(0\le h_i<p^{a-v_i}\). The map from \(c+A\) to **all its high blocks** \(h_i\) is bijective onto their full product: read the sites in pivot order. At site \(i\) the earlier choices determine a residual \(R_i=c_i+\sum_{j<i}g_j[i]t_j\bmod q\). Its low block must be \(\ell_i=R_i\bmod p^{v_i}\); the selected high block specifies \(t_i=h_i-\lfloor R_i/p^{v_i}\rfloor\bmod p^{a-v_i}\). At unselected sites all digits are low and just determined by (5). Thus each high tuple has exactly one preimage, not an affine Fourier sum over an unresolved subspace.

Choose at physical site \(i\) the local transform Fourier on the \(\ell_i\)-factor of dimension \(p^{v_i}\), identity on the \(h_i\)-factor. This is a fixed-size unitary on one physical qudit, including the trivial dimension-one factors. For a state with magnitude \(|A|^{-1/2}\) on its affine support, and original phase \(\alpha e(P_0(t))\) (an angle \(P_0\in\mathbb R/\mathbb Z\)), the transformed amplitude on any new low label \(y_i\) and high label \(h_i\) has the single-term expression
\[
 q^{-n/2}\alpha e(P_0(t(h)))
          \prod_i e_{p^{v_i}}\big(\ell_i(h)y_i\big).
\tag{6}
\]
The normalization uses \(|A|\prod_i p^{v_i}=q^n\). It is exactly flat and full support. In contrast to a cyclic Clifford change, the radix map traditionally has carries; in particular (6) need not be pair-quadratic.

## 5. Fixed-degree reconstruction despite carries

We use polynomial functions on bounded radix digits \(0,\ldots,p-1\), with coefficients in \(\mathbb Z_{p^B}\) for any **fixed** \(B\), taking \(B=a+1\) when needed in even dimension. The following elementary fact controls the degree independently of \(n\):

**Digit-sum fact.** Consider a sum \(S\) of any number of nonnegative terms, with each term a fixed-size table of a constant number of supplied digits (a fixed constant term is allowed). For any fixed \(k\), its \(k\)-th base-\(p\) digit is an integer polynomial of bounded degree in the supplied digits, modulo \(p^B\), uniformly constructible in polynomial time. Modulo \(p\) that digit is \(\binom S{p^k}\) by Lucas' formula, or directly by expanding \((1+z)^S\) in characteristic \(p\) using its base-\(p\) digits. Expand the coefficient of \(z^{p^k}\) in \(\prod_j(1+z)^{S_j}\): each term uses nonconstant factors from at most \(p^k\) summands. Each of their tables modulo \(p\) interpolates over \([p]\) with degree at most \(p-1\) per digit. This gives a polynomial over \(\mathbb F_p\) of bounded degree, and polynomially many terms since \(p,k\) and the local input size are fixed. To lift its value as an actual digit modulo \(p^B\), for an integer lift \(Y\) use
\[
               \sum_{c=0}^{p-1} c\big(1-(Y-c)^{\varphi(p^B)}\big)
                         \pmod{p^B}.
\]
Each parenthesis is the exact indicator \(Y\equiv c\pmod p\): use Euler for units and \(\varphi(p^B)\ge B\) for nonunits. Thus the lift still has bounded degree. Compose the fact with previously computed bounded-degree digit polynomials when needed; any fixed number of such rounds still has bounded degree and polynomial expansion size.

In the triangular system (5), block together all sites with the same valuation \(v\). Contributions of earlier pivots with valuation \(v\) are divisible by \(p^v\), so they influence **only linearly** the equations on high blocks in \(\mathbb Z_{p^{a-v}}\). More explicitly, take \(R_i'=c_i+\sum_{j:v_j<v}g_j[i]t_j\bmod q\) at each site of this block. The low block is \(R_i'\bmod p^v\). The high block equations are a unit lower triangular linear system in the \(t_j\) of valuation \(v\), with right side \(h_i-\lfloor R_i'/p^v\rfloor\), and matrix entries \(g_j[i]/p^v\), including diagonal one. Solve the whole block at once by modular linear algebra. In “extracting digits of the answer” each resulting linear combination is a sum of fixed-coefficient multiples of bounded residue representatives; use nonnegative coefficient representatives and the digit-sum fact to account for modular reductions and carries. The terms \(\lfloor R_i'/p^v\rfloor\) are likewise read from a bounded number of digit-sum outputs. This requires boundedly many bounded-degree operations **per valuation**, not per triangular row. There are at most \(a\) nontrivial levels; the all-low unselected sites are one final digit-sum layer. By induction all digits of every \(t_i\) and \(\ell_i\) in (6) have constant degree depending on \(p,a,B\), not on the number of sites. Arithmetic can equivalently be stored as a bounded-degree polynomial circuit with polynomial expansion size after collecting like terms.

## 6. Application to all pure cyclic stabilizer states

Input consists of commuting cyclic Weyl generators (with scalar phases), defining a pure stabilized state and containing no nonidentity scalar, plus a nonzero support reference \(x_0\) with specified unit phase \(\alpha\) of its amplitude. Weyl phase conventions, dimensions, and efficient input encodings are as in [the free case](FactorRobustModularPairFPTAS.md). Briefly, support is the reference coset of the translation-image submodule: each Weyl shift preserves nonzero amplitudes up to phase, and more than one support coset would yield more than one invariant vector by restriction. The state has constant amplitude magnitude there. Integer residues for each generator exponent may be used; multiplying powers of Weyls makes a quadratic exponent (the repeated-phase term is a multiple of \(\binom{t_j}2\)), as in [Hostens–Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0408190) or [Bermejo-Vega–Van den Nest](https://arxiv.org/abs/1210.3637).

For arbitrary \(d\), separate cyclic primary factors by the CRT basis change on each site. Decompose the stabilizer group itself using its exponent dividing \(d\): this holds because every \(d\)-th power is a scalar, and there is no nonidentity scalar. Taking the CRT idempotent powers of the generators isolates the \(q=p^a\Vert d\) subgroups. Such a Weyl acts trivially on all other factors (put its scalar on the \(q\) factor). The stabilizer average projector is a product of the primary projectors and has rank one, so each factor space supplies a pure primary stabilized state. This separates the **state**, not the supplied product bra across CRT factors within a physical site. Local site matrices combine individual factor transforms into one fixed-size site matrix, which preserves the bra's product structure across physical sites.

For each factor compute (5) from the translation-image generators, keeping a Weyl lift \(s_j\) of each \(g_j\) as a product of the supplied primary generators. In the support parametrization \(x=x_{0,q}+\sum_j t_jg_j\) the amplitude relative to that at \(x_{0,q}\) is the action phase of \(\prod_j s_j^{t_j}\). At odd \(p\) all scalar factors of primary Weyls lie in \(\langle e_q(1)\rangle\): for a \(q\)-dimensional Weyl, the \(q\)-th power of the label operator is one by \(q\mid \binom q2\), and the primary group has exponent dividing \(q\). At \(p=2\) scalar factors can have order \(2q\). The exponent is an integer quadratic modulo \(p^B\) with \(B=a\) at odd \(p\) (where two is invertible) and \(B=a+1\) at \(p=2\) (double each Weyl \(e_q\) exponent). This formula is valid on the chosen representatives even if a lift \(s_j\) has higher order than its shift \(g_j\). The Fourier phase in (6) is at modulus dividing \(q\), so its exponent can be scaled into \(p^B\). Section 5 gives a bounded-degree polynomial modulo \(p^B\) in the input primary digits. For each site, every digit of its new primary label is a linear function of the one-hot encoding of that site's \(d\)-symbol, so substitution preserves bounded degree. Combine prime-power exponents in the common fixed modulus \(2d\) by multiplication with \(2d/p^B\) per factor; the integer polynomial has degree depending only on \(d\). In (6) there is exactly one Fourier summand for every output, so the global phase is the original reference phase \(\alpha\) times the explicitly included relative Weyl and root phases, without a separate small Gauss-sum phase extraction.

Call the transformed bra's normalized local coefficients \(z_i(x)\). Use independent laws \(P_i(x)=|z_i(x)|/\sum_y|z_i(y)|\) and local phase factors \(z_i(x)/|z_i(x)|\) of modulus at most one, with zero-mass terms omitted. The prefactor is \(\prod_i(\sum_x|z_i(x)|/\sqrt d)\le1\) by Cauchy–Schwarz, while the expectation is precisely of the form in Sections 1–3. To implement the laws with rational input, approximate local coefficients inside the unit ball and choose rational upper magnitudes as in the [free-case normalization](FactorRobustModularPairFPTAS.md): local rounding error \(O(\varepsilon/(n+1))\), total upper-magnitude slack of that order per site, prefactor at most two, and bounded exact rational local factors formed with the upper magnitudes. If one sum is zero use the zero overlap. This gives the asserted quasipolynomial additive deterministic guarantee for unrestricted normalized product bras and any supplied pure cyclic stabilizer generators. The known randomized overlap theorem for computationally tractable states [Van den Nest](https://arxiv.org/abs/0911.1624) does not need this gauge; we only claim the different deterministic guarantee.

## 7. A genuine cubic radix phase at dimension four

Take four physical ququarts and the uniform state on the submodule
\[
      A=\{x\in(\mathbb Z_4)^4:x_3\equiv x_1+x_2\pmod 2\}.
\]
This CSS stabilizer has \(X\)-labels \(e_1+e_3, e_2+e_3, e_4,2e_3\) and one \(Z\)-label \(2(-e_1-e_2+e_3)\). Its group has size \(4^4\), but the label reduction mod two has dimension \(3<4\), hence it is not free. Apply the cyclic two-site diagonal Clifford \(|x\rangle\mapsto e_4(x_3 x_4)|x\rangle\); it preserves nonfreeness. Choose the valid triangular pivot order \(1,2,4,3\), so \(v_3=1\) and the other valuations are zero. In (6) restrict the high digit and new low Fourier digit of site \(3\) to zero and restrict the labels \(x_1,x_2,x_4\) to \(0,1\). The remaining phase is
\[
          e_4\big(x_4(x_1\mathbin{\mathrm{XOR}}x_2)\big)
          =e_4\big(x_4(x_1+x_2-2x_1x_2)\big).
\]
Its mixed threefold multiplicative derivative is \(e_4(-2)=-1\), whereas any product of pair and unary phases has mixed threefold derivative \(1\) on these three sites. This disproves a pair-phase assertion for this particular radix gauge, not for every other possible local basis. The restriction is a structural example, not a reduction giving additive hardness or a small amplitude an artificial normalization.

## Scope and prior ingredients

The phase class is modulo a **fixed** integer, and no approximation of continuous unary phases by bounded-order roots is used. The new product-weighted PRG combines the Fourier-shape base with the shifted-derivative modular descent; it does not replace the original optimal logarithmic seeds for pure finite-order phases without arbitrary unary factors. The chain-ring elimination behind the digit gauges is ordinary triangular coding algebra; the combination used here is high-block bijection, exact product-preserving Fourier flattening, and the bounded-digit-degree argument. The proof does not use a quantum oracle, factoring of variable integers, or synthesis of a quantum circuit for the local gauges. Neither conclusion upgrades the fixed-order phase theorem to arbitrary BQP or extends the known free-case FPTAS to all nonfree modules.


## Reproduction

Run normal Python 3 (not optimized mode):

~~~sh
python3 verify_weighted_phase_digit_gauge.py
~~~

The checker independently enumerates 72 small affine supports, comparing the valuation-block reconstruction and direct module enumeration, and checks the sole Fourier term on 17,580 output words. It checks 324 Lucas digit-sum and 624 Euler indicator identities, 96 ordinary-shift degree drops and 1,452 cyclic wrap identities, 203 alphabet-convolution inequalities, 60 smoothing inequalities on signed dyadic tests, and the genuine ququart cubic difference. The asymptotic estimator uses the cited explicit generators and the analytic hybrid proof; the finite checker does not implement those generators or replace that proof.

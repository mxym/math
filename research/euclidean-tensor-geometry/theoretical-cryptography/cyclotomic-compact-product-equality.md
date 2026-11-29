# Exact power-product tests across cyclotomic fields without constructing their compositum

Exact arithmetic in one explicit number field does not immediately give an exact comparison of values in many small cyclotomic fields. Their joint field can have exponentially large degree. A product can still be tested in polynomial **bit** time: projections to the original small fields detect precisely the nontorsion part, and the remaining phase admits a binary-size separation bound. This also removes the bounded-exponent arithmetic assumption in the [integer reachable-span comparison of supplied convolutions](integer-reachable-convolution-identity.md).

Only known algebraic quantities and known forward distributions are compared. There are no samples, unknown signals, keys, or target systems.

## 1. The arithmetic theorem

Write \(K_d=\mathbb Q(\zeta_d)\) with \(\zeta_d=\exp(2\pi i/d)\), so that all inclusions between divisor fields use the same complex embedding. The input gives \(d_1,\ldots,d_m\ge1\) with explicit dense local polynomials of size at least \(d_i\), nonzero \(\alpha_i\in K_{d_i}\) by rational coefficients of such polynomials, binary integers \(e_i\) of either sign, and a separate phase \(\xi=\exp(2\pi i s/Q)\) with \(s,Q\) in binary, \(Q\ge1\). Reduction modulo \(\Phi_{d_i}\) is allowed for the local representation. The modulus \(Q\) has **no** size limit other than the input bit length.

**Theorem 1.** The equality
\[
                            \xi\prod_{i=1}^m \alpha_i^{e_i}=1
                            \tag{1}
\]
is decidable in deterministic bit-polynomial time. No arithmetic in a dense representation of \(K_{\operatorname{lcm}(Q,d_1,\ldots,d_m)}\) is required. An input with no factors reduces to a modular equality of the phase, so assume below that the list is nonempty. One could also allow dense power-basis representations of length \(\varphi(d_i)\): the elementary inequality \(\varphi(d_i)\ge\sqrt{d_i/2}\) follows prime-power by prime-power, so \(d_i\) is still polynomially bounded by the input length.

### 1.1. The family of small-field norms detects nontorsion

Let \(E=\operatorname{lcm}(d_1,\ldots,d_m)\) and \(\alpha=\prod_i \alpha_i^{e_i}\in K_E^\times\). Treat \(K_E^\times\) for a moment as an additive abelian group and put \(\mathcal V=K_E^\times\otimes_{\mathbb Z}\mathbb Q\). Its natural map kills exactly the elements of finite multiplicative order; this is localization from the integers to the rationals. For \(d\mid E\) let \(\Gamma_d=\mathrm{Gal}(K_E/K_d)\), and let
\[
          P_d=\frac{1}{|\Gamma_d|}\sum_{\sigma\in\Gamma_d}\sigma
   \quad\text{on }\mathcal V .
\]
The \(P_d\) are idempotent and commute, since \(\mathrm{Gal}(K_E/\mathbb Q)\) is abelian. The normalization simply means that \(P_d[\alpha]\) is \([N_{K_E/K_d}(\alpha)]/|\Gamma_d|\). Each \([\alpha_i]\) is fixed by \(P_{d_i}\). The product of operators \(\prod_i(1-P_{d_i})\) therefore kills the sum \([\alpha]=\sum_i e_i[\alpha_i]\), because it kills every summand and commutes. On the other hand, if \(P_{d_i}[\alpha]=0\) for every \(i\), that product fixes \([\alpha]\). Consequently
\[
 \alpha\text{ is a root of unity}
 \quad\Longleftrightarrow\quad
 N_{K_E/K_d}(\alpha)\text{ is a root of unity for every }d\in\{d_i\}.
 \tag{2}
\]
The converse implication that torsion has torsion norms is immediate from functoriality of exponentiation. This argument uses that the input product is assembled from the listed subfields; (2) need not hold for arbitrary elements of \(K_E\) outside the corresponding sum of invariant spaces.

### 1.2. Evaluating the small-field norms compactly

For a target \(d\) in the input list and one factor \(K_{d_i}\), put \(h=\gcd(d,d_i)\). The image of \(\Gamma_d\) on \(K_{d_i}\) is \(\mathrm{Gal}(K_{d_i}/K_h)\). In congruence coordinates this says that the units modulo \(E\) equal to \(1\bmod d\) project to exactly the units modulo \(d_i\) equal to \(1\bmod h\). Necessity is immediate, and for sufficiency one solves the two compatible congruences modulo \(d_i,d\) and lifts the resulting unit modulo their least common multiple to a unit modulo \(E\), prime-power by prime-power. Therefore
\[
 N_{K_E/K_d}(\alpha)
       =\prod_i
          \left(N_{K_{d_i}/K_h}(\alpha_i)\right)^{
          e_i\, [K_E:K_d]/[K_{d_i}:K_h]} ,
 \qquad h=\gcd(d,d_i)\text{ in factor }i .
 \tag{3}
\]
In particular every base on the right is in \(K_d\), and the exponent multiplier is an integer. We compute \(E,\varphi(E)\) from the prime-power factorizations of the numerically small \(d_i\)'s, obtainable by trial division in time polynomial in the explicit descriptions. This does not need a factorization of \(Q\), which is not used anywhere in the norm stage. The degree quotient in (3) has polynomial binary length even though the degrees themselves can be large.

Compute \(N_{K_{d_i}/K_h}(\alpha_i)\) by multiplying its at most \(d_i\) conjugates in the explicitly represented small field \(K_{d_i}\). The polynomial size bound follows, for example, by first multiplying in the cyclic polynomial algebra modulo \(X^{d_i}-1\): the coefficient \(1\)-norm is submultiplicative and each conjugation permutes exponents, so coefficient bit lengths add, up to the subsequent monic reduction modulo \(\Phi_{d_i}\). To express the answer in \(K_h\), solve a rational linear system in the columns \(1,\zeta_{d_i}^{d_i/h},\ldots,(\zeta_{d_i}^{d_i/h})^{\varphi(h)-1}\) represented in the power basis of \(K_{d_i}\). The columns are independent because they are an embedded basis of \(K_h\); the norm belongs to their span. Embed the resulting coefficients in \(K_d\) via \(\zeta_h=\zeta_d^{d/h}\). All these are rational operations in polynomial dimension on polynomial bit-length entries. Cyclotomic polynomials for the small integers appearing here can be computed from \(X^r-1=\prod_{h\mid r}\Phi_h\); their coefficient bit lengths are \(O(r)\) by the roots on the unit circle.

The order of any root of unity in \(K_d\) divides \(2d\). Indeed if \(K_d\) contains a primitive \(l\)-th root, it contains \(\zeta_l\) and the compositum is \(K_{\operatorname{lcm}(l,d)}=K_d\). Equality of totients at a divisor and multiple is possible only by possibly adding one factor \(2\) to an odd divisor, which follows directly from the prime-power product for \(\varphi\). Thus deciding whether the norm (3) is torsion is exactly a power-product equality to \(1\) in the single known field \(K_d\), with all exponents multiplied by \(2d\). Apply [Ge's deterministic equality algorithm for multiplicative representations in a given number field](https://doi.org/10.1109/SFCS.1993.366845). Its bit bound is polynomial in the size of the field representation, the base elements and the exponents. If a multiplication table is desired rather than a defining polynomial, it is computed in the small power basis. We do not expand the powers in (3), compute a unit group, or call the equality algorithm in the full compositum. This finishes the bit-polynomial test (2).

### 1.3. Exact remaining phase using a proven separation

If the norm stage rejects, (1) is false because multiplication by \(\xi\) cannot remove a nontorsion component. If it accepts, \(\xi\alpha\) is a root of unity of order dividing \(M=\operatorname{lcm}(2E,Q)\). Its circular argument in turns is either \(0\) or at distance at least \(1/M\) from \(0\) in \(\mathbb R/\mathbb Z\). The integer \(M\) has polynomial bit length. Compute an approximation to
\[
                    s/Q+\sum_i e_i\,\frac{\arg\alpha_i}{2\pi}
                         \quad\bmod \mathbb Z .
 \tag{4}
\]
Since \(\alpha\) is a root of unity, its modulus is exactly one and the normalized phases recover the full product in (1). This step never forms products of potentially extreme real magnitudes.

For each \(i\), write \(\alpha_i=A_i(\zeta_{d_i})/D_i\), \(A_i\) an integer polynomial and \(D_i>0\) a common denominator, and put \(B_i=\max(1,\|A_i\|_1)\). The integer norm of \(A_i(\zeta_{d_i})\) is nonzero, and all its conjugate absolute values are at most \(B_i\), hence
\[
             |\alpha_i|\ge \frac{1}{D_i B_i^{\varphi(d_i)-1}} .
 \tag{5}
\]
Thus the precision loss in getting the argument of a local number is at most polynomially many bits. Specifying each argument in (4) to circular error less than \(1/[8M(1+\sum_i|e_i|)]\) requires polynomially many further bits, including when the magnitudes of the binary exponents are huge. This can be done by rational interval evaluation of the local roots on the unit circle, using ordinary polynomial-bit evaluation of \(\pi\), sine and cosine, followed by an angle on a quadrant where the larger coordinate is bounded below. For concreteness, \(\pi\) can be evaluated by the geometrically convergent arctangent series in Machin's formula, sine and cosine by Taylor series on bounded arguments, and local arctangent values by first halving the angle to make its tangent bounded away from one. The nonzero norm bound (5) guarantees that some coordinate has the required lower bound; the estimate is on the circle and does not require exact resolution of an argument branch cut. Use dyadic rational approximations so (4) is accumulated and reduced without numerical loss. The final circular error is \(<1/(8M)\); compare its distance from the origin to \(1/(2M)\). The separated alternatives make this an exact decision, not an uncertified numerical test at difficult inputs. The bit precision is logarithmic in \(M\), not proportional to it. This proves Theorem 1.

## 2. Any binary-encoded ambient exponent for explicit local tables

Consider the binary invariant-factor description of any finite abelian group \(G\), and two fully specified laws
\[
                              b+\sum_i A_i X_i
 \tag{6}
\]
with known shifts, homomorphisms from explicitly supplied finite source groups \(H_i\), and complete rational tables for the independent \(X_i\). As in the [preceding theorem](integer-reachable-convolution-identity.md), assume the nonzero local Fourier support of each table is a subgroup of \(\widehat H_i\). Every local exponent \(d_i=\exp H_i\) is at most the number of its table entries, so local transforms and their nonzero supports are computed exactly in the small fields \(K_{d_i}\). The common ambient exponent \(Q=\exp G\) is only binary-encoded, and need not be numerically bounded by any polynomial. For example, many distinct small source exponents can give an exponentially large common exponent while all local tables are explicit.

**Theorem 2.** In this model equality of the two laws (6), and independence of any specified finite-abelian direct-sum blocks of one such law, are decidable in deterministic polynomial bit time, with **no** bounded common exponent assumption.

The subgroup comparison works exactly as before. The global nonzero support is the annihilator of \(\sum_i A_i K_i\), where \(K_i\le H_i\) annihilates the local nonzero support. In finite invariant-factor coordinates, such annihilator constraints and the equality and generator computations are integer linear systems modulo \(Q\). Their bit complexity depends on \(\log Q\), by [integer normal forms](https://doi.org/10.1137/0208040), not on \(Q\). So if the supports differ reject; if the same, call the common subgroup \(D\). The local Fourier factors on \(D\) take nonzero values in their respective small fields. At one given character \(a\in D\), their comparison with the shift is an instance of Theorem 1 with signed exponents and a phase of order dividing \(Q\).

It remains to construct only polynomially many genuine characters \(a\); the bounded-exponent proof used an explicit \(Q\)-state chart for the translation. Instead use a single integer feature. Give \(D\) by known generators \(g_j\) and binary order bounds \(M_j\), and expand raw coefficients \(u_j\) in \(\lceil\log_2M_j\rceil\) bits. Write the difference translation character on \(g_j\) as \(\zeta_Q^{s_j}\), \(0\le s_j<Q\), by ordinary arithmetic on the invariant factors. A prefix feature consists of its local one-hot indicators \(v\), one constant coordinate \(1\), and the **unreduced integer** \(z=\sum_j u_j s_j\) of the partial raw word. Appending bit \(c\in\{0,1\}\) at position \(k\) of \(u_j\) acts by permutations on the indicators and by \((1,z)\mapsto(1,z+c2^ks_j)\) on the last two coordinates. This is an integer-linear update; its coefficients and coordinates have polynomial bit length. The integer feature lattice at each new layer is therefore generated by extending any generating list of actual prefixes of the previous layer, exactly as in the reachable-span proof.

Prune from \(r\) rationally independent actual words. If the Euclidean norm of all feature vectors is at most \(B\), the starting index in their saturation is at most \(B^r\), by Hadamard and the integer Gram determinant. Here \(\log B\) is polynomially bounded by the binary lengths of \(Q\), \(M_j\), and the table sizes (for example \(|z|\le 2Q\sum_j M_j\)). Each extra accepted word lowers the index by a factor of at least two, hence the pruned list is polynomial in size. The homomorphism from the feature lattice to \(\mathbb C^\times\) evaluates the nonzero local factors and sends the last coordinate to \(\zeta_Q\). Evaluation on the pruned actual words determines exact equality everywhere on \(D\), and each such comparison is in P by Theorem 1. This proves equality. Comparing to the independent product of the specified block marginals adds only polynomially many charts and retains their original local support promise, proving independence. There is no promise about the global probability table being small, and no algorithm here for finding a point mass, a factor with an unknown description, or a solution to a learning problem.

## 3. Prior work and replay

The use of normalized field norms as projectors is classical; [Biasse–Fieker–Hofmann–Page](https://arxiv.org/abs/2002.12332) develop general norm relations and subfield algorithms for number-field invariants such as unit and class groups. Their group-algebra results are not being replaced here. The particular input in (2) lies in the sum of the declared invariant ranges, so the commuting-projector argument works without any assumption that these norms detect the whole multiplicative group of the large field. Ge's theorem is the pointwise input for each explicit small field, not a bit bound in the possibly enormous compositum. The composition of these two facts with phase separation and integer reachable features yields the arbitrary-exponent comparison of compact forward laws.

The verifier compares the local norm multiplicities with direct norms in small full composita, tests the all-local-norm torsion criterion against exact dense products, and checks the raw-shift prefix lattice and a large-order phase separation fixture. The proof of the polynomial bit bound uses Ge's theorem and the explicit separation above; the verifier does not implement Ge's algorithm.

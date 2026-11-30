# Derandomize center-controlled Clifford motion at the physical readout scale

**Result.** In the central-Pauli representation of [FactorCentralPauliReadout.md](FactorCentralPauliReadout.md), take a Clifford/CCZ gate stream on stabilizer input and the actual final Pauli readout. There is a polynomial-time computable ordered reach parameter \(D\) of that readout; let \(b\) count rank-three active reflections. For fixed \(D\) and \(b=O(\log B)\), where \(B\) is the ordinary binary description length, the readout bias has a uniform deterministic approximation to additive \(\epsilon\) in bit time polynomial in \(B,1/\epsilon\). This can allow unbounded active dimension and unbounded chronological center width, and an unbounded number of variable-enabled rank-two gates. The degree estimate is for the *normalized physical bias*, not a raw cubic path sum multiplied by a Hadamard-dependent scale. No general bound on \(D\) or \(b\) is proved.

## 1. Setup and rank-two labels

Use the exact symplectic central normal form and the stable affine center support of [the preceding note](FactorCentralPauliReadout.md): the original bias is a uniform average over \(y\in\mathbb F_2^f\) of active-circuit biases on a conditioned stabilizer density. All signed Pauli restrictions have identities or fixed unsigned active labels, with affine sign exponents. This reduction and all tableau computations are uniform linear algebra over \(\mathbb F_2\) plus exact Pauli phase multiplication.

For a gate of active rank two, its active restrictions lie in the span of independent commuting Hermitian Paulis \(P,Q\). As in the preceding note, after imposing the two independent eigenvalue conditions there is at most one further, affine consistency condition, since the total gate arity is at most three. Its enable bit \(\eta(y)\) is therefore affine, including the identically disabled and always-enabled cases. The two eigenvalue sign bits \(e_1(y),e_2(y)\) are affine. If a tracked current Pauli word \(A=i^h X^xZ^z\) has unsigned label \(v=(x,z)\), put \(\alpha=\omega(P,v)\), \(\gamma=\omega(Q,v)\), where the Pauli arguments of \(\omega\) denote their labels. The exact conjugation is
\[
 A \longmapsto 
 (-1)^{\eta(\alpha\gamma+\gamma e_1+\alpha e_2)} A P^{\eta\gamma}Q^{\eta\alpha}.
\]
This follows by evaluating on the joint eigenspaces of \(P,Q\) and comparing the two corresponding phase flips. In particular the label map is \(v\mapsto(I+\eta N)v\) where
\[
 N(v)=\omega(Q,v)\,\operatorname{label}(P)+\omega(P,v)\,\operatorname{label}(Q).
\]
Here \(N^2=0\). At rank one the enable bit can be a product of up to two affine bits; the label stays unchanged and only the sign \((-1)^{\eta\omega(P,v)}\) is added. Rank zero and always-disabled gates leave the observable unchanged. A rank-three gate is expanded in both its left and right Pauli words; each fixed expansion branch at that gate translates the active label by a constant in the span of the three gate labels, and contributes an affine center sign and a Pauli product phase.

## 2. Ordered reach, including sources at exceptions

Scan the gates backward from the final observable. Maintain subspaces \(E_0,E_1,\ldots\) of the binary active label space, starting with \(E_0=\operatorname{span}(v_{\rm out})\) and all higher levels zero.

* At an always-enabled rank-two step apply \(I+N\) to every current subspace.
* At a variable-enabled rank-two step, in decreasing \(\ell>0\), replace \(E_\ell\) by \(E_\ell+N E_{\ell-1}\).
* At a rank-three step, adjoin the span of its three active labels to \(E_0\).
* Other steps leave the subspaces unchanged.

The maximum nonzero level \(D\) (zero if all are zero) is computable by Gaussian elimination. There are at most as many levels as there are variable rank-two steps; a fixed cutoff can instead be checked by maintaining only levels through the first prohibited one. Nonzero levels cannot later disappear: a fixed map is invertible, and all other updates preserve or enlarge their old span. This is a chronological reach certificate, not a claim that the whole algebra of the \(N\)'s is nilpotent. In the absence of interposed fixed maps and translations, level \(\ell\) is the span of the ordered products of \(\ell\) selected matrices applied to the observed label; the rules incorporate fixed maps and later sources as they occur.

For each **fixed** rank-three branch choice, represent its current label vector as a multilinear polynomial in formal separate enable variables for the variable rank-two steps seen so far. Its coefficient vectors of degree \(\ell\) belong to \(E_\ell\): the expansion of \(I+\eta N\) adds precisely \(N\) applied to old coefficients in the previous degree, an always-enabled step multiplies all vectors by its fixed matrix, and an exceptional translation adds only a constant. Thus after the actual affine enable bits are substituted, every coordinate of the label at every step has degree at most \(D\) over \(\mathbb F_2[y]\). This argument remains true if actual enables share variables, if a symbolic Boolean coefficient vanishes, and at the prefixes where the local phase factors must be evaluated.

## 3. The fourth-root phase and the stabilizer membership event

Do not silently replace Pauli words by unsigned labels. Track the raw convention \(i^h X^x Z^z\), with \(h\) an integer modulo four. For a fixed rank-three branch, the phase \(h\) has an expression as a sum modulo four of integer multiples of Boolean polynomials, where terms with odd multipliers have degree at most \(D+1\), and terms with even multipliers have degree at most \(2D+2\). In detail:

* A local rank-two phase sign contributes \(2\eta(\alpha\gamma+\gamma e_1+\alpha e_2)\). The bits multiplying the fixed Pauli exponents \(h_P,h_Q\) have degree at most \(D+1\). The signed products with \(A\) contribute twice a dot product with its current \(x,z\) times a controlled exponent, and twice a product of the two controlled exponents times a constant. All the corresponding Boolean degrees are at most \(2D+2\).
* At rank one the doubled sign has degree at most \(D+2\). At rank three the fixed left and right words add constant raw phases, affine center signs and twice linear forms in the current label. The final observable sign is affine.
* To take the input trace, let \(M\) have the independent projected stabilizer labels as columns. Let \(J\) be any fixed linear left inverse of \(M\), defined on the whole active label space. The projection membership event is \(F(y)=v(y)+M J v(y)=0\), with all components of degree at most \(D\). When it holds, the stabilizer word is obtained using the coordinates \(\xi=J v(y)\). Its raw phase is
\[
 \sum_i h_i\xi_i+
 2\sum_{i<j}(z_i\cdot x_j)\xi_i\xi_j+
 2\sum_i s_i(y)\xi_i\pmod4,
\]
using the chosen ordered stabilizer lifts and their affine signs. Subtract this phase from the tracked word. The formula gives an arbitrary but well-defined phase also when membership fails; the trace is then zero.

Each resulting branch contributes a dyadic weight times
\[
\mathbb E_y\,1_{\{F(y)=0\}}\,i^{h(y)}.
\]
The low phase bit \(\lambda(y)\) has degree at most \(D+1\). The high phase bit \(\mu(y)\) is the sum of the individual high bits and all pairwise carries from the odd-multiplier terms, with degree at most \(2D+2\). For example, the high bit of a sum of ordinary bits is their second elementary symmetric function over \(\mathbb F_2\); reduce each constant multiplier mod four first. This also handles negative coefficients and fixed phases. Two exact identities now give a bound that is independent of the number of stabilizer membership equations:
\[
\begin{split}
i^{h(y)} &=
 (-1)^{\mu(y)}\left(\frac{1+i}{2}+\frac{1-i}{2}(-1)^{\lambda(y)}\right),\\
1_{\{F(y)=0\}} &= 2^{-r}\sum_{\theta\in\mathbb F_2^r}(-1)^{\theta\cdot F(y)}
 \quad \text{if \(F\) has \(r\) components}.
\end{split}
\]
In this character expansion every Boolean sign polynomial has degree at most \(d_*=2D+2\). The total absolute weight is at most \(\sqrt2\), because the membership factor has total absolute weight exactly one. This is an error proof only; the algorithm does not enumerate the \(\theta\)'s or recognize individual characters. In particular there is no division by the probability of passing the membership event.

## 4. A uniform deterministic algorithm

For one rank-three gate with three commuting axes the Pauli expansion is
\[
G=\tfrac34 I+\sum_{\emptyset\ne S\subseteq[3]}
       (-1)^{|S|+1}\tfrac14\,P_S.
\]
Its constant coefficients have \(\ell_1\)-sum \(5/2\), even when taken before merging labels in a particular sector. Its two-sided expansion has at most \(64\) terms and total absolute weight at most \(25/4\). Over \(b\) gates the bound is \(M_b=(25/4)^b\). The other gates are exact, signed label updates on each branch and multiply no coefficient magnitudes.

Use an explicit generator that fools all degree-at-most-\(d_*\) sign polynomials on \(f\) bits to additive \(\delta=\epsilon/(2 M_b)\). By Theorem 2 of Viola, [*The sum of \(d\) small-bias generators fools polynomials of degree \(d\)*](https://www.cs.columbia.edu/~viola/papers/d.pdf), such a generator has seed length \(O_{D}(\log(f+2)+b+\log(1/\epsilon))\). Uniformity can also be seen directly: a linear small-bias source has bits given by one fixed nonzero binary coordinate of \(a b^j\) in \(\mathbb F_{2^s}\), with uniform \(a,b\). Each nontrivial character has bias at most \((f-1)/2^s\) by the root bound for its field polynomial; take \(s=O_D(\log(f+2)+\log(1/\delta))\) and sum \(d_*\) independent such sources. A deterministic search for an irreducible degree-\(s\) polynomial with an ordinary finite-field irreducibility test costs \(2^{O(s)}\), still within the promised bound. Uniform exact enumeration of all \(2^f\) center values can be used if cheaper.

For each seed, calculate the exact sector bias by the fixed-\(y\) Pauli updates, at most \(64^b\) branches, and stabilizer membership tests. Its value is real; imaginary contributions from a branch expansion cancel in the sum. Average these rational values deterministically. The error in the actual physical \(\beta\) is at most \(\sqrt2 M_b\delta\le\epsilon\) by §3 and the triangle inequality for these signed extrapolation errors. Dyadic word and coefficient arithmetic has polynomial bit length: every factor has a constant denominator exponent, and seed averaging adds only its seed length. For fixed \(D\) and \(b=O(\log B)\) the seed enumeration and per-seed evaluation therefore take bit time polynomial in \(B,1/\epsilon\). For conventional bounded-error thresholds \(p_{\rm acc}\le1/3\) or \(p_{\rm acc}\ge2/3\), using physical bias error at most \(1/4\) is sufficient to decide by the sign (acceptance error at most \(1/8\)). No claim is made when both promises fail.

This employs standard stabilizer conjugation for a fixed sector (see [Gottesman, *Theory of fault-tolerant quantum computation*](https://arxiv.org/abs/quant-ph/9702029)) and Viola's known derandomization, not a new PRG. The certificate connects an ordered *physical readout* to that low-degree theorem, including fourth-root phases, many membership equations, and a limited number of genuinely non-Clifford active exceptions. It is distinct from using a PRG on an exponentially amplified path-sum bias. Classical additive simulation randomized over the sectors was already available under \(b=O(\log B)\); the additional promise here gives a deterministic algorithm for the actual sector average.

## 5. Range and exact checks

An ordinary H/CCZ realization with growing \(k,w\) uses three banks of \(m\) center bits, and one four-bit active path \((a_0,a_1,a_2,a_3)\) per index triple \((i,j,l)\). Prepare each path as \(1000\). Apply three layers of CNOTs \(a_{h-1}\to a_h\), with the extra control being the corresponding bit of its center bank. Apply rank-one center-controlled Pauli gates to the first and last active sites at the end as follows: an \(X_{a_0}\) with controls from banks one and three, and a \(Z_{a_3}\) with controls from banks one and two. These both commute with the output, which is the parity of all final sites \(a_3\). A final Clifford converts this product into a single measured \(Z\). The late controls ensure every center bit is used on both sides of the cut and the active space spans all pairs. The active dimension is \(k=4m^3\), the center width is \(w=3m\), and along the measured \(Z\) labels there are at most three nonzero variable updates in a chain (there are no updates between paths). Here \(D=3\), \(b=0\). The extensive parity is the product of the three independent bank parities and hence the exact physical bias is \(3/4\), with no need for cancellation by matching duplicate gates. This is a size-growing instance of the certificate, not an inherent-hardness claim about this circuit family.

The normal-mode checker \(\texttt{python3 verify_factor_ordered_centre_degree.py}\) (in the same directory as the preceding central-Pauli checker) independently compares 40 small circuits with dense exact Gaussian-integer contraction; verifies ordered depth by direct vector reach as well as by spans; and checks the actual Boolean degrees of the label, membership coordinates and both phase bits on every enumerated sector. It also checks the growing family via an independent classical propagation at \(m=2\) and the larger rank/width/depth values at \(m=3\). These are exact tests of the algebra and certificate, not a runtime benchmark for Viola's conservative seed constants. The genuine full-H regular \(n=9\) benchmark from the preceding note has \(f=0\) and all 18 gates still rank three. It scores \(D=0\) only because no rank-two enable remains; the bound still carries \(2^{\Omega(b)}\). No extension to all uniform BQP circuits, no equality \(P=BQP\), and no generic sparsity of the active exceptions follows.

# Deterministic phase simulation by ordered anticommutation depth and grid aliases

This is a white-box, deterministic, additive receiver for part of the [four-use static bounded-error model](FactorFourUseStaticBQP.md), which is PromiseBQP-complete without the resource premises below. It uses neither low affine activity rank nor small chronological Pauli frontier. The finite-field generator is Viola's, not a new pseudorandom generator.

**Theorem.** In a static Clifford circuit on a stabilizer input with a single final Pauli readout, let each phase label be independent uniform on the circle and occur at most a fixed \(K\) times. From the gate list one can compute a set of \(s\) exceptional labels, only those for which an affine support test permits at least four active occurrences. For the joint zero mode the other labels may be replaced exactly by their quarter-turn Clifford grid, *even in the presence of the exceptional labels*. Form the directed ordered anticommutation graph of the transported axes. Give a vertex weight one if its label is nonexceptional and zero otherwise. Let \(D\) be the maximum weight of a path starting at a vertex initially anticommuting with the readout (or \(0\) if none exists). Then one readout probability admits a deterministic additive-\(\epsilon\) estimator in \(2^{O_{K,D}(s)}\operatorname{poly}_{K,D}(N,1/\epsilon)\) bit time for fixed \(D\) and \(K\), where \(N\) is input length. In particular if \(s=O(\log N)\) this is polynomial. The readout activity rank and standard chronological interface can both be linear even at \(D=3,s=0\).

This does not show that arbitrary BQP compiles to bounded \(D\) and logarithmic \(s\).

## 1. Screen intrinsic aliases before grid replacement

Transport all fixed Cliffords into signed Hermitian axes \(P_i\), in the order they act on the backward observable, and a signed Pauli \(R_0\). Similarly absorb preparation of the stabilizer input on \(|0\rangle\). Use the conjugation convention \(W\mapsto e^{-i\theta_{\ell_i}P_i/2}W e^{i\theta_{\ell_i}P_i/2}\); changing directions is a sign change of \(P_i\). In the Pauli path expansion let \(y_i=1\) mean taking the sine branch. Then
\[
h_i=\omega(P_i,R_0)+\sum_{j<i}\omega(P_i,P_j)y_j
\]
is the bit testing anticommutation; sine branches require \(y_i\le h_i\). The propagated unsigned Pauli is the binary sum of \(R_0\) and the chosen axes. A diagonal final Pauli is essential on the all-zero state, imposing an affine \(X\)-zero condition on \(y\). Here and below \(\omega\) ignores signed phases.

For each label \(\ell\), a path has the moment \(\mathbb E_\ell\cos^{a_\ell-b_\ell}\theta_\ell\sin^{b_\ell}\theta_\ell\), with \(a_\ell=\sum_{\ell_i=\ell}h_i\), \(b_\ell=\sum_{\ell_i=\ell}y_i\) as integer sums. Both uniform circle and either of the grids used below make this zero whenever \(a_\ell\) or \(b_\ell\) is odd. This follows from invariance under reflection \(\theta\mapsto-\theta\) and translation by \(\pi\). Form the affine support \(S\) by imposing the endpoint condition and even \(a_\ell,b_\ell\) for all labels, optionally adding \(y_i=0\) where \(h_i=0\) identically on the current affine support. An empty support gives zero bias. A convenient screening rule marks a label exceptional if constrained Gaussian elimination finds \(y\in S\) with four of its \(h_i\)'s simultaneously one. Test each of at most \(\binom K4\) quadruples per label. This is a conservative test, since it can mark paths that violate \(y_i\le h_i\). Such false positives affect time only.

For all other labels the effective trigonometric degree on every contributing path is at most three. Uniform averaging over \(0,\pi/2,\pi,3\pi/2\) is exact for such a polynomial. For exceptional labels use a uniform grid of size \(M\), a power of two greater than \(K\) and at least four. This is exact for every local moment; \(M=8\) suffices at \(K=4\). Paths excluded by either of the affine parity tests still vanish after any of these replacements. Taking the finite Pauli path sum first proves exact mixed-grid replacement, with no independence assumption about repeated uses of one label. The parity screen is applied to the joint average, not to a function of frozen exceptional angles. Four equally spaced angles alone can fail: \(R_0=Z\) with four conjugations by \(X\) at the same angle gives diagonal expectation \(\cos(4\theta)\).

## 2. Keep fixed exceptional positions in the graph

Condition on all \(M^s\) exceptional angle assignments. A single conjugation at angle \(\theta\) is a real linear combination of the four quarter-turn conjugations, with coefficients
\[
(w_0,w_1,w_2,w_3)=((1+c)/2,\ s_\theta/2,\ (1-c)/2,\ -s_\theta/2),
\quad c=\cos\theta,\quad s_\theta=\sin\theta .
\]
Their sum is one, and their alternating even and odd differences are \(c\) and \(s_\theta\), respectively. This gives the desired action both on the commuting sector (identity) and on the anticommuting sector (rotation). Their sum of absolute values is at most two. Treat each occurrence of an exceptional label this way *after* fixing its shared angle. The full result is a signed combination of at most \(M^s4^{Ks}\) Clifford-grid subproblems, with sum of absolute weights at most \(2^{Ks}\). Their only randomness is the two independent bits \(A_\ell,B_\ell\) per remaining label, prescribing the Clifford angle \(\pi(A_\ell+2B_\ell)/2\). At the exceptional positions the two angle bits are now constants, different occurrences allowed to have different constants in these summands. No extra random bits for the grid or signed combination must be derandomized.

For \(K=4\) the coefficient norm bound improves to \((5/2)^s\): at the even eighth-grid positions retain a single Clifford. At an odd position use \(w_0=(1/2+c)/2,\ w_2=(1/2-c)/2,\ w_1=(1/2+s_\theta)/2,\ w_3=(1/2-s_\theta)/2\). It has norm \(\sqrt2\). The independent average of the absolute coefficient bound per four-occurrence label is \((1+(\sqrt2)^4)/2=5/2\).

## 3. Bound algebraic degree without expanding the polynomials

In one such Clifford-grid subproblem, let \(A_i,B_i\) be the low and high bits at occurrence \(i\), respecting shared label bits when randomized. The signed readout always propagates as one Pauli, with sine-or-flip bit
\[
y_i=A_i\left(h_{0,i}+\sum_{j<i:\omega(P_i,P_j)=1}y_j\right),\qquad h_{0,i}=\omega(P_i,R_0).
\]
This is an identity of polynomial functions over \(\mathbb F_2\). In the graph \(j\to i\) iff \(j<i\) and the axes anticommute. A recursively unfolded monomial corresponds to a directed path starting at \(h_{0,j}=1\), and incurs at most one bit multiplication for a nonexceptional vertex and none for a fixed vertex. Repeated bit powers reduce by \(A^2=A\). Hence every unsigned coordinate \(x_i,z_i\) of the propagated Pauli has degree at most \(D\), and \(B_i h_i\) has degree at most \(D\) as well: this term adds no degree at a fixed position, and otherwise counts that same final weight-one vertex. Graph paths unreachable from \(h_{0,j}=1\) never contribute. The weighted upper bound \(D\) is found in chronological order, in polynomial time. In particular it need not count a long run of fixed Clifford occurrences.

The Pauli sign matters for derandomization. Write \(P_i=i^{\lambda_i}X^{p_i}Z^{q_i}\) and the signed Pauli before this rotation as \(i^{k_{i-1}}X^{x_{i-1}}Z^{z_{i-1}}\), each exponent in \(\mathbb Z/4\mathbb Z\) and Pauli labels binary. For anticommuting \(W\), quarter-turn conjugation is multiplication on the left by \((-iP_i)^{A_i+2B_i}\), and \((-iP_i)^2=-I\). Thus, whether active or not,
\[
k_i=k_{i-1}+(\lambda_i-1)y_i+2 B_i h_i+2 y_i(q_i\cdot x_{i-1})\pmod4 .
\]
The low-bit addends of all terms are just \(r_0=k_0\bmod2\), \(r_i=((\lambda_i-1)\bmod2)y_i\). The carry into the high bit, modulo two, is \(\sum_{u<v}r_ur_v\); for \(m\) set low bits, \(\lfloor m/2\rfloor\bmod2=\binom m2\bmod2\). The remaining high-bit terms are constants, terms linear in \(y_i\), \(B_i h_i\), and \(y_i(q_i\cdot x_{i-1})\). Therefore the final high-bit \(\sigma\) has degree at most \(2D\). If the final \(X\)-part \(x\) vanishes, Hermiticity forces \(k\) even and the expectation is \((-1)^\sigma\). In all cases the measured bias is the mean of the following function on the random angle bits \(u\):
\[
g(u)=\mathbf 1[x(u)=0](-1)^{\sigma(u)}
=2^{-q}\sum_{b\in\mathbb F_2^q}(-1)^{\sigma(u)+b\cdot x(u)} ,
\]
where \(q\) is qubit count. All characters in this *formal* sum are degree at most \(2D\). Any distribution fooling this degree uniformly with error \(\eta\) therefore fools \(g\) by \(\eta\), not \(2^q\eta\). Neither this sum nor the polynomial coefficients are enumerated.

## 4. Seed enumeration and uniform bit time

Use [Viola, Computational Complexity 2009, Theorem 2](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf): \(d\) independent copies of a \(\delta\)-biased binary distribution, XORed, fool degree-\(d\) polynomial characters with error at most \(16\delta^{1/2^{d-1}}\). Here \(d=\max(1,2D)\); if there are no random bits we just evaluate the fixed Clifford term. For a fully explicit base distribution on \(m\) bits, choose two uniform field elements \(a,b\in\mathbb F_{2^j}\), \(2^j\ge m/\delta\), output \(\operatorname{Tr}(ba^i)\) for \(i=0,\ldots,m-1\). Averaging over \(b\), a nonzero parity has expectation equal to the fraction of roots of a nonzero degree-\(\le m-1\) polynomial in \(a\). This gives the required bias; an irreducible degree-\(j\) polynomial can be found even by candidate enumeration and binary irreducibility tests within the asserted time. Choosing \(\delta=(\eta/16)^{2^{d-1}}\) and enumerating all seeds uses \(2^{O(d\log(m+1)+d2^d\log(16/\eta))}\) evaluations. Each evaluation is just one signed Pauli propagation in polynomial bit time. Independent copies here refer to the generator's seeds, not to repeated uses of phase labels.

Set \(\eta\le\epsilon\,2^{-Ks}\) and sum the estimated terms before converting bias to probability. The seed count compensates the full coefficient absolute sum. For fixed \(K\), the coefficients are in a single fixed-degree real cyclotomic field, with bounded bit lengths per gate; products and dyadic seed averages have polynomial bit lengths, and one can finally round to any desired extra precision in polynomial bit time. Equivalently use an additional fixed factor of two of slack in \(\eta\) for final rounding. This proves a uniform deterministic estimator, with no nonuniform hitting set. The method is an application of the known finite-field generator and the bounded-degree mechanism behind [Williams's system-counting reductions](https://drops.dagstuhl.de/entities/document/10.4230/OASIcs.SOSA.2018.6); the explicit input degree bound here uses chronological signed Pauli propagation and screenable tied-angle aliases. It is distinct from averaging independently drawn noisy circuits or dropping small Pauli paths, and from [Zhang and Zhang's shallow magic-depth algorithms](https://doi.org/10.1103/PRXQuantum.6.010337) for fixed-angle circuits.

## 5. An example outside low rank and frontier hypotheses

On \(n\ge3\) qubits take \(R_0=Z_1\cdots Z_n\). Use four batches, in backward order, with the following two-use tied labels:
\[
(X_i,A_i)_{i=1}^n,\quad (Z_i,B_i)_{i=1}^n,\quad
(Z_1\cdots Z_n Z_i,B_i)_{i=1}^n,\quad (X_i,A_i)_{i=1}^n .
\]
Both middle batches commute with each other, and each outer batch commutes internally. The graph height is at most three and exactly three for the relevant paths. No label is exceptional. For each even-parity vector \(v\in\mathbb F_2^n\), choose sine bits \(v\) in both outer batches and zero in the middle batches. The first and last flags are all one; both middle flag vectors are \(v\), because the additional \(Z_1\cdots Z_n\) pairs trivially with even \(v\). Every such path has diagonal endpoint, respects activity, and has even count and sine parity on each label. Therefore the affine span of actual compatible masks has dimension at least \(n-1\), so the [activity-rank bound](FactorBalancedActivityAdditive.md) does not imply the new estimate. Also the cut immediately after the first batch has \(X\)-span intersection of past and future of dimension \(n\), and no pure-\(Z\) past vector; the [chronological frontier width](FactorPauliFrontierQuotient.md) there is \(n\). These comparisons concern the displayed ordered gate list, not lower bounds on every possible equivalent circuit.

A compiler bringing arbitrary BQP instances in the existing four-use model to \(D=O(1)\), \(s=O(\log N)\), with a preserved gap, would give \(P=BQP\). Such a compiler is not established here. The structural degree of a Pauli coordinate on a general ordered graph can grow with path length, so the estimate cannot be asserted in polynomial time for unbounded \(D\). Run `python3 verify_factor_low_alias_anticommutation_depth.py` in ordinary mode for exact small checks, including independent integer column propagation, algebraic degree, mixed grids, a real quartic alias, and the high-rank example.

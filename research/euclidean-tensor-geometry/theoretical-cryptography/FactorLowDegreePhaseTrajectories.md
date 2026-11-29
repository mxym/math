# Deterministic tracking of unknown low-degree phase-state trajectories

The initial polynomial is given, but no later one is. A constant pointwise trace-distance promise on the **true** pure states suffices to recover an exact symbolic sequence of centers, without a quantum state oracle. Unlike stabilizer-only envelopes, this includes sign states of genuinely higher polynomial degree.

## Statement

Fix a prime \(p\) and an integer \(d\ge1\). Write \(\omega=e^{2\pi i/p}\). For a polynomial function \(F:\mathbb F_p^n\to\mathbb F_p\) of total degree at most \(d\), write
\[
             |\Phi_F\rangle=p^{-n/2}\sum_x\omega^{F(x)}|x\rangle.
\]
Use the unique reduced polynomial, with individual exponents at most \(p-1\), and identify polynomials up to additive constants. A quantum circuit starts in a specified \(\Phi_{F_0}\) and comprises explicit unitary gates, each on at most \(k_{\max}\) qudits. Gate matrices are computable to requested binary precision in polynomial time in their description and precision; one can take explicit algebraic entries, and the proof uses polynomially accurate entries only. Let \(L_{\rm in}\) be the input bit length. Assume every true prefix pure state is within trace distance \(\rho\) of some \(\Phi_{F_t}\), where
\[
 \lambda=p^{-\lceil(d+2)/2\rceil},\qquad
 \rho=\min\{\,1/32,\ \lambda/16,\ (16p\,2^{\lceil(d+1)/2\rceil})^{-1}\,\}.
\]
Neither the \(F_t\) for \(t>0\) nor any samples of the true states are supplied.

**Theorem.** There is a uniform deterministic algorithm recovering the exact normalized center polynomial \(F_t-F_t(0)\) after every listed gate. Its bit time is polynomial in \(L_{\rm in}+n\) and \(p^{O_{p,d}((k_{\max}+1)^{\max(1,d-1)})}\). In particular it is polynomial for fixed locality, and also when \((k_{\max}+1)^{\max(1,d-1)}=O(\log(L_{\rm in}+n))\). The pointwise radius \(\rho>0\) depends only on \(p,d\), not on locality within that range, depth, or width.

A final specified Pauli-string spectral readout, including a single-qubit Pauli, is therefore decidable in deterministic P under the usual \(1/3\)-versus-\(2/3\) decision promise in this range. For \(d\le3\) the Pauli expectation on the recovered center can be evaluated exactly in a fixed cyclotomic field; for general fixed \(d\) it can be evaluated to inverse-polynomial additive accuracy deterministically. The error to the **true** final circuit distribution of that measurement includes the additional pointwise \(\rho\).

## 1. Phase rays form a separated code

A nonzero reduced polynomial of total degree at most \(e\) is nonzero on at least a \(p^{-e}\) fraction of the cube. To see the inequality, write it in a non-constant variable, with highest nonzero coefficient of degree at most \(e-m\), where \(1\le m\le p-1\) is that variable's highest exponent. By induction the coefficient is nonzero on at least \(p^{-(e-m)}\) of the other coordinates. On each such fiber the polynomial has at least one nonzero value, giving \(p^{-(e-m+1)}\ge p^{-e}\). The constant case is immediate.

For distinct phase rays, \(H=F-G\) is nonconstant. Thus no value of \(H\) has probability above \(1-p^{-d}\). For independent uniform \(x,y\), the probability \(H(x)\ne H(y)\) is at least \(p^{-d}\) (the sum of squared value probabilities is at most their maximum). Different \(p\)-th roots of unity are separated in modulus by at least \(4/p\), since \(2\sin(\pi/p)\ge4/p\). Consequently
\[
 1-|\langle\Phi_F|\Phi_G\rangle|^2
  =\tfrac12\mathbb E_{x,y}|\omega^{H(x)}-\omega^{H(y)}|^2
  \ge8p^{-d-2}\ge\lambda^2.
\]
There is only one promised center at each checkpoint.

## 2. One local update becomes a polynomially structured rounding problem

Suppose \(F\) is the previous exact center and \(G\) the unknown next one. Use the representative \(G(0)=0\). By unitarity and the triangle inequality the distance from \(U\Phi_F\) to \(\Phi_G\) is at most \(2\rho\). Hence there exists a common phase \(\gamma\) with
\[
 \mathbb E_y|A(y)-e^{i\gamma}\omega^{G(y)}|^2
       \le2(2\rho)^2,\qquad
 A(y)=p^{n/2}\langle y|U|\Phi_F\rangle.                                  \tag{1}
\]
This is an auxiliary comparison of the *computed prior center* with the next center, not an accumulated approximation to an unknown state.

Write a wire label as \(y=(b,z)\) with \(b\in\mathbb F_p^k\) on the active gate wires. Split the known polynomial as
\[
 F(c,z)=F_{\emptyset}(z)+
  \sum_{\alpha\ne0,\ |\alpha|\le d}c^\alpha F_\alpha(z),
 \qquad \deg F_\alpha\le d-|\alpha|.
\]
The reduced exponents in \(c^\alpha\) are at most \(p-1\). Absorb constant coefficient functions into a local expression. Write \(q(z)\) for the remaining list of \(F_\alpha(z)\), each of degree at most \(d-1\). Then
\[
 A(b,z)=\omega^{F_{\emptyset}(z)}B(b,q(z)),\qquad
 B(b,q(z))=\sum_{c\in\mathbb F_p^k} U_{bc}\,
                      \omega^{F(c,z)-F_{\emptyset}(z)} .
\]
The same formula defines \(B(b,q)\) on all list values, even if unrealizable; a row of \(U\) has norm one, so \(|B|\le p^{k/2}\). An evaluation uses at most \(p^k\) matrix entries. Let \(s=k+|q|+1\); this is \(O_d((k+1)^{\max(1,d-1)})\).

Take a fixed mesh of phases \(\theta=2\pi j/(256p)\). For each \(\theta\), define \(R_\theta(b,q)\in\mathbb F_p\) to be the index of the nearest \(e^{i\theta}\omega^j\) to \(B(b,q)\), using a fixed deterministic tie rule and approximating \(B\) and the candidate roots to within \(1/(64p)\). These approximations can be made dependent only on \(b,q,\theta\). Put
\[
        h_\theta(b,z)=F_{\emptyset}(z)+R_\theta(b,q(z)).
\]
For a mesh point within chord distance \(1/(64p)\) of \(e^{i\gamma}\), the rounded value is correct whenever \(|A(y)-e^{i\gamma}\omega^{G(y)}|<1/p\): the nearest roots have separation at least \(4/p\), and all computed margins remain strict after the stated approximation. For this good mesh point,
\[
 \Pr_{\mathrm{Unif}}[h_\theta(y)\ne G(y)]\le 8p^2\rho^2
     \le \frac{1}{32\cdot 2^{d+1}} .                                    \tag{2}
\]
The critical low-degree property is that the error event is a function just of the \(s\) field values
\[
              b,\quad q(z),\quad G(b,z)-F_{\emptyset}(z).
\]
Each is a polynomial of degree at most \(d\), although the event itself need not be a degree-\(d\) polynomial. The array of local gate entries can otherwise be arbitrary.

## 3. Deterministic correction of the unknown center

We use the [Viola generator](https://www.cs.columbia.edu/~viola/papers/d.pdf) for fixed prime \(p\) and degree \(d\). In \(N\) variables it approximates the expectation of every \(\omega^{P(x)}\), \(\deg P\le d\), within \(\varepsilon\), by a uniform polynomial-time generator on \(O_{p,d}(\log(N+1)+\log(1/\varepsilon))\) seed bits (or the equivalent number of fixed-field symbols). Enumerate all seeds. For example, in a degree-\(d\) sum-of-small-bias construction, the small-bias distribution can be the trace-powering distribution \((\operatorname{Tr}(uv^j))_{j=0}^{N-1}\) for uniform \(u,v\) in an extension field. Its nontrivial character biases are at most \((N-1)/|\mathbb F|\) by the root bound. The needed small-bias accuracy in Viola's theorem is a fixed power of \(\varepsilon\) for fixed \(p,d\). Searching the monic field polynomials for an irreducible one and enumerating the trace seeds are polynomial in \(N\) and \(1/\varepsilon\). If a bounded complex function of \(s\) field values, \(|J|\le B_0\), is composed with \(s\) polynomials of degree at most \(d\), its expectation changes by at most \(p^s B_0\varepsilon\). This follows by Fourier expanding \(J\) on \(\mathbb F_p^s\): every coefficient has modulus at most \(B_0\), each character becomes a single degree-\(d\) phase, and there are \(p^s\) terms. The computational procedure need not form those Fourier coefficients.

To recover \(G(x)\) at a specified point \(x\), consider \(m=d+1\) independent uniform direction vectors \(a_1,\ldots,a_m\in\mathbb F_p^n\). The vanishing higher derivative gives the exact identity
\[
            G(x)=\sum_{\varnothing\ne S\subseteq[m]}
                           (-1)^{|S|+1}G\bigl(x+\sum_{i\in S}a_i\bigr).
\]
This holds also when some directions coincide or are zero. For each nonempty \(S\), the queried point is individually uniform in the uniform experiment. Instead of using random vectors, run through the generator for all \(nm\) field variables. Choosing \(p^s\varepsilon\le 1/(32\cdot2^m)\) makes the error probability under generator seeds at each nonempty query at most \(2/(32\cdot2^m)\), by (2) and the composed-polynomial bound. Indeed the translated query substitutes affine forms into the \(s\) polynomials and cannot raise their degree. Thus for the good mesh point, more than half the seed evaluations of the same sum with \(h_\theta\) in place of \(G\) are correct, even though the query errors can be correlated. A deterministic plurality gives \(G(x)\).

Repeat for the polynomially many points \(x=\beta\) with \(0\le\beta_i\le p-1\), \(|\beta|\le d\), interpreted as field points. These values determine a unique degree-\(\le d\) reduced polynomial: use the Newton basis \(\prod_i\prod_{j=0}^{\alpha_i-1}(x_i-j)\), whose evaluations at \(\beta\) vanish unless \(\alpha\le\beta\) coordinatewise and whose diagonal entries \(\prod_i\beta_i!\) are nonzero. Iterating in increasing total degree is triangular. For each mesh point construct a candidate this way, with a fixed rule for plurality ties and normalize the constant term; the good mesh point gives exactly \(G\). This only symbolically computes from the gate and \(F\); no oracle, samples, or right-angle phase choices of the true circuit are needed.

To select the candidate \(C\), estimate
\[
             \langle\Phi_C|U|\Phi_F\rangle
               =\mathbb E_{b,z}\big[\omega^{F_{\emptyset}(z)-C(b,z)}
                                       B(b,q(z))\big].
\]
This is another function of \(s\) degree-\(\le d\) polynomial values with modulus at most \(p^{k/2}\). Use the same generator theorem at tolerance \(\varepsilon\le\lambda^2/(128p^{s+k})\) and sufficient entry precision to make the total complex error at most \(\lambda^2/64\). The correct candidate is within \(2\rho\) in trace distance; every inequivalent candidate is at least \(\lambda-2\rho\) away. The gap in squared overlap is at least \(\lambda^2-4\lambda\rho\ge3\lambda^2/4\), so greatest estimated squared overlap selects the exact normalized \(G\). The estimates have polynomial bit cost: the number of seed evaluations is \((n+1)^{O_{p,d}(1)}p^{O_{p,d}(s+k)}\), and to evaluate each local sum to fixed absolute precision it suffices to give its \(p^k\) terms another \(O(k\log p)\) bits. Probability scores use fixed additive accuracy and ordinary rational arithmetic; symbolic coefficients are reduced modulo \(p\).

With this exact reset, the next update again compares the known previous center with the next true center. The error bound never grows with depth. For smaller promised radii there is also a direct check on why branch information is accessible: a realizable tuple of the \(s\) values is the support of its nonzero indicator polynomial, which has degree at most \((p-1)ds\). Its mass is at least \(p^{-(p-1)ds}\) by Section 1. At sufficiently smaller radius every such branch is therefore close *pointwise* to its correct phase; a reference at zero and Newton interpolation already succeed. The randomized-cube calculation derandomized above is what gives a radius independent of \(k\).

## 4. Pauli readout and scope

For a generalized Pauli with label \(a,b\), the expectation on \(\Phi_G\) is a known unit phase times an average of \(\omega^{G(x)-G(x+a)+b\cdot x}\), of degree at most \(\max(1,d-1)\). In particular \(d\le3\) gives an exact quadratic Gauss sum, computed by linear-algebra elimination in a fixed number field. For odd \(p\), diagonalize the symmetric quadratic form and evaluate the one-variable factors including the remaining linear terms; for \(p=2\), split the alternating polar form into two-dimensional symplectic blocks and its radical and evaluate the corresponding one- and two-variable factors. For general fixed \(d\) enumerate the same low-degree generator at the desired tolerance. A Pauli spectral outcome probability is a finite Fourier combination of expectations of its powers, after accounting for its known scalar phase; for a Hermitian qubit Pauli this is just \((1\pm\langle P\rangle)/2\). Thus its specified binary event probability can be approximated to fixed error, with total error at most \(\rho\) plus that tolerance, enough for the stated decision gap. No claim is made about relative errors or arbitrary exponentially large observables.

This is not a stabilizer assumption: for example \(F=x_1x_2x_3\) over \(\mathbb F_2\) gives the CCZ phase state. A full-support qubit stabilizer state has, for each shift \(e_i\), a stabilizer whose \(X\) label is \(e_i\), since the full \(X\)-label projection is injective (a nontrivial diagonal stabilizer forbids full support). Its signed phase derivative would then be affine. The CCZ phase has a genuinely quadratic first derivative. The trajectory theorem allows this and arbitrary fixed higher degrees, without a bound on the number of non-Clifford gates.

[Arunachalam, Bravyi, Dutt and Yoder](https://arxiv.org/abs/2208.07851) learn a low-degree phase from copies, and [Alrabiah, Arunachalam, Grewal and Wright](https://arxiv.org/abs/2608.00265) prove copy lower bounds for testing phase-state membership. No copy model or certification is used here: the known prior center and listed local gate supply the structured deterministic rounding oracle. Standard finite-difference decoding, Reed–Muller separation, and Viola's low-degree pseudorandom generator are ingredients; the gate-conditioned error predicate and the exact, locality-independent-radius trajectory reset are the scope of the statement. This does not resolve unrestricted \(P\) versus \(BQP\).

[Finite exact regression](verify_factor_low_degree_phase_trajectories.py) checks interpolation, finite differences, the local conditioning formula, and robust correction with altered truth-table values. The explicit pseudorandomness guarantee is quoted from Viola, not inferred from finite tests.

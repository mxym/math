# The anisotropy crossover for lattice-Gaussian entropy power

Fix a full-rank Euclidean lattice \(L\subset\mathbb R^n\), \(n\ge2\), and write \(\mu_C\) for the centered probability mass on \(L\) proportional to \(\exp(-x^{\mathsf T}C^{-1}x/2)\), where \(C\) is a positive definite matrix. This is the prescribed Gaussian parameter, not the actual covariance. For discrete entropy \(H\) in nats use
\[
                   \mathcal N(P)=\frac{(\det L)^{2/n}}{2\pi e}
                                        \exp(2H(P)/n).
\]
Let \(\lambda=\lambda_1(L^*)\), \(\beta=2\pi^2\lambda^2\), and let \(N\) be the number of shortest nonzero dual vectors, counting signs. For \(w\ge v\to\infty\), take \(C_1=vI,\ C_2=w e^S\) with \(S\) real symmetric trace-free. The two inputs to the convolution are independent. Put
\[
 \mathcal E(v,w,S)
        =\mathcal N(\mu_{C_1}*\mu_{C_2})
                      -\mathcal N(\mu_{C_1})-\mathcal N(\mu_{C_2}) .
\]

**Theorem.** With \(S=e^{-\beta v/2}K\) and \(\|K\|_{\rm F}\) bounded, uniformly over all \(w\ge v\) and all such \(K\),
\[
 \frac{\mathcal E(v,w,S)}{v e^{-\beta v}}
   =\frac{w\,\|K\|_{\rm F}^2}{2n(v+w)}
      -\frac{2N}{n}\big(1+e^{-\beta(w-v)/2}\big)^2+o(1).                \tag{1}
\]
Thus the boundary in squared scaled anisotropy, away from an \(o(1)\) margin, is
\[
             \|K\|_{\rm F}^2
               =4N\,\frac{v+w}{w}
                                \big(1+e^{-\beta(w-v)/2}\big)^2.
\]
It is \(32N\) at equal widths and tends to \(4N\) when \(w/v\to\infty\). The sign is negative below and positive above this boundary with a fixed separating margin. More generally, for any uniformly bounded trace-free \(S\) with \(e^{\beta v/2}\|S\|_{\rm F}\to\infty\), the sign is eventually positive, uniformly over \(w\ge v\). A vanishing scaled anisotropy gives an eventually negative sign by (1). There is no assertion of a finite-\(v\) unique crossing or of the sign at the zero of the leading expression.

The [common-shape result](discrete-gaussian-entropy-power.md) already gives the negative inequality at every width and the sharper error at \(S=0\); that case is not new. The difference here is an exponentially small change of normalized shape that reverses the inequality, with the same control even for an unlimited width ratio. This is a statement about prescribed probability measures and entropy.

## 1. Exact Poisson and entropy identities

Use \(T=v+w,\ C=C_1+C_2,\ P=(C_1^{-1}+C_2^{-1})^{-1}\) and \(B=C_1 C^{-1}\). These matrices commute because \(C_1\) is scalar. For any positive definite \(D\) put
\[
 \Theta_D(z)=\sum_{\ell\in L^*}
                 e^{-2\pi^2\ell^{\mathsf T}D\ell}\, e^{2\pi \mathrm i \ell\cdot z},
 \quad \Theta_D=\Theta_D(0),\qquad
 M_D=\frac{\sum_{\ell\ne0}e^{-2\pi^2\ell^{\mathsf T}D\ell}\ell\ell^{\mathsf T}}
                    {\Theta_D}.
\]
The theta series is real and even. Poisson summation gives the partition function
\(Z_D=(2\pi)^{n/2}(\det D)^{1/2}\Theta_D/\det L\). The actual covariance is
\[
                \Sigma_D=D-4\pi^2 D M_D D\preceq D.                    \tag{2}
\]
To see (2), differentiate \(\log Z_D\) in an arbitrary symmetric matrix direction. From the direct sum the derivative matrix is \(\frac12 D^{-1}\Sigma_D D^{-1}\), and from the dual sum it is \(\frac12 D^{-1}-2\pi^2 M_D\). All Gaussian series, with derivatives, converge normally locally on the positive-definite cone.

For \(Q=\mu_{C_1}*\mu_{C_2}\), completing the square in the convolution and then using Poisson on its shifted sum gives the exact ratio
\[
            \frac{Q(z)}{\mu_C(z)}
               =\frac{\Theta_P(Bz)}{\mathbb E_{\mu_C}\Theta_P(Bz)}.      \tag{3}
\]
In fact the square completion uses center \(Bz\) for the first input and leaves \(z^{\mathsf T}C^{-1}z/2\) outside the sum. Normalization removes the constants, and (3) is valid whether or not \(Bz\in L\).

For a discrete Gaussian \(D\), subtract its continuous Gaussian entropy minus \(\log\det L\) from \(H(\mu_D)\). The remaining entropy correction is
\[
                h_D=\log\Theta_D-2\pi^2\operatorname{tr}(D M_D).        \tag{4}
\]
For \(Q\), make the same subtraction with nominal covariance \(C\). Since its actual covariance is \(\Sigma_{C_1}+\Sigma_{C_2}\), the correction is
\[
 h_Q=\log\Theta_C-2\pi^2\sum_{i=1}^2
               \operatorname{tr}(C^{-1}C_i M_{C_i} C_i)
                         -D_{\rm KL}(Q\Vert\mu_C).                    \tag{5}
\]
This is the cross-entropy identity \(H(Q)=\log Z_C+\frac12\operatorname{tr}(C^{-1}\Sigma_Q)-D_{\rm KL}(Q\Vert\mu_C)\). The entropy power is therefore \((\det D)^{1/n}e^{2h_D/n}\) at \(\mu_D\) and \((\det C)^{1/n}e^{2h_Q/n}\) at \(Q\).

## 2. Uniform control of the convolution entropy correction

If \(D\succeq a I\), \(a\ge1\), any fixed nonnegative power of \(\|\ell\|\) in a nonzero dual sum contributes \(O_L(e^{-\beta a})\). This follows by factoring the shortest-shell exponential and using the convergent lattice Gaussian moment at any fixed positive time. After restricting to the nonshortest vectors the exponent has a positive fixed gap. Write \(u=vw/T\) and \(s=\|S\|_{\rm op}\). In the range of (1), the eigenvalues of \(C_2/w\) and \(C/T\) differ from one by \(O(s)\), those of \(P/u\) also differ by \(O(s)\), and
\[
                             \|B\|\le C_L v/T .
\]
These statements follow directly from the eigenvalues of \(e^S\); the constants in the eigenvalue comparisons can be chosen uniform over \(w\ge v\). Also \(\mathbb E_{\mu_C}\|z\|^2\le\operatorname{tr}C=O(T)\) by (2).

Put \(A(z)=\Theta_P(Bz)-1\) and \(a=\lambda_{\min}(P)\). The ratio in (3) is \(1+[A-\mathbb E_{\mu_C}A]/[1+\mathbb E_{\mu_C}A]\). Uniformly on \(z\in L\), \(A=O(e^{-\beta a})\). From the expansion of \((1+x)\log(1+x)\) at zero, using that the ratio has mean one,
\[
        D_{\rm KL}(Q\Vert\mu_C)
           =\tfrac12\operatorname{Var}_{\mu_C}(A)\big(1+O(e^{-\beta a})\big).       \tag{6}
\]
This uses the relative remainder bound \(O(\|x\|_\infty x^2)\) and includes zero variance. For very large \(w\) it is important not to multiply the crude \(\sup|A|^2\) bound by \(T\). The Fourier inequality \(|e^{\mathrm i z}-1|\le |z|\) gives
\[
 \operatorname{Var}_{\mu_C}(A)
      \le \mathbb E_{\mu_C}|A(z)-A(0)|^2
      \le C_L e^{-2\beta a}\|B\|^2\,\mathbb E_{\mu_C}\|z\|^2
      \le C_L e^{-2\beta a}v^2/T .
\]
Thus if \(w\ge2v\) then \(u\ge2v/3\), \(a\ge(1-O(s))u\), and
\[
                   T D_{\rm KL}(Q\Vert\mu_C)=o(v e^{-\beta v})        \tag{7}
\]
uniformly. This bound does not require \(w s\) to be small.

Now let \(v\le w\le2v\) and write \(\Delta=w-v\). Here \(\beta a=\beta u+o(1)\), since \(s v=o(1)\). If \(\Delta\to\infty\), the crude variance bound \(O(e^{-2\beta a})\) suffices, because
\(2u-v=v\Delta/T\ge\Delta/3\). Again \(T D_{\rm KL}=o(v e^{-\beta v})\). If \(\Delta\) is bounded, \(P=uI+o(1)\) and \(B=I/2+O(1/v)\). Let \(\mathcal S\) be the signed shortest dual shell. In \(L^2(\mu_C)\),
\[
              e^{\beta u} A(z)=
                 \sum_{\ell\in\mathcal S}(-1)^{\ell\cdot z}+o(1).       \tag{8}
\]
Indeed all nonshortest terms have the fixed exponential gap; the shortest exponent weights divided by \(e^{-\beta u}\) go to one; and the phase replacements have \(L^2\) error at most \(O(\|B-I/2\|\sqrt{T})=o(1)\). The residue \(z\bmod 2L\) under \(\mu_C\) tends to uniform: apply Poisson on each coset of \(2L\), whose nonzero dual frequencies are at least \(\lambda/2\), while \(C\succeq(1-O(s))T I\).

A shortest dual vector is nonzero modulo \(2L^*\). The only shortest vectors of its parity class are itself and its negative. Indeed if \(\ell'\equiv\ell\bmod2L^*\) and \(\ell'\ne\pm\ell\), both \((\ell+\ell')/2\) and \((\ell-\ell')/2\) are nonzero dual vectors but their squared lengths sum to \(\lambda^2\), impossible. Therefore the limiting variance of the parity sum in (8) on \(L/2L\) is \(2N\). Applying (6), \(D_{\rm KL}=N e^{-2\beta u}(1+o(1))\) in the bounded-\(\Delta\) regime. Since \(T/v\to2\) and \(2u-v=\Delta/2+o(1)\) there, combination with (7) and the diverging-\(\Delta\) case yields
\[
     T D_{\rm KL}(Q\Vert\mu_C)
          =2N v e^{-\beta v} e^{-\beta(w-v)/2}+o(v e^{-\beta v})          \tag{9}
\]
uniformly over all widths in (1). To justify this uniform formulation, every sequence has a subsequence on which either \(w\ge2v\), or \(w\le2v,\Delta\to\infty\), or \(\Delta\) stays bounded. Each treated estimate is uniform within its required bounds, and the omitted leading expression tends to zero in the first two cases.

## 3. Cancellation at entropy-power scale

Let \(J_C=(\det C)^{1/n}\). Since \(S\) is trace-free, \((\det C_1)^{1/n}=v\) and \((\det C_2)^{1/n}=w\). For small \(s\),
\(J_C/T=1+O(s)\) and \(J_C C^{-1}=I+O(s)\) in operator norm. The input and output covariance terms cancel at leading order:
\[
 \sum_i \left[
        J_C\operatorname{tr}(C^{-1}C_i M_{C_i} C_i)
           -v_i\operatorname{tr}(C_i M_{C_i})
         \right]
   =O_L\!\left(s v^2 e^{-\beta v}
                   +s w^2 e^{-\beta(1-O(s))w}\right)
   =o(v e^{-\beta v}),                                                \tag{10}
\]
where \(v_1=v,v_2=w\). For the first inequality, \(J_C C^{-1}=I+O(s)\) changes each term by \(O(s v_i^2\operatorname{tr}M_{C_i})\). Replacing \(C_i^2\) by \(v_i C_i\) in the remaining trace has the same bound, since \(C_i/v_i=I+O(s)\). For the last inequality use \(s v=o(1)\) and that \(x^2e^{-\beta(1-O(s))x}\) decreases for \(x\ge v\) at large \(v\); its value at \(v\) is \(O(v^2 e^{-\beta v})\). Thus even the separate terms of order \(v^2e^{-\beta v}\) do not survive in the difference.

The partition terms are
\[
 \begin{split}
 v\log\Theta_{C_1}&=Nv e^{-\beta v}+o(v e^{-\beta v}),\\
 w\log\Theta_{C_2}&=Nv e^{-\beta v}e^{-\beta(w-v)}+o(v e^{-\beta v}),\\
 J_C\log\Theta_C&=o(v e^{-\beta v}). 
 \end{split}
\]
The first is the shortest-shell expansion. For the second, if \(w-v\) stays bounded the weights on the shortest shell differ by a factor \(1+o(1)\) and \(w/v\to1\). Otherwise \((1-O(s))w-v\ge (w-v)/2-o(1)\) and \(w/v\le1+(w-v)\), so even the entire term is negligible. The output eigenvalue parameter is at least \((1-O(s))T\) with \(T\ge2v\), giving the third estimate.

Finally the errors from the quadratic and higher terms in the power conversion \(e^{2h/n}=1+2h/n+O(h^2)\) are \(o(v e^{-\beta v})\). For the inputs use \(v_i h_{C_i}^2=O(v_i^3e^{-2\beta(1-O(s))v_i})\), which is uniform for \(v_i\ge v\). For the output (4)–(5), (7)–(9) and the same envelope yield \(T|h_Q|=O(v^2e^{-\beta v})\). Thus \(J_C h_Q^2\le O(v^4 e^{-2\beta v}/T)\). All the listed terms have the required decay, regardless of whether \(T\) grows arbitrarily fast.

Using (9)–(10) in (4)–(5) now gives
\[
  \mathcal E=(J_C-T)
        -\frac{2N}{n}v e^{-\beta v}
                          (1+e^{-\beta(w-v)/2})^2+o(v e^{-\beta v}).
                                                                         \tag{11}
\]
The \(\log\Theta\) input terms and the divergence term account respectively for \(1+e^{-\beta(w-v)}\) and \(2e^{-\beta(w-v)/2}\) inside the square.

## 4. The continuous determinant gap and the outer signs

Let \(\kappa=w/T\). The log of \(J_C/T\) is \(1/n\) times the sum of
\(f_\kappa(s_i)=\log(1-\kappa+\kappa e^{s_i})\) over the eigenvalues \(s_i\) of \(S\). Here \(f_\kappa(0)=0\), \(f_\kappa'(0)=\kappa\) and \(f_\kappa''(0)=\kappa(1-\kappa)\). On any fixed bounded interval, the second derivative is bounded above and below by fixed positive multiples of \(\kappa(1-\kappa)\), and \(|f_\kappa'''|\) is bounded above by such a multiple. This follows by writing \(f_\kappa'(x)=\kappa e^x/(1-\kappa+\kappa e^x)\), so \(f''=f'(1-f')\) and \(f'''=f''(1-2f')\). The trace-free linear term cancels. Taylor expansion and \(T\kappa(1-\kappa)=vw/T\) therefore give the uniform small-shape expansion
\[
                    J_C-T=\frac{vw}{2nT}\|S\|_{\rm F}^2
                                            +O(v\|S\|_{\rm F}^3),
\]
and also the all-bounded-shape lower bound \(J_C-T\ge c v\|S\|_{\rm F}^2\) with a constant depending only on a bound on \(S\) and on \(n\), since \(w/T\ge1/2\). Under the scaling in (1) the expansion in (11) gives precisely (1).

For the positive outer regime it suffices to bound \(\mathcal E-(J_C-T)\) coarsely. If \(v\|S\|_{\rm op}\le1\), the same upper bounds as above give \(O(v e^{-\beta v})\) for this difference: in (10) use \(s v\le1\); for \(w\le2v\) use the crude \(D_{\rm KL}=O(e^{-\beta v})\), and for \(w\ge2v\) the bound (7) still applies. The input/output partition terms and Taylor errors have the same respective bounds. If \(v\|S\|_{\rm op}>1\) but \(S\) is uniformly bounded, eigenvalue comparison still gives \(C_i\succeq c v_i I,\ C\succeq c T I,\ P\succeq c v I,\ \|B\|\le C v/T\). Now the entire noncontinuous difference is \(O(v^2 e^{-c' v})\) without needing the cancellation: each weighted moment term is bounded by this quantity, and the centered bound following (6) gives \(T D_{\rm KL}=O(v^2 e^{-c'v})\) as well. The continuous gap is at least \(c/v\) in this subcase. In the other subcase, the assumed diverging scaled anisotropy makes \(v\|S\|_{\rm F}^2/(v e^{-\beta v})\to\infty\). This proves positivity throughout the asserted outer regime.

## Sources and finite replay

- [Shannon, *A Mathematical Theory of Communication*, continuous entropy power](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), and [Eldan–Mikulincer, *Stability of the Shannon–Stam inequality via the Föllmer process*](https://d-nb.info/1211466426/34) concern the continuous comparison and its stability. The determinant part here is just its Gaussian special case, expanded explicitly.
- [Genise–Micciancio–Peikert–Walter, *Improved Discrete Gaussian and Subgaussian Analysis for Lattice Cryptography*](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf) gives general discrete-Gaussian convolution/Poisson tools. We use the resulting elementary square-completion identity, not any cryptographic hypothesis. The [common-shape repository result](discrete-gaussian-entropy-power.md) proves a strict reverse comparison and uniform isotropic asymptotics. The added part here is the controlled shape perturbation and explicit competition with positive continuous determinant curvature.
- Fixed lattice throughout; the result does not cover noncentered laws or an expanding lattice dimension. A fixed common nonspherical reference shape can be whitened into the lattice. No sampler, implementation, or security conclusion is claimed.

The adjacent verifier checks shortest-shell parity groups and the determinant curvature, and uses high-precision finite convolutions of factorized lattice Gaussians to check signs and normalization. Those examples are illustrations, not the proof of the uniform crossover.

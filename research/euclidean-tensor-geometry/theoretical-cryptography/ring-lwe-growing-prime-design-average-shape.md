# A two-term uniform forward-design average for growing-prime ring mixtures

After averaging independent public ring rows at the narrow pointwise window, the known forward density has two explicit contributions: the grid-phase-preserving product law and one product Gaussian bump at the specified origin. A nonzero grid bump from a small CRT ideal cannot have the same coefficient as the origin, and two distinct such bumps are separated at this heat. This gives a polynomial-bit evaluation of the average at **every** supplied point, without enumerating the CRT subsets.

## 1. Model and result

Let \(q=q_n\to\infty\) be any odd primes, \(n\to\infty\) dyadic, \(R=(\mathbb F_q)[X]/(X^n+1)\), and \(1\le k<\ell\) fixed. The prescribed input \(S\) is uniform in \(R^k\); the \(\ell\) public rows are independently uniform in \(R^k\). The positive forward density \(F_{A,t}\) conditional on \(A\) is that of the outputs \(AS/q+E\) on the coefficient torus of dimension \(N=\ell n\), with independent same-heat wrapped Gaussian coefficients of density \(f_t(y)=\sum_{m\in\mathbb Z}e^{-tm^2}e^{2\pi i m y}\). Put
\[
 \begin{split}
 G_t(y)&=\prod_{j=1}^N f_{q^2t}(qy_j),\qquad
    B_t(y)=q^{-kn}\prod_{j=1}^N f_t(y_j),\\
 U(t)&=B_t(0)/G_t(0),\qquad
   f=\operatorname{ord}_{2n}(q),\quad Q=q^f,\quad g=n/f,\\
 \rho&=(Q^k-1)/Q^\ell,\qquad K=(1+\rho)^g .
 \end{split}
\]
Assume that \(tq^{2k/\ell}/\pi\) lies in a fixed compact subinterval of \((0,\infty)\). Then
\[
 \sup_y\frac{|\mathbb E_A F_{A,t}(y)-G_t(y)-K B_t(y)|}{G_t(y)}
       \le C U(t)Q^{-(\ell-k)}+\epsilon_n(1+U(t)),
             \qquad \epsilon_n=n^{-\omega(1)}.                    \tag{1}
\]
The notation means that \(\epsilon_n\) can be taken smaller than every inverse power along each allowed growing-prime sequence, uniformly in the heat scale. In the slower regime defined in the proof even the \(Q^{-(\ell-k)}U(t)\) term can be omitted. The factor \(K\) is exactly the expected size of the public kernel on the prescribed input space.

In particular, at the pointwise window \(U(t)=O(1)\), the two terms give a multiplicative evaluation with vanishing uniform error \(O(Q^{-(\ell-k)})+n^{-\omega(1)}\). For any supplied rational point and heat, their sum in log form is computable to additional numerical precision \(\varepsilon\) in time polynomial in \(n,\log q,\log(1/\varepsilon)\) and the rational input bit length. This evaluates \(\mathbb E_A F_{A,t}(y)\), not any \(F_{A,t}(y)\) for a given matrix. For fixed \(A\) all image translates share a peak by invariance; averaging changes the shape and cannot replace a fixed-design evaluation. We do not present a method for identifying an image point, an input, or an attack or decision algorithm.

## 2. A positive ideal expansion

There are \(g\) CRT slots over \(\mathbb F_Q\), and \(Q\ge2n+1\). For \(T\subseteq[g]\), write \(I_T\) for the ideal whose support lies in \(T\), and \(b=|T|/g\). Uniform \(S\in R^k\) generates exactly \(I_T\) with probability \(q^{-kn}(Q^k-1)^{|T|}\). Conditional on this generated ideal, the public image in each row is independently uniform on \(I_T\). Therefore
\[
 \mathbb E_A F_{A,t}(y)=q^{-kn}\sum_{T\subseteq[g]}\rho^{|T|}
           \sum_{x\in I_T^\ell} \prod_{j=1}^N f_t(y_j-x_j/q).     \tag{2}
\]
The zero value of \(x\) alone yields \(K B_t(y)\), exactly, over all sectors. For a fixed \(s\) of generated ideal \(I_T\), the probability of zero public image is \(Q^{-\ell|T|}\); summing over \(s\) gives \(\mathbb E|\ker A|=K\). In particular \(K\le e^{1/2}\), because \(\rho\le Q^{-1}\) and \(g/Q\le1/2\).

Let \(L_I\subset\mathbb Z^n\) be the coefficient inverse image of an ideal \(I\). If \(b=\dim_{\mathbb F_q} I/n\), then its determinant scale is \(q^{1-b}\). After scaling to determinant one it and its dual are stable: the canonical minimum-slope subspace is invariant under the irreducible orthogonal signed shift. Use the lattice bounds of [the growing-prime pointwise note](ring-lwe-growing-prime-pointwise-window.md), §3, in heat notation \(\Theta_L(v)=\sum_{x\in L}e^{-v\|x\|^2}\). Stable normalized lattices of dimension \(d\) have tail \(\Theta_L(v)-1\le\frac12 e^{-v/2}\) once \(v\) is above \(2\pi[10(\log d+2)]^2\); at every heat their theta is at most \([C\log(2+d)\max(1,v^{-1/2})]^d\), by reverse Minkowski, Poisson and monotonicity. Also, if necessary, each ideal preimage and its dual split into identical orthogonal coefficient blocks of a base dimension \(n_0\le q+1\), and \(g\le q+1\), \(\log Q\ge n\log q/(q+1)\); see that note for the dyadic base construction. These facts control all sectors without summing one approximation error per codeword.

Fix \(b_0=k/(4\ell)\), \(b_1=k/\ell+\delta_1<1\) with fixed \(\delta_1>0\), and write \(\alpha=k/\ell\). Call \(b\le b_0\) small, \(b\ge b_1\) large, and the rest intermediate. Call \(q\) fast if \(q\ge(\log n)^C\) for a sufficiently large fixed \(C=C(k,\ell,\delta_1)\); otherwise call it slow. All positive powers of \(q\) in normalized heats used below then exceed a sufficiently large power of \(\log n\) in the fast case. In the slow case the base logarithm is \(O(\log(q+3))\). We also use \(\Theta(q^2t)^N/G_t(y)\le\exp[O(n e^{-q^2t})]\), where \(\Theta(u)=f_u(0)\), from the scalar Fourier series. At fast prime growth this ratio is \(1+n^{-\omega(1)}\) uniformly.

## 3. Large and intermediate ideals

For a large ideal the normalized density of the uniform shift on \(I_T^\ell\) convolved with the noise differs from \(G_t(y)\) by at most
\(\Theta_{L_{I_T^\perp}}(t)^\ell-\Theta(q^2t)^N\) in absolute value, because its Fourier expansion retains \(L_{I_T^\perp}\), cancels the common \(q\mathbb Z\) modes, and the remaining scalar Fourier coefficients are positive. The coefficient annihilator \(I_T^\perp\) is an ideal (negacyclic multiplication has the \(X\mapsto X^{-1}\) adjoint), with inverse-image determinant scale \(q^{b}\). Thus its normalized heat is \(t q^{2b}\gtrsim q^{2\delta_1}\). In the fast case the resulting relative error is \(n^{-\omega(1)}\) uniformly over every large \(T\).

In the slow case, for \(I_T=R\) the error is zero exactly. Every other large sector can have relative error at most \(\exp(Cn e_q)\), using the base tail estimate, where \(e_q\le C'\exp(-c' q^\eta)\) for some \(\eta>0\). Such a bound also absorbs the reciprocal of \(G_t\). The total probability of nonfull support of \(S\) is at most \(gQ^{-k}\) by the union over missing CRT slots. Its product with \(\exp(Cn e_q)\) is \(n^{-\omega(1)}\), because \(e_q=o(\log q/q)\) and \(\log Q\ge n\log q/(q+1)\) with \(q\) at most polylogarithmic. Finally the probability of *not* being in the large region is at most \(2^g Q^{-k(1-b_1)g}\) up to harmless boundary rounding, by the binomial missing-slot law. This is \(n^{-\omega(1)}\) in both regimes. Thus the sum of the large sectors contributes \(G_t(y)(1+n^{-\omega(1)})\) in uniform additive relative error. Their possible contribution to the separately displayed zero-image term is negligible: \(\sum_{|T|\ge b_1g}\rho^{|T|}\le2^g Q^{-(\ell-k)b_1g}\).

For the intermediate sectors, Poisson's real period formula gives
\[
 \sum_{x\in I_T^\ell}\prod_{j=1}^N f_t(y_j-x_j/q)
  =(\pi/t)^{N/2}\sum_{v\in L_{I_T}^{\,\ell}}
                    e^{-\pi^2\|y-v/q\|^2/t}
  \le(\pi/t)^{N/2}\Theta_{L_{I_T}}(\pi^2/(q^2t))^\ell .          \tag{3}
\]
The inequality is the shifted-lattice Gaussian maximum, by its positive Fourier series. The normalized inverse-image heat is \(\asymp q^{2(\alpha-b)}\). The all-width stable bound on a base block or on the full lattice yields
\[
   \Theta_{L_{I_T}}(\pi^2/(q^2t))
       \le [C'\log(2+n_0)]^n q^{n(b-\alpha)_+}.
\]
For fast \(q\) one may use \(n_0=n\). In all cases the logarithm per coordinate of the prefactor is \(o(\log q)\), using \(n_0\le q+1\) if slow. After dividing (2) by \(G_t(y)\) and using \(q^{-kn}(\pi/t)^{N/2}\le U(t)\Theta(q^2t)^N\), the power of \(q\) from the coefficient in (2) and this theta is at most
\[
                  q^{-n\min((\ell-k)b,k(1-b))}.
\]
For \(b_0<b<b_1\) the exponent fraction is positive uniformly. It absorbs the prefactors, the reciprocal phase factor and the \(2^g\) possible subsets. Hence the intermediate sectors' sum is \(U(t)n^{-\omega(1)}\) in relative units. The zero-image weights from these sectors are likewise negligible by their positive support fraction.

## 4. Small ideals: separation at every supplied point

In the slow regime the small sectors with \(T\ne\varnothing\) may all be bounded by \(U(t)n^{-\omega(1)}\). Indeed the normalized primal heat in (3) is at least a positive power of \(q\), so the base tail gives \(\exp(Cn e_q)\) uniformly after dividing by the phase bounds. The sum of their coefficients after \(q^{-kn}\) is taken out is at most \((1+\rho)^g-1=O(gQ^{-(\ell-k)})\). This beats \(\exp(Cn e_q)\) as in §3; it also bounds \(K-1\). The ideal \(I_\varnothing=0\) gives \(B_t(y)\) exactly.

In the fast regime subtract the exact \(x=0\) contribution from each small sector. Distinct lifted grid vectors in
\(\bigcup_{|T|\le b_0g} q^{-1}L_{I_T}^\ell\) are separated in real Euclidean norm by at least \(d_q=q^{-2b_0}\). Indeed their difference lies in the lift of \(I_T+I_{T'}\), whose dimension ratio is at most \(2b_0\). Its stable normalized lattice has shortest length at least one, giving this bound after dividing the original lattice length by \(q\). This reasoning covers vectors differing by a nonzero integer translation, too.

For each \(y\) there can therefore be at most one lifted grid vector within \(d_q/3\). The entire contribution of all **other** lifts in each small sector's Gaussian sum of (3) is at most
\[
      e^{-c d_q^2/t}\,\Theta_{L_{I_T}}(\pi^2/(2q^2t))^\ell
                                =n^{-\omega(1)}.
\]
We split the exponential in two, use the distance bound for one factor, and the positive shifted theta bound for the rest. The normalized theta heat is at least a constant times \(q^{2(\alpha-b_0)}\), and \(d_q^2/t\) grows as \(q^{2\alpha-4b_0}=q^{\alpha}\). By the chosen fast threshold the estimate holds uniformly over all small sectors, whose coefficients sum to at most \(K\) after taking out \(q^{-kn}\).

If the unique possible close lift represents a nonzero residue tuple \(x\), its generated ideal is supported on a nonempty \(J\). It can occur only in sectors \(T\supseteq J\). Their total coefficient after taking out \(q^{-kn}\) is bounded by
\[
            \rho^{|J|}(1+\rho)^{g-|J|}
                                \le e^{1/2}Q^{-(\ell-k)} .
\]
The individual lifted bump is bounded by \((\pi/t)^{N/2}\); the phase quotient is \(1+n^{-\omega(1)}\) at fast primes. If the closest lift instead has residue zero, it was already removed from the error being bounded. This proves (1) by summing all three regions and re-inserting the exact zero contributions. The proof only uses the existence of at most one close point; the evaluated expression never locates that point or tests membership in an ideal at \(y\).

Scalar log evaluation and log-sum-exp for the explicit terms proceed as in the [positive ramified evaluation](ring-lwe-ramified-forward-average.md). The order \(f\) is obtained by iterating squaring modulo \(2n\), since the unit-group exponent is a power of two, and \(Q\) has at most \(n\log_2 q+O(1)\) bits. The bit claim thus follows without public design or ideal enumeration. The earlier [pointwise window](ring-lwe-growing-prime-pointwise-window.md) gives an origin result when \(k=1\); the added result here is a uniform shape for the **average at all points**, including the bound on nonzero bumps, as well as arbitrary fixed \(1\le k<\ell\). It neither replaces a fixed-design density nor contributes an algorithm for the standard computational problems.

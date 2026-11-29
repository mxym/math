# Polynomial-bit evaluation of design-averaged collision energy for declared ring marginals

For a fully specified dyadic ring forward law, one can calculate a high-dimensional error aggregate without enumerating any public design or any full output. Fixed odd moduli make the relevant ideals direct sums of fixed-size blocks. Combined with a conditional collision identity, this gives a bit-polynomial formula, even if the declared output includes every coefficient and heat times are heterogeneous or extremely small.

## 1. Known forward model and two reference laws

Fix an odd integer \(q\ge3\) (not required prime). The number \(\ell\) of public rows need not be fixed; rows with no declared coordinate may be ignored. Let \(n\) be dyadic and \(R=(\mathbb Z/q)[X]/(X^n+1)\). The independent public rows \(A_i\) are uniform in \(R\). The prescribed input distribution has independent coefficient laws \(\nu_j\), given as rational probabilities on \(\mathbb Z/q\); the laws need not be the same or have full support. An arbitrary set of coefficient coordinates of the \(\ell\) ring outputs is specified in advance. Let \(\Pi\) select them, and denote their number by \(m\). The known forward law \(F_A\) is that of
\[
        \Pi(A_i S)_{i=1}^\ell/q+E\pmod 1
\]
on the selected coordinate torus, using independent scalar wrapped Gaussians of rational input heats \(t_j>0\), with density \(f_t(x)=\sum_{h\in\mathbb Z}e^{-th^2}e^{2\pi i h x}\). Both the common input law and the observation coordinates are specified independently of public or noisy data.

Let \(U_{\rm Haar}\) be Haar probability on the selected torus. The other reference \(G\) is the product of \(f_{q^2t_j}(q y_j)\), which keeps the true grid phases but takes independent uniform digits. For either \(Q\in\{G,U_{\rm Haar}\}\), set
\[
      \mathcal E_Q=\log\big(1+\mathbb E_A\chi^2(F_A\|Q)\big).
\]
All Gaussian factors are positive. We give a deterministic algorithm approximating \(\mathcal E_Q\) to additive \(\varepsilon\) in time polynomial in \(n\), the bit lengths of the given probabilities and heats, and \(\log(1/\varepsilon)\), with only \(q\) fixed and the selected coordinate indices included in the input length. There is no restriction on ratios of the heats, no typical-point assumption, and no sampling required for this aggregate.

Equivalently, \(\mathcal E_Q\) is exactly the order-two Rényi divergence of the joint law of the public design and the declared output from \(P_A\otimes Q\), by direct disintegration. It is a logarithm after averaging collision energies of known laws, not the mean of their logarithms and not an evaluation of a density on an input observation. It supplies no search or decision algorithm, does not use an unknown label, and makes no claim about deployed parameters. For example, \(\mathbb E_A\operatorname{TV}(F_A,Q)\le\frac12\sqrt{e^{\mathcal E_Q}-1}\) is a forward comparison certificate when the quantity is small, not an interpretation of large \(\chi^2\) as large TV.

## 2. The exact finite collision identity

Let \(I\) range over all ideals of \(R\), including \(0,R\). Put \(a_I=\Pr[R(S-S')=I]\) for independent copies of the specified input. Write \(L_I=\Pi(I^\ell)\le(\mathbb Z/q)^m\). For a single error coordinate let \(\theta=qE\bmod1\), \(J=\lfloor qE\rfloor\bmod q\), set \(g_t(\theta)=f_{q^2t}(\theta)\), and let \(p_t(j\mid\theta)=f_t((\theta+j)/q)/(qg_t(\theta))\). Define on \(\mathbb Z/q\) the scalar weights
\[
  d_t(k)=\int_0^1 g_t(\theta)\sum_j p_t(j\mid\theta)p_t(j+k\mid\theta)\,d\theta,
  \qquad \widetilde d_t(k)=q^{-1} f_{2t}(k/q).                    \tag{1}
\]
For \(Q=G\) respectively \(U_{\rm Haar}\), use \(w_j=d_{t_j}\) respectively \(\widetilde d_{t_j}\). Then the exact identity is
\[
       1+\mathbb E_A\chi^2(F_A\|Q)
         =\sum_I a_I\,\frac{q^m}{|L_I|}
                      \sum_{z\in L_I}\prod_{j=1}^m w_j(z_j).     \tag{2}
\]

To verify it, condition on the phase vector. The conditional digit law is that of \(\Pi(A_i S)_i+J\). Its squared mass sum is the probability of a collision of two **conditionally independent** samples of the digits with the same phase, not two independent phase draws. For a given source difference \(v\), each \(A_i v\) is independently uniform on \(I=Rv\), so the projected difference is uniform on \(L_I\). The public probability of a collision given \(v\) and the noise difference \(z\) is \(|L_I|^{-1}\mathbf 1_{\{z\in L_I\}}\). The sign of the difference is immaterial, since \(L_I\) is a subgroup. The two reference measures are disintegrated in digit/phase coordinates: Haar has uniform phases and digits, while \(G\) has the true density \(g(\theta)=\prod_jg_{t_j}(\theta_j)\) and uniform digits. Therefore the squared conditional digit mass is multiplied by \(q^m g(\theta)\) for the phase-preserving reference, and by \(q^m g(\theta)^2\) for Haar. This gives \(d_t\) in the first case. In the second, the two \(g_t\) factors cancel the two denominators. The scalar phase integral becomes \(q^{-1}\int f_t(x) f_t(x+k/q)\,dx=q^{-1}f_{2t}(k/q)\) by the heat semigroup identity. Independence across coordinates and inputs gives (2).

## 3. Why the exponentially large-looking sums factor

For fixed odd \(q\), all sufficiently large dyadic rings have a fixed dyadic base dimension \(n_0=n_0(q)\). With \(h=n/n_0\) there is a direct additive decomposition
\[
                 I=\bigoplus_{b=0}^{h-1}X^b I_0
\]
for a corresponding ideal \(I_0\) of \(R_0=(\mathbb Z/q)[X]/(X^{n_0}+1)\), with \(R_0\) embedded by substituting \(X^h\) for its generator. This is the fixed-odd [dyadic ideal decomposition](ring-lwe-grid-forward-resolvability.md), §4: odd-prime residue degrees scale by \(h\); the distinct base factors after substitution remain distinct irreducibles modulo each prime dividing \(q\); Hensel lifts give the local chain-ring factors; and all ideals are products of local powers from the base. The decomposition is exact for both the additive group and its coefficient support. Bounded smaller \(n\) can be taken as their own base cases. The number of ideals and the size of a base block depend only on fixed \(q\).

From the supplied \(\nu_j\) compute the scalar difference laws of \(S_j-S_j'\) by a finite cyclic convolution. For each \(I\), \(\Pr[S-S'\in I]\) is a product over the \(h\) blocks of enumerated fixed-size sums. The probabilities \(a_I\) follow by triangular subtraction on the constant ideal lattice because \(\Pr[S-S'\in I]=\sum_{J\subseteq I}a_J\). They are exact rationals of polynomial bit length.

The coordinate selection \(\Pi\) need not be periodic or take the same coordinates in each row. Each selected coordinate belongs to one of the residue-indexed blocks. Thus \(L_I=\bigoplus_{i,b} L_{I,i,b}\), where \(L_{I,i,b}\) is the image of \(I_0\) on the declared positions in row \(i\) of block \(b\). Compute each nonempty cell's image and size by finite enumeration; an empty cell contributes 1 to both products. The inner sum in (2) factors into the product of fixed-size sums over \(L_{I,i,b}\). This is why the row count itself does not have to be fixed. Nothing in the method requires sparse public multiplication matrices or low width of the full code, and the complete output \(\Pi=\mathrm{id}\) is allowed. The Gaussian scalar evaluation is the only remaining numerical step.

## 4. Scalar weights at all positive heats

The phase-preserving weights \(d_t\) form a probability law, with \(d_t(0)\ge1/q\). We show that values to \(P\) binary places are computable in bit time polynomial in \(P\) and the binary length of \(t>0\) for fixed \(q\). Put \(s=q^2t\).

If \(s\le1\) and \(k\ne0\), use \(p_jp_{j+k}\le\sqrt{p_jp_{j+k}}\) in (1) to get
\[
  d_t(k)\le\int f_t(x)^{1/2}f_t(x+k/q)^{1/2}\,dx
     \le \sum_{a\in\mathbb Z}e^{-\pi^2(k/q+a)^2/(4t)}
     \le C e^{-c/s}.
\]
The middle inequality follows by expanding the two wrapped densities, taking the sum of square roots over all translates, and integrating the ordinary shifted real Gaussian affinity. Here \(k/q\) has distance at least \(1/q\) from an integer. If \(s\le c_0/(P+1)\), using the point mass at zero for all \(d_t\) has error at most \(2^{-P}\) after choosing \(c_0\) sufficiently small; this follows also for \(k=0\) by summing the nonzero errors. Thus no quadrature on an exponentially shrinking neighborhood is necessary.

For the remaining range the periodic integrand of (1) is
\[
        h_k(z)=\frac{\sum_j f_t((z+j)/q) f_t((z+j+k)/q)}
                                      {q^2 f_s(z)}.
\]
For \(0<s\le1\) it is analytic on \(|\Im z|\le s/100\) and bounded there by \(C s^{-1/2}\). To see this, write \(z=x+iv\), \(|x|\le1/2\) modulo the period, and use Poisson's Gaussian formula for \(f_s\). After removing the common positive factor, all summands with shift index \(a=0,\pm1\) have phase of magnitude at most \(2\pi^2(3/2)/100<\pi/3\). All other absolute weights are at most
\(\sum_{|a|\ge2}e^{-\pi^2(a^2-|a|)/s}\) times the nearest weight, less than \(1/100\) for \(s\le1\). Consequently \(|f_s(z)|\ge c_1 f_s(x)\). For each numerator factor the Gaussian triangle inequality bounds its absolute value by \(e^{\pi^2v^2/s}f_t((x+j)/q)\) (or the shifted version). It follows that \(|h_k(z)|\le C f_s(x)\le C s^{-1/2}\), since the real conditional collision sum is at most one. For \(s\ge1\), the Fourier series gives a fixed strip and a constant bound (depending only on \(q\)): on, for example, \(|\Im z|\le1/100\) the nonconstant series of \(f_s\) has absolute sum less than one, and \(t=s/q^2\ge1/q^2\) controls both numerators. All functions \(h_k\) are 1-periodic since shifting by one permutes the digit sum.

For a periodic analytic function bounded by \(M\) on a strip of halfwidth \(\rho\), contour shifting bounds its \(j\)-th Fourier coefficient by \(M e^{-2\pi\rho|j|}\); the equally-spaced quadrature error is at most the sum of coefficients at nonzero multiples of the mesh size. Here, off the tiny-\(s\) branch, \(\rho=\Omega_q(1/(P+1))\) and \(M=O_q(\sqrt{P+1})\). A quadratic polynomial number of mesh points therefore suffices. Each real summand can be evaluated by the Poisson formula at narrow heat, or the Fourier series at broad heat, with polynomially many bits and operations. Indeed in the quadrature branch \(t^{-1}=O_q(P+1)\) for \(s\le1\), so even a small real denominator has logarithmic size \(O_q(P+1)\); nearest-lift normalization or extra \(O_q(P+1)\) bits suffice. At broad heat the series has a uniform convergence rate and positive denominator. This proves the promised scalar precision.

For Haar weights \(\widetilde d_t\) we use the factor \(\widetilde d_t(0)>0\) and the ratios \(\widetilde d_t(k)/\widetilde d_t(0)\in[0,1]\); the upper bound follows from the positive Fourier coefficients of \(f_{2t}\). As \(t\downarrow0\), evaluate the log of the zero factor by its leading real Gaussian term times a bounded positive period sum. The desired ratio is the real wrapped numerator divided by the zero Gaussian series after canceling the common scale, so can be computed to absolute \(2^{-P}\) by truncating exponentially small terms. A nearest-lift factoring or simply exponent comparison permits this also when \(1/t\) is exponentially large, because any positive exponent larger than \(O(P)\) can be certified and dropped. At \(t\ge1\), use Fourier series at positive real arguments. The log of the scale has polynomial integer-part bit length even for binary-encoded tiny \(t\). Thus both the normalized weights and the log scale take polynomial bit work in the stated precision and input length.

## 5. Output precision and comparisons

For phase-preserving energy, all scalar weights are in \([0,1]\), each fixed-block evaluation involves a constant finite sum, and each retained total subgroup mass is at most one. An absolute precision \(2^{-P}\) with \(P=m\log_2 q+O(\log(n+1)+\log(1/\varepsilon))\), with constants depending on fixed block size, bounds the total propagated absolute error in (2) by \(O(\varepsilon)\): products telescope, class coefficients sum to one, and the largest multiplier is \(q^m\). If desired, clip and renormalize each rounded scalar vector to a probability vector, increasing the absolute scalar error by only a fixed factor. The actual quantity in (2) is at least one, so its log is stably determined. For the Haar expression, take out the scalar factors \(\widetilde d_{t_j}(0)\). Every normalized block sum contains its all-zero term of weight one and is bounded above by a constant. Compute their logs with polynomial requested precision and use log-sum-exp over \(I\) with \(a_I>0\), retaining the exact rational \(a_I\)'s. Log-sum-exp is 1-Lipschitz in the input logs under the sup norm. The total log scale is just a sum of the scalar logs. Using precision small enough in those \(O(n)\) terms gives additive at most \(\varepsilon\). Expanding real denominators of the enormous Gaussian mass is never required. This completes the bit-complexity claim.

The collision step uses the same conditional public-row mechanism as the [finite-module information spectrum](module-information-spectrum.md) and the fixed-odd dyadic forward theorem, but no clipping, asymptotic entropy threshold, or assumption of a uniform source is needed here. [Pathegama–Barg](https://arxiv.org/abs/2308.11009) relate smoothing of binary codes and Rényi norms; the present increment is the exact fixed-base factorization of the **public-design average** for the declared q-ary coordinate set, heterogeneous priors/heats, and actual phase-preserving or Haar continuous references, along with the bit complexity down to exponentially small heat. This does not evaluate any unknown-conditioned likelihood, replace design-average guarantees by worst-case-design guarantees, or draw a computational inference about standard Ring-LWE.

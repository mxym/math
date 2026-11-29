# Exact broad-noise comparison from the circle to a finite Gaussian residue

The reverse of the [finite-residue to circular comparison](https://github.com/mxym/math/blob/305600385e98e992fc0a9e2518f24342e8b342ee/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-discrete-circle-heat-frontier.md) has its own threshold. Its exact limiting condition is a circular moment problem with a uniform folded marginal. A nearest-cell calculation controls the first harmonic, but not the joint constraints. We show that the optimal extra heat time is of order \(1/q\), strictly larger in scale than the first-harmonic bound of order \(1/q^2\).

The two finite-state location experiments and all error distributions are supplied. This is a statement about exact statistical comparison, not an inference task, a cryptographic construction, or an efficient implementation for a growing grid.

## 1. Model and result

Use an odd integer \(q=2M+1\ge3\), and the angle circle \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\). For each state \(h\in\mathbb Z/q\), the source is a circular heat law \(\Theta_t(x-2\pi h/q)\,dx/(2\pi)\), where
\(\Theta_t(x)=\sum_{k\in\mathbb Z}e^{-tk^2}e^{\mathrm{i}kx}\).
The target is \(h+E\bmod q\), with integer \(E\) having mass proportional to \(e^{-\pi z^2/\sigma^2}\). Set \(t_0=\pi\sigma^2/q^2\) and let \(A_q(t)\) be the infimum of \(t_0-t\) over all \(\sigma>0\) for which one Borel Markov kernel makes the comparison exact for every state. An infimum is used because no monotonicity of the finite-\(t\) feasible Gaussian residue widths is assumed.

For \(a\ge0\), consider even probability measures \(P\) on \(\mathbb T\) whose image on \(\mathbb R/(2\pi/q)\mathbb Z\) is Haar. Equivalently \(\widehat P(k)=0\) at every nonzero multiple of \(q\). In addition require
\[
                       \widehat P(r)=e^{-a r^2}
                          \quad(1\le |r|\le M).                    \tag{1}
\]
Let \(a_q\) be the least \(a\ge0\) permitting these conditions. Then at each fixed odd \(q\),
\[
                          A_q(t)\longrightarrow a_q
                                  \quad(t\to\infty).              \tag{2}
\]
For any fixed \(a>a_q\), exact comparison at \(t_0=t+a\) holds at every sufficiently large \(t\). No claim is made about attainment at \(t_0=t+a_q\) at finite \(t\).

The moment threshold satisfies
\[
                \frac{1}{128q}\ \le\ a_q\ \le\ \Delta_q,
                                                                    \tag{3}
\]
where \(\Delta_q\) is the first positivity time of the finite heat polynomial in the reverse comparison. In particular \(a_q=\Theta(1/q)\) as \(q\to\infty\), in the order of limits just stated. At \(q=3\) it is exactly
\[
                  a_3=-\log\!\left(\frac{3\sqrt3}{2\pi}\right).
\]
For every \(q\ge5\), \(a_q>-\log(\sin(\pi/q)/(\pi/q))\), the first-harmonic bound. The assertions extend to products over any finite number of independent state coordinates with identical scalar families: the scalar threshold is unchanged even allowing joint kernels. Existence follows coordinatewise; necessity follows by fixing the other states, averaging their independent source coordinates and observing a single corresponding target coordinate.

## 2. Group symmetry and the limiting moment problem

Both families have discrete translation and reflection symmetries. Average any exact kernel over the corresponding shifts of the observation and residue, and then over reflection. This preserves exactness and gives an equivariant kernel of the form
\[
                  K(x,z)=\frac1q\,p(x-2\pi z/q),
\]
where \(p\ge0\) is an even Haar density and its discrete shift average is one. For example the density is \(p(x)=qK(x,0)\), and equivariance gives the other columns of \(K\). Conversely any such density defines a kernel. The averaged-shift condition is precisely the folded Haar marginal. Even for a general probability measure with that folded marginal, averaging its \(q\) translates gives Haar, so it is absolutely continuous with density at most \(q\); the measure formulation loses no kernels.

Fourier inversion for the output residue gives the exact equations, for centered residues \(r\),
\[
       \sum_{k\equiv r\bmod q} e^{-tk^2}\widehat p(k)
                    =\widehat\mu_{\sigma}(r),                     \tag{4}
\]
where \(\mu_\sigma\) is the target noise residue. The sign of the second Fourier argument can be removed because \(p\) is even. At \(r=0\) (4) is automatic by the folded condition. For \(r\ne0\), scalar Poisson summation gives
\[
       \widehat\mu_{\sigma}(r)
           =\frac{\sum_{j\in\mathbb Z}e^{-t_0(r+jq)^2}}
                        {\sum_{j\in\mathbb Z}e^{-\pi\sigma^2j^2}}.
\]
For fixed odd \(q\) and \(\sigma\to\infty\), \(\widehat\mu_{\sigma}(r)=e^{-t_0r^2}(1+o(1))\) at every centered \(r\). The scalar alias estimates and positive denominator are the same as in the reverse comparison, but here positivity is a free moment completion, not inversion of the finite input matrix.

As \(t\to\infty\), (4) at \(r=1\) implies \(\widehat\mu_\sigma(1)=O(e^{-t})\), hence \(\sigma\to\infty\). Indeed on every bounded range of positive \(\sigma\) the coefficient is bounded below by a positive constant by the positive Poisson formula and the limit one at \(\sigma\downarrow0\). The same equation then implies \(t_0-t\ge-o(1)\). Along any feasible sequence with \(t_0-t\to a<\infty\), extract a weak limit of the measures \(p(x)\,dx/(2\pi)\). The folded Haar marginal and evenness pass to the limit. Dividing (4) by \(e^{-tr^2}\), all noncentered aliases vanish because their degree gap is at least \(q\), and (1) follows. This proves the necessary lower limit in (2).

The set of \(a\) satisfying (1) is closed by compactness, upward closed by heat convolution, and nonempty: the nonnegative finite heat polynomial at time \(\Delta_q\) itself is feasible and has the folded marginal. For any \(a>a_q\), convolve a feasible measure at \(a_q\) with heat \(a-a_q\). The resulting \(p\) is smooth, stays bounded below by a positive constant, and meets (1) at \(a\). Take \(t_0=t+a\). To make (4) exact at finite \(t\), change each centered nonzero coefficient of \(p\) by the discrepancy in (4) divided by \(e^{-tr^2}\), keeping every other alias the same. These finitely many real corrections tend to zero by (1) and the gap on the noncentered aliases. They give an even trigonometric perturbation which leaves the folded marginal unchanged, and the uniform positive margin makes the corrected density nonnegative for sufficiently large \(t\). This proves the sufficient direction of (2).

This argument uses the finite grid and a freely randomized state-independent comparison, in the sense of [Blackwell](https://doi.org/10.1214/aoms/1177729032). It is different from [equal-bin statistical deficiency](https://github.com/mxym/math/blob/52af1030b52457157976bca072f1c9901b5b4d10/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-quantized-experiment-deficiency.md), which fixes a quantizer and then lets the reconstruction vary, and from [exact discretization on an infinite location lattice](https://github.com/mxym/math/blob/52af1030b52457157976bca072f1c9901b5b4d10/research/euclidean-tensor-geometry/theoretical-cryptography/exact-gaussian-four-thirds-obstruction.md).

## 3. Simultaneous moments force order \(1/q\)

Suppose (1) holds with \(a\le1/(128q)\), and let \(Q\) be the circular heat measure with parameter \(a\) (a point mass at zero if \(a=0\)). Their Fourier coefficients agree through degree \(M\). With \(U=e^{\mathrm{i}x}-1\), in particular
\(\mathbb E_P |U|^{2M}=\mathbb E_Q |U|^{2M}\), because \(|U|^{2M}\) is a Laurent polynomial of degree at most \(M\). Represent \(Q\) by a real Gaussian of variance \(2a\) reduced modulo \(2\pi\). The inequality \(|e^{\mathrm{i}x}-1|\le |x|\) and the even Gaussian moments give
\[
       \left(\mathbb E_P |U|^{2M}\right)^{1/(2M)}
       =\left(\mathbb E_Q |U|^{2M}\right)^{1/(2M)}
       \le\sqrt{4aM}\le 1/8.
\]
The Gaussian bound follows from \(\mathbb E X^{2M}=(2a)^M(2M-1)!!\le(4aM)^M\). For either law the moments \(\mathbb E|U|^j\) with \(M+1\le j\le2M\) are at most \((1/8)^{M+1}\) by Hölder, and at \(j=q=2M+1\) they are at most \(2(1/8)^{M+1}\) since \(|U|\le2\).

Expand \(e^{\mathrm{i}qx}=(1+U)^q\), and retain the terms up to \(U^M\), whose expectations under both laws agree. The expected absolute remainder under either law is at most \(2^{q+1}(1/8)^{M+1}\). The folded condition forces \(\widehat P(q)=0\), whereas \(\widehat Q(q)=e^{-a q^2}\). Thus
\[
 e^{-a q^2}\le 2^{q+2}(1/8)^{M+1}=2^{1/2-q/2}.
\]
This is impossible for \(q\ge3\) and \(a\le1/(128q)\). It proves the lower bound in (3). The upper bound is the finite heat polynomial construction of §2; the reverse comparison gives \(\Delta_q\sim\pi/q\). This lower estimate uses many matched harmonics and a single forbidden alias; it is not a test based only on the first Fourier moment.

## 4. The first harmonic and the ternary threshold

Conditional on the folded angle, the representative that maximizes the real part of \(e^{\mathrm{i}x}\) is uniquely the one in \([-\pi/q,\pi/q]\), except at a set of folded Haar measure zero. Therefore any admissible measure has
\(\operatorname{Re}\widehat P(1)\le m_1:=\sin(\pi/q)/(\pi/q)\).
Equality forces the uniform law on that central arc. This has \(m_1\) as its first moment, folded Haar marginal, and is even, so for \(q=3\), with no other centered moments, it gives \(a_3=-\log m_1\).

For \(q\ge5\) there is also the second centered moment. At \(a=-\log m_1\) it would have to equal \(m_1^4\), whereas the central-arc measure has \(m_2=m_1\cos(\pi/q)\). These are unequal: \((\sin x/x)^3>\cos x\) for \(0<x<\pi/2\). One proof differentiates \(3\log(\sin x/x)-\log\cos x\); its sign is that of \(x(1+2\cos^2x)-3\sin x\cos x\), whose derivative is \(4\sin x(\sin x-x\cos x)>0\). Thus equality at the single-harmonic bound is impossible, and compactness gives strict inequality for \(a_q\). The exact large-\(q\) leading constant of \(a_q\) is not asserted; in particular no reverse comparison constant was silently substituted for it.

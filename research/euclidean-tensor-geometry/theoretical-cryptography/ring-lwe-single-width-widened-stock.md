# Lifting a single shifted Gaussian sampler to the whole widened stock

The classical Ring-LWE reduction uses a spherical Gaussian sampling radius and a family of larger ellipsoidal radii. A known sampler for just the **single spherical width, at prescribed centers**, suffices to generate the entire larger family. In particular there is no need to reverify a geometric sampling certificate on each ellipse or to evaluate its high-dimensional Gaussian normalizing mass. A sample-only positive acceptance coin provides the missing correction to ordinary continuous widening.

## 1. Result

Let \(L\subset\mathbb R^n\) be a full lattice supplied by a rational basis. Write \(D_{L,r,z}\) for mass on \(x\in L\) proportional to \(e^{-\pi\|x-z\|^2/r^2}\), with a known center \(z\). Let \(r^2>0\) be rational and suppose
\[
                                r\ge 2\eta_{1/8}(L),               \tag{1}
\]
where \(\eta_\epsilon(L)\) has the conventional dual-mass definition
\(\sum_{w\in L^*\setminus\{0\}}e^{-\pi r^2\|w\|^2}\le\epsilon\)
at \(r=\eta_\epsilon(L)\). No algorithm to calculate \(\eta_\epsilon\) is assumed; (1) is a premise that is automatic at the relevant given radius below.

Assume a classical subroutine, on a prescribed rational \(z\) and accuracy \(H\), supplies an independent sample within TV \(2^{-H}\) of \(D_{L,r,z}\), in bounded time polynomial in \(H\) and the binary input length including that of \(z\). No value or approximation of
\[
                              Z(z)=\sum_{x\in L}e^{-\pi\|x-z\|^2/r^2}
\]
is supplied by this subroutine.

**Theorem.** Given a prescribed rational center \(c\) and a matrix \(T\), put \(S=r^2I+TT^{\mathsf T}\). The Gaussian on \(L\) with masses proportional to
\[
                        e^{-\pi(x-c)^{\mathsf T}S^{-1}(x-c)}      \tag{2}
\]
can be sampled within TV \(2^{-P}\) in bounded classical bit time polynomial in the input and \(P\), using only calls to the one-width subroutine. There is no numerical size restriction on the widening \(T\) or its condition number. It suffices for \(T\) to be given by a polynomial-bit approximation procedure with a supplied binary magnitude bound. The call count is \(O(n^2(P+1)^2+n(P+\log(n+1)))\), with call precision \(P+O(\log(n+P+2))\) and rational centers of polynomial bit length. Only centers of norm \(O(nr)\) in the ambient Euclidean norm are ever needed, including when (2) is requested at a much more distant known center.

For the last assertion, the sampler returns the appropriate stipulated lattice translate after reduction to a bounded domain. The task is to generate forward randomness for already specified lattice laws. There is no observation to interpret, unknown center, secret, deployment parameter, or algorithm for Ring-LWE search or decision.

## 2. Three uniform facts from smoothing

Let \(C_r=r^n/\det L\) and \(\epsilon=1/8\). Equation (1) implies, in particular, \(r\ge\eta_\epsilon(L)\). By Poisson summation,
\[
           (1-\epsilon)C_r\le Z(z)\le(1+\epsilon)C_r,\qquad
                                 Z(z)\le Z(0)                    \tag{3}
\]
for every real \(z\); the coefficients of the shifted dual series are nonnegative before multiplication by the phases. The second bound in (3) does not need smoothing.

For any unit direction \(v\), \(X\sim D_{L,r,z}\), completion of the square gives
\[
 \mathbb E e^{t\langle X-z,v\rangle}
    =e^{t^2r^2/(4\pi)}
            \frac{Z(z+r^2tv/(2\pi))}{Z(z)}.                       \tag{4}
\]
At \(t=\pm1/r\), the right side is at most
\((9/7)e^{1/(4\pi)}<2\). Since \(u^2\le e^u+e^{-u}\), equation (4) gives
\(\mathbb E\langle X-z,v\rangle^2\le4r^2\) uniformly over \(z,v\). Exponential tilting by the same direction at **any real** \(t\) simply changes the center of the discrete Gaussian. Consequently the second derivative of the log moment-generating function in (4) is a variance at another center, bounded by \(4r^2\) uniformly at all \(t\). Integrating that second derivative proves a centered sub-Gaussian proxy \(4r^2\):
\[
 \log\mathbb E e^{t(\langle X-z,v\rangle-\mathbb E\langle X-z,v\rangle)}
                                     \le 2r^2t^2 .               \tag{5}
\]
This step is important; multiplying a \((1+O(\epsilon))\) bound for the ratio in (4) separately at each step below would lose control as the number of steps increases.

The same raw second-moment bound gives uniform Lipschitz estimates for the two relevant shift laws. From
\[
 \partial_v\log Z(z)= (2\pi/r^2)\mathbb E\langle X-z,v\rangle,\qquad
 \partial_v\log D_{L,r,z}(x)= (2\pi/r^2)
               [\,\langle x-z,v\rangle-\mathbb E\langle X-z,v\rangle\,],
\]
use Cauchy–Schwarz, integrate along a line, and use \(Z(z)/Z(0)\le1\):
\[
   \left|\frac{Z(z)}{Z(0)}-\frac{Z(z')}{Z(0)}\right|
       +\operatorname{TV}(D_{L,r,z},D_{L,r,z'})
                          \le C\|z-z'\|/r .                      \tag{6}
\]
All these bounds use one fixed constant smoothing error, not a width that grows with the requested sampling precision.

## 3. Finding short periods without a short-basis premise

The ratio \(Z(z)/Z(0)\) is unchanged by translating \(z\) by any vector of \(L\); the sampled vector translates by the same amount. We use that periodicity but do not require a nearby lattice point of any prescribed quality.

At \(z=0\), (4) and \(Z(z')\le Z(0)\) show that each projection of \(X\) has the usual centered Gaussian tail bound \(e^{-\pi t^2/r^2}\) in either direction at level \(t\). A \(1/2\)-net of the unit sphere of size \(5^n\) (the elementary volume net bound) therefore gives
\[
                    \Pr(\|X\|>A r\sqrt n)\le 1/64
\]
for example \(A=4\), since the union bound is \(5^n\exp(-\pi A^2 n/4)\). This is a probability argument; the net is never constructed.

Moreover \(\eta_\epsilon(2L)=2\eta_\epsilon(L)\). Equation (1) and Poisson comparison of the \(2L\)-coset masses show that \(X\bmod 2L\) is within \(\epsilon/(1-\epsilon)=1/7\) in TV of the uniform \(\mathbb F_2^n\) value. Indeed each coset mass is between \((1\pm\epsilon)r^n/\det(2L)\), and its probability divides by \(Z(0)\), which obeys (3). If the current collected residues span a proper subspace, the probability of a new independent residue that is also short is at least \(1/2-1/7-1/64\). Use \(O(P+\log(n+1))\) trials for each of \(n\) increases in rank; the probability of failure is at most \(2^{-P-10}\) after increasing the universal trial constant. Both the shortness and the modulo-two span are tested with exact rational/integer arithmetic in the supplied lattice coordinates. An off-lattice output from an approximate sampler, if any, is discarded as a failed trial.

The resulting periods \(b_1,\ldots,b_n\in L\) have \(\|b_i\|\le A r\sqrt n\) and are rational-linearly independent: their integral coordinate determinant in the original lattice basis is odd. They may generate a proper, very high index sublattice; that causes no problem. Compute their rational Gram–Schmidt vectors \(b_i^*\). To reduce a rational \(z\), process \(i=n,\ldots,1\), subtracting the nearest integer multiple of \(b_i\) to put its currently projected \(b_i^*\) coefficient in \([-1/2,1/2]\). Later subtractions leave the already treated orthogonal directions unchanged. This yields a known decomposition \(z=a+u\), \(a\in L\), with
\[
                        \|u\|^2\le
              \tfrac14\sum_i\|b_i^*\|^2\le C_0 n^2 r^2 .          \tag{7}
\]
No minimization of \(\|u\|\) is performed. All operations, including the potentially large period multipliers, use polynomial bit lengths in the input sizes by rational elimination. If the caller already supplies any independent periods obeying (7), the argument below needs only \(r\ge\eta_{1/8}(L)\), not (1).

## 4. A bounded coin from an unbounded unbiased weight

For a reduced center \(u\) in (7), choose an integer \(m\) and let \(z_j=ju/m\), \(\Delta=u/m\). Use independent \(X_j\sim D_{L,r,z_j}\), \(0\le j<m\), and form the mathematical positive weight
\[
 \begin{split}
   W&=\prod_{j=0}^{m-1}
          \frac{e^{-\pi\|X_j-z_{j+1}\|^2/r^2}}
               {e^{-\pi\|X_j-z_j\|^2/r^2}},\\
   \log W&=\frac{2\pi}{r^2}
                 \sum_{j=0}^{m-1}\langle X_j-z_j,\Delta\rangle
                           -\frac{\pi m}{r^2}\|\Delta\|^2 .
 \end{split}                                                       \tag{8}
\]
The product of expectations telescopes exactly:
\[
                             \mathbb E W = Z(u)/Z(0)\le1.        \tag{9}
\]
This is the independent-intermediate-draw case of [Neal's annealed importance sampling](https://arxiv.org/abs/physics/9803008). We do **not** estimate the ratio from many replicas, and do not use a plug-in estimate.

The centered log weight in (8) has, by independence and (5), sub-Gaussian proxy
\[
                             \nu^2=
                          \frac{16\pi^2\|u\|^2}{m r^2}.
\]
Also \(\mathbb E\log W\le\log\mathbb E W\le0\) by Jensen. Therefore for \(x\ge0\), \(\Pr(W>e^x)\le e^{-x^2/(2\nu^2)}\); when \(u=0\) the weight is identically one. For \(\nu^2\le(\log2)/4\) this gives
\[
 \begin{split}
 \mathbb E(W-2)_+
   &\le \int_{\log2}^{\infty} \exp(x-x^2/(2\nu^2))\,dx\\
   &\le \frac{2\nu^2}{\log2}
                    \exp[-(\log2)^2/(4\nu^2)] .
 \end{split}                                                       \tag{10}
\]
For accuracy \(2^{-H}\), set \(m=\lceil C(1+\|u\|^2/r^2)(H+1)\rceil\) with \(C=2^{16}\), which gives \(\nu^2\le 1/[128(H+1)]\) using \(\pi<22/7\). Toss a coin with probability \(\min(W,2)/2\) using a fresh uniform and the computed log weight. Its unconditional success probability differs from the exact target
\[
                                  p_z=Z(z)/(2Z(0))               \tag{11}
\]
by at most \(2^{-H}\), because (9) is exact before clipping and (10) pays only the rare upper tail. Raw weights may exceed one and cannot themselves be used as acceptance probabilities. The clipped quantity in this construction is always in \([0,1]\), is a positive algorithmic coin, and never requires computation of an exponentially large \(W\). The error does not arise from estimating a mass to \(H\) bits with \(1/\mathrm{error}\) samples.

This proof used perfectly distributed intermediate draws only to identify the ideal success probability. Replacing each by a given independent sampler with error \(2^{-H'}/m\) changes the expectation of the **bounded** clipped output by at most \(2^{-H'}\), even on draws for which the raw unclipped weight might be huge. Bitwise evaluation computes (8) on log scale as \(\pi\) times a known rational, and the clipped Bernoulli uses enough guard bits for \(2^{-H'}\) absolute error. All visited centers lie on the prescribed segment \(0\to u\) and are rational with polynomial bit length; (7) gives \(m=O(n^2(H+1))\). No output depending on an unknown quantified value is used.

## 5. Exact limiting mixture, finite trials, and stock interface

Given \(T\), propose an ordinary real \(Y=TG/\sqrt{2\pi}\) using a standard Gaussian \(G\) of the declared factor dimension. At center \(z=c+Y\), accept with the **ideal** probability (11); conditional on acceptance, output an independent \(D_{L,r,z}\) sample. Equivalently reduce \(z=a+u\) as in §3 and translate a \(D_{L,r,u}\) draw by \(a\). The per-trial output subprobability at \(x\) is exactly
\[
       \mathbb E_Y
          \left[\frac{Z(c+Y)}{2Z(0)}
                    \frac{e^{-\pi\|x-c-Y\|^2/r^2}}{Z(c+Y)}\right]
                  =\frac{1}{2Z(0)}
                    \mathbb E_Y e^{-\pi\|x-c-Y\|^2/r^2}.
                                                                    \tag{12}
\]
Gaussian convolution gives a constant independent of \(x\) times (2), even if \(T\) is singular. This is the usual positive widening identity. The computational difference is that (11) was realized by samples, not by any mass evaluation.

By (3) the ideal success probability is at least \((1-\epsilon)/(2(1+\epsilon))=7/18\) uniformly, so \(O(P+1)\) independent trials leave failure at most \(2^{-P-10}\). In each trial use the clipped sample coin of §4 with \(H=P+O(\log(P+2))\), and the same or smaller precision budget for its sample, the dyadic auxiliary, and the accepted conditional sample. The mass and the conditional lattice law in the augmented accept-or-reject outcome are both Lipschitz under perturbing \(c+Y\) by (6). This gives a uniform TV bound \(C\|Y-\widetilde Y\|/r\) for that single ideal augmented outcome. Thus an approximated continuous proposal is legitimate: couple each standard Gaussian with a rational quantile draw on a dyadic grid, cutting off at an exponentially small Gaussian tail and using scalar CDF inversion to the requisite absolute accuracy. Guard bits for multiplying by \(T\) are polynomially many from its supplied norm bound and the binary length of \(r^2\). There is no need for continuity of the chosen bounded representative across fundamental-domain faces: the exact ideal law in (12) is translation-covariant, and the clipped subroutine's error is uniform over every representative satisfying (7).

A finite cap on the trials, the failure of the short-period preprocessing, and the one-trial comparison errors sum to less than \(2^{-P}\) by assigning a fixed margin to the precision. Baseline oracle errors pay only their polynomial number of calls; use \(H'=P+O(\log(n+P+2))\) with the call count in the theorem. If a bound on the binary magnitude of \(T\) is \(2^b\), the dyadic proposal uses a number of bits polynomial in \(b,n,P\) and the explicit factor length; no numerical dependence on \(2^b\) is needed. Conditional on any successful short-period preprocessing, the same exact target law (2) is obtained in the limiting identity, so using random periods has not biased the target.

**PRSD instantiation.** [Peikert–Regev–Stephens-Davidowitz, Definition 6.4 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf) use a radius \(r\ge\sqrt2\,q\,\eta(I)\) on a supplied ideal \(I\) and give sample stock at that radius and at one-place enlargements. At the original smoothing precision \(\epsilon\le1/8\), \(q\ge2\) makes this baseline stronger than (1). Every stipulated widened width-square matrix in that family is \(r^2I+TT^{\mathsf T}\). Thus a center-uniform spherical sampler at that same \(r\) is enough for the entire family. For example, the [fixed spectral theta sampling certificate](https://github.com/mxym/math/blob/be42f110a4f181edd50c30292df321b9bd17e9b4/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-spectral-theta-stock-sampling.md) can be certified once at the spherical radius in a supplied dyadic ideal basis with its rational coefficient metric. There is no assumption that the certificate survives the ellipses. Their known archimedean factors are handled by the bit approximation above. A supplied list of stock laws receives independent samples by using fresh randomness, and joint TV at most \(2^{-P}\) by assigning \(P+\lceil\log_2 M\rceil+O(1)\) bits for \(M\) samples.

This replaces the **multiple-shape Gaussian stock input** on instances where the one-width **shifted** sampler is available. It does not derive shifted sampling from samples only at a centered law, find a baseline sampler for general ideals, lower the radius in the reduction, remove the decision oracle, or replace the outer quantum step.

## 6. Source and replay boundaries

The smoothing and ordinary Gaussian identities are standard; compare [Micciancio–Regev, Lemmas 4.1–4.2](https://cims.nyu.edu/~regev/papers/average.pdf), and the [PRSD DGS and smoothing definitions](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf). The earlier [full prime-power mass and sampling note, §5](https://github.com/mxym/math/blob/be42f110a4f181edd50c30292df321b9bd17e9b4/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-prime-power-full-gaussian-mass.md) uses a mass oracle in the same positive Gaussian mixture, and the [logarithmic-rank subfield stock note, §3](https://github.com/mxym/math/blob/91b1bda8460cd414e3f5f6bb3b7163e3e8d32f31/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-subfield-sublattice-gaussian-stock.md) gets a block-specific correction coin from its raw proposal. Neither is a black-box lifting from normalized one-width shifted draws. The new step is using the standard shifted Gaussian identities uniformly over all tilts to control the clipped AIS coin by (10), and combining this with short periods extracted from the same sampler. A second-moment bound on this scale under (1) is also contained in the cited Lemma 4.2; we do not claim that bound itself as new. No novelty for the importance-weight identity or the continuum mixture itself is claimed.

The standard-library checker verifies exact weights and exponent telescoping on bounded synthetic sets, rational period rounding on small given lattices, and the conservative clipping/precision inequalities. It does not implement a Gaussian sampler, any protocol, or test any deployed parameters.

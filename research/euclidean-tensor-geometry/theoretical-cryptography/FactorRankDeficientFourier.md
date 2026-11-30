# Rank-deficient Fourier coordinates with certified physical mass

**Result.** Extend verified coordinate changes for a normalized two-state overlap to conditional quadratic Fourier spectra with rank defects. Exact Boolean tests certify each retained amplitude, including its sign and dyadic probability scale. Equal defects may be large, and when there are many shared variable rank switches their changing multiplicities can be matched by unused uniform parameter bits. A deterministic low-degree average then works with physical, not path-amplified, weights. This is a restricted readout method, not a uniform simulator for all BQP circuits.

## 1. A verifiable conditional Fourier amplitude

Take two normalized Boolean phase states on \(n\) qubits as in [FactorVerifiedFourierCoordinates.md](FactorVerifiedFourierCoordinates.md). In the first, Fourier-transform a prescribed block \(X\) of size \(a\); in the second Fourier-transform a disjoint block \(Y\) of size \(b\). (The ordinary choice of disjoint blocks gives the physical overlap \(\Phi=\langle f|H_{X\cup Y}|g\rangle\).) Write the resulting normalized states as \(\alpha,\gamma\). Suppose fixing the outside coordinates makes the first input phase quadratic in \(X\) and the second quadratic in \(Y\). This permits many globally cubic terms. Unlike a full-rank flat case, the conditional polars need not be invertible on any sector.

For a proposed coordinate \(\xi\) and its output word \(x\) in the first transformed block, put \(Q(u)=f(u,\xi_{\rm outside})\), \(\widetilde Q(u)=Q(u)+Q(0)+x^{\mathsf T}u\), and let \(B_Q\) be the binary alternating polar. A certificate for \(\kappa=a-2r\) consists of an invertible basis matrix \(C\) with columns \(a_1,b_1,\ldots,a_r,b_r,w_1,\ldots,w_\kappa\), and the check
\[
 C^{\mathsf T}B_Q C = J_2^{\oplus r}\oplus 0_\kappa,\qquad
 J_2=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
\]
One can verify the invertibility of \(C\) by multiplying by an explicit inverse witness; no bounded-degree determinant test is assumed. All entries of \(B_Q\) are evaluations or linear combinations of the given phase polynomials. Check \(\widetilde Q(w_j)=0\) for every radical vector. If this fails the amplitude is zero; otherwise its sign is
\[
 (-1)^{Q(0)+\sum_i\widetilde Q(a_i)\widetilde Q(b_i)}
\]
and its squared magnitude is \(2^{-n+\kappa}\). This follows by summing each radical coordinate and each \(2\)-variable quadratic pair: the pair contributes \(2(-1)^{\widetilde Q(a_i)\widetilde Q(b_i)}\), and each surviving radical coordinate contributes \(2\). The normalization is \(2^{-n/2-a/2}\) in the actual Fourier amplitude. An identical formula holds for \(\gamma\). For supplied low-degree basis and inverse witnesses on proposed coordinates, all these tests and signs have bounded Boolean degree, including the sum over all pairs.

## 2. Defect strata with different probability scales

For a fixed pair of declared defects \((\kappa_\alpha,\kappa_\gamma)\), put \(k=\min(\kappa_\alpha,\kappa_\gamma)\). Try a low-degree coordinate candidate \(\xi=T(\eta)\) with \(\eta\) uniform on \(n-k\) bits, conditional basis certificates as above, and a left inverse \(D(\xi)\) satisfying \(D(T(\eta))=\eta\) on accepted words. The decoder here uses the actual coordinate, not an arbitrary choice of basis certificate, which need not be unique. The validity tests certify both nonzero amplitudes at the declared ranks. Distinct accepted words have distinct images. One can also use several candidates with a common decoder and deduplicate valid coincident images for the same \(\eta\), as in the preceding coordinate result.

Let \(\nu\) be the accepted parameter average, and \(\zeta\) the same average with the product of the two verified signs. The contribution of the image, measured in the **actual** two normalized states, is
\[
 \begin{split}
 m_\alpha&=2^{\kappa_\alpha-k}\nu,\qquad
 m_\gamma=2^{\kappa_\gamma-k}\nu,\\
 c&=2^{(\kappa_\alpha+\kappa_\gamma)/2-k}\zeta.
 \end{split}
\]
These factors depend only on the difference of the two defects, not on their possibly large common part. Indeed each candidate image contributes exactly \(2^{-n+\kappa_\alpha}\) to the first mass, \(2^{-n+\kappa_\gamma}\) to the second, and their geometric mean times its sign to the overlap. The \(n-k\) parameter bits are the measure correction, not a claim that the original word has been sampled uniformly over all physical coordinates.

Validated images for different defect pairs are disjoint because the actual ranks at a coordinate are intrinsic. Summing masses and signed contribution across the tried strata gives \(M_\alpha,M_\gamma,C_0\). The unitary states have norm one, so the unexamined contribution satisfies the exact inequality
\[
 |\Phi-C_0|\le\sqrt{(1-M_\alpha)(1-M_\gamma)} .
\]
This is generally different from the missing unweighted *number* of output words. It can be zero even though one side of the certificate covers only a small fraction of the other state's probability: coverage of either one is enough.

There is also a uniform bound on very unequal defects, with no enumeration of possible rank strata. Where both amplitudes are nonzero and \(|\kappa_\alpha-\kappa_\gamma|\ge d\), their squared magnitude ratio is at least \(R=2^d\) or at most \(1/R\). For nonnegative \(p,q\) with that ratio,
\[
 \sqrt{pq}\le \frac{\sqrt R}{1+R}(p+q).
\]
Hence the combined absolute overlap on all those coordinates is at most \(2\sqrt R/(1+R)\) by normalization, and coordinates with a zero amplitude contribute nothing. In particular a logarithmic imbalance cutoff can discard all much more unequal strata with inverse-polynomial *physical* error. This alone makes no claim about covering the remaining comparable strata.

## 3. Shared switches: match variable multiplicities without counting ranks

A further version does not require enumerating strata by their common defect. Let the untouched bits \(t\) have the same \(c\) positions in both states. Use the same list of \(L\) low-degree switch bits \(s_i(t)\) in the two basis certificates and require their transformed polars to be
\[
 C_\alpha^{\mathsf T}B_\alpha C_\alpha
   = \bigoplus_{i=1}^L s_i(t)J_2\,\oplus\,0_{u_\alpha},
 \qquad
 C_\gamma^{\mathsf T}B_\gamma C_\gamma
   = \bigoplus_{i=1}^L s_i(t)J_2\,\oplus\,0_{u_\gamma}.
\]
The transformed block sizes are \(2L+u_\alpha,2L+u_\gamma\). Check the basis inverses as before. The vectors of disabled pairs are now radical vectors: require each displayed phase value to vanish on the ordinary radical and impose \((1+s_i)\widetilde Q(a_i)=(1+s_i)\widetilde Q(b_i)=0\) for disabled pairs. The sign exponent uses \(\sum_i s_i\widetilde Q(a_i)\widetilde Q(b_i)\), still of bounded degree even for a long list of switches. The actual defects are
\[
 \kappa_\alpha(t)=2|\{i:s_i(t)=0\}|+u_\alpha,\qquad
 \kappa_\gamma(t)=2|\{i:s_i(t)=0\}|+u_\gamma .
\]

Take a **full-sized** uniform parameter \((z,t)\) of \(n\) bits. Define a diagonal coordinate mask \(R_t\) on its \(n-c\) data bits: allocate two distinct slots per switch and \(u_*=\min(u_\alpha,u_\gamma)\) other slots, ignore the two slots of each disabled switch and all the \(u_*\) extra slots, and retain the rest. The parameter dimension suffices because the transformed blocks are in the data bits. All proposals and tests use only \((R_tz,t)\). Keep \(t\) unchanged in the proposed output, and require the decoder of that output to return \(R_tz\). Thus each accepted physical coordinate with fixed \(t\) is matched to exactly one masked parameter and to exactly
\[
        2^{\,2|\{i:s_i(t)=0\}|+u_*}
\]
raw parameter words. For several proposals use the same decoder and collision rule. Validating the polar forms forces the preimage multiplicity to be \(2^{\min(\kappa_\alpha(t),\kappa_\gamma(t))}\), with no separate rank-count computation.

Let \(\nu,\zeta\) now be the unconditional accepted mass and signed score over the uniform \((z,t)\) words. Their actual physical contribution is still of exactly the form in §2, with \(\kappa_\alpha-k=u_\alpha-u_*\), \(\kappa_\gamma-k=u_\gamma-u_*\). Those differences are constants, not functions of \(t\). In particular for \(u_\alpha=u_\gamma\), the mass in each state is \(\nu\) and the missing overlap bound is \(1-\nu\). This matches arbitrarily many simultaneously degenerate blocks to the correct physical norm by *uniform dummy coordinates*, rather than by multiplying a small estimated acceptance rate by \(2^{\kappa(t)}\). There is no sum over all \(2^L\) possible switch patterns.

## 4. Deterministic error estimation

Every acceptance test, including radical compatibility, matrix inverses, decoding, and optionally avoiding earlier duplicate candidates, is an equation test in the explicit input bit functions. The indicator of a conjunction of bounded-degree Boolean equations has a character expansion of absolute coefficient sum one:
\(1_{\{F=0\}}=\mathbb E_\theta(-1)^{\theta\cdot F}\).
The signed version appends the just-verified Boolean phase sign. For \(k_0\) candidates sharing a decoder the duplicate-exclusion factors cost at most \(2^{k_0}-1\) in the absolute character weights of the total, as in the flat case. Use [Viola's generator](https://www.cs.columbia.edu/~viola/papers/d.pdf) on the corresponding uniform parameter to estimate all these expectations; the indicators are evaluated directly on seeds, not expanded. With fixed description degrees, \(k_0=O(\log B)\), and only comparable defect gaps \(O(\log B)\) in §2 (or the corresponding fixed-offset gap in §3), the physical weights and the required inverse error for the sign generator are polynomial in written size \(B\) and \(1/\epsilon\). The at-most-quadratically many tried defect pairs do not change polynomial bit complexity.

For example if \(\widehat C,\widehat M_\alpha,\widehat M_\gamma\) each have certified error at most \(\epsilon\), a physical overlap radius is
\[
 \epsilon+\sqrt{(1-\widehat M_\alpha+\epsilon)_+
                (1-\widehat M_\gamma+\epsilon)_+}
\]
around \(\widehat C\). Round bounds outwards and intersect with \([-1,1]\). Possible \(\sqrt2\) weights have the usual exact integer/rational root comparisons. This is an approximation of a normalized actual amplitude, and hence of the bias of its Hadamard test; it is not an ordinary Boolean bias that would still need an exponential path normalization. The theorem does not ensure that low-degree basis and coordinate maps with sufficient physical coverage exist on arbitrary inputs.

## 5. An extensive rank-switch family and exact tests

Take \(L\) pairs in each of \(X,Y\) and one *independent* spectator bit \(t_i\) per pair. Consider the cubic Boolean phases
\[
 f(x,y,t)=x^{\mathsf T}y+\sum_i t_i x_{2i-1}x_{2i}+r(t),\qquad
 g(x,y,t)=x^{\mathsf T}y+\sum_i t_i y_{2i-1}y_{2i}.
\]
Here \(r\) can be a fixed-degree phase (take a cubic on three additional untouched independent bits for an exact \(3/4\) bias). On a disabled pair each of the two transformed states imposes \(x_{\rm pair}=y_{\rm pair}\). On an enabled pair both have the same dual sign exponent \((x_1+y_1)(x_2+y_2)\) and are flat on the full local support. Use a uniform parameter \((z,y,t)\); on an enabled pair set \(x=z\), and on a disabled pair set \(x=y\) and ignore the corresponding two bits of \(z\). Decode \(z\) with those slots set to zero. This is exactly the shared-mask certificate, with the standard basis as each polar witness. It covers both states completely, even though the common defect can be \(2L\) and the rank-switch pattern has \(2^L\) possible values. The actual \(\Phi=\mathbb E_t(-1)^{r(t)}=3/4\) for the given cubic.

If \(\ell\) further free bits are Fourier-transformed on the first side only, with both phases independent of those bits, the first state has \(|0\rangle^{\otimes\ell}\) on them while the second remains \(|+\rangle^{\otimes\ell}\). This adds a *fixed* defect \(\ell\) on the first side; keeping the same mask and accepting only the zero values of those coordinates gives raw parameter coverage \(2^{-\ell}\), first physical mass 1, second physical mass \(2^{-\ell}\), and exact \(\Phi=(3/4)2^{-\ell/2}\). The difference between raw coordinate coverage and physical probability mass matters already at \(\ell=1\).

Run \(\texttt{python3 verify_factor_rank_deficient_fourier.py}\) with the two related checkers in the same directory. Fifty-two random conditional quadratic circuits are independently evaluated by two exact partial Walsh transforms, and each signed amplitude is compared against the symplectic Gauss formula. The checker verifies the two-state missing mass bound and the mismatched rank inequality with exact \(\mathbb Q(\sqrt2)\) arithmetic; it also verifies the shared switch cases with \(\ell=0,1,4\). The checks concern the algebra and exact physical normalization, not a benchmark of low-degree generator constants.

The elementary conditional quadratic Gauss evaluation is standard. The result here is its use in a certified change of measure for physical readouts, including shared variable rank multiplicities. It is not a derivation of arbitrary explicitly given multi-fold Forrelation (which is BQP-complete by [Aaronson and Ambainis](https://arxiv.org/abs/1411.5729)) from this two-state rank certificate, nor a proof of \(P=BQP\).

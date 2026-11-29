# Centered-only discrete Gaussian widening by a radix chain and a determinant test

The widened Gaussian stock in the classical part of the Ring-LWE proof is normally an input of many prescribed widths. A black box that samples only the **zero-centred** lattice Gaussian at a single width does not by itself supply a shifted sampler. Under a checkable structure on the specified widening, a short arithmetic chain and a final rejection test suffice. In particular an exponentially larger spherical width can use logarithmically many initial draws, rather than one draw per unit of its squared-width ratio. The result concerns Gaussian stock only; it does not take or process any noisy Ring-LWE input.

## 1. Statement and oracle conditions

Let \(\Lambda\) be a full lattice with a supplied exact basis and a rational positive definite Euclidean Gram matrix in that basis. For a positive definite width-square operator \(S\) on its real span, write \(D_{\Lambda,S}\) for the measure with mass proportional to
\[
                   \exp(-\pi \langle x,S^{-1}x\rangle),\qquad x\in\Lambda .
\]
The identity operator in this metric is denoted \(I\); the ordinary spherical width \(s\) corresponds to \(S=s^2I\). The adjoint \(T^*\) throughout is in that metric. All centres in the algorithm are zero.

We are given \(r^2>0\) rational and the following input oracle: each call at a requested accuracy \(u\) returns an independent sample within total variation \(2^{-u}\) of \(D_{\Lambda,r^2 I}\). It takes time polynomial in \(u\) and the input bits, and says nothing about shifted laws, smaller widths, or partition functions. The error guarantee is for each fresh call conditional on previous calls, or simply for independent calls as just stipulated. Without fresh draws the theorem does not assert that recycling one stock item works.

Give a list of lattice endomorphisms \(T_j\), represented by integral coordinate matrices, with a supplied common bound \(B\ge\max_j\|T_j\|_{\rm op}\), and give positive rational numbers \(a_j\). Put
\[
 \begin{split}
     N_j&=\lceil a_j\rceil,\\
     S&=r^2\left(I+\sum_j a_j T_jT_j^*\right),\qquad
     \overline S=r^2\left(I+\sum_j N_j T_jT_j^*\right),\\
     J&=\det(\overline S)/\det(S),\qquad
     K=1+4\sum_j(1+\lfloor\log_4 N_j\rfloor).
                                                               \tag{1}
 \end{split}
\]
Omit zero coefficients without calling an oracle. The Gram gives \(T_j^*=G^{-1}T_j^{\mathsf T}G\) in lattice coordinates, and the stated spectral bound can be checked by an exact rational positive-semidefiniteness test. No method to compute a smoothing parameter is assumed. The geometric premise is that for some \(0<\epsilon\le1/8\),
\[
           r\ \ge\ \sqrt{1+\max(4,B^2)}\,\eta_\epsilon(\Lambda).           \tag{2}
\]
As usual, \(s\ge\eta_\epsilon(\Lambda)\) means \(\sum_{w\in\Lambda^*\setminus\{0\}}e^{-\pi s^2\|w\|^2}\le\epsilon\).

**Centered-only theorem.** A single proposal uses at most \(K\) base draws and only rational arithmetic on lattice coordinates. With ideal exact base draws, it has multiplicative log density error at most
\[
                        \Delta=(K-1)\log\frac{1+\epsilon}{1-\epsilon}       \tag{3}
\]
from \(D_{\Lambda,\overline S}\). An explicit rejection test on the returned point targets \(D_{\Lambda,S}\), without a partition function. With exact base draws it accepts with probability at least \(e^{-\Delta}/[(1+\epsilon)\sqrt J]\); the accepted distribution has multiplicative log error at most \(2\Delta\) from \(D_{\Lambda,S}\). In particular the smoothing error of the proposal is **not multiplied by the inverse acceptance probability**.

If \(K\epsilon\) is bounded by a sufficiently small absolute constant and \(J\) is at most a polynomial in the explicit input length, the oracle procedure runs in expected polynomial bit time with controllable finite truncation and oracle error. To precision \(2^{-P}\) the smoothing part needs \(K\epsilon=O(2^{-P})\); the statement does not grant arbitrary precision at a fixed radius known to satisfy (2) only at a fixed constant accuracy. If \(S=\overline S\), do not reject; then (3) is the only ideal-distribution error. Exact assumptions on the base call and smoothing tolerance are distinct.

A particularly simple separate conclusion is that any positive integer squared-width ratio \(N\) can be generated on **any given lattice** within log error \(O((1+\log N)\epsilon)\), using \(O(1+\log N)\) independent draws at width \(r\), under \(r\ge\sqrt5\,\eta_\epsilon(\Lambda)\). This includes ratios of positive binary bit length that are exponentially large in that length. For any positive rational \(z=s^2/r^2\ge \max(1,\dim\Lambda)\), the same procedure with \(N=\lceil z\rceil\) followed by the rejection test attains the exact specified width parameter in the ideal target law, with \(\sqrt J\le\sqrt e\) and smoothing error as above. No comparable running time for all ratios in \((1,\dim\Lambda)\) is implied.

## 2. One convolution step

The underlying convolution is an instance of the lattice-projection theorem of [Genise–Micciancio–Peikert–Walter, Theorem 3.1 and §4](https://web.eecs.umich.edu/~cpeikert/pubs/gaussians.pdf). We give its precise proof for the linear map used here to fix the required uniformity; the convolution identity is not a novelty claim.

Let \(X,Y\) be exact independent Gaussian draws on \(\Lambda\) with widths-square \(C,D\succeq r^2 I\), and let \(T\Lambda\subseteq\Lambda\). Since the map \((x,y)\mapsto x+Ty\) is onto \(\Lambda\), the mass at each \(z\in\Lambda\) is the sum over \(y\in\Lambda\) with \(x=z-Ty\). Completing the square gives the exact identity
\[
\begin{split}
  &\langle z-Ty,C^{-1}(z-Ty)\rangle+\langle y,D^{-1}y\rangle\\
  &\hspace{6mm}=\langle z,(C+TDT^*)^{-1}z\rangle
                     +\langle y-y_0,H^{-1}(y-y_0)\rangle,\\
  & H=(D^{-1}+T^*C^{-1}T)^{-1},
       \qquad y_0=H T^*C^{-1}z .
\end{split}                                                               \tag{4}
\]
The Schur complement in \(z\) is the displayed inverse by the matrix inversion identity. Moreover \(H\succeq r^2(1+\|T\|_{\rm op}^2)^{-1}I\). If its least width is at least \(\eta_\epsilon(\Lambda)\), Poisson summation bounds the shifted mass
\[
          \sum_{y\in\Lambda}e^{-\pi\langle y-y_0,H^{-1}(y-y_0)\rangle}
       \ \in\ [1-\epsilon,1+\epsilon]\,\frac{\sqrt{\det H}}{\det\Lambda}
\]
uniformly in the real shift \(y_0\). Indeed the nonzero dual sum in absolute value is at most \(\epsilon\). This is a proof about summation over a fibre; the procedure does not call a shifted oracle at \(y_0\). After normalizing (4), the density ratio to \(D_{\Lambda,C+TDT^*}\) lies between \((1-\epsilon)/(1+\epsilon)\) and its reciprocal.

For two probability laws on a countable set write \(P\sim_\alpha Q\) if \(e^{-\alpha}\le P(x)/Q(x)\le e^\alpha\) on their common support. This comparison tensors with addition of the \(\alpha\)'s for independent sources, and cannot increase under pushing forward by any deterministic map, by termwise summation. Together with (4), it allows repeated operations even though a computed intermediate point need not itself be an exact discrete Gaussian.

## 3. Radix chain and acceptance

Represent \(N\ge1\) in *bijective* base 4, meaning digits in \(\{1,2,3,4\}\) and no zero digits. At each step, divide \(N-1\) by 4 and replace the remainder by one plus it; continue on the quotient. The process gives \(N=\sum_i d_i4^i\) with \(O(1+\log N)\) digits and no condition on \(N\bmod4\). Begin with the sum of the \(d_i\) independent initial Gaussians of the leading digit. For each next digit \(d\), use the update
\[
                            X\leftarrow 2X+Y_1+\cdots+Y_d,                 \tag{5}
\]
with fresh independent initial draws \(Y_j\). Combine the first \(Y_j\) with \(2X\) before the rest. This ordering ensures that the result of that step is on the full lattice and its conditional fibre is the one in (4), with \(T=2I\), not the lattice \(2\Lambda\). In width-square the same update is \(x\leftarrow4x+d\) in units \(r^2\). Every conditional smoothing test uses (2) (or \(\sqrt5\,\eta_\epsilon\) alone for the scalar chain), independently of the size of the already accumulated width. With \(Q\) base draws there are at most \(Q-1\) comparisons from (4); all inputs used at a leaf are fresh, and the multiplicative log errors add.

This differs from adding \(N\) independent samples and from writing down a single coefficient vector with exponentially large max entry and applying a uniform coefficient-bound convolution estimate. The accumulated sample is **used once** per digit, not copied and used as if the copies were independent. The integer-convolution approach has a one-dimensional antecedent in [Micciancio–Walter, §5.1 and Corollary 3](https://iacr.org/archive/crypto2017/10401338/10401338.pdf), using recursive sums of two fresh widened integers and an overshoot bound. Here positive digits specify every integer \(N\) directly, recursion does not branch, and the same one-leaf budget works on an arbitrary supplied lattice in a Euclidean metric.

For (1), start from one initial draw, independently generate a scalar chain for each \(N_j\), then add \(T_j\) applied to that chain's output, one \(j\) at a time. Because \(S_{\rm accumulated}\succeq r^2 I\) and \(N_j\ge1\), each step satisfies (4) at the smoothing rate in (2). The total number of initial draws is bounded by \(K\) as stated. Interval and bit-time claims use the supplied time-bounded base oracle, whose outputs have polynomial bit length. The mathematical ideal sampler itself has infinite support. In particular multiplication by large effective powers of two incurs their binary length, not their value. With ideal base draws the conclusion is \(\overline P\sim_\Delta D_{\Lambda,\overline S}\).

Use, on each proposal value \(x\), the acceptance probability
\[
          A(x)=\exp[-\pi\langle x,(S^{-1}-\overline S^{-1})x\rangle].
                                                                    \tag{6}
\]
It is in \((0,1]\) since \(S\preceq\overline S\). At the exact proposal law \(D_{\Lambda,\overline S}\), the accepted law is exactly \(D_{\Lambda,S}\), because (6) changes the unnormalized energy by the needed amount. Its acceptance probability is \(Z(S)/Z(\overline S)\). Since \(S,\overline S\succeq r^2 I\), the centered Poisson series shows
\[
  Z(S)\in[1,1+\epsilon]\sqrt{\det S}/\det\Lambda,\qquad
  Z(\overline S)\in[1,1+\epsilon]\sqrt{\det\overline S}/\det\Lambda .
\]
All dual terms are nonnegative at center zero. Thus the exact acceptance is at least \(1/[(1+\epsilon)\sqrt J]\). With the approximate proposal, termwise multiplication by \(A(x)\) preserves the factor \(e^{\pm\Delta}\); normalization costs at most that factor a second time. This proves the acceptance and error bounds, irrespective of whether \(J\) is small enough to make the repeated algorithm attractive. Conversely at the exact proposal the same two Poisson bounds give acceptance at most \((1+\epsilon)/\sqrt J\). Large \(J\) genuinely obstructs this particular rejection scheme, not necessarily all centered-only algorithms.

Here is one explicit bounded-time accounting. If the smoothing error \(\Delta\le1/10\) and \(J\le H_0^2\) for a supplied polynomially bounded rational \(H_0\ge1\), use at most \(M=\lceil 16H_0(P+1)\rceil\) independent attempts. The ideal process's failure probability is at most \(2^{-P-2}\). Replace every base call by one at accuracy \(u=P+\lceil\log_2(8 M K)\rceil\); a hybrid over all used calls, not just successful ones, adds TV at most \(2^{-P}/8\). The pointwise acceptance Bernoulli can be implemented to accuracy \(2^{-P}/(8M)\) by interval computation of (6) and comparison with the uniform binary digits, capping after \(O(P+\log M)\) digits. Its exponent in the exact Gram is rational apart from \(\pi\), and extremely negative values can be clipped before evaluating the exponential with an error bound. An arbitrary fixed output on failure changes the law by at most the failure probability. The total resulting TV is at most \(\tfrac12(e^{2\Delta}-1)+2^{-P}\) (or one if that bound exceeds one). Stating arbitrary TV \(2^{-P}\) requires choosing the smoothing premise tightly enough, and adding a constant number of precision bits to the capped runs. These time statements are conditional on the explicit base-sampler interface, not on an ability to read an abstract real decision oracle.

For the spherical corollary use the scalar chain at \(N=\lceil z\rceil\) as its own proposal (no additional \(T_j\)), then apply the same test. The determinant ratio is \((N/z)^{\dim\Lambda}\le e\) if \(z\ge\dim\Lambda\). For \(z\) just above one, the naive integer proposal can instead be exponentially inefficient. For example \(z=11/10\) gives a smoothing-controlled acceptance of order \((11/20)^{\dim\Lambda/2}\) from \(N=2\). This shows why a blanket arbitrary-width claim does not follow from the radix construction.

## 4. Explicit widening regimes and original scope

There are several checkable cases where (1) supplies a nontrivial centered-only sampler.

* If every \(a_j\) is an integer, the determinant penalty is absent, even when the increments affect all dimensions.
* Let \(k\) be the dimension of the span of all \(\operatorname{im}T_j\), calculated by exact linear algebra. If each \(a_j\ge1\), then \(\overline S\preceq2S\) and they agree off this span. Hence \(J\le2^k\). Rank \(O(\log n)\) gives a polynomially efficient continuous-width correction in this regime.
* For arbitrary positive \(a_j\), let \(M_0=\|\sum_j T_jT_j^*\|_{\rm op}\), or any supplied rational upper bound. Then \(\overline S-S\preceq r^2\sum_j T_jT_j^*\) and \(S\succeq r^2I\). The determinant ratio is at most \((1+M_0)^k\) by the eigenvalue bound on the same span. In particular constant rank with polynomial \(M_0\), or logarithmic rank with constant \(M_0\), allows **all** binary-encoded rational magnitudes in this specified family. For instance \(T^*\) is explicitly known for a rank-one map \(T:x\mapsto\langle y,x\rangle v\) with supplied \(v\in\Lambda,y\in\Lambda^*\); its norm is \(\|v\|\|y\|\). No actual shortest vector or lattice recovery is done.

In the standard ideal-lattice part of [Peikert–Regev–Stephens-Davidowitz, Definition 6.4 and Lemma 6.6](https://web.eecs.umich.edu/~cpeikert/pubs/rlwe-anyring.pdf), \(\Lambda\) is an ideal lattice and the source baseline is \(r\ge\sqrt2 q\eta(\Lambda)\). In the matching-\(\epsilon\) statement this implies (2) for \(q\ge2\) and \(B\le2\). Consequently a given centered stock supplies the spherical cases above and those ellipses possessing the stated low-norm integral endomorphism decomposition and determinant bound, with errors tracked across all requested independent samples. For specified dyadic coefficient directions the rational metric is particularly simple, but the theorem makes no claim that an arbitrary fractional ideal has a short basis or contains prescribed small-norm endomorphisms.

There is an important geometric gap to a full replacement of PRSD's family: if the number field has more than one archimedean place, any nonzero field element has a nonzero component at every place. Thus no nonzero integral endomorphism can have image contained in a single place. If a positive combination of the \(T_jT_j^*\) had image contained in just that place, each term would have to vanish on its orthogonal complement by positivity, and each \(T_j\) would have image inside the single place. This rules out an exact one-place widening by this positive decomposition for such a field. It is not an obstruction to other centered-only methods or to a supported approximation in a different input model. The method does not manufacture a shifted sampler. In contrast the [shifted one-width stock theorem](ring-lwe-single-width-widened-stock.md) uses a strictly stronger input oracle and is not subject to the same determinant or integer-endomorphism restriction. All statements here concern given ideal data and Gaussian stock, not an unknown-centre instance, the Ring-LWE decision oracle, its search variant, or the outer quantum step.

The finite checker verifies the positive-digit schedule, matrix square completion, rejection ratio and rational acceptance arithmetic on synthetic fixtures. It does not use or process any Ring-LWE observation.

# The synchronous grid-resolvability window for forward random dyadic mixtures

Fixing the grid phase reduces the continuous spherical forward mixture to a systematic random ring quotient of the error digits. At every fixed odd modulus, including prime powers and arbitrary odd composites, this gives a single Gaussian total-variation window against the **grid-averaged** reference. Proper ideals do not cause an earlier window: their conditional digit entropies are strictly larger per output digit than that of the full coefficient alphabet.

This is a comparison of fully specified forward distributions. No procedure for an unknown label, secret recovery, official scheme, implementation, or computational decision problem is given. The reference keeps the exact nonuniform phase density and is not Haar on the response torus.

## 1. Model and theorem

Fix an odd integer \(q\ge3\), a fixed number \(\ell\ge2\) of rows, and let \(n\) grow through powers of two. Put \(R=(\mathbb Z/q)[X]/(X^n+1)\), and let \(a_1,\ldots,a_\ell\) be independent uniform public ring elements. The specified forward mixture is
\[
   Y_i=a_iS/q+E_i\pmod{\mathbb Z^n},\qquad S\sim U_R,
\]
where the \(E_i\)'s have independent scalar coefficients with density
\(f_t(x)=\sum_{k\in\mathbb Z}e^{-t k^2}e^{2\pi\mathrm{i}kx}\)
on \(\mathbb T=\mathbb R/\mathbb Z\). The prior \(S\) is just part of the given forward distribution. Independent uniform scalar signal shifts would instead give the product reference with scalar density
\[
                       g_t(y)=f_{q^2t}(q y).
\]
Let \(D_A(t)\) denote the total variation distance of the mixture conditional on the given row vector \(A\) to this product reference.

For a scalar error \(E\), write its folded phase \(U=qE\bmod1\) and its digit \(J=\lfloor qE\rfloor\bmod q\), using \(E\in[0,1)\). Define
\[
   H_q(t)=\mathbb E[-\log P(J\mid U)],\qquad
   V_q(t)=\operatorname{Var}[-\log P(J\mid U)] .
\]
On compact intervals of positive \(t\), \(V_q\) is positive and bounded away from zero. Let \(\Phi\) be the standard normal distribution function. Uniformly for heat times \(t=t_n\) in any fixed compact positive interval,
\[
 \mathbb E_A\left|D_A(t)-
   \Phi\!\left(\frac{(\ell-1)n\log q-\ell n H_q(t)}
                        {\sqrt{\ell n V_q(t)}}\right)\right|
                      =O_{q,\ell,\mathrm{interval}}\!
                                      \left(\frac{\log n}{\sqrt n}\right). \tag{1}
\]
Thus the normal window is controlled by the full alphabet entropy and not by an ideal-wise minimum with possibly competing directions. The threshold is the unique heat time with \(H_q(t)=\frac{\ell-1}{\ell}\log q\).

In terms of the scalar capacity \(C_q(t)=h(f_{q^2t})-h(f_t)\), with \(h\) Haar differential entropy, \(H_q(t)=\log q-C_q(t)\). The normal argument in (1) is \((\ell n C_q(t)-n\log q)/\sqrt{\ell n V_q(t)}\). This is the same information-scale expression as in the [specified fixed-modulus statistical search threshold](https://github.com/mxym/math/blob/6be6a445071d425daf11519289348531ca18a4ab/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-fixed-odd-modulus-threshold.md), after the ideal-wise ordering is resolved. Equality of asymptotic profiles does not give a computational reduction. This is the fixed-row, fixed-ordinary-heat regime, not the [many-row broad-noise profile](https://github.com/mxym/math/blob/6be6a445071d425daf11519289348531ca18a4ab/research/euclidean-tensor-geometry/theoretical-cryptography/ring-lwe-correlated-noise-critical-window.md). Channel output resolvability and its normal window are classical subjects, beginning with [Han–Verdú](https://collaborate.princeton.edu/en/publications/approximation-theory-of-output-statistics-2/) and including [Watanabe–Hayashi](https://arxiv.org/abs/1404.5507); those general works do not analyze this fixed dyadic public ensemble.

## 2. Conditioning on the phase gives a systematic quotient

Adding a grid shift has no effect on the phase \(qY\bmod1\). The digits given the error phases are independent, with full-support scalar probabilities
\[
       p_t(j\mid u)= f_t((u+j)/q)/(q\, f_{q^2t}(u)).
\]
The reference chooses independent uniform digits given exactly the same phases. Conditional on a public design and on those phases, the mixture digits have law \(Z+U_C\), where \(Z\in R^\ell\) is the error digit vector and \(C=\{(a_i x)_i:x\in R\}\). This law is constant on the cosets of \(C\). Its TV to uniform digits therefore equals the TV of the pushed forward \(Z\) under any onto quotient with kernel \(C\) to uniform on that quotient, averaged over the phases. This is an identity of forward laws.

At fixed odd \(q\), with probability \(1-e^{-\Omega_q(n)}\), \(a_1\) is a unit: reducing modulo the finitely many prime divisors of \(q\), all one-ring simple factors have sizes \(e^{\Omega_q(n)}\), and their number is bounded. Write \(b_i=a_i/a_1\) for \(i=2,\ldots,\ell\). Conditional on \(a_1\) being a unit these are independent uniform elements of \(R\), and the quotient can be written
\[
                     H_b(Z)=(Z_i-b_i Z_1)_{i=2}^{\ell}.
\]
So it is not a general independent-entry linear hash, but a systematic one, with a single shared source block. The bad unit event affects (1) by at most its exponentially small probability. The scalar \(V_q(t)>0\) because a zero variance would force \(p_t(j\mid u)\) constant on all \((j,u)\) by its full support and continuity, hence uniform, contradicting the first nonzero Fourier mode of \(f_t\).

## 3. A two-sided information bound specific to the systematic hash

We record the one-shot step allowing any digit law given arbitrary classical phases \(U\). Let \(\mathcal J\) be all proper ideals of \(R\), including \(0\), and put \(Q_I=|R/I|\). Define
\[
   I_I(Z,U)=-\log P(Z\bmod I\mid U),\qquad
   B_\pm=\Pr\{\exists I\in\mathcal J:
                   I_I(Z,U)<(\ell-1)\log Q_I\pm\gamma\}.
\]
The notation \(I_I\) denotes self-information of the full projected \(\ell\)-tuple. For \(\gamma>0\),
\[
   B_- -|\mathcal J|e^{-\gamma}\le D_b\quad\text{for each }b,\qquad
   \mathbb E_b D_b\le B_+
                      +\tfrac12\sqrt{|\mathcal J|e^{-\gamma}}.     \tag{2}
\]
Here \(D_b\) is the conditional-output distance averaged over the phases, with fixed systematic \(b\).

For the lower bound, at a given phase any heavy projected tuple of type \(I\) has probability greater than \(e^\gamma Q_I^{-(\ell-1)}\). There are at most \(Q_I^{\ell-1}e^{-\gamma}\) of them. Their images under the projected systematic quotient form an output set of at most that cardinality, hence uniform output mass at most \(e^{-\gamma}\). Take the union over the ideals in the original output, using inverse images of these sets. The actual output probability is at least the source heavy-tuple union probability. Integrate in the phase.

For the upper bound, fix a phase and discard every input belonging to the \(B_+\) union. Write \(p_g\) for the remaining subprobability measure and \(C_g\) for its mass. For \(v=Z-Z'\), the ideal \(I=Rv_1\) controls collision exactly: \(b_i v_1\) is uniform on \(I\) independently for each \(i\), so the probability of a collision is zero unless every \(v_i\) is in \(I\), in which case it is \(|I|^{-(\ell-1)}\). For \(I=R\) there is at most the baseline \(C_g^2\) contribution to the expectation of the squared output mass multiplied by \(|R|^{\ell-1}\). For each proper \(I\), enlarge the contributing pairs to *all* pairs congruent coordinatewise mod \(I\). The contribution is bounded by
\[
           Q_I^{\ell-1}\sum_z [p_g(Z\bmod I=z)]^2
                    \ \le\ C_g e^{-\gamma},
\]
because all remaining projection masses are bounded by the original projection threshold. Subtract the squared mass \(C_g^2\) to get the squared fluctuation relative to the scaled uniform law. Cauchy–Schwarz bounds its expected half-\(L^1\) distance by the square-root term in (2); the discarded mass costs \(1-C_g\). Integrate and average. This is the systematic adaptation of the [conditional finite-module information-spectrum bound](https://github.com/mxym/math/blob/6be6a445071d425daf11519289348531ca18a4ab/research/euclidean-tensor-geometry/theoretical-cryptography/module-information-spectrum.md), not an appeal to independence of the exponentially many structured codewords.

## 4. Strict entropy ordering of proper ideals

First take a finite coefficient-block ring \(R_0=(\mathbb Z/q)[X]/(X^{n_0}+1)\) and a proper ideal \(I_0\). The natural linear map to \(G=R_0/I_0\) has columns \(v_j=X^j\bmod I_0\), each nonzero because \(X\) is a unit and \(I_0\ne R_0\). Let the digit vector \(Z\) on this block have the independent scalar heat posterior law given its phase vector \(U\), and write \(G_j\) for the subgroup generated by the first \(j\) columns, \(d_j=|G_j/G_{j-1}|\). Each integer \(d_j\) divides \(q\) and \(\sum_j\log d_j=\log|G|\).

Given the later digits and the phase, the quotient observation in \(G/G_{j-1}\) determines the \(j\)-th digit modulo \(d_j\). The mutual-information chain rule in reverse order therefore gives
\[
      H(Z\bmod I_0\mid U)
              \ \ge\ \sum_j H(J\bmod d_j\mid U_{\rm scalar}).       \tag{3}
\]
Indeed each \(j\) contributes at least the entropy of the indicated digit residue, since that residue is a deterministic function of the observation and the later digits, while the digits are conditionally independent. The scalar term in (3) is
\[
     H(J\bmod d\mid U_{\rm scalar})
         =\log d+h(f_{(q/d)^2t})-h(f_{q^2t}).                     \tag{4}
\]
To check (4), the angle \((q/d)E\bmod1\) is \((U_{\rm scalar}+(J\bmod d))/d\); change variables in its Haar density. For \(d=q\), this is \(H_q(t)=\log q+h(f_t)-h(f_{q^2t})\), and \(d=1\) contributes zero.

We use the [strict log-time entropy concavity for the circle heat kernel](https://github.com/mxym/math/blob/6be6a445071d425daf11519289348531ca18a4ab/research/euclidean-tensor-geometry/theoretical-cryptography/logtime-wrapped-gaussian-ideal-bottleneck.md#1-a-positive-representation-for-the-fisher-deficit). The secant slope of \(u\mapsto h(f_{e^u})\) over the terminal interval from \(\log((q/d)^2t)\) to \(\log(q^2t)\) is strictly smaller than the slope over the longer interval from \(\log t\), if \(1<d<q\). It follows from (4) that each scalar ratio in (3) with \(1<d_j<q\) is strictly greater than \(H_q(t)/\log q\), and every \(d_j>1\) has at least that ratio.

If all \(d_j\) are \(1\) or \(q\), the pivot columns with \(d_j=q\) give a direct decomposition of \(G\) into \(q\)-cyclic factors. Their digits alone have product entropy \((\#\mathrm{pivots})H_q(t)\) after conditioning on phase. If \(I_0\ne0\), there is a nonpivot column, necessarily nonzero in \(G\). Its independent digit has full support, so including nonpivot digits strictly increases the conditional entropy unless the pivot distribution is invariant under a nonzero translation. At almost every scalar phase, the scalar conditional digit distribution has no nonzero period: for any nonzero shift \(r\), equality of its weights at \(0\) and \(r\) would be a zero of the non-identically-zero analytic function \(f_t(u/q)-f_t((u+r)/q)\). A product pivot law consequently has no nonzero period at almost every phase. Strict concavity of finite entropy applied to the mixture of distinct translates gives strict increase. Together with the earlier case this proves
\[
       \frac{H(Z\bmod I_0\mid U)}{\log|R_0/I_0|}
            >\frac{H_q(t)}{\log q}
                   \quad(0\ne I_0\subsetneq R_0),                 \tag{5}
\]
with equality at \(I_0=0\).

To use (5) uniformly in the large dyadic ring, fix a sufficiently large dyadic \(n_0\) depending only on \(q\). For every odd prime \(p\mid q\), \(\operatorname{ord}_{2n}(p)/n\) stabilizes by the elementary \(2\)-valuation formula. If \(h=n/n_0\), every irreducible factor \(F(X)\) of \(X^{n_0}+1\) mod \(p\) gives an irreducible factor \(F(X^h)\) of \(X^n+1\), by its degree. Lift the factorization to each \(\mathbb Z/p^e\) first at \(n_0\) and substitute \(X^h\): the factors remain pairwise coprime modulo \(p\). Each local factor is the unramified finite chain ring and all its ideals are powers of \(p\). Thus every ideal \(I\) at dimension \(n\) is extended from the corresponding ideal \(I_0\) at \(n_0\). Equivalently, the lifted CRT idempotents and local powers generating it are all in the subring with generators \(X^h\). In the power basis,
\[
            R=\bigoplus_{j=0}^{h-1}X^j R_0,\qquad
            I=\bigoplus_{j=0}^{h-1}X^j I_0,
\]
where the second identity is preservation of the coefficient blocks under multiplication by those generators. Hence the projected digit pairs are independent copies of their base-block laws when coefficient positions are grouped by residue modulo \(h\); the base phase and digit laws were independent across all positions. The number of ideals is bounded in \(n\). The strict gap in (5) is uniform on every compact positive heat interval by continuity and finiteness. The projected self-information variances are \(O_{q,\ell,\mathrm{interval}}(n)\) uniformly, since each base block has compactly bounded full-support conditional probabilities on its reachable alphabet.

## 5. Window and limits

The full alphabet \(I=0\) has \(I_0(Z,U)\) a sum of \(\ell n\) iid scalar self-informations, with variance \(\ell n V_q(t)\) and a compactly bounded third moment. Take \(\gamma=\log n\). By Berry–Esseen both thresholds in (2) for this ideal have probabilities within \(O(\log n/\sqrt n)\) of the value in (1), uniformly in compact \(t\). If its mean lies at or above the cutoff up to a sufficiently small fixed linear slack, (5) and the base-block count give a definite linear positive mean gap at every proper nonzero ideal. Their contribution to \(B_+\) is \(O(1/n)\) by Chebyshev and finiteness. If the full mean is instead below the cutoff by that linear slack, its lower bound already drives \(D_b\) to one, uniformly; the displayed Gaussian profile is also one up to an exponentially small term. Thus the per-design lower and averaged upper bounds rejoin to the claimed \(L^1\) squeeze. Integrating the unit-conditioning exception proves (1).

Finally \(H_q(t)=\log q-C_q(t)\) is strictly increasing by strict log-time concavity, and tends to \(\log q\) as the heat law approaches Haar. As \(t\downarrow0\), the scalar angle is concentrated within distance \(1/(2q)\) of zero; there its digit is determined by which half contains the folded phase. The vanishing outside probability gives \(H_q(t)\to0\). This proves uniqueness of the threshold. The conclusion depends on comparing to the stated folded-phase reference and supplies no inference procedure, classical running-time bound, or security claim for any scheme.

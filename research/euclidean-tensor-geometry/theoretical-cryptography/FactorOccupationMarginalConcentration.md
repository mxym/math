# Deterministic fermionic occupation marginals of arbitrary weight

**Theorem.** Fix a maximum local block size \(b\), a nonnegative integer \(\ell\), and a positive additive error \(\eta\). Start with a product of arbitrary local states on disjoint blocks of at most \(b\) fermionic modes, where each local density matrix commutes with local parity. They may be mixed, and no Gaussianity or amount of non-Gaussianity is promised. Apply an arbitrary fermionic Gaussian unitary on all the modes, including active pairing. A list of requested occupation values on any subset of the output modes is given. The probability that at most \(\ell\) of these values are violated has a uniform deterministic polynomial-bit-time additive estimator to error \(\eta\). The exponent can depend on \(b,\ell,\eta\). For \(\ell=0\) this includes **arbitrary subset occupation marginals** and **arbitrary-weight number correlators**, not just a full output string or a fixed number of measured modes.

There is also a dimension-independent concentration statement. Let \(H\) count violated values, pulled back to the input, and put \(\mu=\langle H\rangle\). Then for a constant \(C_b\) depending only on the block width,
\[
       \operatorname{Var}(H)\le C_b\mu,\qquad
       \Pr\{|H-\mu|\ge t\}\le 3\exp\!\left(-\frac{t}{C_b(1+\sqrt{\mu})}\right)
       \quad (t\ge0).
\tag{1}
\]
The estimates are for a prescribed occupation measurement query on the stated product input family. They do not provide weak sampling of the joint output distribution, relative accuracy on rare events, a fully polynomial approximation scheme, or an equality involving P and BQP.

## 1. The mean controls the quadratic coefficients in a local reference frame

For each queried output mode, take its annihilator if the specified value is 0 and its creator if the specified value is 1. Pull these operators back by the given unitary, obtaining orthonormal fermionic modes \(d_\alpha\) (they satisfy the canonical anticommutation relations among themselves). Then
\[
         H=\sum_\alpha d_\alpha^\dagger d_\alpha
\tag{2}
\]
is nonnegative with integer spectrum, and its spectral law on the input is the violation count. In particular the number of queried modes can grow arbitrarily.

First suppose the block input is pure with definite parity at each block. For the **proof only**, choose an independent real orthogonal Majorana canonical frame of each local covariance. With two-by-two blocks \(z_a J_a\), one can take \(0\le z_a\le1\) by orienting the individual planes. Allow either orientation of the whole local frame; its Pin lift preserves a pure definite-parity product, but may make some local factors odd. The use of odd local frames here is just a change of representation of (2), not an assumption on how the input circuit prepares states. For a real skew covariance the two-by-two form is always possible; the bound on each \(z_a\) follows by testing \(i c(v)c(w)\) on orthonormal real \(v,w\). The Majorana/annihilation convention is chosen so that \(z_a=1\) is empty. Thus in these coordinates
\[
       \langle a_a^\dagger a_c\rangle=p_a\,1_{a=c},
       \qquad \langle a_a a_c\rangle=0,\qquad
       0\le p_a\le1/2 .
\tag{3}
\]
Cross-block quadratic means vanish by local parity. Let \(P=\operatorname{diag}(p_a)\). It need not be proportional to the identity within a block; no two-word form is used.

Write \(d=Aa+B a^\dagger\) in this frame. The anticommutator gives \(AA^\dagger+BB^\dagger=I\), so \(\|A\|_{\rm op},\|B\|_{\rm op}\le1\). Using (3),
\[
      \mu=\|AP^{1/2}\|_F^2+\|B(I-P)^{1/2}\|_F^2
           \ \ge\ \|AP^{1/2}\|_F^2+\tfrac12\|B\|_F^2 .
\tag{4}
\]
Normal-order (2) using \(a_i a_j^\dagger=\delta_{ij}-a_j^\dagger a_i\):
\[
       H=c I + d\Gamma(h)+L,\qquad
       h=A^\dagger A-(B^\dagger B)^T .
\tag{5}
\]
Here \(c=\operatorname{Tr}(B^\dagger B)\), \(d\Gamma(h)=\sum_{i,j}h_{ij}a_i^\dagger a_j\), and \(L\) consists of the pair-creation coefficients \(A^\dagger B\) and their adjoints (only the skew part contributes). The two positive single-particle terms in \(h\) are contractions, so \(\|h\|_{\rm op}\le1\). Moreover
\[
   \|hP^{1/2}\|_F^2
        \le 2\|AP^{1/2}\|_F^2+2\|B\|_F^2
        \le 6\mu,\qquad
   \|A^\dagger B\|_F^2\le2\mu .
\tag{6}
\]
To see the first inequality, use \(\|A^\dagger\|_{\rm op}\le1\) and \(\|P^{1/2}\|_{\rm op},\|B\|_{\rm op}\le1\). The pairing coefficient array of \(L\) as a real Majorana quadratic is bounded in Frobenius norm by a fixed multiple of \(\|A^\dagger B\|_F\): substitute \(a=(c_0+i c_1)/2\) on each mode, and use the fixed-dimensional unitary real/complex basis change on coefficient pairs. Equivalently, each complex coefficient contributes to at most four real Majorana products and each affected pair has a bounded number of sources. Thus (4) controls the positive occupation-weighted number part and the unweighted pairing part by the **same mean**. The scalar in (5) disappears on centering.

## 2. Transfer estimate for arbitrary local parity inputs

We give the extension of the excitation-sector argument from [the passive weak-cat paper](FactorPassiveWeakCatTransitions.md) and [the active four-mode paper](FactorFourModeActiveDeterministicTransitions.md) needed for (3). The term “excitation” here means a component orthogonal to a local reference **state**, not physical occupation.

Let \(\psi\) be the fixed-parity product in the proof frame. At each block resolve the local Hilbert space into its reference ray and its orthogonal complement. A support \(S\) is the tensor sector in which exactly the sites of \(S\) are in the complement; its size is the excitation count. Let \(E_{\le m}\) project onto sectors of size at most \(m\). A quadratic changes the count by at most 2. We will use
\[
\begin{split}
 \|(d\Gamma(h)-\langle d\Gamma(h)\rangle)E_{\le m}\|
     &\le C_b(m+1)\big(\|h\|_{\rm op}+\|hP^{1/2}\|_F\big),\\
 \|(L-\langle L\rangle)E_{\le m}\|
     &\le C_b(m+1)\|\kappa\|_F ,
\end{split}
\tag{7}
\]
where \(\kappa\) is the real skew coefficient array of \(L\). At the reference itself the first bound sharpens to
\[
       \|(d\Gamma(h)-\langle d\Gamma(h)\rangle)\psi\|
          \le C_b\|hP^{1/2}\|_F .
\tag{8}
\]
That sharpening is necessary to bound the variance by \(\mu\) even when \(\mu\) tends to zero.

A few signs and weights are important in establishing (7)–(8). A local varying parity \(e_j\) of its reference can be absorbed into relative site parity \(e_j\Pi_j\): now the reference has relative even parity, a particle-changing local vector is relative odd, and the remaining fixed prefix signs conjugate the coefficient arrays by a diagonal sign matrix. Norms and the diagonal weights are unchanged. By (3) the local vectors \(a_a\psi_j\) have orthogonal Gram weights \(p_a\), and \(a_a^\dagger\psi_j\) have orthogonal Gram weights \(1-p_a\). More generally the corresponding local linear maps are contractions by CAR. This is why the estimate uses the mode-weighted \(\|hP^{1/2}\|_F\), not just a block-constant occupancy bound.

**Passive part.** Consider a fixed starting support of size \(m\). To excite two new sites \(i,j\), the two directions of \(a_i^\dagger a_j\) give norm squares bounded, up to a factor 2 for adding them, by \(\|h_{ij}P_j^{1/2}\|_F^2+\|h_{ji}P_i^{1/2}\|_F^2\). This uses the local Gram weights in the two new factors; all prefix parity factors on old sites are unitaries. Summing over newly excited pairs costs at most \(2\|hP^{1/2}\|_F^2\) times squared input norm. A destination support has at most \(\binom{m+2}{2}\) such predecessors, so the \(+2\) norm is \(O_b(m+1)\|hP^{1/2}\|_F\). An onsite term on a new site obeys
\[
    \|d\Gamma(h_{jj})\psi_j\|
     \le \sum_{a\in j}\left\|\sum_{i\in j} h_{ia} a_i^\dagger\right\|\,
                                      \|a_a\psi_j\|
     \le\sqrt b\,\|h_{jj}P_j^{1/2}\|_F .
\tag{9}
\]
Subtracting its mean before creating the site's excitation is the same as projecting onto the complement of the reference, so (9) suffices for the onsite \(+1\) transfer. The square sum of these contributions is weighted as required. For a \(+1\) transfer with one old excited site staying excited, group the source vector array \(\{Q_S a_{i,a}Q_S u\}\) over its at most \(bm\) indices. Its Hilbert-space square sum is at most \(bm\|u\|^2\). Multiplying this array by the single-particle \(h\), using the target creation contractions on the new sites and a common norm-one prefix parity for each target site, bounds the square sum by \(bm\|h\|_{\rm op}^2\|u\|^2\). Reordering the reverse term uses \(h^T\) and the local annihilation maps instead, with the same bound. There are at most \(m+1\) predecessors at each destination of size \(m+1\), giving the stated linear transfer bound after their Cauchy–Schwarz factor.

For the unchanged support piece, centered means on all unexcited sites cancel. The restriction of \(d\Gamma(h)\) to \(bm\) modes has operator norm at most \(bm\|h\|_{\rm op}\), as does the sum of subtracted means in absolute value. The other size-preserving transfers swap a relative-odd defect at one site with a new odd defect. Fix the spectator relative-even excitation sites. The odd defects can be represented in a fermionic exterior power of the direct sum of odd local defect spaces, with at most one defect per site. Its CAR signs are exactly the relative prefix parities. Let \(U_+\) and \(U_-\) have local columns \(a_a^\dagger\psi_j\) and \(a_a\psi_j\), respectively, so both are contractions. The same-size swaps are the compression of the defect second quantization of
\[
          U_+ h_{\rm off}U_+^\dagger
              - U_- h_{\rm off}^{T}U_-^\dagger .
\]
To verify it, the reference-to-odd and odd-to-reference pieces of \(a_i^\dagger a_j\) give a defect creation followed by annihilation with \(U_+\), or its opposite order with \(U_-\). On distinct sites interchanging the latter gives the minus and transpose. Onsite blocks and even spectators are omitted from \(h_{\rm off}\); deleting the onsite part costs at most \(2\|h\|_{\rm op}\). Thus the norm on at most \(m\) defects is \(O(m)\|h\|_{\rm op}\). This describes all same-size terms. Negative transfers follow by adjoints. When \(m=0\) only the weighted \(+2\) and onsite \(+1\) contributions remain, proving (8).

**Pairing part.** This is the unweighted active bound of the four-mode proof, and its dimension constants work for general \(b\). For \(+2\), Cauchy–Schwarz in the bounded number of Majorana coefficients incident on a pair gives total squared output at most \(C_b\|\kappa\|_F^2\) on a single fixed support; the same predecessor count gives a linear-in-\(m\) factor. For \(+1\), besides onsite coefficients, sum over the at most \(m\) old sites interacting with each new site, then sum the squares over new sites. This costs at most \(C_b(m+1)\|\kappa\|_F^2\) before the at most \(m+1\) predecessor factor. For a stationary support there are only \(O_b(m^2)\) coefficients on the old sites and all unexcited means cancel. For swaps of odd defects, write \(W\) for the block map with local columns \(c_a\psi_j\) (norm at most \(\sqrt{2b}\)); the quadratic swap part is compressed defect second quantization of \(i W\kappa_{\rm off}W^\dagger\) up to the fixed normalization. Indeed the cross Majorana product gives \(d^\dagger(u_i)d(u_j)-d^\dagger(u_j)d(u_i)\), matching the real skew coefficients. This has norm \(O_b(m)\|\kappa\|_F\) in the sector. The adjoints and the finite list of possible shifts give (7) for the sum of sectors up to \(m\). This proof only uses definite local parity, not purity rank of any covariance or cat form.

## 3. Concentration and deterministic moment evaluation

Combining (6)–(8) yields, for a fixed-width-dependent constant,
\[
  \|(H-\mu)\psi\|\le C_b\sqrt{\mu},\qquad
  \|(H-\mu)E_{\le m}\|\le C_b(m+1)(1+\sqrt\mu).
\]
The first gives the variance bound in (1) after changing \(C_b\). The second gives exponential concentration: after \(j\) applications to \(\psi\) at most \(2j\) blocks are excited, and
\(\|(H-\mu)^s\psi\|\le[C'_b(1+\sqrt\mu)]^s s!\).
The \(2s\)-th spectral moment is the square of this norm, at most \([C'_b(1+\sqrt\mu)]^{2s}(2s)!\). Sum the even series for \(\cosh\) at a sufficiently small inverse scale \(1/[C_b(1+\sqrt\mu)]\), and use \(e^{|x|}\le2\cosh x\). The exponential moment is at most 3 after increasing \(C_b\). Markov's inequality gives the stated spectral tail. All these are statements about the input spectral measure, not the worst-case Fock operator norm.

The algorithm is particularly simple. Compute \(\mu=\langle H\rangle\) from the supplied covariance of the product (in its original coordinates) and the pullback of the number projections. If \(\mu=0\), \(H\) is nonnegative and the spectral measure is supported at zero. If \(\mu\) is above a sufficiently large fixed threshold, return zero: by (1) or just the variance bound,
\(\Pr[H\le\ell]\le C_b\mu/(\mu-\ell)^2\) for \(\mu>\ell\), below the error tolerance at that threshold. At \(\ell=0\), the one-sided variance bound also gives \(\Pr[H=0]\le C_b/(C_b+\mu)\) by conditioning on zero and nonzero outcomes. This screening does not inspect the exponentially many individual outcomes.

On the remaining instances \(\mu=O(1)\). Equation (1) then gives a uniform \(\langle e^{a|H|}\rangle\le M\) for some fixed \(a>0,M<\infty\). Choose a bounded continuous real function \(f\) equal to 1 for \(x\le\ell\), linear to zero on \([\ell,\ell+1]\), and zero for \(x\ge\ell+1\). On the nonnegative integer spectrum it is the accepted-count indicator exactly. By the elementary exponential-weight polynomial density proof in [the long-cat paper](FactorLongCatDeterministicTransitions.md), choose a fixed real rational polynomial \(p_*\) with \(\sup_x e^{-a|x|/2}|f(x)-p_*(x)|\) as small as needed. This density follows because a finite signed measure annihilating all monomials times the exponential weight would give an analytic Fourier transform after multiplication by the weight, with all derivatives zero. Thus the measure is zero. Fixed slack allows a search over rational polynomials with certified compact and tail error. Cauchy–Schwarz using the exponential moment gives
\[
      \big|\Pr[H\le\ell]-\langle p_*(H)\rangle\big|
           \le \sqrt M \sup_x e^{-a|x|/2}|f(x)-p_*(x)|.
\]
The degree and coefficients depend only on the fixed parameters. Expand \(p_*(H)\) into polynomially many words of bounded Majorana length, including scalar terms from (5) when relevant. Every word is a Jordan–Wigner Pauli product and has efficiently evaluable expectation on the original block product by tensor multiplication of constant-size local matrix elements. No covariance canonicalization is needed by the actual algorithm; it was used only to prove the moment inequality.

With exact rational Majorana gate actions and rational-complex local amplitudes/densities, these coefficient and moment calculations have polynomial bit complexity. The degree is fixed, the arrays are polynomial, and the local traces and all rational products have polynomial bit lengths. With effectively approximable entries, use the same polynomial bit precision and slack at the cutoff; the formula consists of fixed-degree polynomials in polynomially many bounded input entries and sums with polynomially large coefficients. Alternatively standard Gaussian gate rotations may be rationally rounded in their Majorana representation at inverse-polynomial precision and corresponding small spin-state error. The output can be clipped to \([0,1]\) without increasing error. The separate normalization of the proof's \(p_a\) in (3) does not create a numerical eigenvector or orientation requirement.

## 4. Local mixed inputs

The theorem extends as stated to mixed blocks commuting with local parity. For the estimates, purify each block of \(b_j\) modes with at most \(b_j+1\) ancilla modes, using a spectral decomposition whose eigenvectors have definite parity and pairing each with an orthonormal ancilla vector of the same parity. This is possible because each ancillary parity sector has dimension \(2^{b_j}\). The combined local purifications are pure and even on blocks of size at most \(2b+1\). No purification needs to be computed.

Embed data Majoranas with the ancillas following the data inside each block, and let the Gaussian unitary act only on the data algebra. Any Majorana word in the measured polynomials with an odd count on some data block has zero expectation both before and after the purification, by local (combined) parity. If each local count is even, all cross-block Jordan–Wigner prefixes cancel, and the expectation of the corresponding local data word equals its trace in the original reduced density. Thus all moments and the occupation-count probabilities agree in the purification. Apply (1) and (7) with the larger but fixed width, and compute the same polynomial expectations directly on the supplied mixed product using local traces. This includes arbitrary local mixtures of even and odd parity, not just a pure parity subtype.

## Comparison and validation

[Heo et al., arXiv:2609.40187v1, Theorem 7](https://arxiv.org/html/2609.40187v1) give a randomized additive estimator for arbitrary-weight number correlators for pure even **four-mode** product inputs under active Gaussian evolution, with efficient inverse-error dependence. The present statement is deterministic at each fixed accuracy, applies to arbitrary fixed block width and parity-commuting local mixed states, and also allows fixed tolerated counts of violations. It does not retain the earlier inverse-error bound or claim all other readout tasks of that work. The purely Gaussian and logarithmic-operator-weight calculations in that literature are compatible with the moment approach here. The new ingredient is the mean-controlled sector bound from the exact positive form \(\sum d^\dagger d\).

Run `python3 verify_factor_occupation_marginal_concentration.py` in normal Python, not with -O. Finite exact checks compare the transformed violation moments, the coefficient budgets (4)–(6) and parity-preserving purification. They are consistency tests, not a replacement for the concentration proof.

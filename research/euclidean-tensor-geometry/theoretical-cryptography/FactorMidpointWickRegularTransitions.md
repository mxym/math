# Midpoint Wick witnesses and deterministic regular-block fermionic transitions

**Theorem.** Fix the number \(b\ge4\) of modes per block, a regularity threshold \(\nu>0\), and an additive tolerance \(\eta>0\). Let \(|C\rangle\) and \(|D\rangle\) be products of arbitrary pure even states on \(k\) consecutive \(b\)-mode blocks. Suppose that on **one whole endpoint**, each local connected quartic pair matrix (defined below) on its \(\binom{2b}{2}\)-dimensional pair space has least singular value at least \(\nu\). There is a uniform deterministic polynomial-bit-time estimate to error \(\eta\) of the rank-one probability \(|\langle D|U|C\rangle|^2\) for any even fermionic Gaussian unitary \(U\). The other endpoint is unrestricted within the specified block product family; in particular it may include Gaussian or weakly non-Gaussian blocks. The exponent and constants may depend on \(b,\nu,\eta\); no polynomial dependence on inverse error or inverse regularity is asserted.

**Four-mode consequence.** Every pure even four-mode state is locally Gaussian-equivalent to \(\alpha|0000\rangle+\beta|1111\rangle\). Its local connected quartic pair matrix has least singular value \(4|\alpha\beta|^2\). Thus at \(b=4\) the norm condition can be replaced by \( |\alpha|^2,|\beta|^2\in[\gamma,1-\gamma]\) on each block of just one endpoint, for a fixed \(0<\gamma\le1/2\). There is no lower bound on these probabilities at the other endpoint. The theorem also covers even-length \(b\)-mode two-word cats with this one-endpoint condition. The zero-covariance four-mode theorem of [the paired-magic note](FactorFourModePairedMagicTransitions.md) has a sharper quantitative overlap bound in that subcase.

The proof uses a general reverse certificate: significant squared overlap of two Gaussian-rotated block products forces small total covariance and **connected** quartet differences, with bounds independent of the number of blocks. The key is to normal-order both witnesses at the *midpoint* covariance. This theorem is not a sampler, a bound for general observables, or a solution of P versus BQP.

## 1. Real Clifford coordinates and midpoint Wick ordering

For increasing two- and four-sets use Hermitian basis monomials
\[
 B_{ab}= i c_a c_b,\qquad
 B_{abcd}=-c_a c_b c_c c_d .
\]
Extend their indices by alternation. Define \(\Gamma_{ab}=\langle B_{ab}\rangle\) and \(X_{abcd}=\langle B_{abcd}\rangle\), and use Euclidean norms on increasing indices (so the norm of \(\Gamma\) is its exterior two-form norm, not the full skew-matrix Frobenius norm). Write
\[
 T_{abcd}=X_{abcd}-\operatorname{Pf}(\Gamma_{abcd}),
\]
where the Pfaffian is of the indicated four-by-four principal skew submatrix. This is the connected quartic tensor. Orthogonal Majorana changes transport \(\Gamma,X,T\) by their appropriate exterior powers. In a product of fixed local parity states, \(\Gamma\) is block diagonal and \(T\) is supported only inside individual blocks: cross-block quartets either have odd local counts (zero) or factor as \(2+2\) and are exactly cancelled by the Pfaffian.

For any real skew two-form \(W\) and increasing four-set \(I\), define
\[
 \mathcal B_I(W)=B_I-
    \sum_{ij\mid lm=\mathrm{pairing}(I)}\epsilon_{ij\mid lm}
       (W_{ij} B_{lm}+W_{lm}B_{ij})
    +\operatorname{Pf}(W_I)I_{\rm op}.
\tag{2}
\]
There are three pairings using increasing pairs, with signs \(+,-,+\) in the usual increasing four-coordinate order. Both orderings of a pair-of-pairs have the same alternating sign. The right side transforms equivariantly because its terms are exterior tensor contractions. The expectation of (2) in a state with covariance \(\Gamma\) is exactly
\[
 T_I+\operatorname{Pf}\big((\Gamma-W)_I\big).
\tag{3}
\]
This follows by the quadratic polarization identity of the four-by-four Pfaffian. If \(W\) is the midpoint of the covariances of two states, the last term of (3) agrees on those states: their offsets are opposites and the Pfaffian is quadratic.

## 2. Variance bounds for bounded-block products

Let \(d=2b\) real Majoranas per block. We use explicit, nonoptimal constants
\[
 V_2=4\binom{2d}{2},\qquad V_4=400\binom{4d}{4}.
\]
For a fixed-local-parity product state \(|u\rangle\) with covariance \(\Gamma_u\) and real coefficient vectors \(f\) on pairs and \(v\) on quartets, we claim
\[
 \left\|\left(\sum_J f_J B_J-\Big\langle\sum_J f_J B_J\Big\rangle_u\right)|u\rangle\right\|
      \le\sqrt{V_2}\|f\|_2 ,
\tag{4}
\]
\[
 \left\|\left(\sum_I v_I\mathcal B_I(\Gamma_u)
        -\Big\langle\sum_I v_I\mathcal B_I(\Gamma_u)\Big\rangle_u\right)|u\rangle\right\|
      \le\sqrt{V_4}\|v\|_2 .
\tag{5}
\]
The same claims hold for a Gaussian-rotated product by equivariance and invariance of the coefficient norm.

Here is the local excitation proof. In the tensor factors choose the one-dimensional input ray and its orthogonal complement, making orthogonal sectors indexed by the set of excited blocks. Each centered pair word gives a vector in exactly its touched-block sector, or zero: within one block this is simple centering, and with two blocks it flips both parities. Its norm is at most 2. For a centered quartet word at its own covariance, contractions in (2) are entirely within a block. With all four indices in one block centering suffices. For \(2+2\) indices, the word is the product of two locally centered pairs, so each of the two blocks is excited. For \(2+1+1\), the pair is locally centered and the two others are odd. For \(3+1\), every term, including contractions, is odd on both blocks. For \(1+1+1+1\), all four touched blocks are odd. Jordan–Wigner parity strings on untouched blocks act by scalars; on touched blocks they do not affect the orthogonality in the odd cases. In the centered even-pair factor they may multiply by the local parity, but both the state and its even descendant have the same parity. These are all partitions of four indices. Every such word has centered norm at most 20: its operator norm in (2) is at most \(1+6+3=10\), since covariance entries have modulus at most 1. Thus distinct touched sets are orthogonal. A touched set contains at most two blocks for a pair and four for a quartet; it therefore has at most \(\binom{2d}{2}\) or \(\binom{4d}{4}\) possible monomials. Cauchy–Schwarz separately on each touched set proves (4) and (5). No covariance spectral gap is assumed in these bounds.

For another Wick covariance \(W\), \(\sum v_I(\mathcal B_I(W)-\mathcal B_I(\Gamma_u))\) is a scalar plus a quadratic word. Its quadratic coefficient vector \(f\) obeys
\[
 \|f\|_2\le\sqrt6\,\|v\|_2\|W-\Gamma_u\|_2 .
\tag{6}
\]
Indeed at each coefficient on a pair \(J\), sum the terms with complementary disjoint pair, bounding by Cauchy–Schwarz, and then sum over \(J\): each four-set is counted by exactly six choices of \(J\). Combining (4), (5), (6) gives
\[
 \operatorname{sd}_u\left(\sum_I v_I\mathcal B_I(W)\right)
 \le \big(\sqrt{V_4}+\sqrt{6V_2}\|W-\Gamma_u\|_2\big)\|v\|_2 .
\tag{7}
\]

## 3. Overlap controls both observable discrepancies

For any two normalized vectors \(u,w\), Hermitian \(H\), and \(p=|\langle u|w\rangle|^2\), the standard-deviation inequality
\[
 \sqrt p\,|\langle H\rangle_u-\langle H\rangle_w|
 \ \le\ \sqrt{1-p}\big(\operatorname{sd}_u(H)+\operatorname{sd}_w(H)\big)
\tag{8}
\]
follows by splitting the left side times the overlap phase into two cross inner products, centered on the left and right state respectively. For each term the centered vector is orthogonal to its own state, so only the other state's orthogonal component of norm \(\sqrt{1-p}\) contributes.

Let \(u,w\) be Gaussian-rotated block products with maximum block size \(b\) and let \(g=\|\Gamma_u-\Gamma_w\|_2\), \(z=\|T_u-T_w\|_2\). Take in (8) the quadratic whose coefficient vector is \(\Gamma_u-\Gamma_w\); its expectation difference is \(g^2\), and (4) bounds both standard deviations. Next take the quartet with coefficient \(T_u-T_w\) and Wick reference \(W=(\Gamma_u+\Gamma_w)/2\). Its expectation difference is \(z^2\) by (3); each standard deviation is bounded by (7). If either norm is zero the corresponding conclusion is automatic, and otherwise divide to obtain, for \(p>0\),
\[
 g\le 2\sqrt{V_2}\sqrt{(1-p)/p},\qquad
 z\le 2\big(\sqrt{V_4}+\tfrac12\sqrt{6V_2}g\big)\sqrt{(1-p)/p}.
\tag{9}
\]
Thus thresholds depending only on \(b\) and tolerance separate a small-overlap region. By contrast, using raw quartets without connected subtraction retains spurious cross-block pair products; its variance on product states can grow with the number of untouched blocks.

## 4. Invert the regular pair spectrum and round the blocks

For a real four-form \(T\) define \(Q_T\) on the orthonormal increasing two-set basis by \((Q_T)_{I,J}=T_{I,J}\). Its pair-space transport is by \(\wedge^2 R\), and \(\|Q_T\|_F^2=6\|T\|_2^2\). Assume the regular endpoint is \(C\) (otherwise conjugate the transition and replace \(U\) by its adjoint). Its connected \(Q_{T_C}\) has range the full local pair subspace \(\mathcal W=\bigoplus_j\wedge^2\mathbb R^{d}_j\), since its local pair matrices have smallest singular value \(\ge\nu\). In contrast the other endpoint's \(Q_{T_D}\) may have smaller range, but that range is contained in \(\mathcal W\). After \(U\) the source range is \(\mathcal W_R=(\wedge^2 R)\mathcal W\). For \(z=\|(\wedge^4R)T_C-T_D\|_2\), the same pseudoinverse argument as in [the paired-magic estimate](FactorFourModePairedMagicTransitions.md) gives
\[
 L=\|(I-P_{\mathcal W})P_{\mathcal W_R}\|_F^2
 \le \frac{6z^2}{\nu^2}.
\tag{10}
\]
Only the source matrix is inverted; the other endpoint can be arbitrarily singular.

For completeness the rounded class is arbitrary block orthogonals, not just code-preserving ones. With normalized block masses \(w_{ij}=\|P_i R P_j\|_F^2/d\), the identity for \(\wedge^2\) block singular values gives \(L\ge \binom d2(k-\sum w_{ij}^2)\). Maximal weight assignment gives a sum of placed weights at least \(\sum w_{ij}^2\) by a Birkhoff decomposition. Orthogonal polar factors in the placed blocks cost no more squared distance than the displaced squared mass, as \((1-\sigma)^2\le1-\sigma^2\) for \(0\le\sigma\le1\). The assembled orthogonal map then has distance squared \(\le4L/(d-1)\). If its determinant is negative, its distance from \(R\in SO(dk)\) is at least 2; flipping one column raises distance by at most 2, so the determinant-positive solution has
\[
 \|R-R_0\|_F^2\le \frac{16L}{d-1}\le\frac{96z^2}{(d-1)\nu^2}.
\tag{11}
\]
A rational block Givens net with mesh \(1/k\) and a rational assignment achieve this up to an additional constant in distance, independently of \(k\). All local dimensions are fixed. The determinant correction is precisely the one used in the paired-magic proof.

## 5. Proof of the deterministic bit estimate

For fixed accuracy choose rational cutoffs on \(g^2,z^2\) so that (9) guarantees passage for \(p\ge\min(1,\eta)/8\). For a failed cutoff, return zero. All comparisons can use slack in the cutoff values and additional numerical error. For a passing instance, the hypotheses on the indicated source endpoint and (11) give a constant bound on the Majorana Frobenius distance to the rounded, even normalizer. The entries of \(\Gamma,T\) and their rotated arrays are polynomially computable: local even states have fixed size; exterior transport uses constant-size minors and at most \(\binom{dk}{4}\) output coordinates. This step uses only explicit finite tensor arithmetic.

Apply the bounded-distance procedure of [the long-cat estimate, §§3–4](FactorLongCatDeterministicTransitions.md). The proof there has two ingredients independent of the cat assumption. First, the relative even orthogonal map near identity in Frobenius norm has only constant rank of eigenangles near the negative real axis. Split that part via a spectral projector with fixed gap, lift its sign factor as a constant product of Majorana linear forms, and use the branch-safe skew logarithm for the rest. Second, the centered spin quadratic on an unrounded fixed-local-parity product has dimension-free exponential spectral moments: each interblock Majorana pair has odd local parity at its two endpoints, and a centered isolated local term factors to zero. The comparison with a real centered Gaussian quadratic in that proof therefore applies to the present arbitrary blocks. Approximate the spin exponential by a fixed-degree weighted polynomial on this input in norm, and evaluate the constant-degree Pauli-string matrix elements against the rounded target product, factor by factor. An even total block normalizer may include pairs of odd local maps; their Majorana strings contribute only known global signs on definite-parity products, and every output factor remains fixed local parity. It does not require local Gaussian outputs. The branch split, rational approximation, term count and precision estimates of the cited procedure are unchanged.

For definiteness one can take input an exact rational \(R\) and normalized rational-complex local amplitudes, or normalized amplitudes with polynomial-time evaluation to a requested bit precision. In the latter case, round each local state up to \(O(\eta/k)\) in norm to a normalized rational state of the same parity (use the rational stereographic grid of the constant-dimensional complex sphere, selecting the nearest point to sufficient precision). Use a smaller error also depending on \(\nu\); the covariances and local pair matrices are Lipschitz at fixed dimension, so the regular endpoint keeps gap at least \(\nu/2\). The product-state norm error is at most the sum of the local errors. An effectively computable Gaussian rotation list likewise rounds to an exact rational \(R\) by replacing its circle rotations; the resulting spin amplitude up to phase changes by at most a polynomial factor times the Majorana error, as in the long-cat proof. The indicated endpoint satisfying regularity can be supplied, or found under the promise by computing local smallest singular values to slack relative to \(\nu\). This gives a uniformly deterministic algorithm for fixed \(b,\nu,\eta\), with no supplied measurement records or random trials. It estimates the probability, not a global spin phase.

## 6. The regularity check for long and four-mode cats

For a normalized even-length cat \(\alpha|0^b\rangle+\beta|1^b\rangle\), use a local number rotation to take nonnegative coefficients. Write \(x=|\alpha|^2-|\beta|^2\) and \(a=2|\alpha\beta|\), so \(a^2=1-x^2\). The covariance is \(x\) times vacuum covariance. On two complete Majorana mode pairs, the raw quartic diagonal expectation is the product of two vacuum signs; Wick subtraction leaves this sign times \(a^2\). For \(b=4\) the additional off-diagonal contributions come from supported quartets with one Majorana per mode. They are \(a\) times the corresponding maximally paired-magic signs (all other entries vanish). At \(b\ge6\) a quartet cannot couple empty and full, so these cross terms are absent.

In four modes use the signed \(K_4\) pair classes from §1 of the paired-magic result. The global sign choice changes on switching from \(c_I\) to \(B_I=-c_I\), which does not affect singular values. One class consists of the four complete-mode pairs and all its off-diagonal magnitudes are \(a^2\). In each of the other six classes, a pair on two distinct modes is matched to the pair of the two complementary Majoranas on those same modes; their union is a complete double mode. Every other class member uses the two **other** modes: any union of type \(2+1+1\) is not a stabilizer support, and class pairs are disjoint. Thus the matrix after fixed sign-switching, up to overall sign, is a weighted complete four-vertex graph with a perfect matching of weight \(a^2\) and all four other edges of weight \(a\). The complete-mode class has singular values \(3a^2,a^2,a^2,a^2\); in the matching class the magnitudes are
\[
  a^2+2a,\quad a^2,\quad a^2,\quad 2a-a^2 .
\]
This is obtained from the all-ones vector, the two within-matching antisymmetric vectors, and the difference of the two matching constants. Hence the least singular value is \(a^2\), including \(a=0\) by continuity. In even \(b\ge6\) the complete-mode class is the \(b\)-vertex complete graph scaled by \(a^2\) and all other pairs split into signed \(2\times2\) matches (using the other coordinate on the same two modes). Again the least singular value is \(a^2\).

The canonical even four-mode two-word form follows by rotating a maximizing Gaussian overlap state to vacuum and varying through all two-particle Gaussian tangent directions, as detailed in the paired-magic note. Gaussian local changes just conjugate the connected pair matrix by an exterior orthogonal action. Thus neither the covariance nor the two-word form need be computed from a supplied local rotation for the four-mode consequence.

## Prior results and scope

[Amidi, Asadian and Moosavian, arXiv:2610.08723v1](https://arxiv.org/html/2610.08723v1) use connected Majorana quartets and a covariance-compatible commutant to identify hidden blocks in state learning, and their paired-magic result includes the special zero-covariance pair spectrum. Here the additional ingredient is an overlap-to-total-discrepancy estimate for general paired inputs based on midpoint Wick witnesses, followed by deterministic amplitude evaluation rather than learning. [Heo et al., arXiv:2609.40187v1, Theorem 6](https://arxiv.org/html/2609.40187v1) give a randomized estimator for fully unrestricted four-mode even products at both endpoints with efficient error dependence. The present estimator has a one-endpoint regularity promise and only fixed accuracy, but is deterministic, and uses a general regular connected-pair criterion. We do not claim arbitrary weak magic at both endpoints or priority over the established local cumulant and learning techniques.

Run `python3 verify_factor_midpoint_wick_witnesses.py` in the normal interpreter (not under -O). It checks exact local pair spectra, block excitation sector identities, midpoint means and overlap inequalities for rational small examples. Finite checks are not the proof of the scaling result.

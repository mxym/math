# A two-word Gaussian envelope and deterministic simulation with four-mode magic input

A local bound for an arbitrary *mixed* fermionic Gaussian state yields a global absolute-amplitude bound after sequential occupation conditioning. The resulting coefficient cutoff makes full Gaussian-outcome estimation deterministic and fully polynomial for products of arbitrary four-mode positive-parity states, without bounding the number of non-Gaussian factors.

## 1. Two occupation words

Let \(x,y\) be two occupation strings for one block, differing at \(m\ge4\) positions, and write \(p_x,p_y\) for their probabilities in any fermionic Gaussian state on that block (pure or mixed). Then
\[
                          \sqrt{p_x}+\sqrt{p_y}\le1.                 \tag{1}
\]
For the proof keep only the \(m\) differing positions: the two full probabilities are at most the corresponding marginal probabilities, and these marginals are Gaussian occupation probabilities. Flip selected local occupation bits to make the two marginal words vacuum and full. This is a Gaussian change of Majoranas (a physical Pauli bit flip acts by signs on Majorana operators), or simply a change of the two opposite pure reference covariances. The state remains in the Gaussian class. So consider \(m\) modes and put \(J=\Gamma_{\rm vac}\) and \(A=\Gamma J\), with \(\Gamma\) the covariance of the possibly mixed reduced state. Both \(\|\Gamma\|_{\rm op}\le1\) and \(J\) orthogonal hold. The two probabilities obey
\[
    p_-^2=\det((I-A)/2),\qquad p_+^2=\det((I+A)/2),
\]
for vacuum and full respectively, with the nonnegative roots. For clarity this identity follows directly from Wick: expand the joint product of local occupation projectors into products of \(Z\)'s. This is \(2^{-m}\operatorname{Pf}(\Gamma+J)\) for vacuum up to its convention-fixed sign, and the analogous \(\Gamma-J\) for full. In the Pfaffian expansion the \(J\) entries can only pick whole consecutive Majorana pairs. Square and use \(J^2=-I,\ \det J=1\) to get the determinant identities, including their singular cases.

Let
\[
          q_\pm=\frac{\|(I\pm A)/2\|_F^2}{2m}.
\]
We have \(q_++q_-=\frac12(1+\|A\|_F^2/(2m))\le1\). Arithmetic-geometric mean on the \(2m\) squared singular values gives
\[
        \sqrt{p_\pm}=\det((I\pm A)/2)^{1/4}
                 \le q_\pm^{\,m/4}\le q_\pm .
\]
The determinant displayed here is nonnegative by the probability formula; otherwise the AM–GM step bounds its absolute value. The last inequality uses \(m\ge4\) and \(q_\pm\le1\). Adding proves (1). This mixed-state formulation is essential when the unresolved other blocks are traced out.

Let \(\mathcal C\) consist of the product choices of one of two such words in each of \(k\) disjoint blocks, covering all modes. For any Gaussian measurement distribution \(p_G\), one has the stronger rectangular envelope
\[
                           \sum_{z\in\mathcal C}\sqrt{p_G(z)}\le1.     \tag{2}
\]
Indeed fix the occupation outcomes for a first block. Conditioned on any positive-probability specified number outcome, the remaining Gaussian state is Gaussian; unobserved modes can also be traced out in this class. Induct on blocks, using the factorization of each positive branch probability into its prefix probability and conditional suffix probability. The conditional suffix sum is at most one, then the outer two square roots sum to at most one by (1). Zero probability branches need no condition. This does not assume that the original distributions across blocks are independent. The same proof holds for single allowed occupation words in some blocks; the outer bound is then just \(\sqrt p\le1\).

The rectangular hypothesis cannot be replaced by “minimum Hamming distance four” alone. The product of four two-mode equal paired Gaussian states has amplitude \(1/4\) on all 16 patterns in which each pair is occupied together. The eight patterns with an even number of occupied pairs form a distance-four code but have total absolute amplitude two.

## 2. Fidelity and extent on these products

Let \(\Psi=\bigotimes_{j=1}^k(\alpha_j|x_j\rangle+\beta_j|y_j\rangle)\) with normalized factors of the two-word kind above, or the image of such a product under block Gaussian unitaries. The whole-word coefficients \(c_z\) are their products. For any pure Gaussian \(G\), (2) gives
\[
      |\langle G|\Psi\rangle|
       \le \max_{z\in\mathcal C}|c_z|\sum_{z\in\mathcal C}|\langle G|z\rangle|
       \le \max_{z\in\mathcal C}|c_z|.
\]
A dominant-word Fock state attains equality, and the Gaussian dictionary is invariant under the block Gaussian unitaries. In particular the squared Gaussian fidelity is
\[
                         F_G(\Psi)=\prod_j\max(|\alpha_j|^2,|\beta_j|^2).
\]
For the Gaussian extent, the explicit word expansion gives the upper bound \((\sum_z |c_z|)^2\). Use as a dual witness the sum of the support words with coefficients \(c_z/|c_z|\) (zero coefficients may be omitted). Its overlap with every Gaussian state has modulus at most one by (2), hence any Gaussian expansion has coefficient \(\ell_1\) norm at least its overlap with \(\Psi\), namely \(\sum_z|c_z|\). Thus
\[
                            \xi_G(\Psi)=\prod_j(|\alpha_j|+|\beta_j|)^2.
\]
The dictionary can include both parities. If the state is parity-definite and one restricts the dictionary to that parity, the equalities still hold when the local word pairs have the same parity and the Gaussian gauges preserve total parity. This is an extent statement, not an exact or approximate Gaussian **rank** statement.

Every positive-parity pure state on four modes is a block Gaussian image of such a two-word state with words \(0000,1111\). One elementary explanation of this known normal form is to rotate a maximizing pure Gaussian overlap to the vacuum. A nonzero two-particle coefficient then contradicts maximality, since the vacuum and that one two-particle word admit all normalized two-term Gaussian superpositions. Positive parity leaves only the full word after the weight-two coefficients vanish. A maximizing Gaussian exists by compactness and can be chosen in the positive sector. This agrees with the four-mode normal form in [Dias–König, Theorem 5.4](https://arxiv.org/abs/2307.12912). Consequently the two displayed formulas give fidelity and extent multiplicativity for any number of possibly different four-mode factors, as well as the larger two-word class.

## 3. Deterministic fully polynomial probability approximation

Consider the probability of a **single pure Gaussian projector** \( |G\rangle\langle G| \) on a state of the product class. The target can be specified by its exact covariance over a fixed represented number field. This includes one fully specified output word of a nonadaptive standard-form Gaussian circuit with a product of four-mode magic inputs, by propagating that word's covariance backwards through its Gaussian gates. We do not claim an estimate for an arbitrary sum over exponentially many output words or a simulator for an unrestricted adaptive computation.

First suppose the two-word blocks and their coefficients are supplied (in a fixed represented field). Choose a rational cutoff \(\tau>0\). Retain only \(|c_z|>\tau\); there are at most \(\tau^{-2}\) such strings by the product state's squared norm. They can be enumerated deterministically without visiting the other strings: follow the binary tree of word choices, precompute the product of the larger coefficient magnitudes on every suffix, and prune a prefix if its coefficient times that suffix bound is at most \(\tau\). Each visited unpruned prefix has at least one retained descendant. One can use exact squared magnitudes and compare to \(\tau^2\). Equation (2) makes the total omitted amplitude bounded by
\[
              \sum_{\text{omitted }z}|c_z|\,|\langle G|z\rangle|
                           \le \tau ,
\]
even when the omitted squared norm of the input is nearly one. This is why a low-excitation-set truncation or an extent-dependent runtime is not needed.

The retained amplitudes must be added with correct relative phases. These are available without fixing an absolute Gaussian phase. Find one string \(a\) with \(g_a=\langle a|G\rangle\ne0\) by successively choosing a positive-probability prefix (the heavier child can be used). Use the exact physical matrix-element Pfaffian query from [the covariance reconstruction note](FactorGaussianCovarianceTreeReconstruction.md), based on products of occupation projectors or computational matrix units. For normalized \(\rho_G=|G\rangle\langle G|\), the exact squared overlap of the retained input with \(G\) is
\[
             \frac{\left|\sum_{\rm retained} c_z\,\rho_G(a,z)\right|^2}
                  {\rho_G(a,a)} .
\]
Both the entries and the nonzero denominator have polynomial bit length over a fixed field; the calculation does not take a square root of a new algebraic number, and its cost does not depend on the inverse numerical value of the denominator. The true and truncated inputs have norm at most one, so amplitude error at most \(\tau\) gives squared-probability error at most \(2\tau\).

For arbitrary supplied positive-parity four-mode inputs, we can find a rational *approximate Gaussian gauge* deterministically in uniform polynomial bit time, without computing the exact maximizing Gaussian. In constant mode count every even Gaussian unitary up to phase is a product of a bounded number of Majorana plane rotations. Take a deterministic rational net of those products using exact rational points on the unit circle for the spin coefficients \(\cos\theta,\sin\theta\); two bounded charts of the rational circle parametrization suffice. A mesh of order \(\delta\) gives \( (1/\delta)^{O(1)} \) candidates, with the exponent depending only on four modes. Their Fock matrices and covariance rotations have rational complex and real entries, respectively. For each block choose the net element \(U_j\) maximizing the exact squared norm of the projection of \(U_j\Psi_j\) onto \(\operatorname{span}\{|0000\rangle,|1111\rangle\}\). The known exact normal form, net approximation in operator norm up to phase, and the projection residual imply that the omitted norm is \(O(\delta)\). Keep the projected two-word vector **without renormalizing**; this preserves the fixed entry field and gives a vector of norm at most one.

Transform the target covariance by the same product of \(U_j\)'s. The difference between the actual rotated product and the product of projections has norm at most the sum of block residuals by telescoping. Choose the per-block net tolerance \(O(\epsilon/k)\) and \(\tau=O(\epsilon)\) with sufficiently small fixed constants. Then both this state approximation and the heavy-coefficient truncation contribute total probability error at most \(\epsilon\). Every step is polynomial in the input size and \(1/\epsilon\); the exponent from four-mode net search is fixed, though not a practical runtime claim. The result is a deterministic additive scheme, not a uniform weak sampler or an unrestricted adaptive matchgate simulation. Adaptive complete branches are covered only if their target reduces to a specified pure Gaussian effect (or an explicit polynomial-size sum of such effects with controlled total weight).

## 4. Related claims and validation

[Dias–König](https://arxiv.org/abs/2307.12912), §§5–7, prove the two-factor four-mode Gaussian fidelity and extent identities by a different argument. [Cudby–Strelchuk v2](https://arxiv.org/abs/2307.12654v2), §5.4 Proposition 7, already **states** the any-number four-mode extent identity; their current [v4](https://arxiv.org/abs/2307.12654v4), §5, is organized differently and does not retain that section. This note makes no first-claim assertion for that extent identity or inference about why the revision changed. The direct mixed-state determinant proof, the absolute-amplitude envelope on products of two arbitrary words, their fidelity formula, and deterministic heavy-coefficient algorithm are the scope here. The counterexample to a distance-only support rule is independent of manuscript history.

[Heo–Reardon-Smith–Oszmaniec–Zimborás–Oh](https://arxiv.org/abs/2609.40187) obtain randomized polynomial additive estimation through variance control for products of four-mode states (Theorem 6 includes both product bra/ket and the Gaussian-bra special case; Theorem 7 includes arbitrary number correlators). The argument here deterministically sums only polynomially many large input coefficients and controls their discarded amplitude uniformly for the full Gaussian-outcome subcase. It does not derandomize their general two-product-state amplitude or arbitrary number correlators. [Recent Gaussian rank lower bounds](https://arxiv.org/abs/2610.03699) concern a different resource measure and do not follow from the extent formulas here. None of these restricted simulations resolves \(P\) versus \(BQP\).

The finite exact checker compares determinant overlaps with independent occupation Pfaffian inversion for 32 rational pure and mixed local covariances, verifies the two-state inequality and heavy-coefficient truncation on 80 coherent product tests, and verifies the distance-only counterexample. These finite checks do not implement the large constant-dimensional gauge net or substitute for the conditional Gaussian argument.

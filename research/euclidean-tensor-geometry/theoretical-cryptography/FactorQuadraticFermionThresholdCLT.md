# Variance-sensitive Gaussian approximation for quadratic fermion readout

**Theorem.** Consider any product of parity-commuting states on disjoint fermionic blocks of width at most \(b\), with no purity or Gaussianity assumption. Let
\[
       H=cI+\frac{i}{4}\sum_{a,d}K_{ad}c_ac_d,\qquad K^T=-K\ \text{real},
       \qquad \Lambda=\|K\|_{\rm op}.
\]
Write \(\mu=\mathbb E H\) and \(v=\operatorname{Var}(H)\) for the spectral law of \(H\) on the product. There are \(C_b,c_b>0\), independent of the number of modes and of the range of \(K\), such that
\[
  \Pr(|H-\mu|\ge t)\le C_b
       \exp\!\left[-c_b\min\left\{\frac{t^2}{v+\Lambda^2},\frac{t}{\Lambda}\right\}\right]
       \quad(\Lambda>0,\ t\ge0),
\tag{1}
\]
and, when \(v>0,\Lambda>0\),
\[
 \sup_x\left|\Pr\left[\frac{H-\mu}{\sqrt v}\le x\right]-\Phi(x)\right|
          \le C_b\left(\frac{\Lambda^2}{v}\right)^{1/8}.
\tag{2}
\]
Here \(\Phi\) is the standard normal distribution function. The latter bound is useful when the actual variance is large relative to the **single-particle** scale; \(\|H\|_{\rm op}\) may grow with system size and the coefficient matrix may be dense. If \(v=0\), the input spectral law is concentrated at its mean; if \(\Lambda=0\), the observable is scalar.

**Computational consequence.** Fix \(b,W\) and an additive error \(\eta>0\). After arbitrary active Gaussian evolution of this product family, the probability of **any specified integer threshold** for an occupation statistic \(\sum_j w_j n_j\), with integer weights \(|w_j|\le W\), has a deterministic polynomial-bit-time estimate to error \(\eta\). A threshold may move with the input, and differences give any specified interval probability. A fixed number of joint threshold conditions on the same readout are also allowed. This extends the fixed tolerated counts in [the preceding marginal algorithms](FactorOccupationBernsteinAndPrecision.md). It is not a many-coordinate joint sampler, does not allow a growing maximum weight in the fixed-accuracy time bound, and does not answer P versus BQP.

The main device is an auxiliary defect Fock space. The complete vacuum-to-one/two-defect action has exactly the original variance, but its unrestricted vacuum law is an independent sign sum. Its difference from the physical dynamics is small on low-excitation sectors even if the original variance is large.

## 1. Embed a pure reference in an unrestricted defect space

First take a product \(u=\otimes_j u_j\) of pure definite-local-parity references. At every local site split the physical basis into the reference, its same-parity orthogonal complement \(\mathcal E_j\), and the opposite-parity space \(\mathcal O_j\). A relative-even or relative-odd defect is an excitation into \(\mathcal E_j\) or \(\mathcal O_j\), respectively. Let \(M\) count excited sites on the physical tensor product, and \(P_m\) be its exact-\(m\) projector.

Represent the sitewise relative-even defects by the product of local spaces \(\mathbb C|0_j\rangle\oplus\mathcal E_j\), and allow the relative-odd defects to live in the entire exterior Fock space of \(\oplus_j\mathcal O_j\). Their tensor product is the enlarged space \(\widetilde{\mathcal H}\). Its **legal** subspace permits at most one odd particle at a site, and no even defect together with an odd one at the same site. Every physical configuration is embedded isometrically into the legal space by putting its odd local components in site order in the exterior factors. Call this isometry \(J\), its range projector \(\Pi\), and its reference image \(\Omega=Ju\), the joint defect vacuum. Total individual-defect count in the enlarged space agrees with \(M\) on the legal space.

Jordan–Wigner prefix signs are the exterior signs relative to the references. If a reference has physical parity \(\pi_j\), write its parity as \(\pi_j\) times relative parity; the remaining fixed prefix signs multiply the Majorana coefficient array by diagonal signs. Its operator norm is unchanged. A local odd operator, between the reference and opposite-parity part, is consequently represented by one-defect creation (its reference-to-odd column vector) and its adjoint for lowering. Even spectator sites contribute no relative sign.

Put \(H'=H-\mu I\). Its action on the reference consists of:
- one same-parity defect at a site, with vector \(e_j\in\mathcal E_j\) equal to the local quadratic acting on that reference after subtracting its local mean;
- two relative-odd defects at distinct sites, described by an exterior two-form \(\omega\) on \(\oplus_j\mathcal O_j\), with no onsite pair entries. The column map \(W_j\) from a local Majorana label \(a\) to its odd vector \(c_a u_j\) has operator norm at most \(\sqrt{2b}\). Thus, up to the fixed normalization of the quadratic, the skew array of \(\omega\) is \(i W K_{\rm off} W^T\) for the site-off-diagonal coefficient after the sign gauge. In particular its operator norm is at most \(C_b\Lambda\); deleting the diagonal blocks of \(K\) costs at most \(2\Lambda\).

The first claim holds because onsite terms preserve local parity and only their reference components contribute to the mean. For offsite terms each acted-on reference receives one odd operator, so both sites are excited; the exterior order gives exactly the listed signs and the skew form. Also \(\|e_j\|\le C_b\Lambda\) by the norm of a fixed-size local quadratic.

On the enlarged space define the self-adjoint, uncompressed operator
\[
    B=\sum_j\bigl(|e_j\rangle\langle0_j|+|0_j\rangle\langle e_j|\bigr)
          + B_\omega^\dagger+B_\omega,
\tag{3}
\]
where \(B_\omega^\dagger\) is exterior multiplication by \(\omega\). The first sum acts on the independent even sites, the second on the odd Fock space. Both kinds of creation on \(\Omega\) are legal and orthogonal. Hence
\[
        B\Omega=JH'u,\qquad
        v=\sum_j\|e_j\|^2+\|\omega\|_2^2.
\tag{4}
\]
The spectral law of \(B\) on \(\Omega\) is a sum of independent symmetric two-point variables. Each even site contributes \(\pm\|e_j\|\). For the odd part take the skew unitary congruence form of \(\omega\) from the Bernstein paper. The vacuum is unchanged by this one-particle change, and then each canonical pair evolves in the two-dimensional vacant/fully-paired space and contributes an independent \(\pm\lambda_a\), with weights the singular pair coefficients. Operators on distinct pairs commute and the vacuum is a tensor product in the paired order. Every such weight is at most \(C_b\Lambda\), and their squared sum including even sites is exactly \(v\).

## 2. Low-excitation estimates and the effect of the exclusion

We record two norm estimates. Write \(\widetilde P_m\) for exact total **individual** defect count in the enlarged space, and \(P_{\le m}=\sum_{j\le m}P_j\). Then
\[
 \|H'P_{\le m}\|\le C_b\bigl(\sqrt{(m+1)v}+(m+1)\Lambda\bigr),
\tag{5}
\]
and for each physical \(\xi\),
\[
 \|(BJ-JH')\xi\|\le C_b\Lambda\|(M+1)\xi\|.
\tag{6}
\]
The operators being compared have band width two in defect count.

First compare their **legal** transfers. In \(JH'J^\dagger\), the creation of two new sites is exactly the compression of the odd pair creation of (3), with previously occupied sites excluded by \(\Pi\). The onsite part that creates a new site is exactly the compression of the indicated even creation. Their adjoints match the corresponding destruction terms. These identifications use the same local reference columns as for the vacuum; on untouched spectator factors the only remaining operations are the corresponding graded signs. On the \(m\)-defect sector the norm of the odd creation is \(O(\sqrt{m+1}\|\omega\|_2)\) by the exterior pair bound of the Bernstein paper. Even creation has norm \(O(\sqrt{m+1}(\sum\|e_j\|^2)^{1/2})\), by Cauchy–Schwarz over at most \(m+1\) source supports of a resulting even occupation. These estimates hold also for the compressions. Thus this leading part uses \(v\), not the Frobenius norm of all entries of \(K\).

The remaining physical terms have norm \(O_b((m+1)\Lambda)\) on exact excitation count \(m\), for each of the possible changes in size. Here is the sector argument, included to specify its use of the operator norm:
- If one new site is excited while one old site remains excited, on fixed source support arrange the projected vectors \(P_S c_{i,a}P_S\xi\) at old sites as an array. Its squared norm is at most \(2bm\|\xi\|^2\). Multiplication by the single-particle coefficient matrix has operator norm at most \(\Lambda\), so gives a square-sum bound of \(O_b(m\Lambda^2)\|\xi\|^2\) over new sites after their local column-map contraction (norm at most \(\sqrt{2b}\)). The prefix of the new site is one common norm-one factor. A destination has at most \(m+1\) source supports, giving \(O_b((m+1)\Lambda)\) for the transfer. The reverse is its adjoint.
- For unchanged support, all centered reference means on unexcited sites cancel, and the remaining quadratic is supported on at most \(bm\) modes. Its norm is \(O_b(m\Lambda)\), by orthogonal two-by-two normal form of its real skew compression; the subtracted local means have the same bound in total.
- Other same-count transfers exchange one relative-odd defect for one at a new site. For fixed even spectators they are the compression of the defect number-preserving second quantization with coefficient \(i W K_{\rm off} W^\dagger\) up to the normalization. This follows because the old-to-new and new-to-old products on two distinct odd sites are \(d^\dagger(u_i)d(u_j)-d^\dagger(u_j)d(u_i)\). Its one-particle norm is \(O_b(\Lambda)\), implying \(O_b(m\Lambda)\) on \(m\) defects.

These arguments are the operator-norm pieces of [the Bernstein transfer proof](FactorOccupationBernsteinAndPrecision.md), applied to the full Majorana quadratic, with no occupation reference covariance premise. The signs are precisely the relative parity gauge and the exterior order above. Combining the leading and remaining transfers at fixed sizes, and noting orthogonality of outputs of different input sizes for one fixed shift, proves (5).

For (6) we must also bound the **illegal** leakage of \(B\) from a legal state. Destruction never creates an illegal state. Decompose the enlarged output into orthogonal sectors labeled by the set of sites with a collision (an even and an odd defect together, or two or more odd defects). Odd pair creation on a legal input creates at most two collision sites. Let \(P_i^{\rm occ}\) project onto legal inputs with any defect at site \(i\).

- For a single collision at \(i\), project the sum of all pair terms incident on \(i\), applied to \(P_i^{\rm occ}\xi\). In the odd Fock space this incident operator can be written \(\sum_{a\in\mathcal O_i} d_{i,a}^\dagger d^\dagger(w_{i,a})\), with \(w_{i,a}\) the relevant skew-form row (after reordering offsite factors). Its **full** operator norm is \(O_b(\Lambda)\) since each single creation has the norm of its one-particle vector, each row norm is at most the skew operator norm, and a block has only a fixed number of rows. A term hitting any second occupied site is removed by the projection. Orthogonality of the singleton collision labels and \(\sum_i\|P_i^{\rm occ}P_m\xi\|^2=m\|P_m\xi\|^2\) bound this leakage by \(O_b(\sqrt m\,\Lambda)\).
- For a collision pair \(\{i,j\}\), only the two-site term \(B_{ij}^\dagger P_i^{\rm occ}P_j^{\rm occ}\) can contribute. Its norm is \(O_b(\|\omega_{ij}\|_F)\), by summing its fixed number of coefficient magnitudes. The pair labels are orthogonal. For any old occupied set \(S\) of size \(m\), \(\sum_{i<j\in S}\|\omega_{ij}\|_F^2=O_b(m\Lambda^2)\), from the row norm bound of the skew coefficient. Therefore the diagonal operator \(\sum_{i<j}\|\omega_{ij}\|_F^2 P_i^{\rm occ}P_j^{\rm occ}\) has norm \(O_b(m\Lambda^2)\) on this sector. This gives the same \(O_b(\sqrt m\,\Lambda)\) leakage for two collisions.
- An illegal even creation adds an even defect at a site already containing an odd one. Its collision site label is unique; use its bounded local norm and \(\sum_i\|P_i^{\rm occ}P_m\xi\|^2=m\|P_m\xi\|^2\) again.

These projections do not assume that a collided odd vector is nonzero; any Pauli-blocked creation simply vanishes. Add the three illegal norms and the legal mismatch \(O_b((m+1)\Lambda)\). For each shift \(r\) of total individual-defect count, different input sizes have orthogonal destinations, including illegal configurations. Squaring the norm for each shift and summing the fixed shifts proves (6).

As a useful first consequence of (5), iteration from \(u\) gives for every integer \(s\ge1\)
\[
    \|(H')^s u\|\le [C_b(\sqrt{s v}+s\Lambda)]^s .
\tag{7}
\]
Each step has at most twice its index in defects. Square (7) for the even spectral moments and optimize Markov's inequality with \(s\) a small multiple of \(\min\{t^2/(v+\Lambda^2),t/\Lambda\}\). Increase the constant for small \(s\). This proves (1), strengthening the preceding mean-based tail; no measurement limit or asymptotic relation between mean and variance is needed.

## 3. Quantitative normal approximation

By scaling the observable assume \(\Lambda=1\) and \(v\ge1\); the remaining small positive variances satisfy (2) by a sufficiently large constant. Consider the physical evolution \(u(t)=e^{itH'/\sqrt v}u\). Its sector occupation moment
\[
      f(t)=\langle u(t),(M+1)^2u(t)\rangle
\]
obeys
\[
      |f'(t)|\le C_b\bigl(f(t)^{3/4}+v^{-1/2} f(t)\bigr).
\tag{8}
\]
Indeed compute the commutator at sizes differing by at most two. The difference of square weights is \(O(m+1)\). The transition norm of \(H'/\sqrt v\) from size \(m\) is \(O_b(\sqrt{m+1}+(m+1)/\sqrt v)\) by (5). Bound the product of the two sector vector norms by their square sum divided by two; weights of neighboring valid sizes are comparable. The resulting sums are \(O(\langle(M+1)^{3/2}\rangle+v^{-1/2}\langle(M+1)^2\rangle)\). Hölder gives the first term of (8). Since \(f(0)=1\), applying the differential inequality to \(f^{1/4}\), and likewise for negative time, yields
\[
   \|(M+1)u(t)\|=f(t)^{1/2}
           \le C_b(1+|t|)^2 e^{C_b|t|/\sqrt v}.
\tag{9}
\]
This bound involves the actual normalized quantum trajectory, not a restriction to a fixed-size sector during evolution.

Use Duhamel with the two unitary evolutions and the isometry \(J\):
\[
 \left\|e^{itB/\sqrt v}\Omega-J e^{itH'/\sqrt v}u\right\|
    \le \frac{1}{\sqrt v}\int_0^{|t|}
         \|(BJ-JH')u(\operatorname{sgn}(t)s)\|\,ds
    \le \frac{C_b(|t|+|t|^3)}{\sqrt v}e^{C_b|t|/\sqrt v}.
\tag{10}
\]
Use (6) and (9). Taking matrix elements with the vacuum gives the same bound on the difference of the two characteristic functions.

The independent signs for \(B\) have bounded weights \(a_j\), with \(\sum a_j^2=v\). For \(|t|\le T=v^{1/8}\) and \(v\) large enough in terms of \(b\), all \(t a_j/\sqrt v\) lie in \([-1/2,1/2]\). There \(\log\cos y=-y^2/2-E(y)\), \(0\le E(y)\le C y^4\). Hence
\[
 \left|\prod_j\cos(t a_j/\sqrt v)-e^{-t^2/2}\right|
     \le C_b \frac{t^4}{v}e^{-t^2/2},
\]
since \(\sum a_j^4\le (\max a_j^2)v\). Apply [Esseen's smoothing inequality](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5654-11511_2006_Article_BF02392223.pdf) against the normal CDF, with bounded density. Its error bound is a universal multiple of the characteristic-function discrepancy integral \(\int_{-T}^T|\phi(t)-e^{-t^2/2}|/|t|\,dt\) plus \(O(1/T)\). The sign-sum part contributes \(O_b(1/v)\), and (10) contributes \(O_b((T+T^3)/\sqrt v)\) since \(T/\sqrt v\le1\). With \(T=v^{1/8}\), this is \(O_b(v^{-1/8})\). Scaling back proves (2). No optimal exponent is claimed.

The extension to blockwise mixed states commuting with parity is by the parity-matched purification of [the occupation-marginal proof](FactorOccupationMarginalConcentration.md): attach a bounded local ancilla to obtain a pure definite-parity product and embed the original quadratic on the data subalgebra. Its coefficient matrix adds zero directions, so the operator norm is unchanged; all spectral moments and the distribution are unchanged by the parity argument there. The constants used above then depend only on the fixed enlarged width.

## 4. Deterministic arbitrary-threshold algorithm

Pull back the weighted count through the supplied Gaussian unitary to get \(H=cI+(i/4)c^T Kc\). In the occupation basis each mode contributes an independent coordinate two-by-two coefficient of magnitude \(|w_j|\); conjugation by the real orthogonal Majorana action preserves the operator-norm bound \(\Lambda\le W\). Its spectrum is on the integer lattice even when some weights are negative. Compute \(\mu,v\) in deterministic polynomial bit time: first and second moments of the quadratic require only constant-length Majorana words. Their expectations factor as fixed-size local traces of Jordan–Wigner Pauli words. All computation is in the original input basis, without constructing the enlarged Hamiltonian.

Let \(\ell\) be the specified threshold integer. If \(v\) exceeds a fixed cutoff depending on \(b,W,\eta\), (2) is within the desired error budget, and we output the normal CDF at \(z=(\ell-\mu)/\sqrt v\) to the allotted accuracy. The threshold can be arbitrarily far from the mean; the normal tails clip to 0 or 1 outside a fixed standardized window. The standard numerical CDF at fixed accuracy uses only polynomial-bit arithmetic (one can integrate its density to fixed resolution on a fixed bounded interval). If \(v\) is at most the cutoff and \(|\ell-\mu|\) is larger than a suitable fixed constant, return the corresponding endpoint 0 or 1 by the variance inequality or (1). In the remaining case \(v=O(1)\), \(|\ell-\mu|=O(1)\). By (1), \(X=H-\ell I\) has a uniform \(\langle e^{a|X|}\rangle\) for a fixed \(a>0\). On its integer spectrum, the indicator of being nonpositive is exactly the continuous function that equals 1 on \((-\infty,0]\), decreases linearly to zero on \([0,1]\), and remains zero thereafter. By exponential-weight polynomial approximation as proved in [the long-cat note](FactorLongCatDeterministicTransitions.md), choose a fixed-degree rational polynomial approximating this function in weighted supremum norm; the uniform exponential moment makes its expected error arbitrarily small at the fixed parameters. Evaluate its expectation on \(X\) by the constant-degree Majorana expansion. No approximation of the discontinuous step on the real line has been assumed; the integer spectral spacing is used in this low-variance branch.

Use fixed slack at the mean and variance cutoffs when inputs are effectively approximable, and clip output probabilities to \([0,1]\). First and second moments are fixed-degree expressions in polynomially many bounded input coefficients; enough inverse-polynomial precision controls large-value cancellation in computing \(v\). In the large-variance branch the standardized argument is stable on its clipped window. The small-variance polynomial's fixed degree permits inverse-polynomial per-term errors even when \(H-\ell I\) has matrix coefficients or a scalar shift of polynomial magnitude. These give uniform polynomial bit time for the stated fixed parameters. Interval probabilities are differences of two thresholds with corresponding slack. This does not estimate all univariate bins at a simultaneously vanishing error in the same fixed polynomial exponent, and does not produce a many-variable sample.

### A fixed number of joint threshold conditions

The same conclusion holds for the simultaneous truth of any fixed number \(r\) of such conditions on the **same** occupation output, and hence also their fixed Boolean combinations. No covariance nondegeneracy or independence between the \(r\) counts is needed. To see this, replace each indicator by a polynomial with small error in \(L^r\) in the joint output law (where any norm of a single-coordinate function uses just its marginal). A far-from-mean threshold is approximated by its constant using Chebyshev with a smaller fixed tolerance. For small variance and near threshold, use the integer-lattice function above and approximate in exponential-weight norm with exponent \(a/r\), making the error small in \(L^r\). For large variance and a bounded standardized threshold, use a continuous ramp on a small fixed standardized window around that threshold. The ramp and the indicator differ only in that window; (2) bounds its probability by the normal bounded density times the window width plus twice the CDF error. Choose both contributions small enough for the \(L^r\) error budget. Equation (1) gives a uniform fixed-rate exponential moment of the standardized and boundedly shifted variable when \(v\) is large, so a fixed-degree exponential-weight approximation of the ramp again gives small \(L^r\) error. Its argument is the normalized distance to the supplied threshold, so one fixed ramp polynomial suffices in this branch.

All these polynomials have \(L^r\) norm at most \(1+\varepsilon\) when their indicator errors are at most \(\varepsilon\). The telescoping expansion for the product error, followed by Hölder with \(r\) factors, bounds the expectation error by \(r\varepsilon(1+\varepsilon)^{r-1}\). The counts commute because they use the same output measurement, so this is an ordinary joint probability expectation. The product of the fixed number of fixed-degree polynomials is still a sum of polynomially many bounded-length Majorana words. Complementing or subtracting a fixed family of intersections handles the indicated Boolean combinations with slack. This joint extension does not cover a growing number of threshold conditions.

## Context and tests

[Esseen's classical smoothing paper](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5654-11511_2006_Article_BF02392223.pdf) supplies the smoothing estimate. Gaussian full counting statistics have exact determinant and Pfaffian forms [Klich, arXiv:1403.7824](https://arxiv.org/abs/1403.7824); those do not require the present non-Gaussian block argument. [Ivanov and Gurvits, arXiv:1904.06069](https://arxiv.org/abs/1904.06069) examine exact full-counting-statistics generating functions of free particles on product states, including hardness regimes, not this fixed-accuracy threshold statement. [Cramer et al., arXiv:2605.03829](https://arxiv.org/abs/2605.03829) study quantum Berry–Esseen bounds for local lattice Hamiltonians and finite-correlation states; here locality of the coefficient matrix is not assumed, and the setting instead uses a bounded-width product and a quadratic observable. [Heo et al., arXiv:2609.40187v1](https://arxiv.org/html/2609.40187v1), §VIII, treat randomized approximate binned and number readout on four-mode products with different accuracy dependence and, for binned sums, polynomially bounded ranges. We claim neither identical coefficient scope nor that our explicit exponent in (2) is optimal.

Run `python3 verify_factor_quadratic_fock_clt.py` in normal Python (not with -O). Exact checks cover the vacuum variance identity, legal/illegal creation and low-degree comparison on rational fixtures. The large-variance claim is proved by the transfer and smoothing argument, not inferred from finite numerical distributions.

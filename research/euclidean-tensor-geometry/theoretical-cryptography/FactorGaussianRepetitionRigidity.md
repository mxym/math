# Average leakage rigidifies Gaussian gates on Fock repetition codes

**Theorem.** Fix an even number \(b\ge4\) of modes per block and \(k\ge1\) equally sized, consecutive blocks, so \(N=bk\) modes in all. The \(2^k\) logical basis words are the occupations that are all empty or all full on each block. Let \(P\) project onto their span \(\mathcal C\). For an even fermionic Gaussian unitary \(U\), assume only the average computational-basis leakage bound
\[
\epsilon=2^{-k}\sum_{x\in\mathcal C_{\rm basis}}\bigl(1-\|P U|x\rangle\|^2\bigr)\le 2^{-18}.
\]
There is a logical unitary \(L\) made of a permutation of whole blocks and independent two-word phase gates and flips on the blocks, such that
\[
 \|PUP|_{\mathcal C}-L\|_{\rm op}\le30720\,\epsilon,\qquad
 \|(I-P)UP\|_{\rm op}^2\le61440\,\epsilon .
\]
The constants are independent of \(k\) and \(b\). At zero leakage this classifies the exact logical action, and at the Majorana level the exact normalizer is precisely the set of signed complex-structure block permutations. The linear order of the compressed error cannot in general be improved, even at \(k=1,b=4\). Odd-length blocks are excluded intentionally: their fermionic block swap already violates the logical conclusion at zero leakage.

This is a restricted obstruction to implementing logical entangling gates by Gaussian dynamics with near-preservation of this code. It is not a statement about adaptive measurements, supplied non-Gaussian resources, other encodings or universal computation, nor an equality or separation involving P and BQP.

## 1. Gaussian tools and the large good set

Use Majorana covariances \(\Gamma_{ab}=i\langle c_a c_b\rangle\) for \(a\ne b\), zero on the diagonal. Let \(J_j\) be the vacuum complex structure on block \(j\), extended by zero, and let \(P_j=-J_j^2\) be its real Majorana coordinate projector. Thus \(\|J_j\|_F^2=2b\) and the Fock covariance on the sign word \(s\in\{\pm1\}^k\) is \(\Gamma_s=\sum_j s_jJ_j\), with \(+1\) for vacant. Write \(R\in SO(2N)\) for the action \(U^\dagger c_a U=\sum_l R_{al}c_l\).

The disjoint two-word envelope in [the companion proof](FactorFermionicTwoWordEnvelope.md) applies here: on every block the two words differ in \(b\ge4\) occupations. Thus for every pure Gaussian state its absolute amplitudes over all these codewords sum to at most 1. In particular the compression of any even Gaussian unitary has every row and column absolute sum at most 1, using the adjoint for rows. If column \(s\) retained squared mass \(1-e_s\), its largest entry has modulus \(a_s\ge 1-e_s\) since \(\sum |z_i|^2\le(\max |z_i|)\sum |z_i|\).

A second useful estimate is, for two pure Gaussian covariances \(\Gamma,\Gamma'\) and corresponding states,
\[
 |\langle G|G'\rangle|\le
 \exp\bigl(-\|\Gamma-\Gamma'\|_F^2/32\bigr).
\tag{1}
\]
In the application the second state is a Fock word. The Gaussian overlap identity gives \(|\langle G|G'\rangle|^4=\det((I-\Gamma\Gamma')/2)\); in the Fock case it is also the companion's vacuum/filled Pfaffian identity after flipping occupations. The matrix in the determinant is, after right multiplication by the orthogonal \(\Gamma'\), equal to \((\Gamma+\Gamma')/2\). Its mean squared singular value is \(1-\|\Gamma-\Gamma'\|_F^2/(8N)\). AM–GM on the \(2N\) squared singular values and \((1-t)^{N/4}\le e^{-Nt/4}\) prove (1).

Let \(G=\{s:e_s\le1/16\}\). Its complement has uniform probability \(\eta\le16\epsilon\). For each \(s\) in \(G\) let \(f(s)\) be its maximizing row, well-defined because an absolute sum is at most 1 and \(a_s\ge15/16\). By (1) and \(-\log(1-e_s)\le 2e_s\),
\[
 D(s)=\frac{\|R\Gamma_sR^T-\Gamma_{f(s)}\|_F^2}{2b}
       \le \frac{32}{b}\,e_s\qquad(s\in G).
\tag{2}
\]
We do not assume that the maximizing rows define a permutation on the bad set. In fact no data about that set are used.

## 2. From the good set to a signed permutation

Project the orthonormal families \(RJ_jR^T/\sqrt{2b}\) onto the span of \(J_i\); let \(A_{ij}=\langle J_i,RJ_jR^T\rangle_F/(2b)\). This real square \(k\times k\) matrix is a contraction, both in row and column norms. Let \(r(s)\) be the squared normalized Frobenius norm of the component of \(R\Gamma_sR^T\) perpendicular to that span. Then \(r(s)\) is the squared norm of a vector-valued linear function of \(s\), with
\[
 \mathbb E r=k-\|A\|_F^2,\qquad \mathbb E r^2\le3(\mathbb E r)^2 .
\]
For the second inequality write \(r=s^T M s\), \(M\succeq0\), and expand: \(\mathbb E r^2=(\operatorname{Tr}M)^2+4\sum_{i<j}M_{ij}^2\le3(\operatorname{Tr}M)^2\). Thus on deleting a fraction \(\eta\), Cauchy–Schwarz gives \(\mathbb E[1_G r]\ge(1-\sqrt{3\eta})\mathbb E r\).

For row \(a_i\) of \(A\) define the degree-two cube polynomial \(q_i(s)=(a_i\cdot s)^2-1\). For any degree-at-most-two real cube polynomial \(q\),
\(\|q\|_4\le3\|q\|_2\) under the uniform measure, so
\[
 \mathbb E[1_G q^2]\ \ge\ (1-9\sqrt\eta)\mathbb E q^2 .
\tag{3}
\]
For clarity the inequality follows from the noise multiplier \(T_\rho\) at \(\rho=1/\sqrt3\) having \(2\to4\) norm at most 1. Induct on variables: with last-variable decomposition \(T_\rho f=a+\rho s_k d\), the fourth-power mean is \(\mathbb E[a^4+6\rho^2a^2d^2+\rho^4d^4]\le(\|a\|_4^2+\|d\|_4^2)^2\), and induction on the two component inputs gives the claim. Apply this to \(T_\rho^{-1}q\), whose Fourier coefficients are multiplied by at most 3. This proves (3) by Cauchy–Schwarz.

By orthogonal projection, \(r(s)+\sum_i(a_i\cdot s-f_i(s))^2=D(s)\) on \(G\). There \(D(s)\le1/2\), since \(b\ge4\). Hence each \(a_i\cdot s\) differs from its sign target by less than 1 and \(|a_i\cdot s+f_i(s)|\le3\). We have \(\sum_i q_i(s)^2\le9D(s)\). The factors \(1-\sqrt{3\eta}\) and \(1-9\sqrt\eta\) both exceed \(1/2\) at the stated threshold. Taking uniform means in (2) and absorbing the bad set yields
\[
 k-\|A\|_F^2\le64\,\epsilon/b,\qquad
 \sum_i \mathbb E q_i^2\le576\,\epsilon/b .
\tag{4}
\]
For one row set \(u_i=\|a_i\|_2^2\) and \(m_i=\max_j|A_{ij}|^2\). Here \(1/2\le u_i\le1\) by contraction and (4). Directly expanding the cube polynomial gives
\[
 \mathbb E q_i^2=(1-u_i)^2+2\bigl(u_i^2-\sum_j A_{ij}^4\bigr)
 \ \ge\ 2u_i(u_i-m_i)\ \ge\ u_i-m_i .
\]
Combining with (4), \(\sum_i(1-m_i)\le640\epsilon/b\). In particular each \(m_i>1/2\). Since every column norm is at most 1, the maximizing column is unique and these columns are all distinct. Read the resulting matching as a permutation \(\pi\) of input blocks onto output blocks, with signs \(\sigma_j\) on their matched entries. The global (not per-block) squared residual is
\[
 D_0=\sum_j d_j^2,\quad d_j=\|RJ_jR^T-\sigma_jJ_{\pi(j)}\|_F,\qquad
 D_0=4b\sum_i(1-\sqrt{m_i})\le2560\,\epsilon .
\tag{5}
\]
This is why an average leakage premise can give a dimension-free conclusion. A bound on individual rows alone would allow errors accumulating with \(k\).

## 3. Round the Majorana action, then control the spin action

Let \(B_j=P_{\pi(j)} R P_j\) as a map between its \(2b\)-dimensional spaces and let \(o_j=\|(I-P_{\pi(j)})RP_j\|_F\). Squaring the signed structures in (5), using their operator norms 1, gives
\[
 2o_j^2=\|RP_jR^T-P_{\pi(j)}\|_F^2\le4d_j^2 .
\]
The first equality follows by tracing the two equal-rank projectors. Multiplying the residual in (5) on the right by \(R\) and restricting its blocks shows \(\|B_jJ_j-\sigma_jJ_{\pi(j)}B_j\|_F\le d_j\). The graded complex-linear projection
\[
 D_j=\bigl(B_j-\sigma_jJ_{\pi(j)}B_jJ_j\bigr)/2
\]
satisfies \(D_jJ_j=\sigma_jJ_{\pi(j)}D_j\), \(\|D_j-B_j\|_F\le d_j/2\), and \(\|D_j\|_{\rm op}\le1\). Also \(\|B_j^TB_j-I\|_F\le o_j^2\). Consequently
\(\|D_j^TD_j-I\|_F\le d_j+o_j^2\). By the threshold and (5), \(d_j\le1/4\), so this last bound is less than 1. The polar factor \(R_{0,j}=D_j(D_j^TD_j)^{-1/2}\) exists, retains the graded relation because \(D_j^TD_j\) commutes with \(J_j\), and obeys \(\|R_{0,j}-D_j\|_F\le\|D_j^TD_j-I\|_F\) by comparing singular values. This gives \(\|R_{0,j}-B_j\|_F\le(3/2)d_j+2d_j^2\le2d_j\). Assemble the orthogonal block permutation \(R_0\):
\[
 \|R-R_0\|_F^2\le\sum_j(o_j^2+4d_j^2)\le15360\,\epsilon .
\tag{6}
\]
Each anti-complex block has determinant \((-1)^b=+1\) in the standard block coordinates, every complex block is orientation preserving, and permuting \(2b\)-dimensional blocks also preserves orientation. Thus \(R_0\in SO(2N)\).

Its Gaussian lift \(U_0\) preserves the two-word code. In fact factor \(R_0\) into a pure coordinate block permutation, local complex-preserving block rotations, and (when needed) a local reflection of one real Majorana coordinate per mode in a block. The last operation is orientation preserving for even \(b\) and complements empty/full. Each local even lift is a genuine tensor-local operator in the ordered occupation basis, since an even number of Majoranas from that block cancel Jordan–Wigner prefixes. A pure block permutation has the usual occupied-fermion permutation sign; interchanging two occupied whole blocks gives \((-1)^{b^2}=1\). Therefore \(U_0|_\mathcal C\) has exactly the stated logical form (including its global phase). This also proves realizability of every such logical operation: relative phases come from local number rotations, flips and permutations from the indicated orthogonal maps.

It remains to avoid a dimension-dependent error when passing from \(R\) to its spin lift. Let \(R_0^TR=e^K\) with \(K\) the real skew principal logarithm. The right side of (6) is less than \(1/16\), so comparing eigenangles with their unit-circle chord lengths gives
\(\|K\|_F^2\le4\|R-R_0\|_F^2\le61440\epsilon\).
Up to an inessential global phase, \(U_0^\dagger U=e^{iH}\) for the corresponding Hermitian quadratic Majorana generator. In our convention one can take \(H=-(i/2)\sum_{a<c}K_{ac}c_ac_c\); reversing the orientation convention merely reverses the sign. The magnitude \( |K_{ac}|/2 \) of each coefficient matters below. These spin relations also follow directly by differentiating the Majorana conjugation formula.

On a codeword \(x\), let \(\mu_x=\langle x|H|x\rangle\). Intra-mode pairs are the only diagonal terms, so \(\mu_x\) is linear in the block signs; \(e^{i\mu_x}\) is a product of one-block phases. Each remaining pair flips exactly two distinct occupation bits, and there are at most four pairs reaching the same flipped word. By orthogonality of the flipped words and Cauchy–Schwarz,
\[
 \operatorname{Var}_x H=\|(H-\mu_x)|x\rangle\|^2
 \le4\cdot\frac14\sum_{a<c}|K_{ac}|^2\le\tfrac12\|K\|_F^2 .
\]
In the spectral measure at \(|x\rangle\), the mean of \(H-\mu_x\) is zero. The elementary estimate \(|e^{it}-1-it|\le t^2/2\) gives
\[
 |\langle x|e^{iH}|x\rangle-e^{i\mu_x}|\le\|K\|_F^2/4\le15360\,\epsilon .
\]
The absolute row and column sums of \(Pe^{iH}P\) are at most 1 by §1, and every diagonal modulus is at least \(1-15360\epsilon\); the off-diagonal part has operator norm at most \(15360\epsilon\) by its row/column norm bound. Adding the diagonal error proves the compressed estimate after multiplying back by \(U_0\). Finally
\(\|(I-P)UP\|_{\rm op}^2=1-\sigma_{\min}(PUP|_\mathcal C)^2\le 2\|PUP|_\mathcal C-L\|_{\rm op}\).
In particular **average** leakage controls the **worst coherent** leakage, not only the behavior of typical basis words.

If \(\epsilon=0\), (5) already implies the stated exact orthogonal classification. Conversely any signed graded block normalizer preserves the code by the local factorization above.

## 4. Sharp order and the parity restriction

For \(k=1,b=4\), take \(U=\exp(\theta c_a c_c)\) for Majoranas on two different modes. Its sine term flips those two occupations and lands outside the two-word code on either input. The compression is \(\cos(\theta) I\), \(\epsilon=\sin^2\theta\), and its distance to any logical unitary is at least \(1-\cos\theta\) for \(|\theta|<\pi/2\). This is \(\epsilon/(1+\cos\theta)\).

For odd \(b\ge5\) and \(k=2\), the number-conserving fermionic unitary exchanging the two blocks preserves the code exactly. It exchanges the logical bits and gives sign \((-1)^{b^2}=-1\) only when both are full; in other words it is logical SWAP times controlled-\(Z\). The four phases do not factor as one-block phases (their alternating product is \(-1\)), so the even-block logical conclusion fails. No implementation of actual cryptographic operations is considered.

## Scope and comparisons

- [Terhal and DiVincenzo](https://arxiv.org/abs/quant-ph/0108010) and [Knill](https://arxiv.org/abs/quant-ph/0108033) provide the matchgate/free-fermion simulation framework. [Dias and König](https://arxiv.org/abs/2307.12912), §3, give Gaussian overlap and phase-sensitive spin formulas used here at the covariance level.
- [Hebenstreit et al.](https://arxiv.org/abs/1905.08584) give universality from pure non-Gaussian resources. Such injection is not a Gaussian unitary almost preserving this whole code, so it is compatible with the theorem.
- [Fermionic quantum error correction is never free](https://arxiv.org/abs/2609.15059) studies resource requirements for encoding and recovery under error correction, not an average-to-worst bound on the compression of a fixed Gaussian gate on this specified code. The present lemma uses the particular product of disjoint two-word constraints and makes no general assertion about fermion codes.
- The companion establishes the disjoint two-word amplitude bound. The additional ingredients here are the average-to-total signed-block rounding and the variance-based spin phase step; we do not infer a bound on the full spin-space operator norm from the Majorana Frobenius norm.

Reproduction: run `python3 verify_factor_gaussian_repetition_rigidity.py` in the normal interpreter (not under `-O`). The checker uses exact rational spin, covariance and cube arithmetic for small consistency fixtures, for explicit sharp-order/odd-block examples and for cross-checking the constants. The proof supplies the all-size argument.

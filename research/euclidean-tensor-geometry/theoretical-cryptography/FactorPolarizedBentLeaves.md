# Additive quadratic-leaf costs of polarized phases, even for easy gap circuits

For phases \(\sum_i \langle u_i,Q_i(v_i)\rangle+q_2(u,v)\), where the \(Q_i\) are vector-valued quadratic maps on *separate* blocks and \(q_2\) is an arbitrary global quadratic, the minimum codimension of a single affine quadratic restriction is additive over the polarized blocks. The lower bound allows affine directions that mix every block. Applying it to a real, uniformly constructed family of two-diagonal-layer circuits gives the following separation:

* There are \(12m\) written path bits, a cubic phase, and a genuine Hadamard multiplier \(\Gamma=2^{3m}\).
* The two circuit choices have actual all-zero outcome probabilities \(1\) and \(1/4\), both computable by a direct signed elimination. No postselection is used.
* For **both** choices every affine quadratic leaf of the written phase costs at least \(4m\) independent guards. The bound is attained, including by a nonzero leaf, and there is no nonzero affine direction with an affine phase derivative.
* Every quadratic surrogate on an affine partition with all leaf codimensions below \(4m\) disagrees on at least \(1/8\) of the written paths. This defeats a physical-error certificate based just on that Hamming distance. It is not a lower bound on **signed** output approximation: even a globally quadratic but pointwise different surrogate has the correct observable in these examples.

The signed calculation is a standard bent-phase contraction; the result here is the exact arbitrary-affine leaf barrier and its polarized direct-sum explanation, not a general hardness or a new bent-function construction.

## 1. The exact polarized flat minimization

Use finite-dimensional binary vector spaces \(U,V\), a quadratic map \(Q:V\to U^*\), and
\[
 P(u,v)=\langle u,Q(v)\rangle+q_2(u,v).
\]
Write \(\beta(v,w)=Q(v+w)+Q(v)+Q(w)+Q(0)\), an alternating bilinear vector map, and let \(C(A)\) be the span of \(\beta(a,a')\) for \(a,a'\in A\subseteq V\). The least codimension of an affine flat on which \(P\) is quadratic is exactly
\[
 \min_{A\le V}\bigl(\operatorname{codim}_V A+\dim C(A)\bigr).
 \tag{1}
\]

For the lower bound, take a proposed leaf direction space \(W\le U\oplus V\), write \(A=\pi_V W\) and \(B=W\cap U\). The exterior cubic symbol does not depend on the translate. Evaluating it on one pure direction from \(B\) and any two lifts of \(a,a'\in A\) gives \(\langle b,\beta(a,a')\rangle\). If the leaf is quadratic this vanishes identically, so \(B\) annihilates \(C(A)\). Rank-nullity gives
\[
 \operatorname{codim}_{U\oplus V}W
  = \operatorname{codim}_V A+\operatorname{codim}_U B
  \ \ge\ \operatorname{codim}_V A+\dim C(A).
\]
For the upper bound take \(W=C(A)^\perp\times A\). On three of its directions the cubic symbol is the sum of the three choices of one \(u\) argument and the polarized pair of \(v\) arguments. All three vanish. Every translate of this \(W\) is quadratic. The same equivalence holds with \(q_2\) mixing all coordinates, since a quadratic term cannot change the cubic symbol.

Now let \(\beta=\bigoplus_i\beta_i\) on direct sums \(V=\bigoplus_i V_i,\ U^*=\bigoplus_i U_i^*\). Even if \(A\) is not a product, filter by the ordered block tails \(V_{\ge i}\). Let \(A_i=\pi_i(A\cap V_{\ge i})\), and likewise \(C_i=\pi_i(C(A)\cap U_{\ge i}^*)\). Every pair in \(A_i\) can be lifted to a pair in \(A\cap V_{\ge i}\), so \(C_i\supseteq C_{\beta_i}(A_i)\) because their polarization has support only in that tail. Hence
\[
 \dim A=\sum_i\dim A_i,\qquad
 \dim C(A)\ge\sum_i\dim C_{\beta_i}(A_i).
\]
This proves the sum of the individual minima is a lower bound in (1), with equality by direct sum of minimizers. It is a statement about this polarized cubic class; no additivity for general alternating three-forms is assumed.

A useful special case is a quadratic map on an \(s\)-dimensional binary space for which \(\beta(a,\cdot)\) has kernel exactly \(\langle a\rangle\) for every nonzero \(a\). Then (1) equals \(s-1\): if \(A\ne0\), fix \(a\ne0\) in \(A\), giving \(\dim C(A)\ge\dim A-1\), and a line \(A\) attains equality. If in addition the images of \(\beta\) span \(U^*\), the cubic form has zero contraction radical. Indeed for a direction with \(v\ne0\) its polarized form is detected by one \(u\) and one other \(v\) direction; for \(v=0,u\ne0\) it is detected by two \(v\) directions. Having zero contraction radical means no nonzero affine shift can make the derivative merely affine. It does not claim absence of more general Gaussian blocks.

## 2. Physical YES and NO instances at the same cubic-leaf minimum

Use \(K=\mathbb F_2[\omega]/(\omega^3+\omega+1)\), with binary trace \(\operatorname{Tr}\) and the nondegenerate bilinear pairing \(\operatorname{Tr}(ab)\). On \(K\) let \(\pi(v)=v^3\) and \(\pi^{-1}(p)=p^5\). They are inverse permutations, since on nonzero inputs \(3\cdot5\equiv1\bmod7\), and both are quadratic maps over the binary field. Their polar maps are respectively \(ab(a+b)\) and \(ab(a^3+b^3)\). For nonzero \(a\) the kernel in \(b\) is exactly \(\{0,a\}\), since cubing is injective. In each case \(\beta:\bigwedge^2 K\to K\) is an isomorphism: every nonzero 2-vector of a three-dimensional binary space is a wedge of an independent pair, and the formulas are nonzero on each. In particular both maps meet the conditions of §1 with \(s=3\).

For \(m\) copies of \(K\), with \(\pi\) applied coordinatewise, put
\[
 f(u,v)=\sum_i\operatorname{Tr}(u_i\pi(v_i)),\qquad
 \widetilde f(p,q)=\sum_i\operatorname{Tr}(q_i\pi^{-1}(p_i)).
\]
Let \(H_T\) be the real Hadamard matrix using the trace dual pairing of \((u,v)\) and \((p,q)\); this is the product of ordinary Hadamards and a binary linear change of basis. Summing over \(u\) in the transform of the normalized phase vector for \(f\) forces \(p=\pi(v)\). Consequently \(H_T\) maps that phase vector exactly to the normalized phase vector of \(\widetilde f\).

Use the all-zero-to-all-zero amplitude of the circuit: uniform preparation, diagonal \(D_f\), \(H_T\), diagonal \(D_{\widetilde f+h}\), and inverse uniform preparation. Take \(h_0=0\) or the dense cross-block quadratic
\[
 h_1(p,q)=\operatorname{Tr}\Bigl(\sum_i p_i\Bigr)
             \operatorname{Tr}\Bigl(\sum_i q_i\Bigr).
\]
This is a polynomial-size, uniform Clifford+CCZ construction (all phases have degree at most three and the trace forms have explicit binary coordinates). The written phase is
\[
 F_\epsilon=f(u,v)+\sum_i\operatorname{Tr}(u_ip_i+v_iq_i)
                       +\widetilde f(p,q)+h_\epsilon(p,q).
\]
With \(6m\) circuit wires and \(12m\) free path bits, the three normalized Hadamard stages give \(A_\epsilon=2^{3m}\mathbb E(-1)^{F_\epsilon}\). Equivalently, after the exact signed transform, \(A_\epsilon=\mathbb E_{p,q}(-1)^{h_\epsilon(p,q)}\), yielding \(A_0=1\), \(A_1=1/2\) since the two displayed nonzero parities are independent and balanced. Measuring all wires in the computational basis and accepting only the all-zero outcome gives probabilities \(1\) and \(1/4\), without postselection. Thus the raw bias difference \(2^{-3m-1}\) corresponds to a genuine constant decision gap. The two choices are deliberately easy under the Fourier calculation.

For the written phase, §1 applies to \(2m\) polarized blocks of cost two, with all trace pairings and \(h_\epsilon\) absorbed into the arbitrary quadratic. The exact best single-leaf codimension is \(4m\). This implies at least \(2^{4m}\) cells in a disjoint exact affine quadratic partition; a fixed guard chart realizes it by pinning \(v_i,p_i\) to cosets of the binary line \(\langle1\rangle\). In the flat choosing the line itself for all \(i\), averaging \(u\) forces \(p=v\), with conditional signed Gauss average \(2^{-m}A_\epsilon\), which is nonzero for both choices. The contraction radical remains zero, since the two constituent types have zero radicals and the symbols use disjoint blocks. This concerns the leaf/first-affine-shift model on the stated phase only. It is not a bound on gate simplification, on the cost of ignoring known zero leaves, or on every mathematically equivalent path representation.

## 3. Why a pointwise error bound cannot replace the signed calculation

Suppose one partitions the written space by affine leaves of codimension below \(4m\) and replaces each restriction by any quadratic Boolean phase. On every leaf the difference is a nonzero polynomial of degree at most three. Its relative weight is at least \(1/8\): the Reed–Muller minimum-distance argument writes it as \(a(x)+t b(x)\), then either removes the irrelevant bit \(t\), or counts at least one nonzero value of the pair over each nonzero value of \(b\), and inducts on degree. Therefore the surrogate differs on at least \(1/8\) of all paths. A certificate based only on the bound \(2|\Gamma|\times\) Hamming discrepancy cannot certify constant physical precision in this way. Likewise unresolved-volume pruning with only affine quadratic leaves of that cap can certify no positive resolved volume.

By contrast, small **physical signed error** is entirely possible without pointwise agreement. On the same \(12m\) written bits take a sum of \(3m+\epsilon\) disjoint quadratic pairs. Its signed mean is \(2^{-3m-\epsilon}\), exactly matching \(\mathbb E(-1)^{F_\epsilon}\), despite Hamming discrepancy at least \(1/8\). The surrogate here is justified by the bent Fourier identity, not found by a universal procedure or asserted from path agreement. This separates the two strengths of approximation without implying anything about the general \(P\) versus \(BQP\) question.

## Replay and scope

Run `python3 verify_factor_polarized_bent_leaves.py` in normal mode. It checks the polarized minimization by independently enumerating the projected spaces of 45 small mixed-coordinate examples and compares with full affine leaf search. It checks all finite-field derivatives, the actual 64-by-64 Hadamard action, the real 12-bit cubic amplitudes and nonzero leaves, and the signed-but-not-pointwise quadratic surrogates. The growing-family codimension and gap follow from the proofs above, not from extrapolating the small run.

The Fourier flatness and dual formula are the classical [Maiorana–McFarland construction](https://www.math.univ-paris13.fr/~carlet/chap-vectorial-fcts-corr.pdf) and also lie within the [decoded phase approach to normalized overlap](FactorRankDeficientFourier.md). Genuine shallow normalized cases need not have good raw local quadratic charts. This note distinguishes, rather than proposes as equivalent, those two simulation routes.

# Copy-syndrome sketches and coherent aggregation on physically normalized returns

The [quartic residual](FactorQuarticResidualPorts.md) contains exact equality projections between private ports and source path coordinates. A natural proposed shortcut is to replace all projections by a few hashed linear equations, subtract the resulting mean leakage, and retain the original signed amplitude. This note gives an exact test of that proposal on a **PromiseBQP-complete explicit circuit family**. The usual unbiased sketch has exponential variance and, more strongly, an exponentially coarse output lattice even if it is centered by polynomially many exact terms and an entire coherently matched sector. A different, coherent pairing cancels that sector before approximation and supplies exact Fourier bins and a normalized sampler of their squares. Neither method gives a deterministic estimator for the full signed sum.

## 1. A family with physical shifted syndromes and exact coefficient access

Let \(C\) be an explicit real \(H,\mathrm{CCZ}\) circuit with acceptance flag \(f\) on input zero, using the real-universal gate set discussed in [the signed-return reduction](FactorCubicCentroidReturn.md). Use two fresh zero wires \(b,a\), and let \(V\) first apply \(C\), then copy \(f\) to \(b\) and \(b\) to \(a\) by CNOT. Write each copy with \(H\,\mathrm{CZ}\,H\) on its target. Thus \(V\) has \(n\) three-port sign gates and two two-port sign gates. The target is
\[
 A=\langle0|V^\dagger Z_a V|0\rangle=1-2p_C.
\]
The usual PromiseBQP gap is \(|A|\ge1/3\), with opposite signs for the two cases. Gate descriptions may be kept compact relative to \(n+1\): cancel pairs of Hadamards on each wire between its encounters with a phase gate, and discard unused wires. These exact changes preserve \(C\), and the remaining gate and wire counts are \(O(n+1)\). There is no promise about the sample complexity of the circuit in the changed basis.

For a sign gate on \(r=2,3\) ports write \(g_r(y)=(-1)^{\prod_{j=1}^r y_j}\). A **copy syndrome** \(s_i\in\mathbb F_2^r\) replaces this sign table by \(g_r(y+s_i)\). Physically, on the private-copy implementation shift the marked true copies by the stated \(X\)'s before their diagonal operation and undo the \(X\)'s afterward before uncomputing the copies. The dummy copies fixed at one are not included among the syndrome bits. Every fixed syndrome results in an actual unitary \(V_s\); no probability of a postselection event divides the amplitude. Let \(m=3n+4\) be the number of bits in one half, and define the independent-half amplitude
\[
             F(s,t)=\langle0|V_t^\dagger Z_a V_s|0\rangle .
\tag{1}
\]
It is real, bounded by one, and \(F(0,0)=A\). In the copy equality form, \(s,t\) are independently shifted right-hand sides in the two lists of port constraints. The instance consists of the explicit source gate list, not queries to an unknown \(F\).

The normalized Walsh coefficients of a cell are
\[
 \beta_r(u)=\mathbb E_y g_r(y)(-1)^{u\cdot y}
   =\mathbf1_{\{u=0\}}-2^{1-r}(-1)^{u\cdot1^r}.
\tag{2}
\]
For each list \(u\) of chosen port characters, replace every sign gate by the product of the \(Z\)'s it selects, obtaining the local Clifford word \(K(u)\). Expanding the two independent lists in (1) gives the exact coefficient
\[
 c_{u,v}=\Big(\prod_i\beta_{r_i}(u_i)\beta_{r_i}(v_i)\Big)
              \langle0|K(v)^\dagger Z_aK(u)|0\rangle .
\tag{3}
\]
There is no sum over competing configurations in (3). Moving the Hadamards to the output yields phases \(\pm1\) and a product \(H^{h} X^{x(u)} Z^{z(u)}\) in a common local frame, with \(x,z\) linear in the port selections and the sign exponent quadratic. In particular the two halves have the same basis \(H^h\), and \(h_a=0\) because the only target gates on \(a\) in \(V\) were the two Hadamards around its last copy. The Clifford matrix element in (3) therefore belongs to \(\{0,\pm1\}\). It is computed in polynomial bit time directly from the ordered lists.

This is related to work on [group Fourier representations of Pauli paths](https://arxiv.org/abs/2410.13856) and [Hadamard fault masks](FactorCubicFaultMasks.md), but the masks here shift **diagonal-gate copy equalities**, not the Hadamard outputs. The results below use the particular exact arithmetic of (2).

## 2. Small linear constraint sketches cannot give physical additive estimates

Let \(G:\mathbb F_2^M\to\mathbb R\) be a real table, with unnormalized transform \(\widetilde G(\xi)=\sum_z G(z)(-1)^{\xi\cdot z}\). For \(L\) a \(k\times M\) binary matrix and \(q=2^k>1\), replace \(z=0\) by its sketch \(Lz=0\). The signed aggregate over that enlarged set is
\[
 Y_L=\sum_{Lz=0}G(z)=\frac1q\sum_{\alpha\in\mathbb F_2^k}\widetilde G(L^\mathsf T\alpha).
\]
If \(L\) is uniform over its matrices, the bias-corrected estimator
\[
 X_L=\frac{qY_L-\widetilde G(0)}{q-1}
    =\frac1{q-1}\sum_{\alpha\ne0}\widetilde G(L^\mathsf T\alpha)
\tag{4}
\]
is unbiased for \(G(0)\). For distinct nonzero binary \(z,z'\), \(Lz,Lz'\) are independent uniform words, so the exact variance is
\[
                 \operatorname{Var}(X_L)
                         =\frac{\sum_{z\ne0}G(z)^2}{q-1}.
\tag{5}
\]
No full rank of \(L\) is presumed. When coefficients have the explicit evaluator (3), each sketch uses only \(q\) polynomial-time calculations, even though its syndrome sum is exponentially long. The relevant variance is the **unnormalized** energy in (5), not the uniform average \(\mathbb E G^2\le1\).

### An exact arithmetic obstruction, not just a variance estimate

For (1) we take \(M=2m\), so \(\widetilde F(u,v)=2^{2m}c_{u,v}\). Since
\[
              2^r\beta_r(u)\in2\mathbb Z
\]
for every port block, (3) shows
\[
             \widetilde F(u,v)\in 2^{2n+4}\mathbb Z.
\tag{6}
\]
There are \(2n+4\) sign occurrences across the two halves. The absence of an extra normalization in the Clifford overlap is important. The lattice survives setting any selected Fourier coefficients to zero.

Let \(\mathcal D=\{(u,v):u=v\}\) be the whole matched set. Its total contribution at the zero syndrome is exactly zero. Indeed on the matched set the Clifford sign is \((-1)^{u_{a,\mathrm{last}}}\): the only phases on the \(a\)-wire before the central \(Z\) give \(H Z^{u_{a,\mathrm{last}}}H=X^{u_{a,\mathrm{last}}}\). The matched weight is a product of squared local \(\beta\)'s, and the final two-port table has all squared weights \(1/4\); summing over its final target bit cancels. The other cells have squared \(\beta\)'s summing to one.

Hence we can remove \(\mathcal D\) exactly in (3) without losing target value. Also allow removal of any polynomially many other Fourier characters (chosen by any algorithm) and add back their exact signed contribution \(b\) at zero. The matched set contributes nothing to \(b\); for the others,
\[
 |b|\le (\#\text{removed individually})\, (3/4)^{2n}(1/2)^4=o(1).
\]
Apply (4) to the remaining residual table. For **every** \(L\), its answer plus \(b\) lies in \(b+2^{2n+4}(q-1)^{-1}\mathbb Z\). If \(k=O(\log n)\), this lattice spacing grows exponentially. None of these candidate estimates is within \(1/4\) of a promised \(|A|\ge1/3\) for all sufficiently large \(n\): the lattice point \(b\) is too close to zero, and the others too far from \([-1,1]\). This is independent of random sampling. It also holds for medians or for arithmetic means of polynomially many such sketches with a common centered table, even with differing \(k\)'s bounded by \(K=O(\log n)\). Their possible denominators divide the sample count times \(\prod_{j=1}^K(2^j-1)\), which is \(2^{O((\log n)^2)}\) times polynomial. The conclusion does **not** apply to arbitrary nonlinear postprocessing, a different physical normalization or a procedure taking only the sign of a sketch.

### Significant unmatched leakage remains after removing the matched set

Fix a mismatch selecting only the control \(b\) at the last copy in one half and zero in the other, and select zero at the other copy in both halves. In the \(H/Z\) word the mismatch is a \(Z_b\) at an otherwise \(Z\)-basis end of the \(b\) wire: its only two preceding \(H\)'s are those in the earlier copy to \(b\). The two endpoint bit strings in the common basis are therefore equal for this mismatch. The marked source CCZ selections can now be any **matched** subset of the \(n\) source CCZ positions (take one fixed nonzero port word at each chosen position and zero elsewhere). These frequencies are not in \(\mathcal D\). For \(j=\lfloor n/2\rfloor\) chosen positions there are \(\binom nj\) frequencies with Clifford overlap of modulus one. Any one such frequency has
\[
 2^{m}|c_{u,v}|=(9/2)^n\,9^{-j}\ge(3/2)^n .
\tag{7}
\]
The two copy pairs have canceled their contribution to this displayed rescaling. Since \(\binom nj\) exceeds any polynomial, at least one of these characters remains after the allowed centering. Parseval for the residual \(G\) gives
\[
 \sum_{z\ne0}G(z)^2
   =2^{2m}\sum_\xi |c_\xi^{\rm res}|^2-|G(0)|^2
   \ge (9/4)^n-O(1).
\]
Here \(G(0)=A-b\) and \(b=o(1)\). Together with (5) this proves an exponential variance even after removing the entire matched set. The lattice argument was needed to turn one part of this into an additive-accuracy obstruction; variance alone would not imply lack of bounded-success estimates.

## 3. A different aggregation: pair the syndromes coherently first

Set \(h(s)=F(s,s)=\langle0|V_s^\dagger Z_aV_s|0\rangle\). Its coefficient at the difference \(d\) is
\[
 B_d=\sum_u c_{u,u+d} .
\tag{8}
\]
This changes the grouping, not the target: \(h(0)=A\). In particular \(\sum_d B_d^2=\mathbb E_s h(s)^2\le1\), a physically normalized squared mass. Every individual bin in (8), which may aggregate exponentially many independent-half coefficients, is computed **without** enumerating the \(u\)'s.

One way to see the causal computation is to propagate a real Pauli \(P=X^x Z^z\) backwards from \(Z_a\) through \(V_s\). At a diagonal sign cell on \(r\) ports, let \(\ell\) be the restriction of its current \(x\) label. The sign difference of the shifted gate is \(g_r(y+s_i)g_r(y+s_i+\ell)\). Its expansion in \(y\) gives, for a chosen local difference \(d_i\), the coefficient
\[
 J_r(d_i,\ell)=\mathbb E_y\,g_r(y)g_r(y+\ell)(-1)^{d_i\cdot y}
\tag{9}
\]
and the syndrome character \((-1)^{d_i\cdot s_i}\); update \(z\) by the port embedding of \(d_i\). For a Hadamard swap the local \(x,z\) bits, multiplying the real sign by \((-1)^{xz}\). At the input the basis expectation is zero unless \(x=0\). Thus a supplied list \(d\) determines exactly one path, with known signed product weight \(B_d\) if its input label passes. Equivalently (9) is the local twisted autocorrelation \(\sum_u\beta_r(u)\beta_r(u+d_i)(-1)^{u\cdot\ell}\), explaining the elimination in (8).

The exact local table is especially simple: if \(\ell=0\) it is the delta at \(d_i=0\); otherwise
\[
 J_r(d,\ell)=\mathbf1_{\{d=0\}}-
             2^{1-r}(-1)^{d\cdot1^r}\big(1+(-1)^{d\cdot\ell}\big).
\]
This follows because the derivative sign is negative just at \(1^r,1^r+\ell\). All coefficients are dyadic and the number of operations and bit lengths are polynomial in the explicit input. Also \(\sum_d J_r(d,\ell)^2=1\) by the unit modulus of the sign derivative. Hence there is an **exact randomized sampler** that reads the real gate list backwards, draws a local difference according to \(J_r(d,\ell)^2\) at each such step, and returns the resulting list \(d\) if the input test passes, otherwise a failure symbol. Its unconditioned probability of any returned list is \(B_d^2\); its failure probability is \(1-\sum_d B_d^2\). For \(r=2,3\) the few rational local choices are elementary fair-bit draws. This sampler is on **phase-port shifts** directly, without changing the source's Hadamard schedule or taking a square root of an unknown coefficient.

There is still no bound on the signed-sum cost. For example using the squared-law sampler as an importance estimator of \(\sum_d B_d\) would assign payoff \(1/B_d\) on a nonzero sampled bin (zero on failure); its second moment is exactly the number of nonzero bins. Even in the paired description a direct uncentered hash of the form (4) cannot cure the normalization just by replacing \(F\) with \(h\): \(B_d\) has denominator dividing \(2^n\) by (9) (only CCZ contributes factors \(1/2\)), so \(\widetilde h(d)=2^{m}B_d\in2^{2n+4}\mathbb Z\). A separate coherent **signed** aggregation is needed, not another small uniform projection of the same table. No comparison is claimed for centered paired methods that already compute a sizeable signed part by a different rule.

These statements apply to an explicit unrelativized complete encoding and expose arithmetic and cancellation costs of a specified family of approximations, not a lower bound for ordinary classical algorithms inspecting the gate list. A uniform deterministic method that computes the remaining signed bins' total to error below the promise gap would decide standard PromiseBQP; the available exact bin evaluator and sampler do not supply it.

## Reproduction

Run `python3 verify_factor_copy_syndrome_aggregation.py` with Python 3.10+ and no external packages. It compares exact integer native propagation with every coefficient of a two-copy table, then independently compares all coherent Fourier bins with the causal Pauli computation. It also verifies the finite autocorrelation table, the bias and variance of the sketch by exhaustive linear hashes, and lattice membership on a small physical instance. The exponential bounds follow from the proofs, not from the small instance.

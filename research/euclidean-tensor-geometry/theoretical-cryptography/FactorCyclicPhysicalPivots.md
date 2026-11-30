# Bounded cyclic pivot blocks with exact physical normalization

In a signed path calculation, a pivot block need not be acyclic or affine in its own unknowns. A fixed-size block whose equations have at most \(2^d\) solutions, uniformly in its exposed parameters, can be **symbolically verified** and integrated at scale \(2^{-(c-d)}\) for \(c\) block bits. The remaining \(d\) bits index the actual roots, including zero-solution regions, and their signs are retained. This extends the [two-sided physical pivot certificate](FactorTwoSidedPhysicalPivots.md) to arbitrarily many bounded-size cyclic blocks. With a verified bounded-degree substitution and polynomial physical numerical scale, it gives deterministic physical additive accuracy.

There is a uniform Clifford+CCZ constant-gap family where a written chart has linearly many disjoint directed two-cycles with independent selectors, and the ordinary joint-nilpotent quotient of each standard pair is zero. The block method nevertheless pays the whole Hadamard factor, without summing over selector assignments. The stronger circuit-independent claim remains open.

## 1. A symbolic root cap, including inconsistent branches

Consider a block \(X\in\mathbb F_2^c\) with a fixed number of constraints \(C_i(X,z)=0\), each given as a Boolean ANF in the block and exposed coordinates \(z\). Both \(c\) and the number of constraints are fixed bounds. For each candidate \(a\in\mathbb F_2^c\), form the exact Boolean polynomial
\[
 I_a(z)=\prod_i (1+C_i(a,z)).
\]
This is 1 exactly when \(a\) is a solution. It is not an approximation to the number of solutions. Any Boolean function of the fixed-size list of these indicators has a precomputed square-free ANF; substitute the \(I_a\)'s using exact Boolean arithmetic. In particular the predicate \(\sum_a I_a>2^d\) (integer comparison) has such an ANF. Test it for identity zero by checking every resulting Boolean coefficient. This certifies the root bound for **all** settings, without enumerating \(z\). With fixed original degrees, the individual substitution and the identity test are polynomial-time in the written input and the number of exposed bits.

Put the candidate strings in a fixed order. With \(d\) fresh index bits \(J\), make polynomials \(X(z,J)\) for the \(J\)-th root in order (numbering from 0) and a polynomial \(V(z,J)\) saying whether that index exists. These too are substitutions into fixed Boolean functions of \((I_a)_a,J\). Concretely the indicator for choosing a particular \(a\) is \(I_a=1\) and \(J\) equals the integer count of earlier 1 indicators. Their supports over \(a\) are disjoint. At a nonexistent index set \(X=0\), but retain \(V=0\). For any residual signed function \(\varphi\),
\[
 \mathbb E_X\left[\varphi(X,z)1_{\{C(X,z)=0\}}\right]
   =2^{-(c-d)}\mathbb E_J\left[V(z,J)\varphi(X(z,J),z)\right].
 \tag{1}
\]
This is an exact equality even when the number of roots varies with \(z\), when some fibres are empty, or when opposite signs cancel. In the unique-or-empty case \(d=0\), one can avoid the truth-table selector: directly use \(\bigoplus_a I_a\) as validity, and \(\bigoplus_{a:a_i=1}I_a\) for each solved bit, after testing every overlap \(I_aI_b=0\). In neither case are roots given equal weight by an assumed conditioning on nonemptiness.

## 2. A sequence of cyclic blocks and a physical error guarantee

After eliminating the inter-side paired multipliers of rank \(r\), the same two-sided setting as the previous note gives a signed average of constrained data with factor \(2^{n/2-r}\). Partition its pivot equations and unknowns into an ordered list of blocks, such that the constraints of a block refer only to the block itself, earlier blocks, and other exposed data. Directed cycles **inside** a block are explicitly allowed. If the dependency graph of known pivot bits has bounded strongly connected components, one may compute the blocks and their order directly by topological sorting of the component graph. This does not discover the affine-in spaces or the original pivot chart. Additional constraints not used as pivot blocks can be left at the end. Let \(c_i\) be the number of unknown bits of block \(i\). For every block, substitute earlier selected roots and verify the root-cap certificate for that substituted block, treating prior indices as free bits. Checking even settings where an earlier validity flag is false is conservative but safe.

Iterate (1), preserving the product of validity indicators and the remaining signed phase. If the cap of block \(i\) is \(2^{d_i}\), the new physical factor is
\[
 \Gamma_{\rm new}=2^{\,n/2-r-\sum_i(c_i-d_i)}.
\]
No extra factor is paid simply for the number of blocks or the number of zero-root fibres. On the other hand, a potentially many-root block pays fewer powers of two; its multiplicity is not free normalization.

Inspect every substituted phase, later constraint, and validity condition to have fixed degree. Bounded block size alone does not ensure this across unbounded chains; it is a separate explicit degree test. Provided this condition and a polynomial bound on the *numerical value* of \(\Gamma_{\rm new}\), apply [Viola's fixed-degree generator](https://eccc.weizmann.ac.il/report/2007/132/download/), enumerating seeds to the accuracy divided by \(\Gamma_{\rm new}\). To justify the error, write the conjunction of all validity flags and final consistency bits as the indicator that a vector \(G\) vanishes, and use the Fourier identity
\[
 1_{\{G=0\}}=\mathbb E_\lambda(-1)^{\lambda\cdot G}.
\]
The bounded degree applies to any sign polynomial \(R+\lambda\cdot G\), regardless of the number of bits of \(G\). The character expansion is only an error proof; on a seed, evaluate the individual checks directly. This gives deterministic polynomial bit time at the physical output scale, not just a raw-bias estimate. If the physical factor is no greater than the requested error, the bound on the remaining integrand already certifies zero.

## 3. Independent switching cycles in an actual gap circuit

Take the \(M\) modules and the two macro selector bits of [the previous two-sided example](FactorTwoSidedPhysicalPivots.md). Keep its definitions of \(f_0,f_1,g_0,g_1\), its output marker \(\vartheta\), and its first-module defect \(s v_1Y_2Y_3\). In each module and for each \(i=1,2,3\), add two left bits \((\ell_i,z_i)\), two right bits \((\rho_i,w_i)\), and append \(\ell_iw_i+z_i\rho_i\) to the cross pairing. To the left phase add
\[
 \sum_i\bigl[\ell_i z_i+u_i z_i X_i+(1+t)(1+z_i)A_iB_i\bigr],
\]
and to the right add
\[
 \sum_i\bigl[\rho_i w_i+v_i(1+w_i)Y_i+(1+s)w_i C_iD_i\bigr]
\]
in every module. Thus each selector has its own variable rather than all cycles sharing one switch. This is still an explicit bounded-degree (at most four) uniform Clifford+CCZ overlap circuit, with nondegenerate real Hadamard pairing and \(n=18M+2\) quantum wires before the clean diagonal ancillas. The circuit prepares and returns against the uniform state just as before. No selector is measured or postselected.

Average \(\ell,\ell_i\) (from the left) to force \(s=t,\ w_i=z_i\); all \(\rho\)-phases then cancel. Average \(u_i,v_i\) to impose
\[
    Y_i=\phi_i+z_i X_i,\qquad
    X_i=\psi_i+(1+z_i)Y_i,\qquad
    \phi_i=(1+t)A_i+t A_iB_i,\quad
    \psi_i=(1+t)D_i+t C_iD_i.
 \tag{2}
\]
In the first module only, \(\psi_1\) also has \(tY_2Y_3\). Solve that pair after pairs 2 and 3. The other pairs can all run in parallel. For every value of \(z_i,\phi_i,\psi_i\), the unique root of (2) is
\[
   Y_i=\phi_i+z_i\psi_i,\qquad
   X_i=\psi_i+(1+z_i)\phi_i,
\]
because \(z_i(1+z_i)=0\) as a Boolean polynomial. Hence all selectors remain independent exposed variables and all \(3M\) two-cycles have \(d_i=0\). Counting also the exposed-selector equality pivots, \(3M+1+6M=9M+1=n/2\) pivot coordinates are paid. The physical multiplier at the end is exactly one. The final substitution degree is bounded since there is only constant block dependency length.

These are true two-cycles in the written dependency graph, since neither \(z_i\) nor \(1+z_i\) is identically zero. A scalar acyclic order in this chart with the selectors left as variables needs at least one reserved vertex per pair. Fully fixing each independent flag instead gives \(2^{3M}\) flag assignments if done by a joint literal split. Also, in an ordinary pair the coefficient matrix at \(z=0\) is \(A_0=\begin{pmatrix}1&0\\1&1\end{pmatrix}\) and its variable coefficient is \(A_1=\begin{pmatrix}0&1\\1&0\end{pmatrix}\). The normalized coefficient \(A_0^{-1}A_1\) is invertible, so the [joint-nilpotent quotient](FactorNonlinearNilpotentQuotient.md) is zero in that ordinary pair, even though its two pointwise matrices are invertible. These comparisons concern this chart and its stated certificates, not optimal algorithms under every reparametrization.

### Exact signed physical gap

At \(t=0\), \(Y_i=A_i+z_iD_i,\ X_i=D_i+(1+z_i)A_i\). After substitution the new terms \((1+z_i)A_iB_i+z_iC_iD_i\) cancel the extra cross phase left by the changed pivots. Thus this sector's actual mean is 1 for \(\vartheta=0\), and 0 for \(\vartheta=1\) by the balanced marker.

At \(t=1\), set \(a=A_iB_i,\ b=C_iD_i\). For a pair of two-bit words, after summing the cross sign \((-1)^{A_iC_i+B_iD_i}\), the exact integer weights on \((a,b)\) are
\[
 \begin{pmatrix}5&-1\\-1&1\end{pmatrix}.
\]
Indeed the full sum is 4, the \(a=b=1\) cell has weight 1, and each of the two single-one cells has weight \(-1\) by orthogonality of the character indexed by \((1,1)\). For an ordinary pivot pair \((X,Y)=(b+(1+z)a,\ a+zb)\). Summing the weights over both selectors gives the diagonal table \(\begin{pmatrix}10&0\\0&-2\end{pmatrix}\) on \((X,Y)\). Thus the two inactive cubic products \(X_1X_2X_3\) and \(Y_1Y_2Y_3\) cancel on the nonzero aggregate support. Each ordinary module has sign sum \(8^3=512\) out of \(2^{15}\) words, mean \(1/64\).

The first defect acts only when \(Y_2=Y_3=1\). In that part the two aggregate tables force \(X_2=X_3=1\) with joint weight 4. The first pair's phase contribution is then \(X_1+Y_1\). Toggling \(\psi_1\) flips \(X_1\), and flips \(Y_1\) only if \(z_1=1\). Before toggling, the first-pair signed weight is 4 for each \(z_1\) (the sign is \(b\) for \(z_1=0\), and \(a\) for \(z_1=1\)); afterwards these weights cancel. The defect changes 512 to \(512-8\cdot4=480\), so the mean there is \(15/1024\). The total \(t=1\) mean is \(\lambda=(15/1024)(1/64)^{M-1}\). As both \(t\)-sectors were kept, the two amplitudes are \((1+\lambda)/2,\lambda/2\). Four independent OR-return trials give YES at least \(175/256>2/3\) and NO at most \(\lambda^2<1/3\).

Even with the extra bits, one-sided affine-in contraction is insufficient in these written phases. For example on the left, the \(3M+1\) auxiliary bits \((\ell,\ell_i)\) couple only in separate quadratic pairs to the \(3M+1\) selector bits. If a candidate affine-in direction space has selector projection rank \(h\), its intersection with the pure auxiliary space has dimension at most \(3M+1-h\), by the exact second difference in one auxiliary and one general direction. The selector-zero direction space projects to a data space that must be double-isotropic for the cubic top form in a slice \(t=1,z_i=0\). The disjoint triple argument of the preceding note bounds this projection by \(4M\). Thus the full dimension is at most \(h+(3M+1-h)+4M=7M+1\). The right side by the same argument can add at most eight for the defect module, so is bounded by \(7M+9\). Each is linearly below \(9M+1=n/2\) for growing \(M\). This does not exclude an unrelated one-side representation or a different conditional method.

## Replay and boundaries

Run `python3 verify_factor_cyclic_physical_pivots.py` in normal mode. It checks exact symbolic root caps including missing indices and signed cancellation by separate truth output, composes the exact cyclic solution, and independently enumerates the two 32,768-term module sums and the physical promise-gap formula. The exact root-indicator step is finite Boolean arithmetic, not a claim that general Boolean systems have efficiently findable bounded-size blocks. No general BQP compiler, generic precision guarantee without the stated scale, or resolution of \(P\) versus \(BQP\) follows.

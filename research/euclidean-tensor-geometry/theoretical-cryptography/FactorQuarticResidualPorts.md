# A quartic Gaussian-residual test and a full-gap matching normal form

The [signed real return problem](FactorCubicCentroidReturn.md) is PromiseBQP-complete, with physical scalar \(\langle0|C^\dagger Z_f C|0\rangle=1-2p_C\). This note tests the quartic correction after one verified non-radical Gaussian elimination. A low symplectic rank of its quadratic image permits an exact finite Fourier reduction. However, even a residual with **disjoint quartic monomials, no cubics, and a quadratic forest** can retain the entire quantum decision gap. The reduction below comes from a native gate word, tracks the Gaussian factors exactly, and identifies the mechanism by which the two individually simple parts couple.

## 1. The quadratic-image test for a single quartic residual

All polynomial functions in this note are Boolean, with \(x_i^2=x_i\). Begin with a cubic phase in an exact path chart, multiplied by a known physical scalar \(\lambda\), and a verified decomposition
\[
 f(a,u)=f_0(a)+q(u)+\ell(a)\cdot u,\qquad \ell(0)=0,
 \quad \deg f_0\le3,\quad \deg\ell\le2 .
\]
Here \(u\) parametrizes a selected subspace \(L\), \(q(0)=0\) is quadratic on \(L\), and its polar form \(\beta\) is nondegenerate. A constant linear term on \(u\) is included in \(q\). The tensor test \(T(L,L,V)=0\) on the third derivative of \(f\) verifies the form before contraction. A specified \(L\) can be checked in polynomial time; e.g. the gadget compiler below gives its coordinates directly from the gate positions. No complete search for a suitable \(L\) is claimed.

Identify the dual of \(L\) using \(\beta\), write \(w(a)=\beta^{-1}\ell(a)=w_1(a)+w_2(a)\) for its linear and homogeneous quadratic parts, and put
\[
 f_*(a)=f_0(a)+q(w_1(a))+\beta(w_1(a),w_2(a)),
 \qquad Q=\operatorname{span}\{\text{coefficient vectors of }w_2\}.
\]
Then exact completion of the square leaves
\[
 A=\lambda G(q)\sum_a(-1)^{f_*(a)+q(w_2(a))},
 \qquad G(q)=\sum_{u\in L}(-1)^{q(u)},\quad |G(q)|=2^{\dim L/2}.
\tag{1}
\]
In particular \(f_*\) has degree at most three. All the quartic terms come from \(q(w_2)\). The coefficient span \(Q\) can also be obtained by spanning the values of the vector-valued **polar** of \(w\), so it is independent of the data basis; changing the complement by a linear \(L\)-valued section adds only a linear term to \(\ell\) and preserves \(Q\). Changing the origin changes only its lower-degree terms for the same reason. The polar of \(q\) is unchanged by that origin shift, since the fibre quadratic is constant. Thus
\[
                 \rho=\operatorname{rank}_{\mathbb F_2}(\beta|_Q)
\tag{2}
\]
is an invariant of the specified fibre, computed by binary linear algebra from the phase chart.

**Exact reduction.** The Fourier support of \(g=(-1)^{q|_Q}\) has size exactly \(2^\rho\). On the radical of \(\beta|_Q\), the function \(q\) is linear, so translating by a radical vector imposes one affine constraint on each nonzero Fourier character. On a nondegenerate complement, completion of the square gives every permitted coefficient with magnitude \(2^{-\rho/2}\) and an exactly computable sign. Consequently
\[
 \sum_a(-1)^{f_*(a)+q(w_2(a))}
 =
 \sum_{\xi\in\operatorname{supp}\widehat g}\widehat g(\xi)
        \sum_a(-1)^{f_*(a)+\xi(w_2(a))}.
\tag{3}
\]
Every inner phase is at most cubic and has the **same** cubic derivative as \(f_*\), since \(\xi(w_2(a))\) is quadratic. Thus a single verified fibre with \(\rho=O(\log N)\) and \(f_*\) quadratic yields deterministic exact evaluation in \(2^\rho\operatorname{poly}(N)\) bit time. More generally (3) makes \(2^\rho\) calls to an exact cubic solver, for example on a family where those perturbed cubics all pass a sufficient structural test. In the latter case the cubic solver's cost must be counted separately. Every step is exact over dyadic or fixed quadratic-field coefficients; no inverse normalizer is hidden in a numerical accuracy parameter.

For a simple genuine quartic example, use \(q(u,v)=uv\), \(w_2(a)=(Q_1(a),Q_2(a))\) for two independently specified broad Boolean quadratics. Then the residual \(Q_1Q_2\) can have dense quartic support, but only four quadratic Gauss sums are needed if \(f_*\) is quadratic. This test is not a test of raw quartic sparsity.

**Small \(\rho\) alone is a full-gap class.** A diagonal native phase \((-1)^{g(s)b(s)}\) with \(g\) of degree at most two and \(b\) a single bit can be realized by computing \(g\) into a fresh bit \(u\), applying the phase \(u b\), and uncomputing. In our use \(g=1,s_j,\) or \(s_j s_k\), covering \(Z,CZ,CCZ\) respectively, and the computation is \(H,D_{ug},H\) on the scratch, with \(D_{ug}\) an allowed diagonal. The scratch return introduces exactly the phase
\[
             v(u+g(s))+u b(s)
\]
after summing one free repeated scratch direction, with added scalar \(2^{-1}\) per gadget. This follows by writing the three scratch path bits \(c,u,c'\) and collecting \((c+c')(u+g)\). The actual \(v,u\) fibre has pure quadratic polar the nonsingular pair \(vu\); all quadratic coefficient vectors in \(w_2\) are in one side of these pairs, so \(\rho=0\) for the whole marked fibre. But the degree-three terms in \(g b\) are restored by \(\beta(w_1,w_2)\). Replacing **all** source diagonal gates in this manner is a uniform, exact, gap-preserving gate transformation on arbitrary signed return instances. It exposes a failure variable of a rank-only theorem: even with no quartic correction, the linear–quadratic mixed term can contain the *whole* cubic computation.

## 2. Hard quartic residuals whose separate parts look simple

**Theorem.** There is a deterministic polynomial-time, exactly gap-preserving compilation from the signed real return problem to native \(H,Z,\mathrm{CZ},\mathrm{CCZ}\) words equipped with a fully specified non-radical Gaussian fibre. After eliminating only the specified fibre and the explicit free duplicate directions, the physical signed amplitude has the phase
\[
 F(x,z,w)=q_{\rm rails}(x)+
       \sum_{i=1}^M\sum_{j=1}^{4}w_{ij}(z_{ij}+s_{ij}(x))
            +\sum_{i=1}^M z_{i1}z_{i2}z_{i3}z_{i4}.
\tag{4}
\]
Each \(s_{ij}\) is either a single original Hadamard path variable or the constant 1. The quartic monomials are pairwise disjoint and there are no cubic terms. The quadratic graph is a forest of maximum degree three. Every variable occurs in at most three nonconstant monomials. The normalization is the source physical factor multiplied by \(2^{-4M}\). A deterministic polynomial-time additive estimate on this explicit compiled class to error \(<1/3\) would solve the complete BQP promise problem. No claim is made about PromiseBQP membership of arbitrary bare quartic polynomials with an arbitrary number supplied as a scaling factor.

**Source discipline.** Expand source \(X\) as \(HZH\) and CNOT as \(H\mathrm{CZ}H\) on the target, so the source uses only \(H\) and diagonal primitives. Before each source diagonal gate, insert two consecutive \(H\)'s on each of its participating wires; at the end append two \(H\)'s to every data wire. These exact identities ensure every acted-on wire at a given diagonal uses a distinct fresh path variable for that use, never the terminal constrained bit. No diagonal gate changes the data path bit. Therefore the original-data Hadamard sign \(q_{\rm rails}\) is simply the sum of edges on per-wire paths, using first input and last output zero. Each data path variable is incident to at most two rail edges and belongs to at most one diagonal event. The use of local Hadamard pairs to bound occurrences goes back to [Montanaro](https://arxiv.org/abs/1607.08473); [the earlier recognized cubic-matching normal form](FactorConnectedCubicGap.md) already supplies a related sparse cubic promise problem. The point here is the **quartic residual of an explicitly identified non-radical fibre**, not a new claim of hardness of sparse path diagrams in general.

**Private quartic gadget.** For each source diagonal gate \(i\) with \(d_i\in\{1,2,3\}\) wires, allocate four private copy wires. For \(j\le d_i\), copy the source bit \(s_{ij}\) to \(z_{ij}\) using \(H_{z}\mathrm{CZ}_{s,z}H_{z}\). For \(j>d_i\), set the copy to 1 using \(H_{z}Z_z H_{z}\). On these **four distinct** copies apply the sign \((-1)^{z_{i1}z_{i2}z_{i3}z_{i4}}\) by computing \(z_{i1}z_{i2}\) into a fifth private scratch \(a_i\) with \(H_{a}\mathrm{CCZ}_{z_1,z_2,a}H_a\), applying \(\mathrm{CCZ}_{a,z_3,z_4}\), then uncomputing. Finally uncompute the four copies with their previous sequences. The gadget exactly implements the source phase on every input of the data wires with scratch zero; all five private wires return to zero coherently. There is no conditioning on a rare physical measurement.

**Path bookkeeping.** A copy compute-and-uncompute loop has four Hadamards. Its three interior path variables are \(c,z,c'\) with phase \((c+c')(z+s)\), where \(s\) is the source bit or 1. Summing a free direction with fixed \(w=c+c'\) gives factor 2, so the retained pair \(w,z\) has phase \(w(z+s)\) and scale \(2^{-1}\). The scratch product loop does the same: after its duplicate direction, it has scale \(2^{-1}\) and phase
\[
                v_i(a_i+z_{i1}z_{i2})+a_i z_{i3}z_{i4}.
\]
The two-variable fibre \((v_i,a_i)\) has polar the nondegenerate hyperbolic pair and uses two independent quadratic coefficient vectors, spanning the pair. Its exact sum is \(2(-1)^{z_{i1}z_{i2}z_{i3}z_{i4}}\). Thus the full marked fibre \((v_i,a_i)_{1\le i\le M}\) has \(\rho=2M\) and cancels exactly its \(2^{-M}\) scale, leaving only the \(2^{-4M}\) copy scale of (4).

The copy constraints have not been silently gauged away: their \(z_{ij}\) variables are still independent coordinates in (4). Its quadratic graph is the union of data rails, plus each \(w,z\) edge alone or as the two-edge path \(x-w-z\) attached to one data path variable \(x\). Each such source variable has at most one attachment, so the graph has maximum degree three and no cycle. A padded copy contributes one extra linear term on its \(w\), within the occurrence bound. Each \(z\) occurs in just one quartic and its own quadratic edge. Finally for each of the \(4M\) copies,
\[
 \sum_{w,z}(-1)^{w(z+s)}h(z)=2h(s)
\]
for any other factor \(h\) at fixed remaining bits. Applying this exactly in (4) restores every original diagonal phase and cancels its entire added \(2^{-4M}\) factor. This proves the unchanged physical sign and gap directly on the residual chart. Even taken alone, a disjoint collection of quartic signs is easy to sum, and the quadratic forest is easy to sum; their combined effects are not inferred from these two facts.

## 3. An alternative parameter after quadratic nuisance marginalization

The hard example locates the missing resource in the **joint** coupling between the quartet ports and the quadratic path constraints. One can test that resource in a different order, without appealing to \(\rho\). The following is another sufficient rule, not a promise forced by the complete instances.

Suppose an explicit residual phase is \(q(z,y)+\sum_i\phi_i(z_i)\), with \(q\) quadratic, \(z=\bigoplus_i z_i\), and the nonlinear port sets \(z_i\) of bounded size and pairwise disjoint (arbitrary local \(\phi_i\) are allowed). First sum **all** nuisance variables \(y\) exactly. Decompose the polar form on \(y\) into its radical and a nondegenerate complement. Radical characters impose affine constraints \(Az=b\); completing the square on the complement gives an exact signed multiplier \(\Gamma\) and a remaining quadratic \(q'(z)\). If the affine constraints are inconsistent the scalar is zero. Thus the remaining object is
\[
                 \Gamma\sum_{Az=b}(-1)^{q'(z)+\sum_i\phi_i(z_i)}.
\tag{5}
\]
No physical rescaling approximation has been performed.

Let \(R\) be the row space of the constraints in (5), and \(R_i\) its subspace supported wholly on port \(i\). Compute these by linear algebra. Satisfy the within-port constraints \(R_i\) by local affine substitution in each port. There remain \(s=\dim R-\sum_i\dim R_i\) independent global linear checks: the orthogonal complement of the joint space of local directions is exactly \(\bigoplus_i R_i\), so this is rank-nullity on the restricted check map. After the local substitutions, let \(\tau\) be the binary polar rank of the **cross-port** part of \(q'\) (discarding within-port terms into \(\phi_i\)). Expand the remaining check indicator in its \(2^s\) Fourier characters and the cross-port quadratic phase in its \(2^\tau\) nonzero Fourier characters. For every combined character, each port's tilted signed sum is evaluated independently by constant-dimensional enumeration. Thus (5), and the original physical return, are computed exactly in \(2^{s+\tau}\operatorname{poly}(N)\) bit time. All coefficient construction and the signed factors are from the explicit chart. This applies, for example, when a large collection of nonlinear ports is coupled only by a few independent parity relations after exact Gaussian marginalization. A finite-width circuit contraction may also handle cases with large \(s+\tau\); this is not a lower bound.

The unresolved bridge is to bound or otherwise **aggregate these joint constraints** on a universally gap-preserving whole-circuit chart. The quartic-matching construction shows why improving the fragment consisting of just the quartic cells cannot suffice, and the \(\rho=0\) construction shows why eliminating quartic degree alone may merely return a full cubic BQP computation. None of these facts establishes a separation, a total-language completeness statement, or an oracle-based obstruction.

## Reproduction

Run `python3 verify_factor_quartic_residual_ports.py` with Python 3.10+ and no external packages. The tests use exact integer Hadamard propagation for all basis sectors of the native private-cell gadgets, independently contract their exposed path fibres with the actual scales, check the rail-forest degree rule, and compare the finite Fourier identities to direct sums. They do not substitute for the complexity reduction.

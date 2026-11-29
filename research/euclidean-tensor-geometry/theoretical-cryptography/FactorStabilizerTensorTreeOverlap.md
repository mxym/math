# Deterministic additive overlap estimates for stabilizers against tree tensor networks

Fix the cyclic qudit dimension \(d\), a bond cap \(D_0\), and a maximum number \(\Delta\) of children per node in a tree tensor network. Given

* a phase-specified pure cyclic Weyl stabilizer state \(\psi\) on the physical sites, with **no freeness assumption** on its label module, and
* a normalized pure state \(\chi\) specified by an arbitrary open tree tensor network of bond size at most \(D_0\), not necessarily in canonical form,

there is a uniform deterministic additive **FPTAS** for the full complex overlap \(\langle\chi|\psi\rangle\). Inputs may have complex rational tensors; more generally a common fixed effectively represented algebraic number field is allowed. The stabilizer may have long-range interactions unrelated to the tree. The tree may be unbalanced, and the state tensor network may assign one physical site at a node or allow virtual nodes without a physical symbol. In particular this includes arbitrary fixed-bond matrix product states. Neither the treewidth nor the bond size of the stabilizer in the supplied tree is assumed bounded.

There is also a simultaneous sparse \(\ell_2\) additive approximation to the partial overlaps specified by an arbitrary finite abelian additive label of the **gauged** physical coordinates. The pair of input states is normalized and no large Choi or postselection rescaling is allowed. This is not a simulator for arbitrary quantum circuits or a solution of \(\mathsf P\) versus \(\mathsf{BQP}\).

The reduction has two parts: extend [the conditional-variance method](FactorConditionalVariancePhaseFibers.md) beyond product weights to a bounded-output tree automaton, then obtain such an automaton by approximating scaled tree tensor amplitudes in uniform \(L^1\). The cutoff is on **rounded subtree messages**, not directly on the exponentially varying full amplitude.

## 1. Tree-automaton weights in the conditional-variance algorithm

A deterministic bottom-up tree automaton has a finite set of states (cap \(W\)) at every vertex of a rooted tree of arity at most \(\Delta\), transitions taking the child states and that vertex's finite input symbol, and an explicit complex output weight on each root state. Missing physical symbols are singletons. Suppose the weights have modulus at most a supplied integer \(M\ge1\). Each symbol is a fixed-size group of uniform prime digits, independently across all vertices, using the prime-matched domain of [the phase theorem](FactorConditionalVariancePhaseFibers.md). Multiplying the output weight \(u(x)\) by a fixed-grade modular phase \(e(P(x))\) and assigning an additive finite abelian label \(g(x)\) defines a fiber vector
\[
                    F_y=\mathbb E[e(P(X))u(X)\mathbf1_{\{g(X)=y\}}].
\]
It has a deterministic sparse \(\ell_2\) additive estimator with bit time polynomial in input size, \(W,M,1/\varepsilon\) for fixed phase grade, digit sets, site sizes and \(\Delta\).

**Recursive step.** A restriction or a group shift only replaces each vertex's symbol table by its restriction or by a coordinatewise change of the symbol. It preserves tree shape and width. The product of two weights evaluated at different shifts or fixed digit prefixes is computed by the product automaton on that **same** tree, of cap \(W^2\) and output bound \(M^2\), also allowing conjugation. Its additive label is the difference of the two original labels. Hence in the conditional-variance proof the Hilbert inner product of two shifted terms is exactly the zero fiber of this weight and the one-lower-grade modular derivative. The closure of the phase is unchanged.

Use the same small-bias shift average and conditional-variance path as in Sections 2–3 of [the phase theorem](FactorConditionalVariancePhaseFibers.md), but omit its moment guard: all conditional second moments of an individual shifted term are at most \(M^2\), even on previously rare prefixes. In that proof take \(B=M\), \(\Theta=M\), \(\lambda=0\); use the same \(\delta,c_0,\tau\) and the same estimates of a child variance and squared child mean increment from tail-shift second moments. All recursive calls have pointwise cap \(M^2\), so those estimates obey the same bounds. The variance potential telescopes exactly as before and the final leaf shift average is within the requested \(\ell_2\) error. Width and amplitude cap raised to successive powers of two cost a fixed-degree polynomial since the grade is fixed. This argument allows an arbitrary global fixed ordering of the digit restrictions, including partial restrictions of a vertex's physical symbol.

**Base case.** At grade zero the phase is constant. At each node compute the sparse nonnegative probability table on (automaton state, subtree label). The vertex transition adds its local label to the sum of child labels and chooses its deterministic state. Let
\[
       \|v\|_*=\sum_{\text{states }s}\sup_y|v(s,y)|.
\]
For a binary merge or bounded-arity merge, changing one child's table changes the parent table in \(\|\cdot\|_*\) by no more than the child's \(\|\cdot\|_*\) times the product of the other children's total masses. Indeed, for each fixed state tuple the additive convolution obeys the \(\ell_\infty\)-\(\ell_1\) convolution bound; the routing to a particular parent state and translation by the parent label do not increase the sum over states. Average over the vertex symbol probabilities. All retained tables have total mass at most one. Discard entries below \(h>0\) after each merge; at most \(1/h\) positive entries survive per node and that node's \(\|\cdot\|_*\) error from trimming is at most \(Wh\). Independent children and a hybrid over their tables give a total root \(\|\cdot\|_*\) error at most \(n_{\rm v} Wh\), where \(n_{\rm v}\) is the number of vertices. The approximate probability table is dominated entrywise by the true table, since all transitions precede complex weighting and are nonnegative. On multiplying by the terminal weight and summing root states, the complex output error therefore has \(\ell_\infty\) norm at most \(M n_{\rm v}Wh\) and \(\ell_1\) norm at most \(M\). Its \(\ell_2\) norm is at most \(M\sqrt{n_{\rm v}Wh}\). Taking \(h=(\varepsilon/M)^2/((n_{\rm v}+1)(W+1))\) suffices. At each node there are polynomially many combinations of sparse entries because arity is fixed; no enumeration of the label group occurs. All pre-weight entries are exact rationals under uniform finite inputs, and terminal field arithmetic is as in the scalar theorem.

## 2. Canonical local maps and uniformly scaled subtree messages

Write \(d_v=d\) at a physical node and \(d_v=1\) at a virtual node. At a vertex \(v\) with children \(c\), write the original local tensors as maps
\[
          A_{v,x}:\mathbb C^{k_v}\longrightarrow
                           \bigotimes_c\mathbb C^{k_c},\qquad 0\le x<d_v.
\]
The root has \(k_v=1\). Leaves have a scalar output tensor product. Let \(W_v\) be the subtree map from its incoming bond space to its physical Hilbert space, defined by
\(W_v=\sum_x |x\rangle\otimes(\bigotimes_c W_c)A_{v,x}\).
Its Gram matrix, computed without expanding the physical space, satisfies
\[
         H_v=W_v^*W_v
                =\sum_x A_{v,x}^*
                        \left(\bigotimes_c H_c\right)A_{v,x}.
\tag{1}
\]
At the root, \(H_v=1\) by normalization. All these Hermitian matrices are positive semidefinite, possibly singular. With the inverse square root on the support and zero on the kernel, define
\[
       K_{v,x}=\left(\bigotimes_c H_c^{1/2}\right)
                           A_{v,x}H_v^{-1/2}.
\]
Then \(\sum_x K_{v,x}^* K_{v,x}\) is the support projection of \(H_v\) by (1). This is the usual open-tree isometric normalization, including null bonds. To check it preserves the state, use \(U_v=W_vH_v^{-1/2}\) and \(W_c=U_c H_c^{1/2}\) (both sides vanish on \(\ker H_c\)). This gives \(U_v=\sum_x |x\rangle\otimes(\bigotimes_c U_c)K_{v,x}\) and \(U_{\rm root}=W_{\rm root}\).

For bottom-up contraction with all physical labels uniform, put \(L_{v,x}=\sqrt{d_v}K_{v,x}^*\) and propagate messages by
\[
      m_v(X)=L_{v,X_v}\bigotimes_c m_c(X),\qquad
      \mathbb E_{X_v}[L_{v,X_v}L_{v,X_v}^*]\preceq I .
\tag{2}
\]
The empty product for a leaf is the scalar one. The root message \(w(X)\) is \(\sqrt{\prod_v d_v}\,\langle\chi|X\rangle\), hence \(\|w\|_{L^2}=1\). The contraction need **not** be norm-preserving for each fixed input symbol or each incoming tuple.

The usable norm for subtree messages is
\[
             \Gamma(Y)=\|\mathbb E[YY^*]\|_{\rm op}^{1/2}
                      =\sup_{\|a\|=1}\|a^*Y\|_{L^2}.
\]
It has the triangle inequality for random vectors on the same probability space. Subtrees are independent under the uniform inputs. Thus for independent child messages \(Y_c\) and the independent node label, (2) gives
\[
       \Gamma\!\left(L_{v,X_v}\bigotimes_cY_c\right)
                         \le\prod_c \Gamma(Y_c).
\tag{3}
\]
Indeed the covariance of their tensor product is the tensor product of their covariances, each \(\preceq\Gamma(Y_c)^2 I\), and the resulting expected conjugation by \(L\) preserves the bound. In particular \(\Gamma(m_v)\le1\) at every vertex. Multiplying any one random message by an indicator (even dependent on the message) reduces its covariance in the positive-semidefinite order.

## 3. Finite-state approximation of the normalized contraction

Assume first that the maps \(L\) are Gaussian rational with property (2), root \(w\) has \(L^2\) norm at most one. Use a Gaussian rational grid in each bond space whose coordinatewise rounding has Euclidean error at most \(\eta>0\) on the ball of radius \(T\). At each node, use state “dead” if any child is dead; otherwise compute the unrounded tentative message from the child states and (2). If it has norm greater than \(T\), kill this node; if not, round its message to the grid. Propagate “dead” as zero, distinguish it from a live zero vector, and output zero when the root is dead. The root terminal weight is its scalar rounded message otherwise. This is an explicit deterministic bottom-up tree automaton with width
\[
              (1+O_{D_0}(T/\eta))^{2D_0}+1 ,
\]
bounded root weights \(T+\eta\), constructible in polynomial time for fixed \(D_0,\Delta,d\) and polynomial \(T,\eta^{-1}\). No clustering or nonconstructive discretization is required. A coarse full box containing the ball suffices for listing states.

Let \(R_v\) be the rounded message (zero when dead), \(E_v\) the event that the entire below-\(v\) computation survives including \(v\), and \(S_v=m_v\,\mathbf1_{E_v}\) the true message killed on the **same** event. Write \(n_v\) for the number of nodes in this subtree. We claim
\[
       \Gamma(R_v)\le(1+\eta)^{n_v},\qquad
       \Gamma(R_v-S_v)\le(1+\eta)^{n_v}-1 .
\tag{4}
\]
On the event that all children live, the true tensor input is \(\bigotimes S_c\), and otherwise it vanishes; similarly \(\bigotimes R_c\). For the first inequality apply (3) to the rounded child inputs, truncate by the new survival indicator, and add the rounding error \(\le\eta\) in \(\Gamma\). For the second, before truncation telescope the tensor difference \(\bigotimes R_c-\bigotimes S_c\) into terms with one child error, rounded messages on one side and killed true messages on the other. Child subtrees remain independent as random objects; \(\Gamma(S_c)\le\Gamma(m_c)\le1\). With \(\delta_c=(1+\eta)^{n_c}-1\), (3) bounds the sum of these terms by \(\prod_c(1+\delta_c)-1\). Apply the same new survival indicator, and add the error \(\eta\). Both bounds give (4), since \(\prod_c(1+\eta)^{n_c}\ge1\). No conditioning on the union of different survival histories is used to assert independence.

At a vertex whose children are live, a new kill requires its tentative message to exceed \(T\). Its second norm moment is at most \(D_0(1+\eta)^{2n_{\rm v}}\) by (3) and the trace of the covariance. The same bound covers leaves with the empty product. A union bound and Markov give
\[
       \Pr(\text{any new kill})\le
                n_{\rm v}D_0(1+\eta)^{2n_{\rm v}}/T^2 .
\]
Therefore the final root weight \(u(X)\) obeys
\[
  \mathbb E|u(X)-w(X)|
    \le (1+\eta)^{n_{\rm v}}-1
          +\|w\|_2\sqrt{\Pr(\text{any new kill})}.
\tag{5}
\]
The second term is Cauchy–Schwarz for the true discarded amplitudes, not a claim about their pointwise sizes. For example, to get error at most \(\epsilon_0\in(0,1)\), use \(\eta=\epsilon_0/(20(n_{\rm v}+1))\) and \(T=20D_0(n_{\rm v}+1)/\epsilon_0\). The ordinary depth may be \(n_{\rm v}\); the bound uses the total number of nodes rather than an assumption of logarithmic depth. If a unit modular phase or a one-hot label is attached, its pointwise norm is one, so the error (5) also bounds the difference of the corresponding expectation vectors in \(\ell_2\).

## 4. Bit implementation and original arbitrary tensor gauges

The original local dimensions, arity and bond caps are fixed. The stabilizer's local digit Fourier change of basis acts on one physical tensor index at a time and changes no virtual bond or tree. Its entries have fixed algebraic degree and lie in a common fixed field for fixed \(d\). The arithmetic of (1) on the resulting tensors has polynomial bit size: each contraction is a sum of exponentially many monomials but each input tensor coefficient is used at most once in each forward and adjoint copy of a node, so a product of all input denominators with constant multiplicities is a common denominator; the logarithm of the number of terms is polynomial. The polynomial-time bottom-up transfer evaluates it without expanding those monomials. Fixed field multiplication and conjugation use fixed rational structure constants.

Each \(H_v\) is a bounded-size Hermitian matrix over that field. Its square root and support inverse square root can be approximated to any required precision in polynomial bit time. For example isolate the distinct nonnegative characteristic roots, use the projectors from interpolation on those distinct roots, and treat the zero projector separately. Since degree is fixed and coefficients have polynomial bit lengths, the smaller nonzero eigenvalues, and gaps between distinct eigenvalues, are bounded below by \(2^{-\operatorname{poly}(N)}\), by standard algebraic root-separation bounds. Multiplicities and exact zero are determined before inversion. The computations therefore require only a polynomial number of extra precision bits. When forming the local maps from Gram roots, intermediate norms may be large but their logarithms are polynomial; the target maps satisfy (2).

More precisely we may approximate every \(L_{v,x}\) in operator norm to \(\xi>0\) by a Gaussian rational map \(\widehat L_{v,x}\), then shrink all maps at a vertex by \(1/(1+\xi)\). On the row-block operator \([L_{v,0}\ \cdots\ L_{v,d_v-1}]/\sqrt{d_v}\) the perturbation has operator norm at most \(\xi\), so the shrunken maps \(\widetilde L\) satisfy (2) exactly. The row-block difference from the true operator is at most \(2\xi\). Replace local blocks one at a time. At the changed vertex, independent child covariances are bounded by \(I\) in either of the two contracts, and the changed output difference has \(\Gamma\) norm at most \(2\xi\) by the same computation as (3) with the difference map. At each ancestor, the difference occurs in the unique changed child and all unchanged sibling covariances are bounded by \(I\), so it propagates to the root with no increase in \(\Gamma\). Triangle over the nodes gives a root \(L^2\), hence \(L^1\), error at most \(2n_{\rm v}\xi\). Also the shrunken root's \(L^2\) norm is at most one. Choose \(\xi=O(\epsilon_0/(n_{\rm v}+1))\) with the usual budget and then run the exact rational grid algorithm. This handles an extremely ill-conditioned supplied gauge; norm control used the analytically canonical local maps, not a floating point assumption about the input tensors.

## 5. Combining with the stabilizer gauge

The exact [radix Fourier gauge](FactorWeightedPhaseDigitGauge.md) maps the stabilizer to a state of full support with entries
\[
          \alpha d^{-n_{\rm phys}/2}
                \prod_{p^a\Vert d} e_{p^{b_p}}\big(P_p(x^{(p)})\big).
\]
Here the \(P_p\) are fixed-degree polynomials in their own prime digits and \(b_p=a+\mathbf1_{p=2}\). The phase \(\alpha\) is the specified global phase at the original support reference. Apply the same local gauge to the other state, preserving its tensor-network representation and unit norm. Use the uniformly scaled bra amplitude \(w(X)\) of Section 2; the actual overlap is \(\alpha\) times the expectation of \(w(X)\) times the displayed modular phase. There is no extra exponential factor: the uniform-label law has mass \(d^{-n_{\rm phys}}\). Virtual nodes have deterministic input and no phase variable.

Apply Sections 2–4 to the gauged tree bra to get \(u(X)\) with total \(L^1\) error \(O(\epsilon_0)\), and Section 1 at the desired accuracy with pointwise bound \(T+\eta\). Multiplication by the modular phase and the optional label costs no norm factor. All time bounds are polynomial in input size and \(1/\varepsilon\), with fixed exponents depending on \(d,D_0,\Delta\); choosing \(\epsilon_0\) as a small constant fraction of \(\varepsilon\) and approximating the scalar \(\alpha\) in the usual encoding completes the claim.

## Prior context

Ordinary canonical MPS and open tensor representations are standard, e.g. [Pérez-García–Verstraete–Wolf–Cirac](https://arxiv.org/abs/quant-ph/0608197). Their exact contraction routines do not contract an arbitrary long-range stabilizer phase with the chosen tree. Approximate overlap of computationally tractable states has a known randomized algorithm [Van den Nest](https://arxiv.org/abs/0911.1624); both sides here are within the usual scope of that randomized estimate. The deterministic extension uses a fixed local dimension and bond and arity caps, and the phase grade from the cyclic-state digit gauge. Its new reductions are the covariance-controlled killed rounding of normalized tree amplitudes and the use of a deterministic tree automaton as a weight in the shifted conditional-variance recursion. No claim is made about overlapping two unrestricted networks, controlling additive error after postselection, or producing an efficient sampler for arbitrary stabilizer plus tensor-network processes.


## Reproduction

Run normal Python 3 (not optimized mode):

~~~sh
python3 verify_stabilizer_tensor_tree_overlap.py
~~~

The standard-library checker does exact enumeration and rational covariance comparisons on 33 trees and 1,516 input words, including actual cutoff kills and a local map that expands some fixed messages. It also checks 36 singular noncanonical gauges with exact square roots, and 24 sparse tree convolutions against independent input-word enumeration (1,402 weighted cells). This finite replay checks representative identities; the arbitrary-size approximation and bit precision follow from the proof.

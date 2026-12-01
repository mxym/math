# Deterministic Pauli readout with weak overlap and a strong core

The [folded-phase simulation](FactorFoldedWidthBridge.md) requires an actual endpoint Pauli-mass bound to control the size of its intermediate Fourier probes. A different normalization applies when weak gates have bounded **support overlap**. It allows an arbitrarily deep strong computation on a logarithmic number of wires and needs no Pauli-mass promise. Conversely, a compiler that must preserve even a short family of alternative local readouts cannot generally compress the strong wires to logarithmic size, even if every one of those readouts has constant Pauli mass throughout the source circuit.

## 1. Model and results

Let \(U\) be an explicit chronological unitary gate list, acting on computational input \(|0^n\rangle\), with output a signed tensor Pauli \(P\), of **arbitrary** weight. A known arbitrary output Clifford can be absorbed into the given Pauli. Grouping contiguous native gates on a fixed support and obtaining their exact matrices is permitted; the condition below is on those matrices and their supports. An arbitrary entangling Clifford on the **input** is not free, since the product input is essential in the factorization.

Label every group either weak or strong. Weak groups have support at most \(k\) and have a certified \(\|V-I\|_{\rm op}\le\beta\) (global scalar phases can be removed). Strong groups are exactly specified unitaries with no proximity condition. Their supports have a common union \(W\) of size \(r_c\), called the strong core; their number and chronological depth are not restricted. In the forward-plus-adjoint word, make a graph \(G\) on the **weak occurrences only**, with an edge if their supports intersect; the two copies of a gate are separate vertices. Let \(\Delta\) be the maximum degree, and use the explicit sufficient condition
\[
\beta \le \frac{1}{64(\Delta+1)^2}.
\tag{1}
\]
The gate representation is exact over a fixed number field (native Clifford+T is an example); local matrix products and the stated support graph can be obtained from the gate description. One can supply certified upper bounds on local distances or use the fixed-size Frobenius upper bound.

**Theorem 1.** For fixed \(k,\Delta\), the physical bias \(\mu=\langle 0^n|U^\dagger P U|0^n\rangle\) can be estimated deterministically to additive \(\varepsilon\) in \(\operatorname{poly}(N,1/\varepsilon)\exp(O(r_c))\) bit operations, where \(N\) is explicit input size. This permits \(O(\log N)\) **strong wires**, not just \(O(\log N)\) strong gates. There is no hidden promise on an observable, state, column, or unsigned path normalization. A bias estimate gives the one-bit probability \((1-\mu)/2\).

**Theorem 2.** No compilation to this model, with computational product input and \(r_c<m\), can simultaneously preserve all \(2m\) local \(X_j,Z_j\) expectation values of the \(m\)-qubit source \(|h\rangle^{\otimes m}\), to additive \(1/400\), where \(|h\rangle=e^{-i\pi Y/8}|0\rangle\). This holds with an arbitrary output Clifford and an arbitrary number of extra and possibly dirty wires. Each of the source's individual readouts has actual backward Pauli \(\ell_1\le\sqrt2\) at every native Clifford+T cut. The obstruction is to a **common** compiled state/word: it does not exclude a compiler designed for only one particular readout.

## 2. Far-off-diagonal readouts and marked sites

Write \(P\) up to its overall sign as a tensor of \(I,X,Y,Z\); let \(D\) be its \(X/Y\) support. A wire \(j\notin W\) belongs to at most \(\Delta+1\) weak occurrences \(F_j\), since they are a clique. For any chosen set \(A\subset D\setminus W\) having pairwise disjoint \(F_j\), expand just those occurrences as \(V=I+B\), \(\|B\|\le\beta\), or \(V^\dagger=I+B^\dagger\) on the other side. Leave all other occurrences as full unitaries. A term with no activated occurrence touching \(j\in A\) is zero: the only factor changing that wire would be the off-diagonal local \(P_j\). By triangle inequality and operator submultiplicativity,
\[
|\mu|\le \prod_{j\in A}\big((1+\beta)^{|F_j|}-1\big)\le 2^{-|A|}.
\tag{2}
\]
A defect in \(D\setminus W\) not touched by any weak occurrence is an immediate exact zero. Otherwise a greedy disjoint choice keeps at least \(|D\setminus W|/[k(\Delta+1)]\) defects, since any chosen defect rules out at most that many sites across its weak supports. If this gives \(|A|\ge \lceil\log_2(2/\varepsilon)\rceil\), output zero. We can therefore assume the combined marked wire set \(W\cup D\) has size at most \(r_c+O_{k,\Delta}(\log(1/\varepsilon)+1)\). Let \(J\) be the weak vertices incident to these wires, of size \(h\le(\Delta+1)|W\cup D|\).

## 3. A physical reference without defects or strong gates

Choose the reference Pauli \(Q\) equal to \(P\)'s local factor outside \(D\), and equal to \(I\) on \(D\). We take the global sign of \(P\) to be positive until the final output, without loss of generality. For any permitted subset \(S\) of weak vertices, write
\[
N_S(t)=\langle0|\text{doubled word with central }P,\ \text{all strong occurrences kept, weak }(I+tB_j)\ (j\in S)|0\rangle,
\]
and let \(D_S(t)\) be the same expression with **all strong occurrences omitted** and \(P\) replaced by \(Q\). Weak occurrences not in \(S\) are replaced by identity in both. The adjoint side uses \(B_j=V^\dagger-I\) without conjugating \(t\), so these are polynomials in complex \(t\), and at \(t=1\) the full permitted set gives actual unitary expressions. In particular, \(\mu=N_{V(G)}(1)\) and
\[
 |D_{V(G)}(1)|\le1.
\tag{3}
\]
No \(2^{n/2}\)-normalization is concealed in (3).

Expand \(D_S\) in activated sets. Vertices in distinct connected components of an activated set have disjoint supports, so the scalar factors over components in the product input. The local factor for uncovered wires is 1, since \(Q\) is diagonal with \(+1\) on \(|0\rangle\). A nonempty connected set \(\gamma\subseteq S\), called a polymer for this proof, has weight \(w_\gamma(t)\) bounded by \((|t|\beta)^{|\gamma|}\). Thus
\[
D_S(t)=\sum_{\Gamma}\prod_{\gamma\in\Gamma}w_\gamma(t),
\]
summing over disjoint, pairwise nonadjacent polymer sets. The bound is for full local operators, not a sum over their Pauli coefficients.

**Disk of radius 2.** Set \(\rho=1/[4(\Delta+1)]\) and \(d=\max(1,\Delta)\). For \(|t|\le2\) every \(D_S(t)\) is nonzero and \(|D_S/D_{S-v}-1|\le\rho\) for \(v\in S\). Use induction on \(|S|\), separating whether \(v\) is inactive or lies in a unique activated connected set:
\[
\frac{D_S}{D_{S-v}}=1+\sum_{\gamma\ni v} w_\gamma(t)\frac{D_{S\setminus N_G[\gamma]}}{D_{S-v}}.
\]
The deletion induction bounds the quotient by \((1-\rho)^{-(\Delta+1)|\gamma|}\le2^{|\gamma|}\). At most \(d^{2(a-1)}\) connected sets of size \(a\) contain a fixed vertex: use deterministic traversal of a spanning tree and encode its \(2(a-1)\)-step walk. Therefore the total correction is at most \(4\beta/(1-4\beta d^2)\le\rho\), by (1). The same proof works for every permitted induced subinstance.

## 4. The analytic ratio with an arbitrary computation in the core

In \(N_S\), for each activated weak set, distinguish its components \(\mathcal C\) touching \(J\) from all its other components. The latter are disjoint from the supports of all strong gates and from every \(X/Y\) factor of \(P\). They factor exactly as their \(D_S\) component weights. The marked components need not factor among themselves: their scalar is evaluated **together** with the strong gates on the core, in the original temporal order. Write \(B(\mathcal C)\) for the union of vertices in the marked components. Since all strong gates and the readout still have operator norm one,
\[
N_S(t)=\sum_{\mathcal C}w^P_{\mathcal C}(t)
       D_{S\setminus(N_G[B(\mathcal C)]\cup J)}(t),\qquad
 |w^P_{\mathcal C}(t)|\le (|t|\beta)^{|B(\mathcal C)|}.
\tag{4}
\]
This also includes the empty family, whose scalar can be zero. The trace on any uncovered flipped wire is a zero matrix element, not a division by zero. In (4), \(N_G[\cdot]\) is closed neighborhood; removing \(J\) separately prevents an unlisted marked component.

Let \(R_S(t)=N_S(t)/D_S(t)\); the reference is zero-free. Divide (4), delete vertices one at a time, and use the deletion bound. Each marked component can be rooted at its least marked vertex. Dropping the compatibility constraint upper bounds the sum by one choice of none or a rooted component at each \(v\in J\), giving
\[
\begin{split}
 |R_S(t)|&\le (1-\rho)^{-h}\sum_{\mathcal C}(4\beta)^{|B(\mathcal C)|}\\
 &\le (1-\rho)^{-h}\left(1+\frac{4\beta}{1-4\beta d^2}\right)^h
 \le 2^h \quad (|t|\le2).
\end{split}
\tag{5}
\]
This step is what avoids reliance on separately bounded Fourier probes or on the smallness of the strong gates. There is no assumption that the numerator itself is zero-free.

## 5. Computing the scalar and the full bit cost

The logarithm \(\log D_S(t)\) is analytic on the closed disk with branch \(\log D_S(0)=0\). The degree of \(D_S\) is at most \(b=|V(G)|\). By factoring its roots, at \(t=1\) the tail of its logarithm past order \(K\) is at most \(b\,2^{-K}\). The analytic ratio \(R_S(t)\) has tail at \(t=1\) at most \(2^h2^{-K}\) by Cauchy's estimate and (5). For \(S=V(G)\), take \(K=\lceil\log_2(64 (b+1)2^h/\varepsilon)\rceil\). Evaluating the product of the exponential of the truncated log and the truncated ratio now has error \(<\varepsilon/2\) by (3) and (5). Round final arithmetic within the remaining budget. If \(b=0\), simply simulate the strong core and evaluate the external product factor.

The truncated Taylor coefficients are constructed from small induced subsets as follows. For \(c_k(S)=[t^k]\log D_S(t)\) or \(c_k(S)=[t^k]R_S(t)\), let
\[
g_k(T)=\sum_{S\subseteq T}(-1)^{|T|-|S|}c_k(S).
\]
Then \(c_k(V(G))=\sum_T g_k(T)\).
* In both cases \(g_k(T)=0\) if \(|T|>k\), since in separate expansion variables a monomial of total degree \(k\) uses at most \(k\) weak occurrences. The empty term of the ratio is handled directly.
* For the log, disconnected sets vanish because of multiplicativity of \(D_S\), followed by log additivity.
* For the ratio, if a component of \(G[T]\) does not meet \(J\), it factors identically from \(N_S\) and \(D_S\) for every \(S\subseteq T\). Hence inclusion–exclusion in that component gives zero. This remains valid even with strong gates at arbitrarily many distinct times.

Enumerate connected subsets for the log by rooted walks of length at most \(2K-2\). For the ratio, pick a subset of the at most \(h\) canonical marked roots, allocate to its components sizes with total at most \(K\), and use walks of the allocated sizes from each root. Filtering or deduplicating all resulting supports costs at most \(2^{O(h+K)}(d+1)^{O(K)}\) candidates; in particular it is **not** \(h^{\Theta(K)}\). For any retained \(T\) enumerate its subsets to compute the inclusion–exclusion. For a small permitted subset, simulate each activated monomial directly on the union of the strong core and its at most \(kK\) touched wires, with flipped wires outside the union contributing zero. Other local readout factors on untouched \(|0\rangle\) can be removed. A dense simulation on these small unions, including all strong gates in order, costs \(\operatorname{poly}(N)2^{O(r_c+kK+K)}\) per permitted subset for its whole coefficient list. No full-size quantum state or observable is evaluated. Formal power-series division by \(D_S(0)=1\) gives the ratio coefficients and the derivative identity \(D_S'=D_S(\log D_S)'\) gives the log coefficients.

Over a fixed field, a product of the input denominators, then a polynomially bounded power of it, suffices for the exact coefficient computation; log coefficients also use factors of \(K!\). All matrix products have polynomial arithmetic depth and controlled height: a term uses at most the explicit strong gate count plus \(K\) weak factors, and Taylor division products contain at most \(K\) positive-degree factors. Sums over the enumerated terms contribute only their logarithmic count to the height. The truncated log is \(O(b)\) by the zero-free root bound, and the ratio approximation is \(O(2^h)\), so evaluating the scalar exponential and final product takes polynomial precision in \(b+h+\log(1/\varepsilon)\) and input coefficient size. This verifies the stated runtime, since \(h=O_{k,\Delta}(r_c+\log(1/\varepsilon)+1)\). The use of connected induced sets for polynomial interpolation follows the general method of [Patel and Regts](https://arxiv.org/abs/1607.01167); the short-time cluster context is discussed by [Wild and Alhambra](https://arxiv.org/abs/2210.11490). Here the normalization is a physical diagonal readout, and the arbitrary extensive Pauli and unbounded depth on the strong core are handled separately by (2) and (4).

## 6. The compiler obstruction

Consider a candidate word in this model before its free reporting Clifford. If a wire is outside \(W\), no strong gate touches it. In the forward word, expand **only** the weak gates touching this wire. The component having every such occurrence equal to identity cannot produce \(|1\rangle\) on that wire. Keeping every other operation full and unitary gives
\[
\|\Pi_{j=1}U|0\rangle\|
 \le (1+\beta)^{\Delta+1}-1 < 1/32
\]
by (1). Therefore its \(Z_j\) expectation is \(>1-2/32^2>0.99\). After an arbitrary reporting Clifford, these form \(n-r_c\) independent commuting Hermitian Pauli labels with expectations \(>0.99\).

In the desired reported state, each of the \(m\) magic wires has local \(X\) and \(Z\) expectation at least \(1/\sqrt2-1/400\). The local overlap with \(|h\rangle\) is at least \(1-1/(400\sqrt2)\), because \((X+Z)/\sqrt2\) is its Bloch observable. Project the full pure state onto \(|h\rangle\) on that one wire and normalize. The resulting state is a product across that wire, at pure-state trace distance at most \(\sqrt{1/(400\sqrt2)}\) from the actual state. Any Pauli acting nontrivially on that wire has expectation magnitude at most \(1/\sqrt2\) on the product state, hence at most \(1/\sqrt2+2\sqrt{1/(400\sqrt2)}<0.8\) on the actual state. The argument treats each wire separately and does not assume a high joint product fidelity. It also works for mixed garbage by purification if needed.

Consequently all \(n-r_c\) highly polarized labels act trivially on *each* of the \(m\) magic wires. A commuting isotropic Pauli label subspace on \(n-m\) wires has dimension at most \(n-m\), so \(n-r_c\le n-m\). Thus \(r_c\ge m\). The source is native: each \(|h\rangle\) preparation is one T-type rotation with surrounding local Cliffords. For any single local \(X_j\) or \(Z_j\) readout, other wires never contribute to its backward observable, and the one T action can increase its mass by at most \(\sqrt2\). Each local readout can also be reported as \(Z\) via an output one-wire Clifford. The obstruction thus still applies with these individually low-mass source promises.

## 7. Scope and an example outside the mass promise

For a simple example where a mass cap is not necessary for the positive theorem, take \(m\) disjoint one-qubit rotations approaching \(e^{-i(a/\sqrt m)Y}\) for fixed nonzero \(a\), and measure \(Z^{\otimes m}\) via a final parity Clifford. The bias approaches \(e^{-2a^2}\), while the Pauli \(\ell_1\) of the endpoint observable is \(\exp(\Theta(\sqrt m))\): each local conjugated Pauli has mass \(|\cos(2a/\sqrt m)|+|\sin(2a/\sqrt m)|\). The exact native version uses bounded-support one-qubit Clifford+T groups [synthesized](https://arxiv.org/abs/quant-ph/0505030) to \(O(m^{-3})\), which perturb each local coefficient by \(O(m^{-3})\), preserving both conclusions; \(\Delta=1\) and the weak test eventually holds. The example happens to factor, but the algorithm also handles noncommuting blocks on arbitrary bounded-overlap graphs and long interleaved strong words.

Theorems 1 and 2 give a positive subclass and a rigorous limit on a **readout-independent**, state-preserving bridge to it. This does not exclude a uniform gate-and-readout-dependent rewrite that retains just the one promised acceptance probability. Such a polynomial-time constant-gap rewrite from arbitrary BQP would imply \(\mathrm{BQP}\subseteq\mathrm P\) (with the usual promise analogue for circuits), but no such rewrite is proved here. No computational lower bound for single-readout simulation, oracle separation, or conclusion about general \(\mathrm P\) versus \(\mathrm{BQP}\) follows.

## Reproduction

Run `python3 verify_factor_weak_core_readout.py` with Python 3.10+ and no external packages. The checker uses exact rational local gates and validates the full physical scalar independently of the decomposition, the two inclusion–exclusion filters, the marked/unmarked split, the deletion-ratio bounds, and a finite off-diagonal-defect family. The asymptotic theorem and the output-Clifford compiler obstruction are proved above, not inferred from these checks.

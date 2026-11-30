# Signed overlap across arbitrary bounded quantum block partitions

**Theorem.** Fix an integer \(b\). Given two states \(A=\bigotimes_{i\in L}a_i\), \(B=\bigotimes_{j\in R}b_j\) on the same qubits, each written as a product of explicitly specified complex block vectors on at most \(b\) qubits, with each block norm at most one, one can deterministically estimate the **complex** overlap \(\langle A|B\rangle\) to absolute error \(\varepsilon\) in bit time \(\operatorname{poly}(n,L_{\rm in},1/\varepsilon)\), for fixed \(b\). The two partitions can differ arbitrarily; their incidence graph need not have bounded treewidth. A known local gate of bounded arity can be inserted by coalescing only the blocks of \(A\) that it meets. This extends the [physical history test](FactorDecodedQuantumHistory.md) to polynomial-weight coherent combinations of bounded block product snapshots, rather than just globally decoded flat charts. Neither an unrestricted snapshot representation nor a general circuit simulation is proved.

[Bravyi–Gosset–Movassagh](https://arxiv.org/abs/1909.11485) use near-identity cluster expansions for shallow-circuit mean values, and [Coudron–Gullans–Nelson–Rajakumar–Tan](https://arxiv.org/abs/2610.02146) obtain deterministic additive estimates of **probabilities** for all bounded-arity constant-depth circuits. In particular, the latter already imply efficient \(|\langle A|B\rangle|^2\) here. Our question is the complex overlap, necessary for coherent sums; taking a square root of a probability does not recover it. The cluster-expansion mechanism itself is not new; compare also [Midha–Zhang on cluster-corrected tensor networks](https://arxiv.org/abs/2510.02290), where convergence is based on decay of loop contributions. Here the needed small connected amplitudes are derived from a local physical overlap screen, rather than assumed. The specific reduction here uses a common intersection-cell vacuum and keeps the physical complex prefactor and the defects.

## 1. Screen the actual physical overlap and construct a shared reference

For simplicity the input block entries are rational real and imaginary parts. Constant-size blocks specified by efficiently approximable amplitudes can be rationally rounded and slightly shrunk: choosing local error \(\leq \varepsilon/(16n)\) and keeping all block norms \(\leq1\) gives total error bounded by the sum of local errors via telescoping. Thus all remaining arithmetic can use rational complex numbers. Take \(0<\varepsilon\leq1/2\).

Intersect the two partitions to form a bipartite incidence graph \(G\), with one edge per nonempty intersection cell. Its maximum degree is at most \(b\). Put \(D=\max(b,2)\), \(c_0=(D+2)^2\), \(s=1/(100c_0)\), and \(\tau=s^2/(100(D+1))\). For each left vertex \(i\), take the tensor product \(\rho_i=\bigotimes_{j\sim i}\rho^B_{ij}\) of the reduced matrices of the adjoining \(b_j\)'s on their respective intersection cells. These matrices have trace at most one. Compute \(p_i=\langle a_i|\rho_i|a_i\rangle\) locally. Call \(i\) bad when \(p_i<1-\tau\).

For a subset \(I\) of bad left vertices whose right neighborhoods are pairwise disjoint,
\[
 |\langle A|B\rangle|^2\leq\prod_{i\in I}p_i.
\]
Indeed use the measurement effects \(|a_i\rangle\langle a_i|\) and discard every left effect outside \(I\); the remaining expectation factors on disjoint right blocks, with any unused norm factors at most one. Greedily take a maximal such \(I\). The left conflict degree is at most \(D(D-1)\). Return zero if \(\prod_{i\in I}p_i\leq(\varepsilon/4)^2\), a certified physical error. Otherwise there are \(O_b(\log(1/\varepsilon))\) bad left vertices because \((1-\tau)^{|I|}>(\varepsilon/4)^2\). Mark these left vertices and their right neighbors as defects; write their set as \(J\). Then \(|J|=O_b(\log(1/\varepsilon))\). This test uses the exact rational probabilities and entails no diagonalization.

Every cell incident to a good left vertex has a reduced right matrix of largest eigenvalue \(\lambda_{ij}\geq1-\tau\), because \(p_i\geq1-\tau\), \(\|a_i\|\leq1\), and the largest eigenvalue of \(\rho_i\) is the product of the individual maxima, each at most one. Its principal eigenvector \(v_{ij}\) is unique up to phase. Choose a rational complex unit vector \(w_{ij}\) within \(\tau\) of \(v_{ij}\) up to phase. This can be done entirely rationally: on each constant-dimensional unit sphere take a fixed rational \(\tau/4\)-net and maximize \(w^\dagger\rho^B_{ij}w\) over it. A net candidate near the principal vector loses at most \((\tau/4)^2\) in Rayleigh quotient, by orthogonal decomposition. The top gap is at least \(1-2\tau\); hence the maximizer has squared projection loss at most \((\tau/4)^2/(1-2\tau)\) and phase-adjusted Euclidean discrepancy less than \(\tau\). A net of rational unit vectors is obtained from a fixed fine rational grid in dimension one less by stereographic coordinates, using both hemispheres. For a cell whose left end is bad use any rational unit vacuum.

At vertex \(v\) let \(P_v\) denote the tensor product *vector* of its incident \(w_{ij}\)'s. For a good left vertex, \(\rho_i\) has all eigenvalues on the complement of its principal product vector at most \(\tau\). If \(u\) is that product vector, then
\[
 1-\tau\leq p_i\leq |\langle u|a_i\rangle|^2+
          \tau(1-|\langle u|a_i\rangle|^2),
\]
so its squared reference overlap is at least \(1-2\tau\) before replacing principal vectors by rational anchors. At a nondefect right vertex \(j\), all neighbors are good left vertices. Its distinct cell projectors commute. Failure of their joint product is bounded by the sum of individual failures, so its squared overlap with the exact principal product is at least \(\sum_{i\sim j}\lambda_{ij}-(\deg j-1)\|b_j\|^2\geq1-D\tau\). Replacing exact by rational vectors changes each squared overlap by at most \(2D\tau\), using telescoping and irrelevant local phases. For every \(v\notin J\) we have
\[
 T_v=\alpha_v(P_v+E_v),\qquad \alpha_v=\langle P_v|T_v\rangle,\qquad
 \langle P_v|E_v\rangle=0,\qquad
 1-10(D+1)\tau\leq|\alpha_v|^2\leq1,\quad\|E_v\|\leq s.
\]
Here \(T_v\) is the supplied ket tensor. In the overlap network conjugate all left tensors and their scalars. Let \(\Lambda\) be the oriented product of the \(\alpha_v\)'s at the nondefect vertices. Each local reference is shared by both ends of a cell, and the all-vacuum contraction is exactly one.

## 2. Pure good regions: a complex logarithm at the physical scale

Consider the contraction with residual tensors allowed only on a subset \(W\) of nondefect vertices and vacuum on **all** other vertices. Before proportionality factors, allow \(P_v+zE_v\) on \(W\) with the *same formal variable* \(z\) on both sides of the overlap (orient the tensors before inserting \(z\)). Expand by the subset of residual vertices. The vacuum splits the contraction across connected components of the residual subset. For each nonempty connected \(C\subseteq W\), write \(w(C)\) for the contraction with residuals only on \(C\), projecting all boundary cells onto their vacua. The network is one bipartite inner product, so projection and the Cauchy–Schwarz inequality give \(|w(C)|\leq s^{|C|}\). Thus \(Z_W(z)\) is the sum of products of \(z^{|C|}w(C)\) over pairwise disjoint and nonadjacent connected subsets \(C\) of \(W\).

We give explicit zero-freeness. For \(v\in W\), deletion of \(v\) or selection of its unique component gives
\[
 Z_W=Z_{W\setminus\{v\}}+
       \sum_{\substack{C\subseteq W\ \mathrm{connected}\\v\in C}}
          z^{|C|}w(C)Z_{W\setminus N[C]} .
\]
Here \(N[C]\) is the closed neighborhood. Suppose every strictly smaller deletion ratio differs from 1 by at most \(\gamma=1/(D+1)\). On \(|z|\leq2\) the quotient of the last partition function by \(Z_{W\setminus\{v\}}\) then has magnitude at most \((1-\gamma)^{-(D+1)|C|}\leq5^{|C|}\), by repeated deletions. Connected sets of size \(\ell\) containing \(v\) number at most \(D^{2(\ell-1)}\): each is the set visited by a spanning tree depth-first walk of length \(2(\ell-1)\). Hence the new deviation is at most
\[
 \sum_{\ell\geq1}D^{2(\ell-1)}(10s)^\ell
 =\frac{10s}{1-10sD^2}\leq\gamma<1 .
\]
The induction starts with \(Z_\emptyset=1\). Every \(Z_W\) is nonzero on \(|z|\leq2\).

The branch \(\log Z_W(0)=0\) therefore has a truncation through degree \(m\) with error \(\leq n_V 2^{-m}\) at \(z=1\), where \(n_V=|L|+|R|\). In fact if the polynomial has roots \(r_k\) they all satisfy \(|r_k|>2\), and its \(j\)-th logarithm coefficient is \(-\sum_k r_k^{-j}/j\). Compute the coefficients only from connected supports of size at most \(m\): the Möbius sum
\[
 h_X(z)=\sum_{Y\subseteq X}(-1)^{|X|-|Y|}\log Z_Y(z)
\]
vanishes for disconnected \(X\) by factorization, and starts at degree \(|X|\) because \(j\)-th coefficient terms use at most \(j\) different vertices. More formally give each residual vertex its own variable, then substitute \(z\) for the allowed variables and zero for the rest; the Möbius sum retains precisely monomials of support \(X\). The sum of these \(h_X\)'s gives \(\log Z_W\). There are \(n_V D^{O(m)}\) candidate supports; \(Z_Y\) for any \(|Y|\leq m\) has coefficients computed by summing over its residual subsets and contracting their at most \(b m\) incident qubits. All pure-good logarithm coefficients are thus computed with \(n_V 2^{O_b(m)}\) operations. Exponentiating the truncation gives relative complex error \(\eta\) for \(m=O(\log(n_V/\eta))\).

The important scale bound is
\[
 \left|Z_W(1)\prod_{v\in W}\alpha_v\right|\leq1 ,
 \qquad |\Lambda Z_W(1)|\leq1
\]
(with left factors conjugated). The rescaled contraction is an actual inner product of unit or subunit **block** vectors: choose \(T_v\) on \(W\) and \(P_v\) everywhere else. The second inequality uses \(|\alpha_v|\leq1\) off \(W\). It avoids any assumption that the product of vacuum coefficients is not exponentially small.

## 3. Keep the defects and sum their attached components

If \(J=\emptyset\), the answer is \(\Lambda Z_{L\cup R}(1)\). Otherwise expand the nondefects in residual subsets while using the full tensor at every defect. Group the residual subsets by \(Q\): the residual vertices in components that touch \(J\). Every component of \(G[J\cup Q]\) meets \(J\). The other residual components can lie anywhere in
\[
 W(Q)=(L\cup R)\setminus\bigl(J\cup Q\cup N(J\cup Q)\bigr).
\]
Conversely adding any residual subset of \(W(Q)\) to \(Q\) does not change \(Q\). Write \(d(Q)\) for the contraction using residual tensors on \(Q\), full tensors on \(J\), and vacua outside \(J\cup Q\). All tensors at defects have norm at most one. The exact grouping identity and bound are
\[
 \langle A|B\rangle=\sum_{Q}\Lambda\,d(Q)\,Z_{W(Q)}(1),\qquad
 |\Lambda\,d(Q)\,Z_{W(Q)}(1)|\leq s^{|Q|}.
\]
Factorization across disjoint components follows from the product reference on each vacancy; projection of their boundary cells is contractive.

For counting and enumeration only, add a path through \(J\). Then \(J\cup Q\) is connected in a graph of degree at most \(D+2\); starting at a fixed defect, the walk argument above bounds the number with \(|Q|=t\) by \(c_0^{|J|+t}\). Thus the total omitted absolute contribution from \(t>r\) is at most \(c_0^{|J|}(c_0s)^{r+1}/(1-c_0s)\). Choose \(r=O_b(\log(1/\varepsilon))\) to make it \(\leq\varepsilon/4\); one sufficient choice is any integer \(r\) with \(2^{-r}c_0^{|J|}\leq\varepsilon/4\). Enumerate all candidate walks, remove duplicate visited sets and test the true attachment criterion in the original graph. There are \((1/\varepsilon)^{O_b(1)}\) retained sets. Contract each \(d(Q)\) directly, involving \(O_b(\log(1/\varepsilon))\) qubits. Approximate each pure factor to relative error \(\varepsilon/(4M)\) where \(M\) is the number retained. The scale inequality means the resulting *physical absolute* errors sum to at most \(\varepsilon/4\). In particular this step preserves destructive interference between defects and includes complex phases, rather than using their absolute values as estimates.

For bit complexity common integer denominators for the rational local tensors can be constructed by taking products of local denominators; they have polynomial bit length. Each contraction coefficient uses at most one oriented tensor per vertex. At logarithm degree \(m\) denominators divide a power at most \(m\) of a common denominator times a divisor of \(m!\), and the number of summed arithmetic terms is \(n_V 2^{O_b(m)}\) times at most \(2^{O(m\log n_V)}\) in unexpanded formal arithmetic, still with polynomial logarithmic size. Equivalently the recurrence \((\log Z)'=Z'/Z\) computes the same rational coefficients with polynomial bit lengths. The root bound above makes the absolute truncated complex logarithm \(O(n_V)\), so exponentiation to sufficient absolute precision requires only \(O(n_V+\log(M/\varepsilon)+1)\) target bits. Complex exponential via power series with standard range splitting suffices. Round with a separately reserved error \(\leq\varepsilon/4\). All other scalar factors are rational, and the optional initial local input rounding is covered by the remaining error budget.

## 4. What this adds to the physical history test

If a bounded-arity gate precedes the overlap, first merge just the blocks it acts on and update the merged vector. For a Pauli product, update each block locally without merging. Consequently all adjacent overlaps and readouts of a supplied coherent combination of polynomially many bounded-block product states can be estimated to the true physical precision if the total absolute coefficient weight is polynomial; expand pairs and divide their individual additive tolerances by the coefficient weight. The adjacent-error argument in the decoded-history note can then use these overlaps with no assumption of a common partition or bounded width over time. For the fixed-block-size family in the [global chart obstruction](FactorLowDegreeChartObstruction.md), these snapshots include the phase states directly. They still need not exist for general \(BQP\) circuits. The argument here neither reduces arbitrary depth to this block model nor proves \(P=BQP\).

**Checks.** Run `python3 verify_factor_signed_block_overlaps.py` without `-O`. It compares 20 exact complex overlaps, including two unrelated partitions with incidence graph K₃,₃, to shared-cell gauge transformations, independent screening, formal connected-support coefficients, and the defect-component partition. It also checks a 64-vertex grid fixture with physical overlap a^64 + i b^64, in which all nonempty residual supports of size less than 64 vanish by exact mode agreement. The rational finite tests illustrate the algorithm; validity for arbitrary instance size uses the scale and tail bounds above.

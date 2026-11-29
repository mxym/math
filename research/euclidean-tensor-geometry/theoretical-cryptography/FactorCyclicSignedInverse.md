# Cap-free fixed-shift positive inverse hardness by cyclic signed clocks

For each of the following two fixed pairs \((d,z_0)\),
\[
              (3,1+\sqrt2),\qquad (5,3),
\]
the following promise problem is PromiseBQP-complete under deterministic polynomial-time reductions. A succinct row circuit describes the signed adjacency \(H\) of a **connected simple bipartite \(d\)-regular graph**, all its nonzero entries being exactly \(+1\) or \(-1\). A marked vertex and rational threshold are supplied. Decide the comparison of its inverse diagonal in \(A=z_0I-H\), under a fixed constant additive separation from the threshold, \(A\succ0\), and \(\|A^{-1}\|\le 108(\lceil\log_2 N\rceil)^2\) for \(N\) vertices. In fact the reduction has \(\|A\|\le2z_0\), \(\|A^{-1}\|=\Theta((\log N)^2)\), and the marked inverse entry changes by order \(\log N\) across the source's promised gap. A constant-gap normalized version divides the marked inverse diagonal by one supplied positive scalar of order \(\log N\).

The cubic case uses one **fixed** scalar \(1+\sqrt2\) with a constant absolute comparison gap. This improves the combination of conditioning and precision in [the earlier open-clock construction](FactorUniformSignedCubicInverse.md) and uses neither a cap nor a length-dependent spectral tuning. [The later open-clock bipartite construction](FactorFixedShiftBipartiteCubicInverse.md) gave a different fixed scalar \(z_*\), with cubic inverse norm \(O((\log N)^3)\). The degree-five case here gives the fixed **rational** shift \(3\), not a claim about the rational shift of a cubic graph. The result is not an unsigned-girth theorem; these graphs have ordinary girth four.

## 1. A return transform with two nontrivial twist angles

Use the real Hadamard--Toffoli circuit model for bounded-error quantum acceptance, by [Shi](https://arxiv.org/abs/quant-ph/0205115) and [Aharonov](https://arxiv.org/abs/quant-ph/0301040). Let \(U\) be the source circuit and \(p\) its probability of output bit \(o=1\) on the zero input (a specified computational input could instead be used as the marked label). Append an angle bit \(a\). On the entire logical work space define
\[
 C=\Pi_0\otimes(-I_a)+\Pi_1\otimes J_a,\qquad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
 \qquad W=(U^\top\otimes I_a)C(U\otimes I_a),
\]
where \(\Pi_o\) tests the source output bit, and write \(P_o=U^\top\Pi_o U\). The operator \(C\) is a diagonal sign followed by a CNOT: the sign on \((o,a)\) is \(-1\) on both \(o=0\) values, and \((-1)^a\) on \(o=1\). Thus this exact monomial gate needs only a sign and two Hadamards on \(a\) surrounding a CZ. Both twists are bounded away from \(+1\) on the **entire** work space, including nonzero auxiliary inputs. In either twist direction,
\[
 (I-W)^\top(I-W)=(I-W^\top)^\top(I-W^\top)
                 =(4P_0+2P_1)\otimes I_a .
\tag{1}
\]
The sign, rotation and real conjugation are used on genuine linear operators, not on a postselected subspace.

Replace every Toffoli by Hadamard--CCZ--Hadamard, and combine diagonal signs into neighboring single-Hadamard slots, allowing signs on either side of the Hadamard. The first and last slots can carry any endpoint signs. The number \(T_0\) of slots in \(W\) is even: each source slot contributes twice, and \(C\) contributes two. For the cubic case take \(k=1\); for degree five take \(k=2\) and one additional cycling bit. Pad the total number \(n\) of work bits to at least \(T_0\) and a fixed minimum. On each nondummy bit append two successive Hadamard slots, preserving \(W\) and making every nondummy bit occur. For \(k=2\), in every slot tensor on a Hadamard on the same cycling bit, distinct from the designated logical Hadamard. Since the number \(T\) of slots is even, the cycling bit has net operator \(I\). In both cases the product of all slots on the entire work space is \(W\) tensored by identities on padding, which are henceforth implicit. We have \(2(n-1)\le T\le 3n\).

Denote the resulting slots \(Q_1,\ldots,Q_T\) in chronological order, so \(Q_T\cdots Q_1=W\). Every row and column of a slot has exactly \(2^k\) entries of magnitude \(2^{-k/2}\). Its nonzero positions allow any pattern of flips on its \(k\) Hadamard bits, including preserving the label. A local algorithm gives all the signs.

## 2. A physical signed graph with a flat clock degree

At slot \(t=0,\ldots,T-1\) and work label \(x\in\{0,1\}^n\), create vertices \(\ell_t(x),r_t(x)\). Connect each matching \(\ell_t(x),r_t(x)\) by a positive unit edge. From \(r_t(x)\) to \(\ell_{t+1}(y)\), with \(t+1\) read modulo \(T\) for vertex labels, add the edge of sign \(2^{k/2}(Q_{t+1})_{yx}\) whenever it is nonzero. There are no other vertices or edges. The graph is simple since \(T\ge 4\), bipartite with color classes \(\ell,r\), and exactly \(d=1+2^k\) regular. It is connected: any forward transition allows preserving the work label, and each bit can be flipped at a transition that acts on it while holding the other bits fixed. Starting at any vertex one can circulate to the desired clock index and change bits one at a time. Every transition contains a copy of \(K_{2^k,2^k}\) as an unsigned bipartite subgraph, so the ordinary girth is four.

Let \(s=2^{k/2}\) and \(z_0=1+s\). Initially in the physical work basis, the quadratic form of \(A\) is the sum of \(T\) unit-edge block energies \(\|u_{\ell_t}-u_{r_t}\|^2\) and \(T\) transport energies \(s\|u_{\ell_{t+1}}-Q_{t+1}u_{r_t}\|^2\). This identity uses orthogonality of \(Q_t\); the block scalar \(s\) is **not** a physical edge weight. In the orthogonal gauge \(u_{\ell_t}=V_t q_{\ell_t}\), \(u_{r_t}=V_t q_{r_t}\), \(V_t=Q_t\cdots Q_1\) and \(V_0=I\), every transport except the last is the identity. List the resulting clock sites as \(\ell_0,r_0,\ell_1,r_1,\ldots,r_{T-1}\), using indices \(0,\ldots,L-1\), where \(L=2T\). Then
\[
     E(q)= \sum_{i=0}^{L-1} w_i\|q_{i+1}-q_i\|^2,
     \qquad q_L=W^\top q_0,\qquad
     w_{2t}=1,\quad w_{2t+1}=s .
\tag{2}
\]
This is a twisted vector-valued Laplacian. Define its total series resistance \(\mathcal R=\sum_i w_i^{-1}=T(1+s^{-1})\).

For a fixed \(q_0\), the minimizing displacements along the path from \(q_0\) to \(W^\top q_0\) are \((W^\top-I)q_0/(\mathcal R w_i)\). Weighted Cauchy--Schwarz gives the matching lower bound. Thus the Schur complement onto the full \(q_0\) work space is
\[
      \mathcal R^{-1}(I-W^\top)^\top(I-W^\top).
\tag{3}
\]
This is not an approximation by a scalar path at the marked coordinate: elimination retains the entire work block before reading one coordinate. The gauge at site \(0\) is exactly the identity, so the inverse diagonal at the physical marked vertex \(\ell_0(0^n)\) is, by (1) and (3),
\[
      F=\mathcal R\langle 0^n|
                     (P_0/4+P_1/2)\otimes I|0^n\rangle
       =\mathcal R(1+p)/4 .
\tag{4}
\]
Use threshold \(3\mathcal R/8\). Values with \(p\ge2/3\) are above it by at least \(\mathcal R/24\); those with \(p\le1/3\) are below it by as much. Given integer \(T\), this threshold has polynomial bit approximations, and a rational rounding error below \(1/100\) preserves, for example, a promised gap of \(1/16\) with the indicated padding. Alternatively \(F/\mathcal R\) has threshold \(3/8\) and promised gap \(1/24\).

## 3. Uniform positivity, tight conditioning in this construction, and membership

Equation (1), telescoping (2) and Cauchy--Schwarz give
\[
   \sqrt2\,\|q_0\|\le\|(W^\top-I)q_0\|\le\sqrt{\mathcal R E(q)},\qquad
   \|q_i\|\le (1+1/\sqrt2)\sqrt{\mathcal R E(q)} .
\]
Since \(\mathcal R\le L\) and \((1+1/\sqrt2)^2<3\), summing gives \(E(q)\ge\|q\|^2/(3L^2)\). In particular the positivity promise is valid **for both outcomes and every work basis input**. As \(L=2T\) and \(T\le3n\le3\log_2 N\), the stated bound on \(\|A^{-1}\|\) follows. Conversely insert \(q_i=\sin(\pi i/L)v\) for any fixed nonzero work vector \(v\), with \(q_0=q_L=0\); this respects the twist. The standard sine path vector (or its three-term difference identity) gives Rayleigh quotient at most \(4s\sin^2(\pi/(2L))=O(T^{-2})\). The bound \(\|A\|\le 2z_0\) follows from \(\|u-Qu'\|^2\le2(\|u\|^2+\|u'\|^2)\) summed over the blocks. As \(N=2T2^n\) and \(T=\Theta(n)\), the resulting condition number is of exact order \((\log N)^2\), not an optimality statement for all reductions.

The row/sign circuit just computes one matching neighbor and the constant number of flips from one source slot. It is implementable by a deterministic polynomial-size classical circuit using the source gate list and clock index. No acceptance-dependent numbers occur in the specified graph or threshold. The shift \(1+\sqrt2\) is a fixed effective algebraic constant, not part of the succinct description. The shift \(3\) in degree five is exact and integral.

For membership, the reversible implementation of the supplied succinct row circuit gives sparse Hamiltonian simulation access (e.g. [Berry--Childs--Kothari](https://arxiv.org/abs/1501.01715)). Phase estimation on the marked basis state samples the spectral measure of \(A\) to inverse-polynomial spectral accuracy. Under the promised gap, \(x\mapsto1/x\) is polynomially bounded and Lipschitz with polynomial constant in \(\log N\) after clamping to the promised spectral interval. Thus polynomially many repetitions and polynomially precise estimates give constant absolute error with bounded probability of failure. All arithmetic on the given rational threshold and on the fixed algebraic shift uses polynomially many bits. The normalized version also has polynomial-time membership. The reduction has polynomial bit size and works on promises as well as on total BQP languages. A deterministic polynomial algorithm for this promise problem would give \(\mathsf P=\mathsf{BQP}\) on total languages; no converse about promise classes is needed.

## 4. A matched moment-order obstruction

After the same clock gauge, for any basis mark at site \(0\) and every integer \(0\le m<L\), the moment \((H^m)_{vv}\) is independent of \(W\) and of the mark's work label at fixed \(T,k\). Indeed expand block walks on the \(L\)-cycle. Any closed walk of length \(m<L\) has winding zero: the number of forward minus backward traversals equals \(jL\) with \(|j|L\le m\). The work product on it is \(W^j=I\), because the only non-identity transports are the wrap and its inverse. Each scalar walk weight depends only on the alternating profile \(1,s\). At length \(L\), the first two nonzero-winding walks are one full forward and one full backward turn, giving the additional value
\[
       s^T \langle 0^n|(W+W^\top)|0^n\rangle
                          =-2s^T(1-p).
\tag{5}
\]
One can choose a pair of sources with \(p=0\) and \(p=1\) on the same literal Hadamard schedule: use \(H I H\) versus \(H Z H\) on the output bit. Thus the physical unsigned graphs, numbers of vertices, shifts, spectral order bounds and marked labels agree. Their first \(L-1\) diagonal moments agree exactly, and their inverse diagonals differ by \(\mathcal R/4=\Theta(L)\). This forces the maximum moment order used by any reconstruction based **only on these exact moments and the common parameters** to be \(\Omega(\sqrt{\kappa})\) at this conditioning, even for constant absolute error. It does not lower-bound algorithms that inspect the full signed row circuit or the physical neighborhoods.

## 5. Relation to earlier work and verification

[Janzing--Wocjan](https://theoryofcomputing.org/articles/v003a004/) use cyclic and phase-shifted clock spectra for sparse-matrix powers. [Cifuentes--Wang--Silva--Berta--Aolita, Theorem 36 and Proposition 63](https://arxiv.org/html/2410.13937v2) already give the general inverse-diagonal completeness theorem and use cyclic phases for an inverse of a real sparse matrix that is not required to be positive. The use of cyclic computation or of a connection Laplacian is not new; see also [Bandeira--Singer--Spielman](https://arxiv.org/abs/1204.3873) and the twisted-cycle calculation in [Kenyon](https://arxiv.org/abs/1001.4028). The combination here uses two real twist sectors neither containing \(+1\), physically uniform signed regular edges with no caps, and a direct exact series Schur complement at the positive scalar edge. This gives the above simultaneous fixed parameters, the explicit conditioning and the moment obstruction. No unsigned uniform result, growing global girth, or resolution of \(\mathsf P\) versus \(\mathsf{BQP}\) is implied.

Run the accompanying normal Python 3 checker:
~~~sh
python3 verify_cyclic_signed_inverse.py
~~~
It computes source probabilities independently by applying the logical gate lists, constructs actual signed graphs of both degrees, verifies their graph properties, and computes marked inverse values by exact sparse Schur elimination over \(\mathbb Q(\sqrt2)\). It also compares the physical walk moments from the pair of matching schedules through their first full winding. The replay covers seven actual graphs (1,248 vertices total), 42 marked moment values from the two matched pairs, and two exact tests of the shifted spectral lower bound. The proof does not rely on these finite examples.

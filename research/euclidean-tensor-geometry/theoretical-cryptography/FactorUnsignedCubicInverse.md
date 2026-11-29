# Positive inverse hardness on ordinary unweighted cubic graphs

Consider a succinct neighbor circuit for a **connected simple ordinary cubic graph** \(G\), with adjacency \(B\) having entries only \(0,1\). Fix once and for all the real algebraic scalar
\[
        z=\frac{2+\sqrt2+\sqrt{10-4\sqrt2}}{2}
           \in(27/10,14/5),\qquad (z-\sqrt2)(z-2)=1 .
\]
Given a marked vertex and a rational threshold, deciding the marked diagonal of
\[
                            (zI+B)^{-1}
\]
to a fixed constant absolute comparison gap is PromiseBQP-complete, under the additional promises \(zI+B\succ0\), \(\|(zI+B)^{-1}\|\le C(\lceil\log_2 N\rceil)^2\) for an absolute constant \(C\), and ordinary girth four. The reduction has condition number \(\Theta((\log N)^2)\). No edge signs or weights occur in the **output** adjacency. The plus sign in \(zI+B\) is essential: this is a lower spectral edge and the produced graphs are nonbipartite. We also give an ordinary unweighted seven-regular version at the **fixed integer shift** \(5\).

The reduction uses the [cyclic signed clock](FactorCyclicSignedInverse.md), not the earlier tuned open-clock gadgets. The standard sign-to-edge-cover decomposition is due to [Bilu--Linial](https://arxiv.org/abs/math/0312022). A two-lift alone would leave the unwanted unsigned bipartite sector singular or indefinite at the desired shift. The extra square below moves the symmetric and antisymmetric sectors in opposite directions **without increasing physical degree**.

## 1. Unsigned cubic square cell

Recall from the signed-clock proof that the input real circuit \(U\) of acceptance probability \(p\) gives a work register of \(n\) bits and \(T=\Theta(n)\) single-Hadamard slots with diagonal signs. The slot matrices are \(Q_1,\ldots,Q_T\); their product is the orthogonal twist \(W\). At every site of the marked work block,
\[
  (I-W^\top)^\top(I-W^\top)=(4P_0+2P_1)\otimes I,\qquad
  \langle 0|P_1|0\rangle=p .
\tag{1}
\]
For topology, each ordinary signed clock port \(\ell_t(x)\) or \(r_t(x)\) has one within-slot matching bond and two signed gate-transition bonds. Here \(t\) runs modulo \(T\).

Make two ordinary exterior vertices for every port, with copy index \(\sigma\in\{0,1\}\). For a gate-transition sign \((-1)^h\) between two base ports \(u,v\), put an ordinary edge between \((u,\sigma)\) and \((v,\sigma+h\bmod2)\) for both \(\sigma\). Do **not** include the base within-slot matching edges. Instead, for each fixed \(t,x\) create four new interior vertices \(L_0,L_1,R_0,R_1\). Join them in the square with edges
\[
                   L_0L_1,\quad R_0R_1,\quad L_0R_0,\quad L_1R_1 ,
\]
and join each of them by a single bridge to its corresponding exterior vertex \(\ell_t(x,\sigma)\) or \(r_t(x,\sigma)\).

Every exterior vertex has two gate-transition edges and one bridge. Every interior vertex has two square edges and one bridge. The graph is simple, and connected because each square with its bridges connects both ports and both copies and the base clock support is connected. The interior squares contain four-cycles. Exterior-only edges are bipartite, the interior induced graph is a disjoint union of squares, and the bridges are a matching, so none of these parts can participate in a triangle. Thus the ordinary girth is four. There are \(N=8T2^n\) vertices. All neighbors can be specified by a deterministic polynomial-size circuit; connections inside a cell do not depend on the source computation.

Simultaneously swap copies \(0,1\) on the exterior and interior. This symmetry decomposes the matrix into parity sectors \(\eta\in\{+1,-1\}\). The gate-transition adjacency in the plus sector is the entrywise absolute gate adjacency; in the minus sector it is the original signed gate adjacency. A physical exterior basis vertex has equal squared weight \(1/2\) in the two sectors.

In each sector the cell's interior block of \(zI+B\), with left and right coordinates, is \((z+\eta)I+X\), where \(X\) exchanges the coordinates. The exterior-to-interior bridge is the identity. Eliminate all interior vertices, which have principal block bounded below by \((z-2)I\succ0\). The inverse of the displayed interior block is \(a_\eta I-b_\eta X\), with
\[
          a_\eta=\frac{z+\eta}{(z+\eta)^2-1},\qquad
          b_\eta=\frac{1}{(z+\eta)^2-1}>0 .
\]
The exterior Schur matrices are consequently
\[
            S_\eta=(z-a_\eta)I+b_\eta X_{\rm slot}+G_\eta ,
\tag{2}
\]
where \(X_{\rm slot}\) is the collection of within-slot exchanges and \(G_\eta\) the appropriate gate-transition adjacency. In the plus case \(\|G_+\|\le2\): each exterior port belongs to a single gate-transition block with two neighbors. Since \(a_++b_+=1/z\),
\[
                   S_+\succeq(z-1/z-2)I=:\delta_+ I,
                   \qquad \delta_+>3/10.
\tag{3}
\]
Here \(z>27/10\) gives the last strict inequality.

## 2. The informative lower-edge sector

The equation for \(z\) gives \(z-a_--b_-=\sqrt2\), since \(a_-+b_-=1/(z-2)\). Conjugate \(S_-\) by multiplying all right exterior ports by \(-1\); this only changes off-diagonal signs, because every term in \(b_- X_{\rm slot}+G_-\) joins a left to a right port. The result is precisely the twisted vector path from the signed-clock proof, with alternating positive conductances \(b_-\), \(\sqrt2\) and with scalar diagonal \(b_-+\sqrt2\). The circuit gauge is again the identity at the marked exterior left site. Set
\[
             \mathcal R_-=T(b_-^{-1}+1/\sqrt2).
\]
For a fixed work vector at site \(0\), its final vector after opening the twist is \(W^\top\) times that vector. The same weighted telescoping argument as for the signed clock therefore gives the work block Schur matrix \(\mathcal R_-^{-1}(I-W^\top)^\top(I-W^\top)\). In view of (1), the marked exterior inverse diagonal in the minus sector is
\[
                 F_-=\mathcal R_-(1+p)/4 .
\tag{4}
\]
All edge weights in this equation are **Schur or orthogonal-gauge parameters**, not weights of the ordinary graph.

Uniform positivity follows without estimating \(p\). The conductances \(b_-\), \(\sqrt2\) are fixed strictly positive constants. A vector \(q\) on the \(2T\) clock sites has energy \(E=\sum_i w_i\|q_{i+1}-q_i\|^2\) with \(q_{2T}=W^\top q_0\), so \(\sqrt2\|q_0\|\le\sqrt{\mathcal R_- E}\), and \(\|q_i\|\le(1+1/\sqrt2)\sqrt{\mathcal R_- E}\). Summing shows \(\lambda_{\min}(S_-)\ge cT^{-2}\). A sine vector vanishing at both copies of the opened endpoint has Rayleigh quotient \(O(T^{-2})\), so the gap has order \(T^{-2}\). On the full positive matrix eliminating the interior is a block congruence with transformation and inverse bounded in norm by a fixed constant, since the bridge has norm one and the interior lower bound is the fixed \(z-2>0\). Hence the full matrix's least eigenvalue has order \(T^{-2}\) too, using (3). Its norm is at most \(z+3\). Since the graph is ordinary cubic and \(z<3\), positivity precludes bipartiteness: a bipartite cubic graph would have adjacency eigenvalue \(-3\).

At \(\ell_0(0,\sigma)\) in the physical basis the inverse diagonal is
\[
       \tfrac12(F_-+F_+),\qquad
       F_+=\langle \ell_0(0)|S_+^{-1}|\ell_0(0)\rangle
                     \in[0,\delta_+^{-1}].
\tag{5}
\]
Use threshold \(3\mathcal R_-/16\). In the yes case \(p\ge2/3\) the value exceeds it by at least \(\mathcal R_-/48\); in the no case \(p\le1/3\) the value is below it by at least \(\mathcal R_-/48-1/(2\delta_+)\). Fixed padding makes \(T\) large enough that both gaps exceed \(1\). Neither computing \(F_+\) nor any cancellation of nearly equal growing quantities is necessary. Round the threshold to a rational within \(1/10\). The row operations and bit approximation of the algebraic constants are deterministic polynomial-time. The same statement with an **instance-dependent rational shift** holds by rounding \(z\) upward within \(c'T^{-6}\); the positive gap persists and the inverse changes in norm by \(O(T^{-2})\), via the resolvent identity, with \(c'\) an appropriate fixed constant. This latter variant is not a claim of a fixed rational scalar for the cubic graph.

## 3. Fixed-integer shift on ordinary seven-regular graphs

Use the degree-five signed cyclic clock instead. Its \(k=2\) slots on two current Hadamard bits have all \(4\times4\) nonzero sign blocks of the form \((-1)^{x^\top y+u(x)+v(y)}\) up to the usual bit ordering, with \(x,y\in\mathbb F_2^2\). The other bits are conserved in each gate block. Let \(h_{uv}\) be the bit describing the base signed adjacency, and introduce a second symmetric edge sign \(e_{uv}\), zero on a within-slot matching. On forward gate-transition edges set \(e_{uv}=x^\top D y\), with
\[
             D=\begin{pmatrix}0&1\\1&1\end{pmatrix}\quad
                    \text{over }\mathbb F_2.
\]
The rule on the reverse direction is the same edge bit as in the forward direction. Both \(D\) and \(I+D\) are invertible. Therefore for any gate slot the solely second-signed block and the doubly signed block, each divided by \(2\), are real orthogonal matrices: two distinct rows differ by a nontrivial bilinear character, and any row or column signs do not affect orthogonality. Their upper and lower spectral magnitudes on the full clock are at most \(1+2=3\), using one matching and the gate block of norm two at each port.

Create four vertices \((v,\sigma,j)\) per base vertex, indexed by two bits. A base edge \(uv\) gives the four ordinary lifted edges \((u,\sigma,j)\)--\((v,\sigma+h_{uv},j+e_{uv})\), with bit arithmetic. Within each fiber add the four edges of the ordinary \(K_{2,2}\) between the two \(\sigma\)-halves, with all pairs of \(j\) permitted. The ordinary graph is simple, connected and seven-regular. On a Fourier sector \((\alpha,\beta)\in\mathbb F_2^2\) of the fiber, these inner edges contribute \((-1)^\alpha(1+(-1)^\beta)\). The base adjacency has sign \((-1)^{\alpha h_{uv}+\beta e_{uv}}\). Thus at shift \(5\) the informative sector \((1,0)\) is \(3I+H\), with \(H\) the original signed adjacency. It is conjugate to \(3I-H\) by the bipartition sign on the **base**. The \((0,0)\) sector has scalar diagonal \(7\) and base norm at most \(5\); each remaining sector has scalar \(5\) and norm at most \(3\) by the two orthogonal gate patterns. All nuisance sectors are bounded below by \(2I\). The informative sector has the previous \(T^{-2}\) gap and inverse diagonal \(\mathcal R(1+p)/4\) with \(\mathcal R=3T/2\). Each physical basis mark has squared weight \(1/4\) in each sector. The threshold \(3\mathcal R/32\) again separates the cases after fixed padding (nuisance contribution at most \(3/8\)). This is a fixed integer shift on ordinary graphs, not on weighted or signed ones; since the graph is ordinary seven-regular and \(5<7\), it too is nonbipartite. Its ordinary girth is four: the fiber contains a square; a triangle confined to distinct fibers would project to a triangle in the bipartite base, and one with exactly two fibers is impossible because each base-edge lift is a matching.

## 4. Membership, boundaries, and exact replay

As for the preceding signed-clock construction, sparse Hamiltonian simulation and phase estimation on the marked basis vector give bounded-error polynomial time in the bit size of the succinct description under an inverse-polylogarithmic gap. Estimating the bounded reciprocal of the spectral sample gives its inverse diagonal. The reduction's gap is of order \(T^{-2}\) and its size is exponential in \(n=\Theta(T)\). Thus both new promise problems are PromiseBQP-complete. The general inverse-entry theory is [Cifuentes--Wang--Silva--Berta--Aolita, Theorem 36](https://arxiv.org/html/2410.13937v2); its scope does not impose the fixed ordinary adjacency and positive single-sign conditions above. The general equivalence of sign sectors and graph lifts is not claimed new. The degree-preserving square and the two orthogonal sign patterns address the actual obstruction to positivity of the otherwise uninformative sectors.

There is a distinct, easy direction for the opposite sign. For an ordinary \(d\)-regular graph, \(zI-B\succ0\) necessarily requires \(z>d\) by the constant-vector eigenvalue. For a fixed such \(z\), truncating a geometric series in \(B/z\) at constant order gives a deterministic constant-additive estimate of a marked inverse diagonal via bounded-depth local walks; the tail is uniformly geometric. The above theorem is about \(zI+B\) with \(z<d\), not that case or an \(M\)-matrix. It establishes no unrelativized separation or equality of \(\mathsf P\) and \(\mathsf{BQP}\).

Run normal Python 3 (with the signed-clock checker in the same directory):
~~~sh
python3 verify_unsigned_cubic_inverse.py
~~~
The checker creates actual ordinary graphs, checks their degree, simplicity, connectivity, nonbipartiteness and witnessed four-cycles, and uses exact sparse elimination on the physical cubic matrix over \(\mathbb Q(\sqrt2,z)\). It independently compares the physical inverse value with the two parity contributions and tests the integer-shift higher-degree variant over the rationals. The normal replay covers four physical cubic graphs (3,200 vertices total), three physical seven-regular graphs (1,792 vertices total), and 112 explicit auxiliary Hadamard blocks. The analytic proofs supply the uniform assertions.

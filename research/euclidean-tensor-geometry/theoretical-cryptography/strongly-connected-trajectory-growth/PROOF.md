# Exact fixed-length observation growth on strongly connected graphs

## 1. Statement

Let \(G\) be a finite strongly connected directed multigraph with at least one edge, with a rational vector label \(a_e\in W=\mathbb Q^d\) on each edge. Loops and parallel edges are allowed. Let \(T:W\to W\) be a rational linear map with every eigenvalue zero or a root of unity. For a path \(P=e_0\cdots e_{n-1}\) define its observation
\[
          A_T(P)=\sum_{j=0}^{n-1}T^j a_{e_j}.
\]
We count distinct observations, not paths. Let \(\mathcal O_n(q,p)\) be the set of these observations for paths of length exactly \(n\) from fixed \(q\) to fixed \(p\). Its size is zero at inadmissible lengths.

Let \(W_1=\operatorname{im}T^d\), the invertible part of the Fitting decomposition, and project every edge label to it along \(\ker T^d\). In the definitions below work with these projected labels and the invertible restriction, still written \(T\). Let \(g\) be the period of \(G\), the greatest common divisor of the positive lengths of loops at \(q\). Define
\[
  U_q=\operatorname{span}_{\mathbb Q}
      \{ A_T(P)-A_T(Q):
          P,Q\text{ loops at }q,\ |P|=|Q|\}.                    \tag{1}
\]
Then \(T^g U_q=U_q\). Choose for the moment any positive integer \(M\) divisible by \(g\) and by the orders of the eigenvalues of \(T\) on \(W_1\). Set \(D=T^M-I\), which is nilpotent on \(W_1\), and
\[
    J=\sum_{k\ge0}(k+1)\dim_{\mathbb Q}
             \bigl(D^k U_q/D^{k+1}U_q\bigr).                   \tag{2}
\]
This integer is independent of \(M\), \(q\), and the endpoint \(p\). It and a basis of \(U_q\) are computable from the explicit rational input in deterministic polynomial **bit** time, without constructing \(M\) or unfolding a long block graph.

**Theorem.** For every fixed input \(G,T,(a_e)\) with the above hypotheses, and endpoints \(q,p\), there are positive constants \(c,C\) such that
\[
                  c\,n^{J}\le |\mathcal O_n(q,p)|\le C\,n^J       \tag{3}
\]
for every sufficiently large admissible \(n\). The result does not claim an exact limiting constant or a polynomial bound on the onset of the asymptotic. In particular it describes fixed-length sets even when the graph is periodic, without counting either signed words in a group ball or the multiplicity of paths.

If \(W_1=0\) use \(U_q=0,J=0\). A single edgeless vertex has no positive admissible lengths and is separately trivial.

## 2. Loops, periodicity and the small subspace

First the nilpotent part can be removed with only a constant factor in cardinality. Indeed it receives contributions from at most the first \(d\) edge labels of a path, since \(T^d\) vanishes there. The set of possible nilpotent components is contained in one fixed finite set over all path lengths. Projected paths have exactly the same admissible lengths; projecting their observations cannot increase the count, and each fibre has at most the fixed finite number of nilpotent components. Henceforth assume \(T\) invertible.

Composition in the stated orientation gives
\[
          A_T(PQ)=A_T(P)+T^{|P|}A_T(Q).                        \tag{4}
\]
For any positive length \(\ell\) of a loop at \(q\), use one such loop as common prefix to a same-length pair. This gives \(T^\ell U_q\subseteq U_q\); invertibility and equality of dimensions imply equality. This gcd is independent of the start vertex: wrapping a loop at another vertex and subtracting the length of the wrapping loop shows one divisibility, and interchanging the vertices gives the other. The gcd \(g\) is an integer combination of finitely many such lengths, so \(T^g U_q=U_q\) by also using inverse powers. If \(q'\) is another vertex, wrap all loops at \(q'\) with one fixed path \(q\to q'\) of length \(a\) and one \(q'\to q\). Then \(T^a U_{q'}\subseteq U_q\), and wrapping in the other direction gives the reverse inequality on dimensions. Thus \(T^a U_{q'}=U_q\), and as \(T^a\) commutes with \(T^M\), transports all ranks in (2).

For use in the proof, form the graph whose edges are paths of length \(M\) in \(G\), labelled by the \(A_T\)-observations of those paths. Keep the set of vertices reachable from \(q\) in this block graph. It is strongly connected: if an original path from \(q\) to \(u\) has length \(a\equiv0\bmod M\) and a path \(u\to q\) has length \(b\), then the latter followed by \(M-1\) copies of the closed path of length \(a+b\) returns from \(u\) to \(q\) in length a multiple of \(M\). Each intermediate block-start vertex in those paths belongs to the reachable set. In this graph the step map is \(S=T^M\) and block observations are precisely the original observations at the corresponding lengths.

The same-length loop differences span the **same** space in the block graph. Its differences are among those in (1). Conversely for any original pair of length \(\ell>0\), append a common suffix of length \((M-1)\ell\) formed by repeating either of those loops. The resulting pair has length \(M\ell\), belongs to the block graph, and has the same difference by (4). The empty pair has difference zero. In particular \(U_q\) is already a span of true differences in the block graph, with no enlargement from ambient coordinates.

The ranks in (2) depend only on the sizes of the Jordan blocks of \(T^g|_{U_q}\). Its eigenvalues are roots of unity. On a block at \(\lambda\), a polynomial with a simple zero at \(\lambda\) acts as one Jordan nilpotent times an invertible polynomial of that nilpotent, so it has the same power ranks. Both \(X^{M/g}-1\) and the squarefree part of the minimal polynomial of \(T^g|_{U_q}\) have simple zeros there. This proves independence of \(M\) and explains why constructing \(M\) is unnecessary for computing \(J\).

## 3. Removing drift and vertex potential

The crucial upper bound is not obtained by intersecting an ambient Jordan filtration with \(U_q\). Such an intersection can give the wrong weights. Instead the labels are reduced to \(U_q\) by subtracting a quotient drift and a twisted potential.

Work in the strongly connected block graph of §2, with step \(S=T^M\). Write bars for quotient by \(U_q\); \(\bar S\) is well-defined and unipotent. For each positive loop length \(n\) occurring at \(q\) in this graph, all such loops have the same observation \(c_n\) in the quotient by (1). Put \(F_n(Z)=1+Z+\cdots+Z^{n-1}\). The operator \(F_n(\bar S)\) is invertible, since its scalar on every Jordan block is \(n\ne0\). For any two such lengths \(n,k\), repeat a length-\(n\) loop \(k\) times and a length-\(k\) loop \(n\) times. The common-length observations in the quotient satisfy
\[
     F_k(\bar S^n)c_n=F_n(\bar S^k)c_k.
\]
Using \(F_k(\bar S^n)F_n(\bar S)=F_{nk}(\bar S)\) and its counterpart on the right, invertibility gives
\[
       F_n(\bar S)^{-1}c_n=F_k(\bar S)^{-1}c_k=\bar a .
\]
Subtract \(\bar a\) from every block label. Then every loop at \(q\) has quotient observation zero, even though non-loop paths need not have zero observations.

For each vertex \(u\) take any path \(R_u:u\to q\) in the block graph. Let \(\bar h(u)\) be its observation after this subtraction. If \(P:q\to u\) has length \(n\), the zero observation of \(PR_u\) says its subtracted observation is \(-\bar S^n\bar h(u)\). This also shows independence from the choice of \(R_u\) by comparing with the same \(P\). We may take \(h(q)=0\) in the quotient. Appending an edge \(u\to v\) to \(P\) and applying the same formula at \(v\) yields the quotient identity
\[
          \bar a_e-\bar a=\bar h(u)-\bar S\bar h(v) .           \tag{5}
\]
Here \(a_e\) denotes an entire block-edge label. This is a finite twisted coboundary identity; it uses exactly equal-length loop data and a constant drift, not a claim that all original loop observations vanish.

Choose any rational lifts \(a,h(u)\) to \(W_1\). Each new block-edge label \(\tilde a_e=a_e-a-h(u)+S h(v)\) lies in \(U_q\). By telescoping, the original and new observations for paths of the same length \(n\) with the same start and endpoint differ by the constant
\[
                       F_n(S)a+h(\text{start})-S^n h(\text{end}) .
\]
Hence their cardinalities agree. All new labels are from one fixed finite subset of \(U_q\), with no additional allowance for state dependence in an upper bound.

Use a rational decomposition of \(U_q\) into complements of consecutive subspaces \(D^kU_q\supseteq D^{k+1}U_q\), where \(D=S-I\). On level \(k\), \(S^j\tilde a_e=(I+D)^j\tilde a_e\) has coordinates \(O((j+1)^k)\): binomial terms of degree greater than \(k\) vanish under projection to that level. The coordinates share a fixed denominator in this basis since the finitely many vectors \(D^k \tilde a_e\) suffice for all binomial expansions. Each path observation at level \(k\) therefore has coordinates in a fixed rational lattice, with lengths \(O((n+1)^{k+1})\) per coordinate. Multiplication of the coordinate counts gives \(O((n+1)^J)\) for each endpoint in the block graph. In the original graph, write the length as \(Mn+r\), \(0\le r<M\). Split off the length-\(r\) suffix. There are finitely many intermediate vertices and suffix observations, independent of \(n\); (4) translates the prefix for each suffix. Summing these upper bounds gives \(O((Mn+r)^J)\) at all large original lengths. All constants in this step may depend on the fixed input.

## 4. Lower bound on each admissible length sequence

Take finitely many genuine same-length loop differences spanning \(U_q\) in the block graph, using §2. For their positive pair lengths \(\ell_1,\ldots,\ell_s\), choose a common positive multiple \(L\). For each pair of length \(\ell_i\), append the same loop of length \(L-\ell_i\), obtained by repeating a loop of length \(\ell_i\) from that pair. The resulting differences at length \(L\) have not changed. If \(U_q=0\), choose for \(L\) any positive loop length in the block graph; there is one since \(G\) has a cycle through \(q\). Thus the finite alphabet \(\mathcal B\) of observations of all length-\(L\) loops at \(q\) in the block graph is nonempty, and its differences span exactly \(U_q\).

Concatenating these loops produces the **unconstrained** trajectory of \(\mathcal B\) under \(S^L\) inside the observations at original lengths \(MLk\), \(k\ge0\). The visible space of the alphabet is \(U_q\), since that space is \(S\)-invariant and already spanned by differences. The ranks of \((S^L-I)^j\) on this space equal those of \(D^j\), because \(S^L-I=D(LI+\cdots)\) and the factor in parentheses is invertible. The all-alphabet quasi-unipotent theorem [PR, Theorem (2)] gives at least a positive constant times \(k^J\) observations. It applies even if the loop alphabet is narrow or some different loops have equal observations. This is the only unconstrained growth input.

It remains to handle arbitrary admissible lengths and the prescribed endpoint \(p\). For each residue class modulo \(ML\) in which a path \(q\to p\) exists, fix one such path whose length is \(s_r\). For an admissible sufficiently large \(n\) in that class, \(n-s_r\) is nonnegative and divisible by \(ML\). Append the fixed path to every concatenation at that prefix length. Equation (4) adds the same vector to each observation, so it preserves distinctness. Since the finitely many \(s_r\) are fixed, this proves the lower bound \(c\,n^J\) on **all sufficiently large admissible lengths**, including when there are holes in the set of admissible lengths. It does not make a large inadmissible length admissible.

## 5. Polynomial computation without block expansion

The algebra in (5) and the finite alphabet in §4 are for the proof of the asymptotic; they need not be constructed. We compute (1) on the original graph via the following familiar affine-span reachability method.

Use synchronized pairs of vertices, with **reverse** steps: for edges \(e:u\to v\) and \(f:u'\to v'\), there is a step from \((v,v')\) to \((u,u')\) acting linearly on \((x,c)\in W_1\oplus\mathbb Q\) by
\[
             (x,c)\longmapsto (T x+c(a_e-a_f),c).
\]
Start with vector \((0,1)\) at \((q,q)\) and zero span elsewhere. At each paired vertex keep the rational linear span of all reachable vectors; propagate each subspace by its step matrices, sum with the prior subspace, and stop at the first simultaneous fixed point. Reversal is important: prepending an original edge puts its label at exponent zero, and multiplies the accumulated observation by \(T\), exactly as in (4). The reachable vectors at \((q,q)\) are precisely the lifts \((A_T(P)-A_T(Q),1)\) of equal-length pairs of loops, including the empty pair. Projecting the span onto \(W_1\) therefore gives (1). Allowing linear combinations before a step is exact because each step is linear on the augmented coordinates.

At most \(|V(G)|^2(\dim W_1+1)\) synchronous rounds can strictly increase the sum of the dimensions; one extra round detects closure. All intermediate spans have generating families of actual reachable vectors of path length at most the number of rounds so far. Products of that polynomial length in rational input matrices have polynomial bit size by clearing the denominators and bounding entries by matrix dimension times the maximum magnitude at each multiplication. Selecting independent actual vectors gives a small basis; the canonical rational RREF itself has polynomial bit size by minors. Thus exact span arithmetic computes the same spaces in polynomial bit time. Computing \(W_1=\operatorname{im}T^d\) and the projection along \(\ker T^d\) was also polynomial rational linear algebra.

For the period, choose directed paths of distances \(d(u)\) from \(q\) to each \(u\), with \(d(q)=0\), and take the gcd of the integers \(d(u)+1-d(v)\) for edges \(u\to v\), using absolute values. Every loop length is divisible by this gcd by telescoping. Conversely each such edge gives a difference of two loop lengths by completing with one fixed path \(v\to q\), so the period divides all these integers. They are not all zero when a positive cycle exists. The period is at most the number of vertices since it divides the length of a simple directed cycle. Compute \(B=T^g|_{U_q}\) by exact rational powers, its minimal polynomial by a linear dependence among \(I,B,\ldots,B^{\dim U_q}\), and its squarefree part \(p\) via a polynomial gcd with the derivative. The ranks of all powers of \(p(B)\) give (2) by §2. No root isolation, cyclotomic factoring, or powering to \(M\) is required for this computation. If \(U_q=0\), simply return \(J=0\). The bit bound here is for the exponent and subspace; it does not produce uniform asymptotic constants or list all observations of very long paths.

## 6. Concrete boundaries

If two vertices \(q,u\) alternate and parallel \(q\to u\) edges have labels \(0,b\), with the \(u\to q\) label zero, then \(U_q\) is the cyclic span of \(b\) under \(T^2\). It need not be \(T\)-invariant. For \(T=\begin{pmatrix}R&I\\0&R\end{pmatrix}\) with \(R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) and \(b=(0,0,0,1)^{\mathsf T}\), this is two-dimensional and \(T^2\) has a single size-two Jordan block on it. Thus \(J=3\) on both positive even \(q\to q\) and odd \(q\to u\) lengths, not the ambient index six.

A strongly connected graph may have labels spanning the ambient space while \(U_q\) is just its lowest Jordan line. For \(T=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), take edges \(q\to u\) with label \(-e_1\), \(u\to q\) with label \(2e_2\), and two self-loops at \(q\) labelled \(e_2,e_2+e_1\). Modulo \(\mathbb Q e_1\), this is (5) with \(a=e_2,h(q)=0,h(u)=e_2\). The two loops give difference \(e_1\), so \(J=1\). An ambient weight assigned to the deepest coordinate would incorrectly give two.

Strong connectivity cannot just be deleted. With a zero-labelled self-loop at each of two vertices \(q,p\), and only one extra edge \(q\to p\) labelled \(e_2\) for this last \(T\), \(U_q=0\) but there are \(n\) distinct observations from \(q\) to \(p\) in length \(n\): choose the position of the edge carrying \(e_2\). The two phases can contribute variable switching times. No claim is made for arbitrary unions or concatenations of strongly connected components.

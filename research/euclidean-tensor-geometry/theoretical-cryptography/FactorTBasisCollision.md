# The sharp stabilizer-basis collision gap for product \(T\) states

A proposed [flat-phase compilation](FactorFlatPhaseBellFlags.md) might seek a different Clifford basis in which the same product magic source is still flat while more of the measured checks become computationally diagonal. For the usual equatorial \(T\) state, an exact quantitative obstruction holds even for fully entangling Clifford changes of basis.

Write \(|T\rangle=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt2\) and take \(|T\rangle^{\otimes m}\). Measure a full stabilizer basis with phaseless Pauli Lagrangian \(L\subseteq\mathbb F_2^{2m}\). Let \(p_y\) be its joint record law, \(r\) the rank of the \(X\)-projection of \(L\), and define the dimensionless collision factor
\[
             R=2^m\sum_y p_y^2.
\]
Then for every \(0\le r\le m\),
\[
               \boxed{ R\ \ge\ 1+\frac{1-(-1/2)^r}{3}. }
 \tag{1}
\]
The bound is attained at **every** \(r\). In particular a full stabilizer basis is exactly flat only if its label group is the computational \(Z\) Lagrangian. Any other basis has normalized squared distance from uniform \(R-1\ge1/4\). This is a relative collision/\(\chi^2\) bound, not a dimension-independent total-variation bound. It does not bar particular partial records from being exactly uniform.

We also characterize equality at fixed \(r\), and give a clean-ancilla reduction. The key extremal statement is a bound on the nullity under an independent **diagonal completion** of an arbitrary symmetric binary matrix.

## 1. From Pauli Fourier coefficients to a random diagonal completion

The Fourier transform of a full stabilizer record consists, up to signs, of the state's Pauli expectations on \(L\). Parseval therefore gives
\(R=\sum_{v\in L}|\langle T^{\otimes m}|P_v|T^{\otimes m}\rangle|^2\).
On one wire the squared values for \(I,X,Y,Z\) are \(1,1/2,1/2,0\). These are the inclusion probabilities in the random product Lagrangian
\[
               D_\xi=\{(x,z):z_i=\xi_i x_i\ \forall i\},
\]
with independent fair \(\xi_i\). Independence on the input gives the exact identity
\[
                 R=\mathbb E_\xi |L\cap D_\xi| .
 \tag{2}
\]

Let \(U\) be the \(X\)-projection of \(L\). By isotropy and dimension its pure-\(Z\) kernel consists precisely of \((0,z)\) with \(z\in U^\perp\). Choose a full column rank binary \(m\times r\) matrix \(M\) with image \(U\). There is a symmetric \(r\times r\) matrix \(B\) such that
\[
       L=\{(Ma,z):M^Tz=Ba,\ a\in\mathbb F_2^r\}.
\]
Indeed \(M^Tz\) is well defined for each \(Ma\) modulo the pure-\(Z\) kernel; isotropy says the resulting bilinear form is symmetric. If \(b_i^T\) are the rows of \(M\), then
\[
         |L\cap D_\xi|=
                    2^{\operatorname{nullity}(B+\sum_i \xi_i b_i b_i^T)} .
 \tag{3}
\]
For a fixed \(a\), a label in \(D_\xi\) has its \(z\) uniquely determined, so (3) has no extra dimension factor. Choose \(r\) independent physical coordinate rows and take them as the logical coordinate basis. Now the corresponding \(b_i\)'s are the standard basis. Conditioning on all other \(\xi_i\) leaves a symmetric matrix with fixed off-diagonal entries and an independent fair diagonal.

## 2. Extremal nullity for all binary graphs

For a symmetric \(n\times n\) binary \(A\), let \(N(A)\) be the nullity after adding independent fair diagonal bits. The fixed old diagonal has no effect. Put \(a_n=(1-(-1/2)^n)/3\), including \(a_0=0\). Then
\[
        \Pr[N(A)\ge1]\ge a_n,\qquad
        \mathbb E 2^{N(A)}\ge 1+a_n.
 \tag{4}
\]
At either equality the off-diagonal graph is a path (with the natural empty and one-vertex cases), and paths attain both equalities. In particular the full-rank probability of an arbitrary binary symmetric diagonal completion is maximized by the path at fixed order.

For the probability bound use \(a_1=1/2\) and \(a_n=(a_{n-1}+a_{n-2})/2\). An isolated vertex at order at least two contributes singularity with probability \(1/2>a_n\). Otherwise take an edge \(vw\). Conditional on the entry at \(v\) being \(1\), pivot on that entry and use the Schur complement. It deletes \(v\), toggles all edges among its neighbors, and leaves an independent fair diagonal on the smaller graph up to fixed flips. Conditional on the entry at \(v\) being \(0\), the \(v,w\) principal block is invertible for either entry at \(w\). Condition on that entry too, pivot on the block, and get a symmetric matrix of order \(n-2\) with fair remaining diagonal. The pivot preserves the nullity of the Schur complement. This proves the recurrence lower bound. For a path choose an endpoint \(v\); the first pivot leaves the shorter path, and the edge pivot leaves the path with its first two vertices deleted because the endpoint has no other incident edge. The path completions have nullity at most one by the tridiagonal recurrence on a null vector, so they attain both bounds. The known [path rank census, Safarji–O'Brien–Quinlan, Theorem 2.2](https://arxiv.org/html/2509.10332v1) agrees with the resulting \(a_n\). Their path census is not the all-graph extremum in (4).

Here is a direct equality proof for the probability bound. Induct on the order. At equality no vertex is isolated (for order at least two), and the positive-probability one-entry pivot at **every** vertex shows that local complement at that vertex followed by its deletion must give a path of order \(n-1\). A disconnected graph with no isolated vertices cannot do this. Also every vertex of degree at least three must be universal, because a local complement and deletion at any of its non-neighbors leaves its degree unchanged. If there is no such vertex, the graph is a path or cycle; a cycle of length at least four leaves a smaller cycle under that operation, and a triangle leaves two isolated vertices.

For \(n\ge6\), a universal vertex \(u\) and a degree-at-most-two vertex \(v\) are impossible together: local complement at \(v\) then delete it leaves \(u\) of degree \(n-1-\deg(v)\ge3\). If all vertices are universal the operation leaves an independent graph, again impossible. For \(n=5\) in the mixed case every low-degree vertex must have degree two, hence there are at most two universal vertices. With two, complement-delete a low-degree vertex to obtain \(K_{2,2}\). With one, the low-degree vertices induce a matching; complement-delete the universal vertex to obtain a four-cycle. For \(n=4\) with a universal vertex, its complement-delete can yield \(P_3\) only if the other three originally induce an edge and an isolated vertex. Then complement-delete the resulting pendant vertex of the full graph and obtain a triangle. The remaining small orders are immediate. This proves uniqueness for (4). Since \(2^k\ge1+\mathbf 1_{k\ge1}\), the expectation bound and its uniqueness follow. The proof uses standard Schur pivoting as in the [interlace-polynomial matrix literature](https://doi.org/10.1016/j.laa.2003.06.010), but here all vertices remain in the random-diagonal completion problem until the pivot; no sum over arbitrary vertex deletions is taken.

## 3. Equality in the magic bound, clean ancillas and partial records

Apply (4) to the independent diagonal retained in (3). With the coordinate row basis chosen there, equality holds iff the off-diagonal graph of \(B\) is \(P_r\) and **each extra coordinate row** is zero, a standard basis vector, or (only for \(r=4\)) the all-ones vector.

Necessity follows because every conditioning of the extra bits has positive probability. With them all zero the off-diagonal graph is a path by the equality case of (4). Changing only a single extra \(\xi_i\) toggles all edges among the support of \(b_i\). For support size \(k\ge2\), preserving the edge count of the path requires \({k\choose2}=2e(P_r[\operatorname{supp}b_i])\). Since the induced graph is a forest this gives \(k\le4\), and parity excludes \(k=2,3\). At \(k=4\) the support must induce a consecutive \(P_4\). Its complement is again a \(P_4\) but the old endpoints become interior vertices; any neighbor outside that consecutive block would now create degree three. Thus it must be the whole path and \(r=4\). For sufficiency the zero or one-hot changes affect only the diagonal, while at rank four the only extra clique toggling is the full \(P_4\) complement, again a path. This also gives sharp examples at every \(r\): take the logical \(X\)-space supported on the first \(r\) physical wires and choose \(B\)'s off-diagonal graph to be \(P_r\).

The result has an exact clean-ancilla normalization. Let the product input include \(a\) clean \(|0\rangle\) wires and let \(L\) now be the full measurement Lagrangian on all wires. Put \(s=\dim(L\cap Z_{\rm clean})\), where \(Z_{\rm clean}\) contains only pure \(Z\) labels supported on clean wires. Its clean-\(X\) map has rank \(a-s\): by duality and \(L^\perp=L\) this is the rank of the pairing with \(Z_{\rm clean}\). The kernel of the map therefore has dimension \(m+s\); projecting it onto resource labels has kernel dimension \(s\), and its image \(L_{\rm res}\) is an isotropic \(m\)-space, hence Lagrangian. All kernel labels have clean expectations of modulus one; all labels outside the kernel have expectation zero. Consequently
\[
       2^{m+a}\sum_y p_y^2
           = 2^s R(L_{\rm res}) .
\]
Exact flatness requires \(s=0\) and \(L_{\rm res}\) diagonal. This rules out making the genuine resource checks non-diagonal by free clean flags when one needs the **entire** basis to be flat.

If instead each resource is a pure equatorial state with both squared \(X,Y\) expectations in \([\delta,1-\delta]\), \(0<\delta\le1/2\), (2)–(3) still hold with independent biased bits. For nonzero \(r\) the collision gap is at least \(\delta^2\) uniformly in rank and dimension, sharp as a rank-independent bound. To see this, the diagonal bits after fixing extras remain independent with probabilities in the same interval, including after fixed flips in Schur elimination. Order one gives singularity probability at least \(\delta\). At order two the one-entry pivot has probability at least \(\delta\) and leaves order one, giving \(\delta^2\); isolated vertices instead give at least \(\delta\). At larger orders either isolated vertices have the same bound or both pivot branches have positive smaller order and probability at least \(\delta^2\) by induction. Rank two with off-diagonal entry \(1\), and both diagonal bits equal to \(1\) independently with probability \(\delta\), is singular only when both equal \(1\); it attains the gap.

Finally, partial records are not governed by (1). For example on a path, keep the graph stabilizers \(X_v\prod_{w\sim v}Z_w\) at all vertices except the first one, measuring \(m-1\) independent checks. Every nonzero \(X\)-support used in such a product starts at some vertex \(j>1\), so the product has a pure \(Z\) at \(j-1\). Its expectation vanishes exactly, making the entire partial record **uniform despite \(X\)-rank \(m-1\)**. An extension to a uniform full basis is impossible at that rank. The result concerns exact state flatness and its collision-norm relaxation in a proposed known-state compilation, not the complexity of non-oracle \(P\) versus \(BQP\).

Run \(\texttt{python3 verify_factor_t_basis_collision.py}\) normally. The exact verifier independently enumerates all binary graphs through order five, paths through order fourteen, randomized coordinate representations, the rank-four exception and biased diagonals. The asymptotic bound and equality classification do not rely on these finite checks.

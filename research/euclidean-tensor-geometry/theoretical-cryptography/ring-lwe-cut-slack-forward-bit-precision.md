# Integer cut slack removes the numerical-width cost of a binary forward density

A positive partition function may be evaluable with exact rational weights, yet have a much more expensive bit problem when positive weights are given through their logarithms. The issue matters even for a supplied binary Ring-LWE forward marginal: a very narrow wrapped Gaussian can give edge weight ratios with exponentially long expansions, and the individually preferred bits need not form any cut. We remove that numerical-width cost for planar cut marginals. The same method works with a supplied bounded-genus embedding if the cut polytope has no \(K_5\)-minor obstruction.

## 1. The forward problem and result

Let \(V\) be a set of independent uniform bits \(S\), all integrated out. For every specified coordinate \(j\), the known output digit is either zero or \(S_{u_j}+S_{v_j}\pmod 2\). Given rational \(y_j\in\mathbb R/\mathbb Z\) and \(t_j>0\), the noise coordinates are independent with respective Haar densities
\[
 f_{t_j}(u)=\sum_{h\in\mathbb Z}e^{-t_j h^2}e^{2\pi ihu}.
\]
Thus the known forward density at the supplied argument is
\[
 F(y)=\mathbb E_S\prod_j f_{t_j}\!\left(y_j-\frac{(S_{u_j}+S_{v_j})\bmod2}{2}\right).       \tag{1}
\]
Constant coordinates have only the zero-digit factor. Multiple outputs on the same unordered pair are allowed. The underlying simple graph \(G\) has those unordered pairs as edges; isolated input bits may be retained or omitted. No statistical independence between the output digits is assumed or asserted. Active vertices and the list of coordinates are supplied explicitly; omitted isolated bits have no effect.

**Theorem.** If \(G\) is planar, \(\log F(y)\) can be approximated to absolute error \(2^{-P}\) deterministically in time polynomial in the binary input length and \(P\), for all \(P\ge1\). No numerical upper bound on any \(1/t_j\), common-width assumption, or consistency condition on the coordinatewise nearest bits is needed. More generally, given a cellular embedding on an orientable surface of genus \(g\) and the promise that \(G\) has no \(K_5\) minor, the time bound is \(4^g\operatorname{poly}(\text{input length}+P)\). Disconnected components may be treated separately; the bound uses the maximum of their supplied genera. The conclusion is relative precision for a strictly positive density, including values whose binary fractional expansion would take exponentially many bits just to display its first nonzero digit.

A direct same-width ring example uses \(n=m^2\) with \(m\) a power of two, \(R=\mathbb F_2[X]/(X^n+1)\), and the fully specified two rows \(A_1=1+X,\ A_2=1+X^m\). Draw \(S\) uniformly in the coefficient coordinates of \(R\) and add the standard dyadic coefficient-torus spherical noise, with binary grid digit divided by 2. In row 1 retain the positions \(j\) with \(j\bmod m\ne0\); in row 2 retain those with \(j\ge m\). These are fixed before drawing anything. The corresponding pairs are \(\{j-1,j\}\) and \(\{j-m,j\}\) without wrap, exactly the edges of an \(m\)-by-\(m\) planar square grid. The graph has treewidth at least \(m-1\): the connected sets consisting of one whole row and one whole column meet pairwise and cannot all be hit by fewer than \(m\) vertices (a smaller set misses some row and some column). The corresponding pairwise intersecting subtrees in any tree decomposition have a common bag. This example is neither an exact output coordinate product nor a bounded-treewidth graph. On a unit square, the phases can be \(1/2\) on just one edge and \(0\) on the other three, so the coordinatewise preferred digit pattern has odd cycle parity and is incompatible. It is a stipulated projected binary experiment, **not** a claim about typical iid public rows, generic full-row outputs, arbitrary higher-order characters, or general moduli.

All calculations concern supplied probability laws; the task returns one aggregate and no latent assignment. It does not provide a decision oracle, replace any quantum part of a reduction, or make a claim about an unknown label or a deployed system.

## 2. Integer-slack compression of a logarithmic partition function

Write \(x(z)_e=z_u+z_v\bmod2\) for the cut vector of \(z\in\{0,1\}^V\). After taking logarithms of the scalar factors and grouping parallel outputs, (1) has the form
\[
 F=e^{-b}\,2^{-|V|} Z(c),\qquad
 Z(c)=\sum_{z\in\{0,1\}^V} e^{-c\cdot x(z)},                       \tag{2}
\]
where \(b\) is the sum of all negative log weights for digit 0, including the constant coordinates, and \(c_e\) is the sum of negative log weight differences (digit 1 minus digit 0) on edge \(e\). The coefficients can have either sign. For bit analysis first approximate each input negative log weight to \(2^{-H_0}\), where \(H_0=P+\lceil\log_2(N+1)\rceil+12\) and \(N\) is the number of given factors. Every conditional log product then changes by at most \(N2^{-H_0}\). Its sum or average changes by at most the corresponding factor \(e^{\pm N2^{-H_0}}\), so this is also a log error bound, without conditioning on some assignments being typical. In the rest of the proof \(b,c\) denote the resulting exact rational data.

Put \(v=|V|\), \(m_E=|E|\). On a graph without a \(K_5\) minor the cut polytope is given by the box \(0\le x_e\le1\) and all cycle slack inequalities
\[
 s_{C,D}(x)=\sum_{e\in C\setminus D}x_e+\sum_{e\in D}(1-x_e)-1\ \ge0
       \quad(C\text{ a simple cycle},\ |D|\text{ odd}).             \tag{3}
\]
This is the Barahona--Mahjoub characterization, stated there with redundant inequalities omitted. In particular, an LP optimum \(a=\min_{x\in\operatorname{CUT}(G)}c\cdot x\) has the value of at least one cut. We need a polynomially supported, polynomial-bit identity
\[
 c\cdot x-a=\sum_s \lambda_s s(x),\qquad \lambda_s\ge0,              \tag{4}
\]
where \(s\) are box or cycle slacks. This is the exact optimum dual, not a bound produced by an approximate relaxation. Section 3 gives an explicit polynomial LP and extraction avoiding any assumption that its separation oracle returns a dual.

Let \(L=P+v+12\) and replace each \(\lambda_s\) by \(\lambda'_s=\min(\lambda_s,L)\). Define the affine function \(g'(x)=\sum_s\lambda'_s s(x)=c'\cdot x-a'\). On each cut, all slacks are nonnegative integers. Thus \(g'\) agrees with the original nonnegative gap \(g=c\cdot x-a\) unless some clipped multiplier has positive integer slack. In that event \(g\ge g'\ge L\). At least one cut has \(g=g'=0\), whether or not the nearest bits form any cut. As a result,
\[
 1\le W:=e^a Z(c)\le W':=e^{a'}Z(c'),\qquad
 0\le W'-W\le 2^v e^{-L}\le2^{-P-12}.                             \tag{5}
\]
We used \(L\ge P+v+12\) and \(e>2\). This bounds the log difference by the same number. If the support of (4) has size \(T\), then \(|c'_e|\le T L,\ |a'|\le T L\max(1,m_E)\). All new numerical costs are polynomially bounded independently of the numerical magnitudes of \(b,c,a\). Those original constants are retained in binary and never exponentiated. Finally approximate
\[
                 -b - v\log2 -a + a' + \log Z(c').                \tag{6}
\]
This recentering is essential: just dividing each edge by its preferred weight does not ensure a single global term of weight one.

More generally, (4)--(5) are a certificate-level method for finite binary configurations with linear costs whenever an optimum dual of polynomial support uses nonnegative integer slacks of polynomially bounded description, and a bounded-cost partition sum is computable. Integer slacks, not a sign or ferromagnetic assumption on the input weights, permit independent clipping of large dual multipliers. Here the clipped objective remains an edge objective on the *same* graph.

## 3. Polynomial LP and explicit extraction of the integer slacks

In the two-layer graph on \(V\times\{0,1\}\), each graph edge gives a layer-preserving connection of cost \(x_e\) in each layer and a layer-switching connection of cost \(1-x_e\) in each possible layer pairing. Use both directed arcs for each connection. All literal costs are nonnegative on the box. For each \(i\in V\) put a separate unrestricted potential \(h^i\) on the two-layer graph. Impose
\[
 h^i_b-h^i_a\le \ell_{ab}(x)\quad(a\to b\text{ any arc}),\qquad
 h^i_{(i,1)}-h^i_{(i,0)}\ge1 .                                  \tag{7}
\]
A shortest path from \((i,0)\) to \((i,1)\) has cost at least one exactly when (7) is feasible. In one direction telescope along the path. In the other use shortest-path distances clipped at one, with unreachable nodes assigned one. The projected path is a closed walk marked by an odd number of layer switches. Decompose that walk into closed simple cycles and two-edge backtracks, preserving edge multiplicity and marks. At least one component has odd switch parity. A simple odd component costs at least one by (3); an odd backtrack traverses the same edge once with each literal and costs exactly one. Other literals are nonnegative. Conversely, each marked simple cycle in (3) lifts to such a path or walk. Thus the projection of the polynomial LP (7) plus the box is exactly the cut polytope in the stated graph class.

Solve the finite rational LP minimizing \(c\cdot x\) and its exact dual. The elementary polynomial bit-time algorithm for rational linear programming yields a polynomial-bit dual solution (we require no enumeration of cuts or cycles). Write all primal constraints as nonnegative slacks and take the resulting affine dual identity. For each \(i\), cancellation of the potential coefficients says that arc multipliers form a nonnegative flow from \((i,0)\) to \((i,1)\) with value the multiplier of the last inequality in (7). Decompose this rational flow into paths and directed cycles; iterative subtraction of a positive bottleneck uses only a polynomial number of terms. Each directed cycle contributes just a nonnegative sum of box literals, after cancellation of the potentials. A path contributes the sum of its literal costs minus one. In its projected walk select one odd marked component as above. Subtract one from that component; its contribution is (3) or zero for the odd backtrack. The remaining literal costs are again nonnegative sums of box slacks. The original box multipliers and these extracted multipliers give (4) identically as an affine function, with a polynomial number of rational terms. This argument does not need to find or exhibit a latent cut attaining \(a\).

## 4. Bounded-cost evaluation with signed edge parameters

For the clipped rational costs, approximate \(\beta_e=e^{-c'_e}\) by positive rationals with relative errors at most \(2^{-P-12}/(m_E+1)\). This is possible in polynomial bit time: all \(|c'_e|\) are numerically polynomial in the input and \(P\), so both ends of the dynamic range require only polynomially many bits. Replacing each \(\beta_e\) by its approximation perturbs the log of the positive sum by at most \(2^{-P-10}\). With the approximations treated as exact rational numbers, put \(d_e=(1-\beta_e)/(1+\beta_e)\). The usual spin expansion is the identity
\[
 Z=2^v\prod_e\frac{1+\beta_e}{2}
       \ \sum_{\substack{B\subseteq E\\ \deg_B(u)\ {\rm even}\ \forall u}}
                      \prod_{e\in B} d_e .                          \tag{8}
\]
Indeed on an edge the agreement/disagreement weight is \((1+\beta_e)(1+d_e(-1)^{z_u+z_v})/2\); averaging the product over the independent input bits keeps exactly the even subgraphs. Remove edges with \(d_e=0\) in the even-subgraph sum only.

For completeness, an explicit Fisher decoration makes (8) an exact rational dimer computation even when some \(d_e<0\). At a vertex of degree \(d>0\) in the remaining graph, put one triangle with port \(a_i\) and two inner vertices \(b_i,c_i\) for each incident edge in cyclic order, and bridge \(c_i\) to \(b_{i+1}\). Keep bridges as distinct edges if parallel. A port has one external edge joining it to the port across the original edge. If \(x_i\) marks use of this external edge and \(r_i\) use of the bridge from \(c_i\), a triangle is uniquely completed precisely when \(x_i+r_{i-1}+r_i\) is odd. Hence an external-edge set admits two completions per positive-degree vertex exactly when the complement has even degree at that vertex. Internal weights are one and external weights are \(d_e^{-1}\). Multiplying the dimer partition by \(\prod_e d_e\) and dividing by \(2^{v_+}\), where \(v_+\) is the number of positive-degree vertices of this remaining graph, gives exactly the last factor of (8). The decoration preserves the surface embedding. If deletion disconnects it or makes the embedding noncellular, restrict the rotation system to each component, take a regular surface neighborhood and cap its boundary discs; this gives a cellular embedding of genus at most the supplied one. Empty edge sets have the even-subgraph factor one.

The planar Kasteleyn formula (or the \(4^g\) surface Pfaffian formula) is a polynomial identity, so signed rational edge weights are allowed. The all-external matching, with inner \(b_i,c_i\) matched, supplies a known reference for the formula's signs. One can solve the orientation parity constraints and compute the spin-structure signs over \(\mathbb F_2\) in polynomial time per term using the supplied embedding. Exact Pfaffian elimination over rationals has polynomial bit cost: clear a common denominator of polynomial bit length, and rational pivots/updated entries are ratios of minors or Pfaffians of submatrices, bounded in bits by the factorial expansion; zero pivots can be swapped or the Pfaffian is zero. Summing the \(4^g\) terms adds at most \(2g\) bits beyond common-denominator bounds. Thus numerical cancellation causes no loss of precision. The rational \(Z\) from (8) is positive, because its pair weights were positive; computing its log is ordinary positive rational high-precision arithmetic. With comparable guard bits for (6), (5) and the initial weight rounding give the stated \(2^{-P}\) bound.

For the scalar starting weights, if \(0<t\le1\), Poisson gives
\[
 f_t(u)=\sqrt{\pi/t}\,e^{-\pi^2 u_0^2/t}
       \sum_{k\in\mathbb Z}e^{-\pi^2[(k+u_0)^2-u_0^2]/t},\qquad |u_0|\le1/2.
\]
The sum is at least one, with uniform tail since the exponent difference before multiplication by \(\pi^2/t\) is at least \(|k|(|k|-1)\). Evaluate the large leading term only in the log, and approximate each remaining bounded exponential with \(\operatorname{poly}(P,\text{input bits})\) work. For \(t\ge1\) the Fourier series has uniform Gaussian tail, and \(f_t\) is uniformly bounded below by \(\inf f_1>0\) by the heat semigroup and the same positive Poisson formula. These are uniform absolute log approximations for all rational phases, also ties on the circle. No numerical \(1/t\) factor is spent anywhere.

## 5. What is new here, and what is not

[Barahona--Mahjoub, Corollary 3.10 and the preceding double-cover separation](https://www.lamsade.dauphine.fr/~mahjoub/Papers/BM86.pdf) gives the prior cut-polytope characterization; we use its separation geometry as a finite LP. [Fisher, *On the Dimer Solution of Planar Ising Models*](https://doi.org/10.1063/1.1704825) and [Cimasoni--Reshetikhin, *Dimers on Surface Graphs and Spin Structures, I*, §5](https://arxiv.org/abs/math-ph/0608070) give the counting framework. The latter's sign identity is used only for an embedded graph, not as a low-genus guarantee on typical public rows. The [LPR canonical-ring model](https://sites.cc.gatech.edu/fac/cpeikert/pubs/ideal-lwe.pdf) explains the dyadic coefficient torus; no hardness theorem is used here.

The earlier [toroidal binary forward note](ring-lwe-toroidal-binary-forward.md) uses low genus, even with some repeated-root checks, and supplies a bound independent of numerical inverse heat when all coordinatewise nearest preferences are jointly compatible. It also handles toroidal charts and parity conditions not claimed here. The increment here is the integer-slack truncation covering **arbitrary signed preferences, including frustrated cycles**, on the stated \(K_5\)-minor-free embedded graphs, with precision polynomial in the bit length of the heats. This is not a new Pfaffian formula, an elimination of graph structure from the hypotheses, or an implementation speed benchmark. General planar Ising polynomial solvability and cut optimization are prior; the proven improvement is the explicit bounded integer-slack certificate transferring the bit guarantee to the log-input forward problem.

The accompanying finite verifier checks affine cut slacks and their clipping, decomposition of projected paths (including odd two-edge backtracks), the signed rational identity (8), the parity of the triangle decoration, and the ring-to-grid indexing. These examples test the normalizations; they do not replace the LP dual or surface Pfaffian theorems.

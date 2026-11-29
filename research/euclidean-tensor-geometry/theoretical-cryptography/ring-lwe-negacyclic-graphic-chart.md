# Exact graphic and transfer structure of a supplied two-row ring quotient

A two-row forward quotient with a specified unit row has a systematic matrix \([I\mid M_a]\), where \(M_a\) is a negacyclic multiplication matrix. Which such matrices really come from graphs? We give a complete answer over every field, and exact counts over finite fields in dyadic degree. A slightly larger, explicitly recognized class has deterministic polynomial-time forward evaluation even when its matroid is not graphic.

This concerns supplied linear maps, weights, and evaluation points. It does not fit unknown data or produce a procedure for the search or decision problems of Ring-LWE.

## 1. Classification

Let \(F\) be a field, let \(n\ge1\), and consider \(F[X]/(X^n+1)\). In the power basis, \(M_a\) denotes multiplication by a supplied \(a\). If \(a\ne0\), write \(S\subseteq\mathbb Z/n\) for its support, and let \(m\mid n\) be its least positive cyclic period, taking \(m=n\) for trivial stabilizer. Set \(h=n/m\). Thus \(S\) is the full preimage of an aperiodic nonempty \(T\subseteq\mathbb Z/m\).

**Theorem 1.** The column matroid of \([I_n\mid M_a]\) is graphic if and only if \(a=0\), or all the following conditions hold.

1. \(|T|\le2\).
2. \(X^m a=c a\) for a scalar \(c\in F^\times\). Equivalently
   \[
                 c^h=-1,\qquad
      a=B(X)\sum_{j=0}^{h-1}c^{-j}X^{m j},\quad \deg B<m.          \tag{1}
   \]
   For \(m=n\) this is automatic, with \(c=-1\).
3. If \(B=b_uX^u+b_vX^v\) with \(0\le u<v<m\), let \(\delta=v-u\), \(g=\gcd(m,\delta)\), \(L=m/g\), and \(\lambda=b_v/b_u\). Then
   \[
                          (-\lambda)^L c^{\delta/g}=1.            \tag{2}
   \]

This class is also exactly the cographic class, and in the graphic case a planar multigraph realization is obtained explicitly. In binary, (1) and (2) are automatic once the support period is known; the \(|T|\le2\) condition alone characterizes it. The support-characterization argument actually applies to translations of a subset in any finite abelian group, with periodicity measured by its translation stabilizer.

**Theorem 2.** Over \(\mathbb F_Q\), let \(n=2^s\). The number of \(a\)'s in this class, including zero, is
\[
\begin{cases}
 1+(Q-1)(2n^2+1)/3,
      & Q\text{ even},\\[3pt]
 1+n(Q-1)\left[d+1+\displaystyle\sum_{k=2}^{d}(d-k+1)2^{2k-2}\right],
      & Q\text{ odd},\quad d=\min(s,v_2(Q-1)-1).
\end{cases}                                                       \tag{3}
\]
Thus at any fixed odd \(Q\) recognition of this type is an event of order \(n Q^{-n}\) for uniform \(a\), not a typical regime. The conditional distribution of \(a=A_1/A_0\) is indeed uniform if \(A_1\) was drawn independently and uniformly and \(A_0\) is a specified unit.

**Theorem 3.** The broader class satisfying only (1) and \(|T|\le2\) evaluates any supplied point mass of \(x+M_a y\) for independent finite-field coordinates of \(x,y\), with complete rational probability tables given, in deterministic polynomial bit time. It uses \(O(nQ^3)\) rational arithmetic operations, including zero masses. The test is from the given coefficients, without a chart being provided. This broader class includes aperiodic binomials that fail (2); for fixed odd \(Q\), it has \(\Theta_Q(n^2)\) elements as \(n\to\infty\). In the continuous spherical two-row forward experiment at any positive heat time, the same structural condition gives polynomial bit time in the supplied input and requested logarithmic accuracy for fixed \(Q\). The graph classification and evaluation statement are not a classification of all possible polynomial-time representations.

## 2. The support obstruction via canonical splits

We first prove a graph observation. A connected, bipartite, vertex-transitive simple graph with at least four vertices and no two vertices with the same open neighborhood admits no split. Here a split is a bipartition of both sides of size at least two with its crossing edges a complete bipartite graph. Use [Cunningham's theorem in the graph-labelled-tree form, Gioan–Paul Theorem 2.9 and Corollary 2.10](https://arxiv.org/abs/0810.1823). The reduced tree is canonical, its original vertices are leaves, every internal label is a connected graph, the internal degrees are at least three, and label adjacencies along the path between leaves encode the graph's adjacency. Each label graph is bipartite: choose one original leaf accessible through each port by successively leaving each entered node through an adjacent port other than the entering one. Finiteness of the tree and connected label graphs guarantee that such a path ends at a leaf. The induced graph on these chosen leaves is the label graph.

If the reduced tree has more than one internal node, take a terminal node in the subtree of internal nodes. All its ports except one lead directly to original leaves; there are at least two such leaves. Any automorphism sending one of those leaves to another fixes the node and its sole internal port. Vertex transitivity thus implies that all the leaf ports are adjacent to the internal port, since at least one is by connectedness. As the label is bipartite, they are nonadjacent to one another and have identical open neighborhoods in the accessibility graph. This contradicts the hypothesis. If there is a single node and a split, its label is a clique or a star by the canonical theorem. Neither is both bipartite and vertex-transitive of size at least four. The observation follows.

Now start with binary support. Let \(P_T\) be the zero-one matrix whose column indexed \(j\) has support \(j+T\). If the full support has period \(m<n\), delete all but one nonbasis column per class \(j\bmod m\) and contract all but one of the basis columns in each class. This gives \([I_m\mid P_T]\) as a minor of the original binary matroid. Conversely, any graphic realization of the compressed matroid expands to the periodic pattern: subdivide each basis edge into \(h\) series edges and repeat each nonbasis edge \(h\) times in parallel. Each fundamental basis path then has the required repeated support.

When \(T\) is aperiodic, translate \(T\) to contain zero, relabeling nonbasis columns. Let \(D=\langle T-T\rangle\) in the underlying finite abelian group. The support graph of \(P_T\) (basis and nonbasis vertices, edge for each nonzero entry) splits as a disjoint union of its restriction to cosets of \(D\). The matroid splits accordingly into its direct-sum components. Inside a component it suffices to take the group \(D\), so the support graph is connected. It is vertex-transitive: simultaneous translations act on each side, and swapping the sides together with inversion of both group indices preserves \(i-j\in T\). There are no same-side twins by aperiodicity and no opposite-side twins since both degrees are positive. The graph observation applies whenever \(|T|\ge3\).

For completeness, with basis side \(B\), nonbasis side \(N\), and a set \(U\) of matroid elements, the matroid connectivity function is
\[
 r(U)+r(\overline U)-r(B)
  =\operatorname{rank}(P_{B\setminus U,N\cap U})
     +\operatorname{rank}(P_{B\cap U,N\setminus U}).               \tag{4}
\]
Indeed the included basis columns can be projected out before computing rank for each side. The right side is exactly the cut rank over \(\mathbb F_2\) in the support graph. Rank zero is excluded by connectivity; cut rank one with both sides of size at least two is exactly a split (the nonzero entries of a rank-one binary matrix are an all-ones rectangle). Thus the compressed component is a 3-connected matroid.

If it is graphic, choose a graph with no isolated vertices. It must be simple, connected and 3-vertex-connected, since any cut vertex gives a matroid disconnection, and a two-vertex cut yields a partition of edges with the two sides sharing only the two cut vertices and both sides having at least two edges. A nonseparating cocircuit of this graphic matroid is exactly a vertex star: removing a vertex preserves graph 2-connectivity, whereas deleting any bond with at least two vertices on each side leaves two components with edges. It follows that matroid automorphisms induce graph automorphisms, the edge permutation being determined by incidence with these stars. Equivalently this is the 3-connected case of [Whitney's 2-isomorphism theorem](https://www.math.ens.psl.eu/~benoist/refs/Oxley.pdf), §5.3.

In the component, translations act transitively on the basis edges and preserve the basis forest, which here is a tree. A finite tree with an edge-transitive subgroup of automorphisms is a star or a single edge: its center is invariant, and either the central edge is the only edge or all edges must lie at the same (hence first) level from the central vertex. Every fundamental path in this basis tree has at most two edges. This contradicts \(|T|\ge3\).

If \(|T|\le2\) the compressed binary support is realized directly with a star basis. A singleton shift represents an extra edge parallel to one spoke; with two shifts the extra edges join leaves in cycles along the difference of the two shifts (parallel chords in a two-cycle). An empty column is a loop. These graphs are planar, even if there are several components with separate stars. Subdivision and parallel repetition preserve planarity. This proves the binary support result for all finite abelian groups; minor compression uses one representative per stabilizer coset exactly as above.

## 3. The coefficient condition over a field

In a graphic matroid with displayed basis, after normalization to \([I\mid M]\) over any field, the support of a nonbasis column records the edges in its fundamental path. Thus replacing each nonzero entry by 1 yields exactly a binary representation of the same graphic matroid. Apply §2 to \(M_a\). Moreover whenever two nonbasis supports coincide and are nonempty, their fundamental paths coincide and the edges are parallel. Their field columns are then proportional. Taking columns 0 and \(m\) when \(m<n\) gives \(X^m a=c a\); \(m=n\) gives the same equation with \(c=-1\). Writing the coefficients in positions \(r+mj\) then gives \(a_{r+mj}=c^{-j}a_r\), with the negacyclic wrap condition \(c^h=-1\) for nonzero \(a\). This proves the equivalence in (1).

With (1), columns \(r+mj\) are \(c^j\) times column \(r\), and row slots \(r+mj\) of every column are \(c^{-j}\) times the row \(r\). Deleting all nonrepresentative nonbasis columns and then contracting all nonrepresentative displayed basis columns gives the chart on representatives \(0,\ldots,m-1\). Its remaining matrix is multiplication by \(B\) in \(F[X]/(X^m-c)\). This follows either by direct wrapping or from the identity for the repetition polynomial \(X^m\sum_{j<h}c^{-j}X^{mj}=c\sum_{j<h}c^{-j}X^{mj}\); its coefficient blocks identify \(F[X]/(X^m-c)\) with the repeated-row subspace injectively. In this chart, selecting a monomial for \(B\) gives a monomial multiplication matrix, so the support is realized over \(F\) with parallel spokes.

For two terms, a monomial permutation/rescaling reduces to \(I+\lambda P^\delta\), with \(P\) multiplication by \(X\) in \(F[X]/(X^m-c)\). The two nonzeros of each column join leaf indices \(i,i+\delta\) in the star chart. In any graphic realization of the compressed matrix with this aperiodic support, the reduced component's basis must again be a star: for a component of size at least three, the same twin-free argument and vertex-star characterization apply to its binary support matroid, which is the graphic matroid in question. If an orbit of difference length two is considered, its two supports are directly identical and force parallelism instead. Hence the nonbasis edges on each difference cycle form a cycle in the graph and are linearly dependent. The product of the signed wrap multipliers of \(P^\delta\) on each cycle is \(c^{\delta/g}\) because \((P^\delta)^L=P^{m\delta/g}\). The cyclic determinant of \(I+\lambda P^\delta\) is \(1-(-\lambda)^L c^{\delta/g}\) on that cycle. This gives (2). Conversely if (2) holds, rescale the rows around each cycle so that the two entries in every column become opposite; the closing equality is exactly the product condition (2). Then rescale columns to make those entries \(+1,-1\). This is the incidence chart of the leaf chords with a star basis, after corresponding basis-column rescalings. The periodic copies from (1) are projectively the series and parallel expansion in §2, so give the asserted planar realization over \(F\).

For cographicity, duality sends \([I\mid M_a]\) to \([-M_a^{\mathsf T}\mid I]\). The signed coefficient permutation sending \(X\) to \(X^{-1}\) conjugates \(M_a^{\mathsf T}\) to \(M_a\): the signed shift is orthogonal for the coefficient dot product and its adjoint is \(X^{-1}\). Basis/nonbasis interchange and rescaling therefore exhibit a self-dual abstract matroid. Graphic and cographic coincide in this family.

## 4. Counting exactly

For each \(m\mid n\), a nonzero accepted \(a\) has a unique triple \((m,c,B)\), because the exact period comes from the support and \(c\) is the eigenvalue on \(a\). A single support position in \(B\) is always aperiodic at length \(m\). A pair is aperiodic except when its difference has order two in \(\mathbb Z/m\). In dyadic length a valid pair thus has difference order \(L=2^k\), \(k\ge2\).

If \(Q\) is even, \(h\) and \(L\) are powers of two, so \(c^h=1\) forces \(c=1\), and (2) forces \(\lambda=1\). Each accepted support therefore has \(Q-1\) nonzero coefficient choices. At \(m=1\) there is one support. For each \(m\ge2\) there are \(m+\binom m2-m/2=m^2/2\) supports with exact period \(m\). Summing, then adding zero gives the first line of (3).

Let \(Q\) be odd, and write \(h=2^j\), \(v=v_2(Q-1)\). The equation \(c^h=-1\) means that \(c\) has exact multiplicative order \(2^{j+1}\), so there are \(2^j\) such values if \(j\le v-1\) and none otherwise. Each eligible \(j\le \min(s,v-1)\) contributes \(n(Q-1)\) monomial choices. For a difference of order \(2^k\), the exponent \(\delta/g\) is odd. The condition on \(\lambda\) is therefore soluble iff \(j+k+1\le v\): in the cyclic group \(F^\times\), a \(2^k\)-power can have \(2\)-primary order \(2^{j+1}\) iff this inequality holds. If soluble there are \(2^k\) choices. The number of unordered pairs of this difference order in \(\mathbb Z/m\) is \(m\,2^{k-2}\). Accounting for the first coefficient and \(c\) gives \(n(Q-1)2^{2k-2}\) at each eligible \((j,k)\). For each \(2\le k\le d=\min(s,v-1)\) there are \(d-k+1\) choices of \(j\). This proves the second line.

For example at \(Q=3\) only zero and monomials are graphic. At \(Q=5\) and \(n\ge2\), the number is \(1+2n(Q-1)\), with the second \(n(Q-1)\) arising from support period \(n/2\). In the broader class not demanding (2) all coefficients of the two-term representative can be independently nonzero; the number of eligible periods and eigenvalues is bounded at fixed odd \(Q\). Already \(m=n\) gives order \(n^2\) aperiodic pairs, proving the asserted order for Theorem 3.

## 5. A distinct positive evaluation mechanism

Suppose only (1) and \(|T|\le2\). The following calculation works even when (2) fails. Let \(\pi_i,\rho_i\) be the given scalar probabilities for \(x_i,y_i\), and let \(z\) be specified. Define independent group variables
\[
       Y_r=\sum_{j=0}^{h-1}c^j y_{r+mj},\qquad 0\le r<m.
\]
Their tables are obtained by ordinary addition convolutions of the \(h\) tables after the indicated rescalings. Since \(M_a y\) has coordinates \(c^{-j}(\widetilde M_B Y)_r\) at indices \(r+mj\), the required probability is
\[
   \sum_{Y\in F^m}\prod_r
        \Pr(Y_r)\cdot W_r((\widetilde M_B Y)_r),\qquad
   W_r(l)=\prod_{j=0}^{h-1}\pi_{r+mj}(z_{r+mj}-c^{-j} l).         \tag{5}
\]
The weight \(W_r\) and each \(Y_r\) table cost \(O(hQ^2)\) operations. For a monomial \(B\), each weight reads just one \(Y_r\) and (5) factors. For a binomial \(B\), every factor in (5) reads two neighboring \(Y\)'s along a difference cycle, with known nonzero scalar multipliers. Multiplying \(Q\times Q\) transfer matrices and taking one trace per cycle evaluates (5) using \(O(nQ^3)\) operations. Nonnegative rational operations can be done with denominators from the input tables, each original factor used once in any term, giving polynomial bit complexity; the bit bound is in the full table input, not \(\log Q\) alone. Testing the cyclic period and coefficient proportionality is polynomial by direct comparison; condition (2) adds only field powering. All scalar tables are explicit. At prime field size, the usual finite-ring inverse of the specified unit \(A_0\) can also be computed by polynomial gcd.

For a wrapped continuous spherical experiment with a specified unit public row \(A_0\), reindex the supplied uniform prior by \(A_0\), so the given shift image is the graph of \(M_a\), \(a=A_1/A_0\). Conditional on the fine phase \(U\) of the response on the \(Q\)-grid, the error digits \(Z=(Z^{(1)},Z^{(2)})\) have independent supplied scalar laws. This is the same phase decomposition as in the [fixed-row forward model](ring-lwe-grid-forward-resolvability.md). For a given response digit pair \(j\) and phase \(u\) the forward density relative to its phase-preserving grid reference equals
\[
       Q^n\Pr[Z^{(2)}-M_a Z^{(1)}
                      =j^{(2)}-M_a j^{(1)}\mid U=u] ;            \tag{6}
\]
the quotient is surjective and every digit in a fiber has the same density. Here the Ring-LWE field notation applies at prime \(Q\); no claim is made about the coefficient ring \(\mathbb Z/Q\) when \(Q\) is a nonprime prime power. Equation (5) applies with a minus sign absorbed into the supplied scalar tables. For fixed \(Q\), the one-dimensional wrapped Gaussian logarithms have polynomial precision complexity uniformly for positive binary-rational heat times, as shown in §2 of [the continuous forward tree note](ring-lwe-continuous-forward-tree.md) by Poisson scaling for tiny times and Fourier truncation otherwise. Apply the positive sum/product evaluation in logs to (5). Increasing all scalar log input accuracies by \(O(\log n)\) controls the cumulative error, because along a complete term exactly \(2n\) factors are multiplied, and a positive log-sum-exp changes by at most the maximum absolute perturbation of its terms. Log-sum-exp of two numbers can also be evaluated to requested precision in polynomial bit time using \(\max(x,y)+\log(1+e^{-|x-y|})\), safely dropping a sufficiently tiny second term. This gives the claimed bit complexity for the log at each **supplied** point, not optimized over an unknown input. For \(a=0\) the probability is simply \(\prod_i\pi_i(z_i)\).

For perspective, [the given graphic and cographic forward-mass note](graphic-cographic-forward-approximation.md) starts with a supplied realization and has a general binary approximation theorem; it does not classify negacyclic ring multiplication charts. [The sparse negacyclic interface analysis](ring-lwe-negacyclic-tree-diameter.md) concerns tree-contraction width and does not address this matroid recognition or the field-dependent cycle equation. The transfer evaluation is classical for a cycle; its role here is after a proven coefficient-level lower-dimensional representation, including periodic matrices with many nonzero scalar entries. These theorems do not infer a standard search/decision relation, provide a solver, or constrain ordinary running time on the unconstrained random model.

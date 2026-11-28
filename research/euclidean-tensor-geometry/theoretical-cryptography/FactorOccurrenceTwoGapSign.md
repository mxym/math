# Exact sign and relative approximation at Boolean variable occurrence two

For a reduced and explicitly described Boolean ANF \(f\), let
\[
                   g(f)=\sum_{x\in\mathbb F_2^n}(-1)^{f(x)} .
\]
There is a deterministic polynomial-time algorithm to decide whether \(g(f)\) is positive, zero, or negative whenever **each variable appears in at most two monomials**. In the same generality there is a deterministic FPTAS for its absolute value, with exact recognition of zero. Singletons, constants, and arbitrarily large monomial arities are permitted; no bounded-intersection, linearity, or field hypothesis is required. All polynomials are supplied by their explicit monomial lists (with the domain dimension explicit), not as black-box evaluations.

Together with the [bare degree-three PromiseBQP-complete class of occurrence at most three](FactorConnectedCubicGap.md), this is a sharp sparsity boundary for the signed-gap decision at that promise scale, in the sense that the occurrence-two problem is already in \(\mathsf P\) even without a magnitude promise. It does not prove \(\mathsf P=\mathsf{BQP}\), a separation, or an exact polynomial-time algorithm for the integer magnitude. Exact counting can remain hard where sign and relative estimation are easy.

The restricted conclusion of [FactorMixedGapOccurrenceTwo.md](FactorMixedGapOccurrenceTwo.md) allowed no singletons in its unconditional statement. The point here is an exact elimination of **every** possibly unstabilized low-degree group; it removes that last assumption.

## 1. Reduction to a signed ferromagnetic two-spin sum

Factor out a constant term as a global sign. An unused variable contributes two. View occurrence-two as a tensor network: each variable is a shared edge between its incident monomial nodes or a singly used dangling index. Quadratic monomials have matrix
\[
     K=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\]
singleton monomials impose the vector \(\zeta=(1,-1)^{\mathsf T}\), and a free end not carrying a singleton supplies \(\mathbf1=(1,1)^{\mathsf T}\). A variable that appears only in a singleton makes the entire gap zero. Components without arity at least three are chains with these boundary vectors or cycles; their exact scalar contributions follow from \(K^2=2I\) and the trace on a cycle. An exact zero scalar terminates with answer zero.

Every remaining monomial node of arity \(r\ge3\) has the two-term tensor decomposition
\[
        (-1)^{x_1\cdots x_r}
                     =u^{\otimes r}-2v^{\otimes r},
        \qquad u=(1,1)^{\mathsf T},\quad v=(0,1)^{\mathsf T}.
\]
Write a selector \(s=0,1\) for the \(u,v\) terms, with weights \(1,-2\). Collapse all chains of quadratic nodes between ports into positive powers of two times \(I\) or \(K\), by parity. In the selector basis their two bilinear pairing matrices are
\[
        M=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
        J=\begin{pmatrix}2&0\\0&-1\end{pmatrix}
            \quad\text{for }I,K\text{ respectively}.
        \tag{1}
\]
A collapsed boundary is, up to a positive power of two, \(\mathbf1,e_0,\zeta\), or \(e_1\) because \(K\mathbf1=2e_0\) and \(K\zeta=2e_1\). In selector coordinates these give, respectively, the vector \((2,1)\), a pin to zero with positive weight, a pin to one with negative weight, or the free vector \((1,1)\).

The \(J\) connectors impose equality, so contract their connected components into groups, retaining all internal-edge ratios. For a group of \(t\) arity-\(\ge3\) nodes with \(h\) internal \(J\) edges, \(i\) internal \(M\) edges and \(b\) free \(\mathbf1\) boundaries, if unpinned its raw activity (selector one weight divided by selector zero weight) is
\[
                 r=(-1)^{t+h}\,2^{\,t-h-i-b}.          \tag{2}
\]
Here loops count as edges, so a \(J\) loop contributes ratio \(-1/2\). The selector-one weight \(-2\) contributes once per original node; the internal ratios of \(J\) and \(M\) are respectively \(-1/2,1/2\); the only free boundary attenuation is \(1/2\). Contradictory pins within a group give exact zero. If a group is fixed, evaluate its weights and its links to other fixed groups explicitly. Each \(M\) link to a free vertex attenuates the latter's raw activity by \(1/2\) if the fixed bit is zero and leaves it unchanged if the fixed bit is one.

For every unpinned group \(h\ge t-1\). Thus (2), including this subsequent attenuation, has the special invariant
\[
      r\text{ is a signed integer power of }2,\qquad
      |r|\le2,\qquad |r|=2\ \Longrightarrow\ r=-2 .
         \tag{3}
\]
Indeed exponent \(+1\) requires \(h=t-1\) and no attenuation; then \(t+h=2t-1\) is odd. The calculation did not use the arities beyond being at least three. At this stage the gap is an explicit nonzero signed factor times the unnormalized selector partition
\[
  \mathcal Z(G,\boldsymbol r)
       =\sum_{s\in\{0,1\}^{V(G)}}\ \prod_{v} r_v^{s_v}
                       \prod_{uv\in E(G)}M(s_u,s_v).
          \tag{4}
\]
The graph may have parallel edges and loops, and its current vertex degrees are not bounded. Absorb any \(M\) loop into positive scalar \(2\) and raw activity multiplier \(1/2\); this preserves (3).

## 2. Exact peeling removes every bad field

Eliminate isolated vertices directly, multiplying the scalar by \(1+r_v\), including detection of zero. Among other vertices only those with raw field \(-2\) and degree at most two need special treatment. (Degrees count edges with multiplicity after loop absorption.) The two small identities responsible for the full algorithm are
\[
          M\begin{pmatrix}1\\-2\end{pmatrix}
                   =\begin{pmatrix}0\\-1\end{pmatrix},\qquad
          M\begin{pmatrix}1&0\\0&-2\end{pmatrix}M
                   =\begin{pmatrix}2&0\\0&-1\end{pmatrix}.
          \tag{5}
\]

A degree-one vertex of raw field \(-2\) therefore pins its neighbor to one with multiplier \(-1\). Evaluate that pinned vertex immediately: take its selector-one weight into the scalar and remove its remaining edges, because \(M(1,0)=M(1,1)=1\). A degree-two vertex of raw field \(-2\) imposes equality of its two neighbors and contributes the diagonal weights in (5). If they are different vertices, merge them; take the factor two into the scalar and multiply their two raw activities by \(-1/2\) to obtain the new one. If the neighbors coincide (parallel links), do not merge; use the same diagonal weight and multiply the single neighbor's raw activity by \(-1/2\). Any new loops are absorbed.

The invariant (3) persists. In the two-neighbor merge, magnitude at most \(2\cdot2/2=2\) is immediate, and equality can occur only when both old activities were \(-2\), yielding a new \(-2\). All other updates attenuate or remove activities. Each operation removes vertices, with no increase in the total number of surviving edges; graph updates and exact scalar arithmetic are polynomial time. Any early zero is mathematically exact. At termination, either the graph is empty (known nonzero scalar), or it has no isolated vertices and every remaining raw \(-2\) vertex has degree at least three.

## 3. A bounded **total-degree** Taylor algorithm

Let \(d_v\ge1\) now be each surviving degree. Rewrite
\[
       M(a,b)=2\,2^{-(a+b)/2}\,\beta^{|a-b|},
           \qquad \beta=2^{-1/2},
       \qquad \lambda_v=r_v 2^{-d_v/2}.
\]
After factoring \(2^{|E(G)|}\), the expression (4) is \(Z(1)\) for the polynomial
\[
       Z(s)=\sum_{S\subseteq V(G)}
                     \Bigl(\prod_{v\in S}\lambda_v s^{d_v}\Bigr)
                          \beta^{|\partial S|}.
       \tag{6}
\]
The degree in the exponent here is that of the **remaining** graph, not the size of an original group. The invariant and the stopping condition imply
\[
                  |\lambda_v|\le2^{-d_v/6}.
         \tag{7}
\]
For \(|r_v|\le1\) even \(2^{-d_v/2}\) suffices. For \(r_v=-2\) use \(d_v\ge3\) to get \(1-d_v/2\le-d_v/6\).

The multivariate ferromagnetic Lee–Yang disk property applies to the cut-weight model in (6). For completeness, each edge has polynomial \(1+\beta z+\beta w+zw\), zero-free in its unit bidisk because its diagonal roots are of modulus one and the Grace disk coincidence theorem applies. The product over edges, followed by pairwise disk contractions of the incidence copies on each vertex, is zero-free for unit-disk activities and has exactly the cut weights in (6). The required elementary disk contraction is proved in [FactorBooleanGapZeroFree.md](FactorBooleanGapZeroFree.md). Parallel edges merely supply independent copies. By (7), \(Z\) is therefore zero-free for \(|s|<2^{1/6}\). Since \(Z(0)=1\), \(Z(1)>0\). The exact sign is the known sign of all factored scalars; if none was zero there is no remaining zero case.

There is a fixed radius margin, so \(k=O(\log((N+1)/\epsilon))\) Taylor terms of \(\log Z\) suffice, where \(N\) is the explicit input length. Indeed the degree of \(Z\) is at most \(\sum_vd_v=2|E(G)|\), which is bounded by the number of incidences of the original input, and the usual root expansion bounds the tail geometrically. The difficulty is computing coefficients when graph degrees may be large after merging. A connected support \(S\) can contribute to order \(k\) only if \(\sum_{v\in S}d_v\le k\), by formal multivariate logarithm followed by \(s^{d_v}\) substitution. As previously, inclusion-exclusion over allowed supports cancels all disconnected sets, with absent vertices fixed to selector zero, not deleting their cut interactions.

All connected sets of total degree at most \(k\) can be enumerated in \(|V(G)|\,2^{O(k)}\,{\rm poly}(N,k)\) time, **independently of maximum degree**. Start at any vertex of affordable degree. Maintain the chosen connected set, a set of permanently excluded vertices, and a list of edge incidences out of the chosen vertices to process. When encountering a new neighbor, branch on including it if the degree budget allows, or excluding it. Inclusion appends its entire adjacency list; encounters already decided cause no branch. Along any search path at most \(k\) incidence records are processed, since a chosen vertex is charged its full degree. Choices consistent with any target connected set produce that set; duplicates can be removed. This proves the bound even for parallel edges.

For each connected support, compute the restricted polynomial by brute force on its subsets, compute the truncated logarithm by exact formal division/integration, and use inclusion-exclusion to isolate the contribution on the whole support. This adds \(2^{O(k)}{\rm poly}(N,k)\) overhead. Every coefficient can be represented as an exact dyadic rational before the logarithm: in (6) the exponent \((\sum_{v\in S}d_v+|\partial S|)/2\) is an integer, by the degree/cut identity, and every \(r_v\) is a signed power of two. Short Taylor products and the integer divisions in the logarithm still use polynomial bit length. The known scalars from the reductions have polynomial bit length as well (products of exact powers of two and isolated-site factors). Exponentiating the truncated logarithm to the requested relative precision and multiplying those scalars completes the deterministic FPTAS. Return exact zero whenever the algebraic peeling detected it.

## Scope and verification

The tensor-to-Ising framework uses standard holographic and Lee–Yang ideas; compare [Guo–Liao–Lu–Zhang](https://arxiv.org/abs/1807.09129), [Bai–Cao–Wang](https://www.sciencedirect.com/science/article/pii/S0304397522001554), and [Patel–Regts](https://arxiv.org/abs/1607.01167). The distinctive steps here are the invariant (3) of actual Boolean monomial signs, the exact \(-2\) identities (5), and interpolation weighted by the residual degree to allow arbitrarily high-degree merges. This proof is not a general approximation theorem for arbitrary signed activities supplied to an Ising model.

Run `python3 verify_factor_occurrence_two_gap_sign.py` normally. The finite checker cross-checks the elimination identities and invariant against direct exact selector sums, includes deliberately wide merged graphs, compares supported logarithm coefficients, and separately compares actual occurrence-two ANFs including singleton signs to their reduced values.

# Low dyadic bits of a Boolean hypergraph gap and perfect matchings

Let \(H=(V,E)\) be a finite simple \(r\)-uniform hypergraph on \(n=|V|\) vertices, with \(r\ge2\) and \(r\mid n\), and let
\[
 G(H)=\sum_{x\in\{0,1\}^{V}}(-1)^{\sum_{e\in E}\prod_{v\in e}x_v},
 \qquad F(H)=2^{-n/r}G(H).
\]
Write \(M(H)\) for the number of perfect matchings, including \(M(\varnothing)=1\). Isolated vertices are part of the specified vertex set.

1. \(F(H)\) is an integer and \(F(H)\equiv M(H)\pmod2\). In particular the first potentially nonzero bit of \(G(H)\) is \(\oplus\mathsf P\)-complete for **linear, 3-uniform, 3-partite and 3-regular hypergraphs with 3-connected incidence graph**. This is so even though every 3-partite instance has strictly positive gap.
2. For every fixed \(r,\Delta,t\) with \(t\ge1\), on \(r\)-uniform hypergraphs of maximum degree at most \(\Delta\), computing \(F(H)\bmod2^t\) and computing \(M(H)\bmod2^t\) are polynomial-time **nonadaptive Turing equivalent**. Every query in the reductions is to an induced subhypergraph of order divisible by \(r\), so the equivalence also holds in any induced-hereditary subclass. The number of queries and elementary time are \((n+1)^{O_{r,\Delta}(t)}\) at fixed parameters. Here an induced subhypergraph retains only those original edges wholly contained in its specified vertex set.
3. In particular at maximum degree two the entire fixed-length block is computable in deterministic polynomial time, whereas at maximum degree three for \(r=3\) it is complete for computing residues of \(\#\mathsf P\) functions modulo \(2^t\), under polynomial-time nonadaptive Turing reductions. In fact every fixed bit of \(F\) is individually \(\oplus\mathsf P\)-complete by many-one reductions, even for partite linear max-degree-three inputs without isolated vertices. The 3-connectivity and regularity in item 1 are not claimed for the higher bits.

This is an exact-arithmetic distinction. It neither classifies the gap sign at degree three nor rules out relative or additive real approximation. The PromiseBQP-hard real-precision problem of [the degree-four companion](FactorLinearDegreeFourCubicGap.md) is different.

## 1. Exact expansion and the defect

For \(S\subseteq E\), write \(W=V(S)\) for its union, \(u=n-|W|\) for its number of uncovered vertices, and \(o=r|S|-|W|\) for its repeated incidences (each covered vertex with selected degree \(a\) contributes \(a-1\)). Expanding each phase factor as \(1-2\prod_{v\in e}x_v\) and summing monomials over the cube gives
\[
 G(H)=\sum_{S\subseteq E}(-1)^{|S|}2^{n+|S|-|V(S)|},
 \qquad
 n+|S|-|V(S)|-\frac nr
 =\delta(S):=\frac{(r-1)u+o}{r}.                              \tag{1}
\]
The exponent on the right is a nonnegative integer. The defect \(\delta(S)\) vanishes exactly for perfect matchings, and in that case \(|S|=n/r\). Divisibility and the leading-bit identity follow. For \(r=3,n=3m\), the bit is bit \(m\) in zero-based indexing; equivalently it detects valuation exactly \(m\), with valuation \(+\infty\) for the zero integer. Signed integer residues, not absolute-value approximations, are used throughout.

The divisibility exponent itself is classical Reed–Muller weight divisibility (McEliece/Ax). The monomial sign expansion is also classical; compare [Khovratovich, 2006](https://eprint.iacr.org/2006/180). The leading-bit formula also follows from [Hou, *Polynomials meeting Ax's bound*, Theorem 2.4 and (2.22)](https://doi.org/10.4064/aa8405-7-2016) at \(q=2\): take \(n/r\) degree-\(r\) supports whose exponent sum covers every vertex, hence uses it exactly once. Here \(G(H)=2|Z(f_H)|-2^n\), so its first possible bit is that of \(2|Z(f_H)|\) for positive \(n\) divisible by \(r\ge2\). We do not claim those ingredients. The focus here is the bounded-occurrence complexity of the first bit and the induced-subgraph reductions for a block of bits.

## 2. The finite-defect decomposition

Retain the terms with \(0\le\delta<t\) in (1). Given \(S\), declare:

* \(U\) consists of vertices not covered by \(S\).
* \(O\) consists of vertices incident to at least two members of \(S\).
* \(J\) consists of **all** selected edges that meet \(O\).

At \(O\) the selected degrees are exactly those from \(J\); at \(V(J)\setminus O\) they are one. In particular \(U\cap V(J)=\varnothing\) and \(O\subseteq V(J)\). Then
\[
 o=r|J|-|V(J)|,\qquad
 \delta=\frac{(r-1)|U|+r|J|-|V(J)|}{r}.
\]
Put \(V'=V\setminus(U\cup V(J))\), \(H'=H[V']\). The remaining selected edges \(S\setminus J\) are exactly a perfect matching of \(H'\). A selected edge avoiding \(O\) cannot touch any vertex of \(V(J)\setminus O\), since such a vertex would then belong to \(O\). Conversely, for any enumerated triple \((U,O,J)\) satisfying the checks below, every perfect matching of \(H'\) completes it to one selected set with precisely this data. Thus its contribution to \(F(H)\) is
\[
             (-1)^{|J|+|V'|/r}2^\delta\, M(H')                 \tag{2}
\]
when \(|V'|\) is divisible by \(r\); otherwise there is no completion.

Enumerate disjoint \(U,O\) with \((r-1)|U|+|O|\le r(t-1)\), since each vertex in \(O\) costs at least one repeated incidence. At each vertex in \(O\) there are at most \(2^\Delta\) subsets of incident edges. Take the union of the chosen subsets as \(J\), deduplicating possible identical triples. Require every edge of \(J\) to meet \(O\), require \(U\cap V(J)=\varnothing\), and require the vertices of \(J\)-degree at least two to be exactly \(O\). Exclude \(|V'|\not\equiv0\pmod r\); then \(\delta\) is an integer. Reject any \(\delta\notin[0,t-1]\). These operations find all desired triples, count no false completions, and take \((n+1)^{O_{r,\Delta}(t)}\) time. For \(\delta=0\) the only data are \(U=O=J=\varnothing\), yielding \((-1)^{n/r}M(H)\). The argument is not an approximation to the missing high-defect terms: they vanish identically modulo \(2^t\).

One direction of the reduction follows immediately by querying \(M(H')\bmod2^t\) for all acquired data. For the other, subtract all positive-defect corrections from \(F(H)\) and multiply by \((-1)^{n/r}\). A correction of defect \(\delta\ge1\) needs \(M(H')\) only modulo \(2^{t-\delta}\). Repeat recursively. The oracle queries are all values of \(F\) of induced subhypergraphs; asking for full residue modulo \(2^t\) suffices, followed by reduction. No queried instance depends on an oracle reply: the recursion can be expanded first by using only the hypergraphs and defects. The cost bound is retained, since an individual recursion branch chooses defects \(\delta_1,\ldots,\delta_j\ge1\) with \(\sum_i\delta_i<t\), and a node with specified defect \(\delta_i\) has at most \((n+1)^{C_{r,\Delta}\delta_i}\) patterns. This yields at most \(2^{O(t)}(n+1)^{C'_{r,\Delta}t}\) branches and no hidden dependence exponential in \(n\) for fixed \(t\). For \(|V'|=0\) no oracle is necessary.

At maximum degree two, a perfect matching is a Boolean selector for each edge. Each degree-one vertex forces its incident edge to be selected; each degree-two vertex imposes \(x_e+x_f=1\) as an integer equality on its incident distinct edges. A zero-degree vertex forbids a perfect matching (unless there are no vertices). Bipartite propagation of the latter constraints with the forced selections gives zero, one, or two assignments per component, and the component counts multiply exactly. This proves the low-occurrence algorithm without needing to estimate a real-valued gap and round.

## 3. Complexity consequences for cubic phases

For parsimonious hardness use the construction of [Döcker–Dorn–Van Santvliet–Willger, November 2026, arXiv:2611.31145v1](https://arxiv.org/abs/2611.31145v1), in particular Lemmas 3.4–3.5 and 5.3, the linear 3-connected construction of Section 6 (Corollary 6.7), and its translation to 3DM-E3 (Corollary 8.4). The resulting instance is 3-partite, linear, 3-regular and incidence-3-connected. Its three parts have equal size \(m\): each has total incidences \(|E|=3m\). Passing from the partite presentation to the bare triple list does not alter its perfect matchings. In the clause presentation, one takes clauses as vertices and each variable as a triple of the clauses in which it occurs, one per part; the true variables are exactly a perfect matching. Clause linearity forbids a repeated pair of clauses in two triples; the incidence graph is just transposed.

For clarity, the starting positive one-in-three formula is parsimoniously hard, not merely hard under an interpolation reduction. One direct construction uses exact-one clauses on three distinct positive variables. Use the clauses \((a,b,c),(a,b,d),(c,d,e),(e,a,s)\) on fresh variables to force uniquely \(a=c=d=s=0,\ b=e=1\). A complement \(\bar x\) is uniquely enforced by \((x,\bar x,c)\). To encode an AND gate on \(x,y\), use fresh \(u_{ij}\) for the four possibilities, with exact-one clauses \((u_{00},u_{01},x),(u_{10},u_{11},\bar x),(u_{00},u_{10},y),(u_{01},u_{11},\bar y)\). For fixed inputs precisely one \(u_{xy}\) equals one; take \(u_{11}\) as output, and use complements for NOT. A final clause \((z,c,d)\) forces the circuit output \(z=1\). Apart from unused original free variables, which can be explicitly supplied a complement clause, all extensions are unique given the input assignment. Thus the standard parsimonious \(\#\)SAT source applies to any desired modulus. The newer paper supplies the sparse linear, partite, 3-connected realization, not this low-bit gap identity.

Membership for the first bit is immediate by guessing the subset of triples and checking whether it is a perfect matching. Combining this with (1) gives the many-one \(\oplus\mathsf P\)-completeness assertion. For \(t>1\), a \(\#\mathsf P\) branch can guess \(S\), compute \(\delta(S)\), and accept with multiplicity equal to the nonnegative residue of \((-1)^{|S|}2^{\delta(S)}\pmod{2^t}\). Thus computing \(F(H)\bmod2^t\) is itself the residue of one \(\#\mathsf P\) function (at fixed \(t\)). The reverse reduction of Section 2 and parsimonious matching hardness give the claimed functional completeness, on the broader bounded-degree linear class admitting induced subgraphs. These reductions do not assert that corrections can be queried on regular or 3-connected graphs only.

For the additional single-bit statement, the \(j\)-th bit of a nonnegative \(\#\mathsf P\) count \(K\) is the parity of \(\binom{K}{2^j}\): over \(\mathbb F_2\), factor \((1+z)^K\) as a product of the factors \(1+z^{2^i}\) for the one bits of \(K\). For fixed \(j\), the binomial coefficient is itself a \(\#\mathsf P\) count by guessing \(2^j\) distinct successful witnesses in increasing order. Apply this to the nonnegative branch count representing \(F(H)\bmod2^{j+1}\) above, so it applies even when \(G(H)<0\). For hardness, use a disjoint union of the source instance with \(j\) copies of a fixed 9-vertex hypergraph \(K_0\) with triples \(148,057,238,156\) (digits are vertices \(0,\ldots,8\); the three consecutive blocks of three vertices are its parts). Its gap is \(208\) by (1), so \(F(K_0)=26\) has valuation one. Multiplicativity on disjoint vertex sets gives \(F(H\sqcup jK_0)=2^j13^j F(H)\). The bit at offset \(j\) therefore encodes the first bit of \(H\). There are no isolated variables and the incidence degree and linearity restrictions survive, but the padding does not preserve regularity or connectivity.

Finally, on a 3-partite hypergraph with parts \(X,Y,Z\), sum first over \(x\). Each phase is linear in \(x\) when \(y,z\) are fixed, so
\[
 G(H)=2^{|X|}
 \#\bigl\{(y,z):\ \sum_{(x_i,y_j,z_k)\in E} y_j z_k=0
                  \text{ for every vertex }x_i\bigr\}.
\]
The homogeneous system has at least the assignments \(y=0\) with arbitrary \(z\); in particular the sign is trivial even without being given the partition as advice on this promised family. On the regular source \(|X|=n/3\), the right-hand count is also exactly \(F(H)\). This explains why the modular hardness is distinct from a hardness result for either sign or a fixed real gap. A real additive estimator need not resolve an exponentially fine bit.

## Reproduction

Run the dependency-free companion with `node verify_factor_cubic_gap_low_bits.mjs`. It compares exact truth tables, direct edge-subset expansion, both induced-subgraph reduction directions, bounded-degree-two matching propagation, and the bilinear count on small partite fixtures. It also checks the source's local linear equality gadget after completing the three ports by a common dummy neighbor, varying both flag permutations and both cyclic pairings (72 charts). Removing any two vertices leaves each such completed graph connected. This is the local condition that lets the gadget replace a degree-three vertex in a 3-connected input: if no gadget vertex is deleted, contract the intact gadget; if a gadget vertex is deleted, the base graph minus that vertex's predecessor and at most one outside vertex stays connected. Each surviving gadget component sees a live outside port; when one outside and one inside vertex are lost the remaining gadget is itself connected and at least one port survives. We rely on the cited source for the upstream 3-connected 1-in-3-SAT construction; the checker does not reimplement its entire reduction.

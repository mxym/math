# Fixed-accuracy polynomial estimation of arbitrary biased quadratic phases

For a finite list of independent random blocks \(X_i\), let each block have at most \(K\) possible symbols, with explicit rational probabilities and binary encodings (their dimensions may differ). Let \(Q\) be a binary quadratic phase modulo four: a constant, arbitrary linear coefficients, and even coefficients on products of two distinct bits. For any explicitly given binary linear map \(A\) on all the encoding bits, define
\[
        F(b)=\mathbb E\!\left[i^{Q(X)}\mathbf1_{\{AX=b\}}\right].
\]
There is a uniform deterministic algorithm that outputs a sparse table approximating **all** \(F(b)\) to complex absolute error \(0<\varepsilon<1\) in
\[
       (N+2)^{O_K((1+\log(1/\varepsilon))^2)}
\tag{1}
\]
bit time, where \(N\) is the input bit length. Omitted entries count as zero; there is no rank bound on \(A\), no bound on ordinary phase interaction degree, and no lower bound on any positive probability. An empty \(A\) gives an additive phase mean estimator. The dependence on \(\varepsilon\) in (1) is not an FPTAS, but for **every fixed** requested accuracy the algorithm is polynomial time. At inverse-polynomial error one may use [the layered PRG bound](FactorLayeredProductPRG.md) instead.

**Pauli consequence.** A two-flip Hermitian Pauli rotation circuit with arbitrary rational tangents, loopless subcubic flip multigraph, and no triple edge admits deterministic polynomial-time fixed-accuracy additive estimation of any specified computational-basis transition amplitude. In particular the fixed-gap imaginary zero-return problem is in \(\mathsf P\) on the no-triple class, whereas allowing triple edges is [PromiseBQP-complete even on a matching with fixed tangents and weight-three gates](FactorPauliTripleBoundary.md). These are restricted-model statements. They do not decide \(\mathsf P\) versus \(\mathsf{BQP}\) or give a classical simulator for unrestricted gates or arbitrary observation/sampling tasks.

The new ingredient is a constructive rank-or-weighted-residual dichotomy for **arbitrary heterogeneous product laws**, including categorical blocks whose support is not an affine subspace. Rectangular Schur pivots have two distinct roles: many marked pivots certify smallness via a box Cauchy argument, while a small search witness leaves a low ordered phase width plus a controlled weighted tail. The underlying Gaussian elimination and tree inequality are not new.

## 1. Type matrix and a greedily computable packing

In each block translate a most probable symbol to \(0\), preserving binary affineness of the map and cross bilinearity of the phase. A **type** \(u=(i,x)\) is a particular nonzero symbol of block \(i\), with probability \(p_u\). Ignore types of probability zero. The reference probability in each block is at least \(1/K\). After translation the cross-block part of the phase is
\[
       (-1)^{\sum_{i<j}B_{(i,X_i),(j,X_j)}}
\]
with the convention that entries for a reference type vanish. The matrix \(B\) is symmetric over \(\mathbb F_2\) on the types: each cross-block entry is the corresponding bilinear form evaluated at the two symbol vectors. Same-block entries can be set to zero. Local phases include all in-block terms.

The trivial empty-block instance is evaluated directly. Let \(I,J\) each consist of \(s\) type indices with all their \(2s\) blocks distinct, and assume \(B[I,J]\) invertible. Zero rows/columns for the empty choice are allowed, with \(s=0\). On types \(W\) of all **unused blocks** form
\[
  L=B[W,J]B[I,J]^{-1}B[I,W], \qquad M=B[W,W]-L .
\tag{2}
\]
The empty \(L\) is zero. The residual graph has an undirected edge \(uv\) for distinct blocks whenever at least one of \(M_{uv},M_{vu}\) is nonzero. In particular the graph does not assume that the Schur complement is symmetric. If \(M_{uv}=1\), adjoining \(u\) to \(I\) and \(v\) to \(J\) produces an invertible next minor by the block determinant identity.

For any such residual graph, greedily assign a nonnegative rational weight \(x_e\) to its edges, in a stipulated deterministic order. Give each vertex initial unused capacity \(p_u\); give edge \(uv\) cap \(p_up_v\); allocate the minimum of its cap and its endpoints' current unused capacities, and subtract that allocation from both endpoints. Write \(\kappa=\sum_e x_e\). Two simple consequences of this **particular greedy packing**, not an optimum assumption, will be used:

1. The weights satisfy \(x_{uv}\le p_up_v\) and \(\sum_{e\ni u}x_e\le p_u\).
2. If \(H\) is the set of vertices with exhausted capacity, then \(\sum_{u\in H}p_u\le2\kappa\), and the residual graph outside \(H\) has weighted edge sum \(\sum_{uv\not\ni H}p_up_v\le\kappa\): an edge with both capacities still positive at the end must have received its full cap.

All these operations use exact binary linear algebra and rational additions or comparisons.

Put
\[
 \ell=\left\lceil \log_2(8/\varepsilon)\right\rceil,\qquad
 r=32K^2(\ell+1),\qquad T=16r.
\]
Search all invertible choices (2) of size \(s<r\) for which \(\kappa\le T^2\). The search takes \((N+2)^{O(r)}\) bit operations, up to a polynomial factor. If there is no such choice, output zero at every label, as justified next. If a choice is found, go to Section 3.

## 2. No small packing witness implies smallness

We first bound the mean of a phase, allowing arbitrary unary or in-block phases of modulus at most one. For any partition of the blocks into left and right, write its integrand as
\[
       \alpha(X_{\rm L})\beta(X_{\rm R})
                    (-1)^{B_{\rm LR}(X_{\rm L},X_{\rm R})}.
\]
This expression uses the original bilinear form on the binary encodings, which has entries \(B_{uv}\) at type-vector pairs. The two sides have independent product laws. Two Cauchy–Schwarz applications, first over the left variable and then over the two independent right replicas, give
\[
       |\,\mathbb E i^{Q(X)}\,|^4
            \le M_{1,1},
       \qquad
       M_{a,b}=\mathbb E(-1)^{B_{\rm LR}(U_{2a},V_{2b})},
\tag{3}
\]
where \(U_{2a}\) (respectively \(V_{2b}\)) is the XOR of \(2a\) (respectively \(2b\)) independent full left (respectively right) draws. Explicitly the square after the second Cauchy is \(\mathbb E_{Y,Y'}|\mathbb E_X(-1)^{B_{\rm LR}(X,Y+Y')}|^2\), equal to \(M_{1,1}\). For fixed \(V\), the character mean from \(2a\) left draws is the \(2a\)-th power of the real character mean from one left draw. Jensen therefore gives \(M_{a,b}\ge M_{1,b}^{a}\), and the analogous argument on the right gives \(M_{1,b}\ge M_{1,1}^{b}\). In particular
\[
                   |\,\mathbb E i^{Q(X)}\,|^{4K^2}\le M_{K,K}
\tag{4}
\]
for every fixed partition, and \(M_{K,K}\ge0\). These are ordinary box/Cauchy and even-power inequalities; the smoothing is only for the proof and does not change the quantity the algorithm estimates.

Prepare \(2K\) independent copies of each block law. Assign a different copy to each of its at most \(K-1\) nonreference types \(u=(i,x)\). That copy can be written as the mixture of the uniform law on \(\{0,x\}\) with weight \(2p_u\), and a remaining law: both \(0\) and \(x\) have probability at least \(p_u\). The weights \(2p_u\) are at most one. For each assigned copy, call the associated type marked when the fair-line part was chosen. All marks, **even those in the same block**, are independent because they use distinct copies. Conditional on all marks and all non-fair values, the XOR of the \(2K\) copies in each block is a fixed offset plus the sum of independently and fairly chosen marked type vectors. These are auxiliary sums in the bilinear expression (4), not a claim that the original law itself has independent types or affine support.

To bound the rank on these marked vectors, first make \(T\) independent trial batches, each marking each type \(u\) independently with rate \(q_u=p_u/T\). The union of their marks can be coupled to a subset of the fair-line marks above, since its probability at a type is at most \(p_u\le2p_u\) and the unions are independent across types. Start with empty \(I,J\), and at each batch attempt one Schur pivot on two batch-marked unused blocks. If the current size is less than \(r\), the missing-search-witness hypothesis says \(\kappa>T^2\) in (2). Put \(y_e=x_e/T^2\) and \(\lambda=\sum_e y_e>1\). For the batch define
\[
        Z=\sum_{uv}\frac{y_{uv}}{q_uq_v}
                   \mathbf1_{\{u,v\ {\rm both\ marked}\}}.
\]
Here \(y_{uv}\le q_uq_v\), and \(\sum_{e\ni u}y_e\le q_u\). Consequently \(\mathbb E Z=\lambda\) and \(\mathbb E Z^2\le\lambda^2+3\lambda\). Indeed disjoint-edge products cost at most \(\lambda^2\), diagonal terms at most \(\lambda\), and the ordered products sharing \(u\) cost at most \(q_u^{-1}(\sum_{e\ni u}y_e)^2\le\sum_{e\ni u}y_e\). Summed over vertices the latter bound is \(2\lambda\). Therefore
\[
           \Pr[Z>0]\ge\lambda/(\lambda+3)>1/4 .
\]
Any hit supplies an oriented Schur pivot, by reversing the endpoints if necessary. Fresh batch choices are independent of the previously chosen pivot lists. The chance of fewer than \(r\) successes is at most \(2^r(7/8)^T\le2^{-r}\). For example, after reaching \(r\) allow fictitious successes with probability \(1/4\); conditional expected \(2^{-\text{one success indicator}}\) is at most \(7/8\), and Markov gives the stated bound. Thus, except with probability \(2^{-r}\), there is an invertible \(r\)-by-\(r\) witness on marked types, with all \(2r\) blocks distinct.

Take a uniform independent random left-right partition **of the blocks**. Conditional on any such fixed witness and the mark choices, the witness rows that land on the left number \(S\sim{\rm Bin}(r,1/2)\) and are independent as rows of the original witness. Choose a basis of \(S\) witness columns for these rows without using their side assignments. Each of these column blocks goes to the right independently with probability \(1/2\), independent also of the row sides. Their surviving number is a lower bound on the rank of the marked cross matrix \(C\). It follows that
\[
                 \mathbb E_{\rm cut} 2^{-\operatorname{rank} C}
                        \le\mathbb E(3/4)^S=(7/8)^r .
\tag{5}
\]
On failure of the witness use the trivial upper bound one. Conditional on the original fair-line marks and offsets, averaging the smoothed bilinear character over one side's fair choices first enforces an affine linear equation on the other side: its probability is at most \(2^{-\operatorname{rank} C}\), regardless of linear terms from the offsets. This upper bounds the magnitude of that conditional mean. The rank of the matrix on all marked type coordinates is at least the rank of any retained witness submatrix; internal dependencies of type vectors do not affect that fact. Averaging (4) over independent cuts and marks, and using (5), gives
\[
  |\,\mathbb E i^{Q(X)}\,|^{4K^2}
                   \le2^{-r}+(7/8)^r
                   \le2^{1-r/8}
                   \le 2^{-4K^2\ell},
\tag{6}
\]
using \((7/8)^8<1/2\). The proof required no algorithm to find or sample the cuts, batches or fair-line mixtures.

The same proof applies after multiplying by any \((-1)^{\lambda^T AX}\): this is a product of unary block characters and leaves \(B\) unchanged. Via the character expansion of \(\mathbf1_{AX=b}\), whose coefficients have total absolute weight one, (6) bounds every \(|F(b)|\) by \(2^{-\ell}\). Thus the all-zero table is valid in this branch.

## 3. A small residual becomes bounded weighted tails plus a small ordered phase

Take a found \(I,J\) with \(\kappa\le T^2\). Condition exactly on the actual symbols of their \(2s\) blocks; there are at most \(K^{2s}\) possibilities, with their original probabilities. This changes the remaining phase only by local terms and a constant. Write \(L=UV\) as in (2), with \(s\)-dimensional factors. For a fixed order of the remaining blocks use \(L_{uv}\) for the ordered pair \(u=(i,x)\), \(v=(j,y)\), \(i<j\), not a symmetric rank completion. The background phase \(\phi\) is the product of all local phases and
\[
           (-1)^{\sum_{i<j} U_{(i,X_i)}\cdot V_{(j,X_j)}} .
\]
It has modulus one. To compute with it, maintain the binary \(s\)-bit prefix sum of \(U\) features, so each new block uses precisely the sign paired with its \(V\) feature and then adds its \(U\) feature. Reference features are zero. Thus its scalar mean on any product restriction is an exact \(2^s\)-state signed dynamic program. For output labels one may retain the original affine syndrome prefix too, using the pointwise signed-permutation contraction of [phased fiber transport](FactorPrefixFiberTransport.md). In particular no assertion that the symmetric part or triangular truncation of \(L\) has ordinary rank \(s\) is needed.

The remaining correction is a product over a **subgraph** of the residual type graph: include \(uv\) if \(M_{uv}=1\) in the order \(i<j\). Its factor is \((-1)^{I_u I_v}\), where \(I_u=\mathbf1_{\{X_i=x\}}\). Types in a common block cannot occur together. Let \(H\) be the exhausted set in Section 1, and \(H_1\) the types outside \(H\) whose weighted neighbor sum in the residual graph outside \(H\) exceeds \(1/(256K)\). Put \(D=H\cup H_1\). By the two packing properties,
\[
       \sum_{u\in D}p_u\le(2+512K)T^2 .
\tag{7}
\]
The indicators that a given block chooses one of its \(D\)-types are independent across blocks. Their count has \(\mathbb E 2^{\text{count}}\le \exp(\sum_{u\in D}p_u)\). Enumerate the assignments of at most \(\lceil2\sum_{u\in D}p_u\rceil+\ell\) chosen \(D\)-types compatible with at most one per block, each other block being restricted to its non-\(D\) symbols. Branches of zero probability may be omitted. Their discarded probability is at most \(2^{-\ell}\). This remains valid for any additional output fiber indicator.

When a \(D\)-type is chosen, its block is fixed and its residual edges contribute only a known global or unary correction. Keep fixed symbols in the ordered background calculation, or account for their \(U,V\) features as constants. Every unfixed block is restricted to a set including the reference of mass at least \(1/K\). Its new type probabilities \(p'_u\) are therefore at most \(Kp_u\). For remaining correction edges one has
\[
        \mu'=\sum_{uv}p'_up'_v\le K^2 T^2,\qquad
        \alpha=\max_u\sum_{v\sim u}p'_v\le1/256 .
\tag{8}
\]
Both estimates only need the corresponding bounds on the larger residual graph. Each branch is still a product law on the blocks, not on the type indicators.

## 4. Support expansion with a background, and simultaneous affine labels

For the retained residual graph \(G\), expand its factors as \(1-2I_u I_v\). Group them by used type support \(S\), with coefficient
\[
     \gamma_S=\sum_{F:\,V(F)=S}(-2)^{|F|}
             =\sum_{B'\subseteq S}(-1)^{|S|-|B'|}(-1)^{|E(G[B'])|}.
\tag{9}
\]
The second equality is ordinary inclusion–exclusion. The branch's contribution for label \(b\), before the branch probability, is exactly
\[
       \sum_S\gamma_S
                  \mathbb E\left[\phi\,\mathbf1_{\{AX=b\}}
                                      \prod_{u\in S} I_u\right] .
\tag{10}
\]
Incompatible \(S\)'s give zero. For compatible \(S\) the expectation in (10) has modulus at most \(\prod_{u\in S}p'_u\), since the prescribed symbols belong to distinct independent blocks. The background need not factor. This bound rather than factorization suffices for the whole weighted tail.

Here are the details of the tail argument (compare [the weighted-support phase expansion](FactorWeightedQuadraticPhase.md) and its cited [Penrose inequality](https://arxiv.org/abs/0810.4703)). For a nonempty connected support \(C\) of size \(k\ge2\), partition its connected spanning edge sets by their Kruskal spanning tree, using a fixed edge order. Each interval consists of the tree plus arbitrary subsets of certain allowed extra edges (those later than every edge of their tree path). Summing those extra factors multiplies the tree's weight by products of \(1-2=-1\). Thus the connected coefficient has absolute value at most \(2^{k-1}\) times the number of spanning trees of \(G[C]\). Root and order each tree, bound the number of resulting plane rooted shapes by \(4^{k-1}\), sum embeddings of its first oriented edge with weights at cost at most \(2\mu'\), and each other child at cost at most \(\alpha\). Allowing repeated vertices only enlarges this bound. The sum over all \(k\)-type connected coefficients, after weighting by \(\prod_{u\in C}p'_u\), is at most \(16\mu'(8\alpha)^{k-2}\). A general support groups into a collection of disjoint connected components; taking absolute weights then dropping disjointness gives
\[
     \sum_S 2^{|S|}|\gamma_S|\prod_{u\in S}p'_u
            \le \exp\!\left(\frac{64\mu'}{1-16\alpha}\right)
            \le 2^{150\mu'} .
\tag{11}
\]
Ignoring incompatible supports in this **upper bound** is harmless, since it only includes additional nonnegative terms. In (10) those supports are still dropped. Truncate (10) at \(|S|\le m_0=\lceil150\mu'\rceil+\ell\); the additive tail is at most \(2^{-\ell}\) uniformly over every \(b\).

For each retained compatible \(S\) compute its exact probability \(p'_S=\prod_{u\in S}p'_u\), skip any zero probability, and impose its symbols in the product law. Use the signed prefix program for \(\phi\) to evaluate the desired conditioned flow. In the scalar case this can be exact. For a general \(A\), process a full prefix state consisting of the \(A\)-syndrome and the \(s\) auxiliary \(U\)-sum bits. Given a particular block symbol its transition is a translation of the state with a unit-modulus multiplier. The mixture contracts both \(\ell_1\) and \(\ell_\infty\). As in the earlier phased-fiber transport, after each block discard entries of modulus less than \(\eta/(2^s(n+1))\), so there are at most \(2^s(n+1)/\eta\) retained entries, and the final fibers after summing over auxiliary bits have simultaneous error at most \(\eta\). Fixed choices and affine offsets are included in the state updates. Use
\[
                  \eta=2^{-\ell-\lceil150\mu'\rceil}.
\]
Each output label error after summing these tables weighted by \(p'_S\gamma_S\) is at most \(2^{-\ell}\), by (11). Merge sparse tables without enumerating absent labels. The conditioning and hub branch probabilities are nonnegative and sum to at most one, so the two support errors remain at most \(2\cdot2^{-\ell}\) after averaging; the dropped hub assignments add at most \(2^{-\ell}\). This is less than \(\varepsilon\).

The number of pivot choices, branch assignments and type supports, the cost of (9), and the auxiliary state factor, together satisfy (1): the thresholds in (7)–(11) are \(O_K(\ell^2)\). Even if a threshold exceeds the number of variables, simply enumerate all choices of that kind. Exact rational arithmetic suffices. Greedy capacities have a common denominator dividing the square of the product of the input probability denominators. Each transition layer involves at most one original block probability; conditioning divides by one rational total per block. Multiplying by the branch weight and \(p'_S\) cancels all such divisions for the retained contribution. Partial tables use at most a polynomial number of bits per common denominator (products of those block denominators and totals) and exact summation increases numerator bit sizes only by the logarithm of the number of terms. Threshold comparisons can use squared exact moduli. There is neither an exact-real model nor a division by an arbitrarily small **output** fiber probability.

## 5. Application, comparison, and limits

Apply the normalized product-block reduction in [the double-edge theorem](FactorPauliDoubleEdges.md), with the angle-independent packing and normalization explained in [the arbitrary-bias sequel](FactorSubexponentialQuadraticPhase.md), to any specified Pauli transition in the no-triple subcubic class. At fixed cutoff it leaves polynomially many retained core branches; each freely varying block has at most three bits (at most eight symbols), and the positive branch prefactors have total at most one. This reduction does not require any bias bound when combined with the present estimator: nonzero tangents are represented by their exact rational magnitudes, and the common square-root factors can be approximated in polynomial bit time as in that reduction. Replace each bounded-block phase mean by the estimator above with a constant error budget. Errors average with the positive prefactors and add to the packing cutoff rather than accumulating by the number of branches. This supplies the stated fixed-gap decision upper bound for arbitrary rational tangents; the existing fixed-tangent triple-edge construction supplies the contrasting PromiseBQP lower bound.

The rank criterion here does not assert that a high *unweighted* polar rank forces smallness under biased laws. It instead applies only when every small disjoint-block Schur witness leaves a large greedy weighted packing. It also is not a domain-uniform PRG: pivots, hub sets and support enumeration depend on the particular phase-input instance. In contrast, the [layered method](FactorLayeredProductPRG.md) works for any fixed degree and any explicit alphabet with a common generator for all phase tests and all polynomial output labels, with a better inverse-polynomial-error bound; the present fixed-error polynomial-time improvement is **quadratic**, and its output-map extension is **affine**. Compare the standard uniform-law low-degree structure in [Kaufman–Lovett](https://arxiv.org/abs/0806.4535) and the product-law PRG framework of [Chattopadhyay–Hatami–Hosseini–Lovett](https://theoryofcomputing.org/articles/v015a010/); neither is a low-rank claim for the original nonuniform graph. We take the older weighted connected-support bound and low-width fiber transport as ingredients, not as new here.

This result preserves additive precision on a normalized input scale. It does not estimate exponentially small selected probabilities with multiplicative precision, and it does not control the possibly exponential normalization of a generic signed quantum path sum. In particular \(\mathsf P\) versus unrestricted \(\mathsf{BQP}\) remains open.

Run [verify_factor_weighted_schur_dichotomy.py](verify_factor_weighted_schur_dichotomy.py) in ordinary Python for independent finite rational checks of the greedy cover, batch second moment, smoothed box bound and rank loss, Schur-prefix decomposition, and typed support expansion.

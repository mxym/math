# Simultaneous nonnegative tree compression of a known common label

A classical forward distribution may have the same known label visible on several sides, for example a prescribed joint uniform modular sum followed by independent private fibers. Reducing every interface in a nonnegative tree representation at once need not be achieved by optimizing each cut separately. Here we give the exact leading total-variation cost for any fixed tree and any, possibly unequal, edge capacities. We also characterize when a simple sharp upper bound is attained, by a support condition on a uniform-marginal coupling. No latent law is inferred from observations; there is no hidden-value recovery or conclusion about a cryptographic scheme.

## 1. Models and results

Let \(T\) be a finite tree with \(m\ge2\) observed leaves numbered \(1,\ldots,m\), all other vertices unobserved. Each edge \(e\) carries at most \(K_e\ge1\) nonnegative states. Write \(k_j\) for the capacity of the edge of leaf \(j\), and \(L=\sum_j k_j\). Let \(\mathcal R_T(q)\) be the normalized, entrywise nonnegative probability laws on \([q]^m\) obtained by contracting nonnegative tensors at all vertices, with one visible \(q\)-coordinate at each leaf. The edge spaces and topology are fixed; the internal tensors and the emissions at leaves may vary. This is not arbitrary signed factorization of a nonnegative target.

For the uniform diagonal law \(U_q^\Delta=q^{-1}\sum_{i=1}^q\delta_i^{\otimes m}\), define the optimal overlap
\[
 S_T(q)=1-\min_{R\in\mathcal R_T(q)}\operatorname{TV}(U_q^\Delta,R)
       =\max_{R\in\mathcal R_T(q)}\sum_{x=1}^{q}\min(1/q,R(x,\ldots,x)).
\]
These optima are attained by the compact normalized parameterization below. Define a fixed real constant
\[
 C_T=\max_{R\in\mathcal R_T(L)}\sum_{x=1}^{L}R(x,\ldots,x)^{1/m}.
\tag{1}
\]
Our first conclusion is that \(L\) labels suffice for the unrestricted maximum of this root sum and, whenever \(C_Tq^{1/m}+L\le q\),
\[
  C_Tq^{-(m-1)/m}-L/q
     \ \le\ S_T(q)\ \le\ C_Tq^{-(m-1)/m}.                            \tag{2}
\]
The upper bound holds for every \(q\). In particular \(q^{1-1/m}S_T(q)\to C_T\). The constant is a real algebraic number specified by a finite polynomial optimization with no \(q\)-dependent dimension. For fixed \(T,(K_e)\), a symbolic specification of the optimal overlap to within \(L/q\) uses only \(\operatorname{poly}(\log q)\) bit time. This is not an exact finite-\(q\) formula at arbitrary dimensions.

Choose a leaf \(*\) of largest capacity, and put \(B=(\prod_{j\ne *}k_j)^{1/m}\). For any edge \(e\) let \(J_e\) be the leaf set of its component *away* from \(*\) after deleting \(e\). It is a subset of the non-\(*\) leaves. Define this finite condition:
\[
 \begin{gathered}
 \text{There is a probability coupling }\nu\text{ on }\prod_{j\ne *}[k_j]
     \text{ with every marginal uniform, and}\\
 \big|\operatorname{pr}_{J_e}(\operatorname{supp}\nu)\big|\le K_e
                              \quad\text{for every edge }e .
 \end{gathered}                                                        \tag{3}
\]
The projection for the edge of \(*\) is the whole tuple. We prove \(C_T\le B\), with equality **if and only if (3) holds**. In particular, if (3) fails there is a strict deficit already in the leading constant in (2), not merely an integer rounding loss in \(q\).

For finite \(q\), the upper bound \(S_T(q)\le Bq^{-(m-1)/m}\) is an equality exactly when \(h=(q\prod_{j\ne *}k_j)^{1/m}\) is an integer with \(1\le h\le q\) and there is a coupling as in (3) representable by a uniform multiset of \(h\) tuples. The latter means its weights are integer multiples of \(1/h\), with repeated tuples allowed. In particular \(k_j\mid h\) for every \(j\ne *\).

## 2. Normalization and finite compression

The normalized contraction has a stochastic parameterization. Root the tree: at the root vertex sample the joint states of the outward edges from a probability vector; at every other internal vertex sample the joint outward states from a stochastic kernel given its incoming state; at each leaf \(j\) use an emission distribution \(\mu_{j,a}\) given its edge state \(a\). To obtain these kernels from any nonnegative tensors, contract all lower subtrees into nonnegative messages. For a fixed incoming state multiply the tensor entries by the child messages and normalize by their sum; at a zero sum use arbitrary parameters on the unreachable event. Normalize the root last. The outer tensors give the emissions by the same message operation. One may also root at an observed leaf: sample its edge state first, emit locally, and propagate conditional kernels away from it. All these forms describe the same laws by this normalization or by taking products of the resulting nonnegative factors. For two adjacent observed leaves, the same single edge state is used on both sides. The product-of-simplexes parameter space for each \(q\) is compact. Marginalization over the internal states fixes a joint latent law \(W(a_1,\ldots,a_m)\) on the leaf-edge states, and
\[
 R(x_1,\ldots,x_m)=\sum_{\boldsymbol a}W(\boldsymbol a)
                                \prod_j\mu_{j,a_j}(x_j).              \tag{4}
\]
Only certain \(W\) are permitted by the internal capacities and topology; we will not replace them by arbitrary cores unless the network is a star. In particular, conditioning on an edge state makes the two components on its sides independent, since the summand factors into separate functions on the two components when the edge state is fixed.

Fix any feasible \(W\), and concatenate the \(L\) probabilities at a label \(x\) into \(v(x)=(\mu_{j,a}(x))_{j,a}\). The sum of these vectors is \(\mathbf1\) in \(\mathbb R^L\). On a nonnegative vector \(v\) set
\[
 g_W(v)=\left(\sum_{\boldsymbol a}W(\boldsymbol a)
                                  \prod_j v_{j,a_j}\right)^{1/m}.
\]
This function is continuous and homogeneous of degree one. For each nonzero \(v(x)\), put \(u_x=v(x)/\|v(x)\|_1\), in the unit simplex. Consider the finite linear program in weights \(a_x\ge0\):
\[
 \max\sum_x a_x g_W(u_x)
          \quad\text{subject to }\sum_x a_xu_x=\mathbf1 .
\tag{5}
\]
The original column scales \(\|v(x)\|_1\) are feasible. The feasible set is compact because every \(\|u_x\|_1=1\) gives \(\sum_x a_x=L\). An extreme optimum uses at most \(L\) nonzero weights: if more, their \(u_x\)'s are linearly dependent and permit a sufficiently small two-sided perturbation inside the same feasible set. The new columns \(a_xu_x\) still give normalized emissions in every row, with the same feasible \(W\). Thus each finite label law can be replaced by one with at most \(L\) labels and at least as large a root sum. Padding with unused labels and compactness prove the claim in (1).

The general upper bound in (2) is the scalar inequality
\[
 \min(1/q,z)\le q^{-(m-1)/m}z^{1/m},
\tag{6}
\]
with equality only for \(z=0\) or \(z=1/q\). For the lower bound use an \(L\)-label maximizer with diagonal entries \(d_x\) in (1). Make \(n_x=\max(1,\lfloor(qd_x)^{1/m}\rfloor)\) distinct copies of label \(x\) and split its emission probabilities equally among its copies in every row of every leaf. This is a legal change of the leaf tensors; it does not change any internal state or capacity. When the floor is positive, each new diagonal entry is \(d_x/n_x^m\ge1/q\), so it contributes \(1/q\) to the overlap. When the floor is zero the single copy keeps the conditional normalization but no positive contribution is needed for the bound. At most \(C_Tq^{1/m}+L\) labels are used and the rest may have zero mass. Summing the floors gives the lower bound. Crucially the same replication is used at all leaves, rather than constructing different approximations on different cuts.

For computation at fixed architecture, use the stochastic parameters above with \(L\) observed labels. The constraints are polynomial with rational coefficients, including \(d_x\) given by a finite nonnegative tensor contraction and \(t_x^m=d_x,\ t_x\ge0\) for the real roots. Maximizing \(\sum t_x\) on this compact set yields a semialgebraic maximum and an algebraic \(C_T\); real algebraic quantifier elimination determines it. The architecture and \(C_T\) description can be fixed in advance. Integer arithmetic on \(q\) and one radical then give the interval in (2) in polynomial bit time in \(\log q\). The cost of computing \(C_T\) when architecture sizes grow is not claimed polynomial. The maximizing finite parameter set also has a real algebraic witness. For a given \(q\), the copy counts can be found by exact integer-versus-algebraic comparison and binary search; store each family of identical copies as one index interval rather than listing all labels. This supplies the corresponding near-optimal network in compressed form, with a polynomial-bit-time query for any of its emission entries. The visible joint array itself is not enumerated.

## 3. Upper envelope and all its equality cases

Fix a representation of \(R\) as in (4). Write \(f_*(x)=\Pr_R[X_*=x]\). For a non-root leaf use \(M_j(x)=\max_{a\text{ used}}\mu_{j,a}(x)\), where used means that its latent marginal has positive mass. Then
\[
 d_x=R(x,\ldots,x)\le f_*(x)\prod_{j\ne *}M_j(x),\qquad
 \sum_xM_j(x)\le k_j .
\tag{7}
\]
Take \(m\)-th roots and sum, applying Hölder to the \(m\) sequences \(f_*^{1/m},M_j^{1/m}\). Since \(\sum f_*=1\), this gives \(\sum d_x^{1/m}\le B\). In fact any root leaf gives this bound with its capacity omitted; a largest \(k_*\) yields the smallest bound.

Suppose equality holds. Every inequality in (7) and Hölder must be tight. First, all \(k_j\) states at every \(j\ne *\) are used, and their emission supports are disjoint: \(\max\) over nonnegative numbers equals their sum pointwise only when at most one is positive. Let \(\sigma_j(x)\) be the unique emitting state for \(x\) at \(j\ne *\) on the common positive support. Equality of normalized Hölder factors gives one probability \(\pi\) such that
\[
 f_*(x)=\pi(x),\quad M_j(x)=k_j\pi(x),\quad
 d_x=\Big(\prod_{j\ne *}k_j\Big)\pi(x)^m .                            \tag{8}
\]
The disjoint normalized emissions imply \(\Pr_{x\sim\pi}[\sigma_j(x)=a]=1/k_j\) for all \(j\ne *,a\).

For a used state \(b\) at the root leaf, consider any label \(x\) having \(\mu_{*,b}(x)>0\). If any positive joint latent state with first coordinate \(b\) chose a non-root state different from \(\sigma_j(x)\), that summand would make the pointwise inequality in (7) strict, because all \(M_j(x)>0\). Thus the entire non-root latent tuple is a deterministic function \(F(b)=(\sigma_j(x))_{j\ne *}\) of \(b\); any two labels emitted at \(b\) have the same tuple. Its law is the pushforward \(\nu\) of \(\pi\) under \((\sigma_j)_j\), and its marginals are uniform.

For any edge \(e\), the projection \(F(b)|_{J_e}\) is on the far side whereas the root state \(b\) is on the near side (if \(e\) is the edge of \(*\), simply use its own capacity). Given the edge state these variables are independent by the tree factorization. One edge state with positive probability cannot be used by two root states having different projected tuples: independent conditional distributions would create a cross-pair that contradicts deterministic dependence. The number of distinct projected tuples is therefore at most \(K_e\). This proves necessity of (3), not just separate upper bounds on each leaf capacity.

Conversely suppose (3) holds. Use one root state per positive whole tuple in \(\nu\), sampled with the corresponding weight. For every edge toward the other leaves, send precisely the projected tuple for the leaves beyond it. This fits (3); each vertex restricts its incoming tuple to the relevant child tuples and needs no additional hidden states. For the edge from the root, send the whole tuple. Let each tuple be a visible label \(x\) and \(\pi(x)=\nu(x)\). The root emits its tuple label; every other leaf at state \(a\) emits label \(x\) with probability \(k_j\pi(x)\) if \(x_j=a\), and zero otherwise. These are normalized since the \(j\)-th marginal of \(\nu\) is uniform. Equation (8) follows, attaining \(B\). Multiple desired labels per tuple are also allowed: choose any \(\pi\) by splitting the tuple weights and let the root emit with the conditional probabilities on its label class. This proves sufficiency and describes a practical mathematical realization of all required equality profiles. Compactness after the \(L\)-label reduction makes \(C_T<B\) strict if (3) fails.

Finally, suppose equality holds in the finite-\(q\) upper bound involving \(B\). Equality must hold both in (6) and the root bound, so every positive \(d_x=1/q\). By (8) \(\pi\) is uniform on exactly \(h\) labels, and its tuple law is a uniform multiset with the properties stated in Section 1. Conversely such a multiset gives that \(\pi\) and (8), hence diagonal entries \(1/q\) on the desired \(h\) labels. This also checks the possible small-\(q\) regime: if \(h>q\) then equality is impossible even if (3) holds.

## 4. Concrete consequences of the coupled-edge condition

**Three-leaf star.** Let the capacities be \(a\le b\le c\). Then \(C_T=(ab)^{1/3}\) if and only if \(c\ge a+b-\gcd(a,b)\). To see this, regard a coupling of uniform distributions of sizes \(a,b\) as a nonnegative \(a\)-by-\(b\) matrix. In any connected component of the bipartite support graph the numbers \(r,s\) of row/column vertices satisfy \(r/a=s/b\) by mass balance. If \(g=\gcd(a,b)\), each component uses at least \(a/g\) rows and \(b/g\) columns, so there are at most \(g\) components. Each connected component needs at least its vertex count minus one edges, so there are at least \(a+b-g\) positive cells. Conversely split \([0,1]\) into \(a\) equal intervals and independently into \(b\) equal intervals; the overlap lengths form the coupling with exactly \(a+b-g\) cells, by counting distinct interior endpoints of the two grids. If \(a,b\mid h\), use the same construction on \(h\) equal discrete labels; it realizes the minimal support by integer counts. Thus for finite \(q\) the star attains \((ab)^{1/3}q^{-2/3}\) exactly when \(h=(qab)^{1/3}\) is integral, \(h\le q\), \(a,b\mid h\), and \(c\ge a+b-g\). These conditions can be checked without enumerating \(q\) or \(h\). For \((a,b,c)=(2,3,4)\) and \(q=36\) this gives \(S_T(36)=1/6\), with six complete labels. For \((2,3,3)\) even the leading constant is strictly below \(6^{1/3}\).

**A genuine internal bottleneck.** Give four leaves capacities \(4,1,2,3\); put leaves \(4,1\) on one end of an internal edge, leaves \(2,3\) on the other (numbers denote capacities here). Root at the leaf of capacity four. The other-side tuple needs at least \(2+3-1=4\) support values from its uniform margins alone. Internal capacity three forbids that: \(C_T<6^{1/4}\). The star with the same four leaf capacities attains \(6^{1/4}\), as does this two-node tree if the internal capacity is at least four. Thus even this fixed-width leading constant is not determined solely by the external widths.

**Uniform capacity on the whole tree.** If every edge has capacity \(K\), use the uniform coupling in which all non-root states coincide. Then \(C_T=K^{1-1/m}\) and the finite upper bound is attained exactly for \(q=K a^m\), \(a\) a positive integer. Indeed the necessary \(K\mid h\), \(h^m=qK^{m-1}\), is equivalent to this relation; the common-state grouping attains it whenever it holds. Away from these points, (2) is sharp at leading order, not a claim that the exact common-mixture optimum remains the full-tree optimum.

## 5. Forward-law use and source boundary

If each visible label has disjoint local fibers, and the given target emits independent known private values on the fibers conditional on the label, the same optimal overlap applies. Sending each side through its local label readout gives the lower bound for TV by data processing; sending an optimal diagonal approximation through the given product of private emission kernels gives the upper bound and preserves every state capacity. For example, if local finite-group sum maps have a common image subgroup and a joint forward law is uniform on arrays with the same local sum on all sides, then the local coset fibers have constant cardinality, are independent given the sum, and give precisely this setup. A general subgroup constraint \(\sum_j x_j=0\) need not give a common label visible on every side; this theorem does not apply to it without verifying the fiber hypothesis.

- The conventional probabilistic Tucker model for a star is described in [Johndrow–Bhattacharya–Dunson, §2.2.2](https://arxiv.org/abs/1404.0396). For related nonnegative probabilistic tensor-network factorizations see [Glasser–Sweke–Pancotti–Eisert–Cirac](https://arxiv.org/abs/1907.03741). The factorization itself is not the new statement.
- The earlier [single-common-mixture result](https://github.com/mxym/math/blob/b0525e7fa735297b7e18be09c8ec1ed673b6faa1/research/euclidean-tensor-geometry/theoretical-cryptography/common-label-interface-tv.md) gives an exact finite partition formula, but fixes one common latent state for all sides. Here arbitrary correlated latent cores allowed by the whole tree are optimized, with unequal capacities, a fixed-size leading-constant problem, and a simultaneous edge obstruction. We do not claim their exact finite optima coincide.
- Exact finite checks in the companion standard-library script cover transportation support, constructive examples on two tree shapes, edge-projection obstructions and the replication rounding arithmetic. They are not used as a substitute for compactness or the equality proof.

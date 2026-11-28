# Switching and the first dependence term of modular lattice Gaussians

**Scope.** Compare two entirely specified families of lattice Gaussians and their forward coordinate residues. The parameter is a common formal real perturbation parameter, not missing input. The result concerns exact equality of families and leading coefficients; it does not recover any unknown parameter from samples, and has no claim about an encryption scheme.

For \(d\ge1\) fix diagonal precision coefficients \(\alpha_i>0\), integer moduli \(q_i\ge2\), and two given real symmetric off-diagonal arrays \(B=(b_{ij})\), \(C=(c_{ij})\), with zero diagonal. Let \(\mu_B(t)\) be the law of the coordinate residues of \(Z\in\mathbb Z^d\) where
\[
 \Pr_B(Z=z)\ \propto\
  \exp\left(-\sum_i\alpha_i z_i^2-t\sum_{i<j} b_{ij}z_i z_j\right),
 \qquad r_i=z_i\bmod q_i.
\]
This is defined in an open neighborhood of \(t=0\). The two families have the same diagonal law there. Call a coordinate an *anchor* when \(q_i\ge3\); at a coordinate with \(q_i=2\) sign negation is not seen by the residue.

**Theorem.** The following are equivalent:

* \(\mu_B(t)=\mu_C(t)\) on an open neighborhood of \(0\).
* There exist \(s_i\in\{-1,1\}\), with \(s_i=1\) at every anchor, such that \(c_{ij}=s_i s_j b_{ij}\) for every pair.

In the equivalent case the laws agree at every real \(t\) where the defining precision is positive definite. Otherwise, the first nonzero Taylor order \(j\) of their difference is as follows:

1. If some anchor–anchor coefficient differs, \(j=1\).
2. If all anchor–anchor coefficients agree but some absolute edge magnitude differs, \(j=2\).
3. If the absolute magnitudes agree, use the common support graph and assign to its edge \(ij\) the relative sign \(\sigma_{ij}=c_{ij}/b_{ij}\in\{-1,1\}\). The order \(j\) is the minimum length of a simple cycle with relative sign product \(-1\), or of a simple path between distinct anchors with relative sign product \(-1\). The minimum over an empty set is infinity (the equivalent case). This same minimum rule includes order one when magnitudes agree but an anchor–anchor sign differs.

In the nonequivalent cases the total variation is \(K|t|^j+O(|t|^{j+1})\) for a positive constant \(K\) depending on the two specified inputs. For rational arrays, equivalence and the first order have deterministic polynomial bit complexity without evaluating any theta values. Neither the size of the neighborhood of valid leading behavior nor its TV constant is asserted uniform.

A related consequence is that a given coordinate partition splits \(\mu_B(t)\) independently for all sufficiently small \(t\) if and only if no nonzero edge of \(B\) crosses blocks. If some edge crosses, the leading failure of factorization starts at order one when an anchor–anchor edge crosses, and otherwise at order two. The continuous covariance analogy alone does not account for this difference between ordinary residues and sign-blind residues.

## 1. Conditional moments that expose edge shape

Let \(P_0\) be the product law on residues at \(t=0\). All its points have positive mass. Under the corresponding independent integer Gaussians write
\[
  m_i(r_i)=\mathbb E_0[Z_i\mid r_i],\qquad
  f_i(r_i)=\mathbb E_0[Z_i^2\mid r_i],\qquad
  g_i=f_i-\mathbb E_0 f_i.
\]
The function \(m_i\) is odd under \(r_i\mapsto-r_i\), zero at parity coordinates, and not identically zero at an anchor. The function \(g_i\) is even and not identically zero for every \(q_i\ge2\).

Here is an analytic proof of the two nonvanishing statements. The one-dimensional characteristic function at phase \(\xi\) for width parameter \(\alpha>0\) is, by the Jacobi triple product,
\[
 \varphi_\alpha(\xi)=
  \prod_{n\ge1}\left(1-\frac{2u_n}{(1+u_n)^2}
                              (1-\cos(2\pi\xi))\right),
       \qquad u_n=e^{-(2n-1)\alpha}.
\]
Every factor is strictly positive. On \(0<\xi<1/2\) the derivative in \(\xi\) is strictly negative; this follows by differentiating logarithms termwise (locally uniformly), as every term has that sign. At \(\xi=1/q_i\) for \(q_i\ge3\) the derivative is, up to \(2\pi i\), the Fourier value of the residue mass weighted by \(m_i\). It cannot be nonzero if \(m_i\) is identically zero. At any nontrivial \(\xi\), the derivative in \(\alpha\) is strictly positive: the map \(u\mapsto 2u/(1+u)^2\) is strictly increasing on \(0<u<1\), while every \(u_n\) decreases with \(\alpha\). But this derivative is minus the Fourier value of the residue mass weighted by \(g_i\), proving the other nonvanishing statement. These arguments also work at \(\xi=1/2\) for the derivative in \(\alpha\). In particular \(1\), \(m_i\) (when present), and \(g_i\) are pairwise orthogonal in \(L^2(P_{0,i})\), with the latter two having strictly positive squared norms.

## 2. Expansion and the first two orders

Put \(V_B(Z)=\sum_{i<j} b_{ij}Z_iZ_j\) and
\[
  A_B(t,r)=\mathbb E_0[e^{-t V_B(Z)}\mid r],\qquad
  L_B(t,r)=\frac{\mu_B(t,r)}{P_0(r)}
           =\frac{A_B(t,r)}{\mathbb E_0 A_B(t,r)}.
 \tag{1}
\]
These functions are analytic near zero, including in complex \(t\): shrink the disc so \(e^{-tV_B}\) against the diagonal Gaussian is dominated in absolute value by a fixed summable Gaussian, with analogous control for derivatives. The denominators in (1) have constant term 1. If \(A_B-A_C=t^j D(r)+O(t^{j+1})\), with previous coefficients equal, then
\[
 L_B-L_C=t^j(D-\mathbb E_0D)+O(t^{j+1}).
 \tag{2}
\]
Thus any nonzero centered tensor test against \(D\) proves a nonzero order in the normalized law. The remainder is uniform over the fixed finite residue space.

The linear term of \(A_B\) is \(-\sum_{i<j}b_{ij}m_i m_j\). The only surviving terms join anchors, and orthogonal tensor tests \(m_i m_j\) separate all such pairs. If these coefficients agree, every first-order coefficient of both \(A\)'s agrees.

In the quadratic term, average over independent residue sign changes in each coordinate. Products of two distinct edges have at least two odd-degree vertices and are eliminated, either because a sign-symmetric parity block has zero odd moments, or because even projection kills odd functions at anchors. This leaves
\[
 \frac12\sum_{i<j} b_{ij}^2 f_i f_j.
\]
The tests \(g_i g_j\) separate these unordered pairs and are insensitive to the mean subtraction in (2). This proves the claimed order-two criterion when the first-order coefficients agree.

## 3. Why the first sign discrepancy cannot cancel

Suppose the edge magnitudes match. A sign switch by \(s_i\) with \(s_i=1\) at anchors is invisible on the residues: change integer variables by \(z_i\mapsto s_i z_i\). Its existence is equivalent to all cycle signs and all anchor-to-anchor path signs being \(+1\). Necessity follows by cancellation of internal vertex signs. For sufficiency choose a root in each component (an anchor if it has one) and assign each vertex the sign product along a root path. Cycle agreement makes the choice independent of path and gives the desired edge relations, and anchor-path agreement makes each anchor's sign \(+1\).

Now let \(\ell\) be the smallest length of a disagreeing feature in the graph. The \(k\)-th Taylor coefficient of \(A_B\) is a sum over edge multisets of size \(k\): each edge supplies a factor \(b_{ij}\) per occurrence, the scalar multiplier is \((-1)^k\) divided by the product of multiplicity factorials, and the residue test function is the product across vertices of the corresponding conditional moments of their incidence degrees. At parity vertices odd degrees give zero. Hence in a contributing term all odd-degree vertices are anchors. Discard the edges with even multiplicity and keep the others each once. The resulting subgraph still has odd degrees only at anchors and has the same relative sign as the edge multiset. Its edges can be partitioned into simple cycles and simple paths between anchors: pair the odd-degree vertices by trails (or add a temporary vertex joined to all odd-degree vertices and use Euler tours), and split repeated vertices into cycles. In particular any term with negative relative sign contains a disagreeing simple feature of length at most \(k\).

For \(k<\ell\) the coefficients of \(A_B,A_C\) therefore agree. For \(k=\ell\) only simple disagreeing features of length exactly \(\ell\) can contribute to their difference: such a feature already uses the entire multiset. The term of a cycle is
\[
 (-1)^\ell\left(\prod_{ij\in\mathrm{cycle}}b_{ij}\right)
       \prod_{i\in \mathrm{cycle}} f_i,
\]
and the term of a path is the same edge product with \(m_i\) at its two ends and \(f_i\) at every interior vertex. The coefficients in the difference have nonzero prefactor, since changing the relative product sign changes the sign of the entire nonzero edge product.

If there is a disagreeing cycle of length \(\ell\), take one. It is chordless in the whole support graph: any chord splits it into two shorter cycles, whose relative signs multiply to its negative sign. No other simple cycle on its vertex set can therefore differ from it. Use the tensor test with \(g_i\) on its vertex set and 1 elsewhere. All other cycles of length \(\ell\) miss a required vertex unless they coincide; all paths have two odd endpoints and are killed by the even tests. The remaining term has nonzero inner product \(\prod_i \mathbb E_0[g_i f_i]=\prod_i\|g_i\|_2^2\) times the nonzero edge prefactor.

Otherwise choose a disagreeing anchor-to-anchor path of length \(\ell\). There is no interior anchor, since splitting there would give a shorter disagreeing path. A chord other than a direct edge between its two endpoints would give a cycle of length at most \(\ell\), with positive relative sign because there is no disagreeing cycle of that length or shorter. So replacing the chorded segment would give a shorter disagreeing path, impossible. The possible direct endpoint chord cannot be used in a different Hamiltonian path on the same vertices with the same endpoints when \(\ell>1\). Thus this path is uniquely specified by its vertex set and endpoints among paths of length \(\ell\). Test it with \(m_i\) at the endpoints and \(g_i\) at its interior vertices. Other terms vanish by support or residue parity, and its term is nonzero by Section 1.

Both cases prove the first nonvanishing coefficient after the mean normalization (2). On the finite residue space, absolute values of its signed coefficient in each coordinate sum to a strictly positive constant, giving the stated TV asymptotic.

## 4. Exact checking and partitioning

For rational arrays compare the anchor–anchor coefficients and the edge magnitudes exactly. The sign check uses the two-sheet unsigned lift of the support graph: an edge of sign \(\sigma\) connects \((i,\epsilon)\) to \((j,\epsilon\sigma)\). The shortest disagreeing feature is the minimum of distances \((v,+)\) to \((v,-)\) over vertices \(v\), and \((a,+)\) to \((b,-)\) over distinct anchors \(a,b\). Indeed the paths in the lifted graph record negative walks; removing repeated vertices decomposes each walk into simple cycles and, when its endpoints are distinct, a simple path. At least one piece is negative. Conversely every target simple feature appears as such a walk. Breadth-first search determines all the needed distances in polynomial time. This involves only the two supplied arrays and the known residue symmetries. It is not a method for estimating their entries from empirical data.

For the partition assertion, use \(\mu_B(t)/P_0\). Its block marginals have density obtained by averaging over other coordinates under \(P_0\). A cross anchor–anchor test \(m_i m_j\) sees a nonzero difference at order one between the full law and product of blocks. Otherwise the first-order full density consists only of within-block terms. For a nonzero cross edge \(ij\), the centered even tensor \(g_i g_j\) sees a nonzero \(b_{ij}^2/2\) term at order two in the full law, with the squared norms as in Section 2. In the product of marginals this test could only see a product of two first-order marginal terms, which vanishes by orthogonality to their odd functions. Constants and single-block terms are also killed. There is therefore a genuine difference already at second order. If there is no edge across blocks then the original integer law, and consequently its residues, factor exactly. In the special case when all coordinates are modulo two, the complete second-order density defect is
\[
 \frac{t^2}{2}\sum_{\substack{i<j\\\text{different blocks}}}
        b_{ij}^2 g_i(r_i)g_j(r_j) + O(t^3)
\]
in the original product-density coordinates. These statements concern specified local families; the restriction is necessary. For three equal residue moduli \(q\), take the integer unitriangular maps
\[
 U=I+qE_{12}+qE_{13},\qquad V=I+qE_{12}+qE_{23},
\]
where \(E_{ij}\) is the matrix unit. The two positive definite precisions \(U^\top U,V^\top V\) have the same diagonal \((1,1+q^2,1+q^2)\), but the magnitude at position \(1,3\) is \(q\) in the first and zero in the second. They are not sign-switch equivalent. Nevertheless each wrapped law at these full precisions is exactly the same as the wrapped product law with identity precision: the respective unimodular substitutions act as the identity on the labeled residues. Making each precision part of a path with the common diagonal shows that such families can differ near \(0\) yet coincide exactly at \(t=1\). The same proof works for a common symmetric product base with exponential-square tails and full residue support whenever the conditional first and second moment nonvanishing conditions of Section 1 hold. The theta calculation verifies exactly those hypotheses for the Gaussian base; the graph argument uses no further property of it.

## Prior context

* [Harary, *On the notion of balance of a signed graph*](https://doi.org/10.1307/mmj/1028989917) supplies the classical switching/cycle criterion. The anchor condition here just fixes some allowed vertex signs. The new comparison uses residue moment tests to detect the first order of a failed condition.
* [Duminil-Copin, *Random currents expansion of the Ising model*](https://arxiv.org/abs/1607.06933) gives the classical power expansion by edge multiplicities and odd-degree sources. Here the coefficient is a product of different conditional moments under a specified integer Gaussian. The nonvanishing tensor tests and the shortest-cycle/path cancellation argument use that structure.
* [Agostini–Améndola, *Discrete Gaussian distributions via theta functions*](https://arxiv.org/abs/1801.02373) provides the general discrete Gaussian/theta family context. Its Proposition 3.9 characterizes block independence of the unreduced integer vectors, not of coordinate residues or of the first perturbative order. The Jacobi product used for the one-dimensional moment tests is classical. The existing [forward block factorization note](gaussian-log-harmonic-factorization.md) assumes independent scalar Gaussians and arbitrary supplied output maps; the present theorem instead uses correlated precisions and exact first discrepancy for simple coordinate residues.

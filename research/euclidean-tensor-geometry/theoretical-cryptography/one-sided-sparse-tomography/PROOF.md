# One-sided sparse tomography: arbitrary competitors and linear reconstruction

A finite linear projection menu can determine a small atomic probability
law even among completely unrestricted probability laws. On that
one-sided domain, exact uniqueness already implies a linear Wasserstein
inverse, uniformly over all exponents. This yields an unconstrained
finite linear program for reconstruction from finitely supported noisy
marginals. Generic scalar menus of nearly logarithmic length satisfy
the required one-sided uniqueness for all small atomic targets at once.

## 1. Statements

Fix \(d\ge1\), an integer \(k\ge1\), and a nonempty finite menu
\(\mathcal P=(P_1,\ldots,P_m)\) of linear maps
\(P_j:\mathbb R^d\to\mathbb R^{d_j}\). Equip the source and each target
with fixed norms. Let \(\mathcal A_k\) denote the probabilities with at
most \(k\) atoms, with arbitrary real sites and positive masses. For
\(1\le p<\infty\), put
\[
 \Delta_p(\mu,\nu)=\left(\sum_{j=1}^m
 W_p((P_j)_\#\mu,(P_j)_\#\nu)^p\right)^{1/p};
\]
use the maximum for \(p=\infty\). If \(\eta=(\eta_1,\ldots,\eta_m)\) is a
list of target laws, \(\Delta_p(\mu,\eta)\) means the same expression
with \(\eta_j\) in the second slot. In statements involving
\(W_\infty\), a bound can equivalently be read only when its right hand
side is finite.

**One-sided comparison.** Let \(M=1+m(k-1)\). The following are
equivalent:

1. For \(\mu\in\mathcal A_k\) and an arbitrary probability law \(\nu\),
   equality of all \(m\) projections implies \(\nu=\mu\).
2. The same implication holds when \(\nu\) ranges over \(\mathcal A_M\).
3. There is one constant \(C=C(\mathcal P,k)\) such that
   \(W_p(\mu,\nu)\le C\Delta_p(\mu,\nu)\) for \(\mu\in\mathcal A_k\)
   and arbitrary \(\nu\), for every \(1\le p\le\infty\) with finite
   right hand side.

The forward inequality \(\Delta_p\le(\sum_j\|P_j\|) W_p\) is immediate.
There is no atom, weight, support or separation restriction on the
competitor. The constant may depend on the fixed menu and atom budget;
no dimension-uniform numerical condition number is asserted.

**Generic scalar views.** In every \(d\ge2\), one-sided uniqueness on
\(\mathcal A_k\) holds outside a finite union of proper algebraic sets of scalar
menus with
\[
 T=\left\lceil4\ln(2k)\,\ln(4\log_2(2k))\right\rceil,\qquad m\ge2dT.
 \tag{1}
\]
This is \(O(d\log(2k)\log\log(4k))\), with an absolute implied constant.
Rational menus with entry bit lengths polynomial in \(d,k,m\) also
exist. We prove this by adapting the colored spanning-tree argument
of Hair--Sahai and Lester--Sørensen from matchings to fiber partitions.

**Rational reconstruction.** Assume the fixed rational menu satisfies
one-sided uniqueness. Fix \(d\) and fix a positive integer \(p\); use
\(\ell^1\) norms for the LP. Given explicitly listed rational probability
laws \(\eta_j\), one can find a rational discrete law \(v\) in
deterministic polynomial bit time such that, simultaneously for every
\(\mu\in\mathcal A_k\),
\[
                   W_p(v,\mu)\le C'\Delta_p(\mu,\eta).       \tag{2}
\]
The decoder need not know a value of the noise and need not impose
any atom budget in its LP. If the observations are exact, it recovers
the generating law. In the noisy case the output is not claimed itself
to have at most \(k\) atoms or to have exactly every supplied marginal.
The LP is also uniform in the rational menu's encoding, assuming
one-sided uniqueness; it does not certify that assumption.

## 2. An unequal-cap input and the finite compression

We use the fixed finite-view comparison theorem [C] with possibly
different atom caps \(a,b\): if equality of the menu forces equality
between \(\mathcal A_a\) and \(\mathcal A_b\), there is a common
comparison constant for that pair of classes for all
\(1\le p\le\infty\). This version follows from the same proof without
requiring injectivity within the larger class. In the weight charts
use an \(a\)-by-\(b\) transportation matrix and the product of the two
marginal simplices; in the geometry charts use sign cells in the
\(d(a+b)\) location coordinates. The sole use of injectivity in
[C, §3] is at one averaged location vertex with these same two caps:
equality of its projected laws yields a full zero-cost coupling,
reused on its zero-cost cell vertices. No step uses a comparison
between two laws both in the larger class. Zero padding, simultaneous
scaling, and the \(p\to\infty\) argument are unchanged.

Suppose condition 2 holds. The stacked linear map
\(A:x\mapsto (P_1x,\ldots,P_mx)\) is injective, since condition 2
applied to two Dirac masses rules out a nonzero common kernel.
Fix a linear left inverse \(J\) of \(A\). Equip the product of the
target spaces with the maximum norm for its operator norm \(K=\|J\|\),
and put \(B=\sum_j\|P_j\|\). This yields a location identity and
an error estimate, for every \(y\) and tuple \(u\):
\[
 x=J u,\qquad
 \|y-x\|\le K\max_j\|P_jy-u_j\|.                            \tag{3}
\]

Fix \(\mu\in\mathcal A_k\), and let \(S_j\) be its projected support in
view \(j\), of size \(n_j\le k\). Let \(\nu\) be arbitrary. For each
\(j\) choose an optimal coupling of \((P_j)_\#\nu\) with
\((P_j)_\#\mu\), and write its conditional masses over the finite
second support as \(s_j(v,u_j)\). Such versions can be obtained by
taking the Radon--Nikodym densities of the first-coordinate measures
with each second-coordinate label fixed. Sample \(y\sim\nu\) and,
conditional on \(y\), sample all \(u_j\in S_j\) with product masses
\(\prod_j s_j(P_j y,u_j)\). Integrating its \((P_j y,u_j)\) marginal
recovers the \(j\)-th optimal coupling. Optimal couplings exist for
finite costs for each exponent used here; for the maximum cost this
also follows from compactness of the coupling set and closedness of
the distance sublevel sets.

Set \(e_j(y,u)=\|P_jy-u_j\|\), and let \(E_p(y,u)\) be their
\(\ell^p\) norm, including their maximum at infinity. Its \(L^p\)
norm is exactly \(\Delta_p(\mu,\nu)\) (essential supremum at infinity).
Let \(w\) be the unconditional finite probability vector of the tuple
\(u\). The law \(\widehat\nu=J_\#w\) is a snapped competitor. By (3)
the joint law on \(y,J u\) shows
\[
 W_p(\nu,\widehat\nu)\le K\Delta_p(\mu,\nu).
\]
For each \(u\) put \(D_p(u)=\|(\|P_jJu-u_j\|)_j\|_{\ell^p}\). The
triangle inequality and (3) give
\[
             D_p(u)\le (1+BK)E_p(y,u).                      \tag{4}
\]
All constants in (3)--(4) are independent of the exponent.

The coordinate marginals of \(w\) are precisely \((P_j)_\#\mu\).
The probability vectors on the finite product \(\prod_j S_j\)
with those coordinate marginals form a compact polytope. The equality
matrix has rank at most \(1+\sum_j(n_j-1)\), since one normalization
and all but one row per coordinate suffice. Any extreme vector has
support of at most that size: otherwise a linear dependence of its
positive columns gives a nonzero supported kernel direction, which
can be added and subtracted in small amounts. Decompose \(w\) as a
convex combination of extreme vectors \(w_r\) of this polytope;
use only positive coefficients \(\lambda_r\). Let
\(\nu_r=J_\#w_r\); each has at most \(1+\sum_j(n_j-1)\le M\) atoms.
Merging tuples with coincident sites cannot increase that number.

For each \(r,j\), the pushforward of \(w_r\) under
\(u\mapsto(P_jJu,u_j)\) is a valid coupling between the \(j\)-th
projection of \(\nu_r\) and the \(j\)-th projection of \(\mu\).
It need not be optimal. For \(p<\infty\),
\[
\begin{split}
 \sum_r\lambda_r\Delta_p(\mu,\nu_r)^p
 &\le \sum_r\lambda_r\sum_u w_r(u) D_p(u)^p\\
 &= \sum_u w(u)D_p(u)^p
 \le (1+BK)^p\Delta_p(\mu,\nu)^p .                          \tag{5}
\end{split}
\]
For \(p=\infty\) every contributing tuple of each \(w_r\) occurs in
\(w\), and (4) gives the same estimate with weighted \(p\)-sums
replaced by maxima. Apply the unequal-cap comparison to each
\((\mu,\nu_r)\), and average their full couplings, keeping the first
marginal \(\mu\) fixed. This bounds
\(W_p(\mu,\widehat\nu)\le C_0(1+BK)\Delta_p(\mu,\nu)\).
Adding the snap cost proves condition 3.

For infinite right hand sides inequality 3 is vacuous. A finite right
hand side for \(p<\infty\) implies that every pushforward of \(\nu\)
has finite \(p\)-moment, because each pushforward of \(\mu\) is finite.
Since \(A\) is injective, \(\nu\) then has finite \(p\)-moment as well.
For \(p=\infty\) the same argument using bounded supports gives
essentially bounded \(\nu\). In particular 3 implies 1 even if no
moment assumption was made on an exact competitor. The implication
1 to 2 is immediate. The expensively large tuple polytope in
(5) is a proof device only, not the reconstruction algorithm.

## 3. A partition version of colored pinning

Fix distinct test sites indexed by a set \(V\) with
\(2\le b=|V|\le2k\). For each of \(m\) colors let there be a partition
of \(V\). Assume that for every color \(i\),
\[
                  r_i(V):=|V|-\#\{\text{blocks of color }i\}
                    \ \ge b/2.                             \tag{6}
\]
For \(U\subseteq V\) let \(r_i(U)\) be the same quantity for the
partition restricted to \(U\). We show that under (1) some
\(W\subseteq V\), \(|W|\ge2\), admits \(d\) spanning trees in its
colored equality edges with pairwise disjoint color sets. An edge of
color \(i\) is a pair in one block of that color, and a tree may reuse
its own color.

Let \(f(U)=\sum_i r_i(U)\). Choose \(W\) maximizing
\(f(U)/(|U|\ln|U|)\) over \(|U|\ge2\), and call the maximum \(\rho\).
By (6), \(\rho\ge m/(2\ln b)\). If \(W=A_1\sqcup A_2\) with
\(|A_1|=a\le w/2\), \(w=|W|\), then in color \(i\) the difference
\(r_i(W)-r_i(A_1)-r_i(A_2)\) is exactly the number of its blocks
meeting both sides. There are at most \(a\) such blocks per color.
Thus the number of crossing colors is at least
\[
 \rho\left(\ln(w/a)+\frac{w-a}{a}\ln\frac{w}{w-a}\right)
              \ge \rho\ln(2w/a).                          \tag{7}
\]
Maximality supplies the displayed lower bound using
\(f(A_j)\le \rho |A_j|\ln |A_j|\), also true for singletons.
For the last inequality put \(t=a/w\le1/2\); the function
\(((1-t)/t)\ln(1/(1-t))\) decreases to \(\ln 2\) on that interval,
as follows by differentiation and \(-\ln(1-t)\ge t\).

Expose a uniformly random block of \(T\) different colors in order,
and let \(X_s\) count the connected components of \(W\) after its first
\(s\) colors. Given \(X_s=x\ge2\) and the actual history, call a component
small if its size is at most \(w/2\). None of the exposed colors crosses
one of these components. By (7) the conditional expected number
\(Y\) of small components crossed by the next color is at least
\[
 \frac{\rho}{m-s}\sum_{C\text{ small}}\ln(2w/|C|)
                  \ \ge\ \frac{\rho}{m}x\ln x.              \tag{8}
\]
If every component is small, the sum is at least \(x\ln(2x)\) by
Jensen. If one is larger, the other sizes have sum at most \(w/2\);
their contribution is at least
\((x-1)\ln(4(x-1))\ge x\ln x\) for \(x\ge2\), with equality
at \(x=2\) and positive derivative of the difference thereafter.

When the next color has been added, at least \(Y\) of the old
components are nonisolated in the contraction graph on old
components. This decreases the count by at least \(Y/2\). Using
\(\ln(x/(x-z))\ge z/x\), (8) gives a contraction of the conditional
mean of \(\ln X_s\) by a factor at most
\(1-\rho/(2m)\le1-1/(4\ln(2k))\). The same holds trivially when \(x=1\).
Consequently a uniform block of \(T\) colors fails to connect \(W\)
with probability at most
\[
 \log_2(2k)\exp(-T/(4\ln(2k)))\le1/4 .
\]
Take \(2d\) disjoint blocks of that size from a random color ordering.
The expected number failing is at most \(d/2\), so some ordering has
at least \(d\) connecting blocks. They give the required trees. This
is the established matching pinning proof with crossing blocks,
rather than crossing matching edges, as the cut budget. Disconnected
color classes and large fibers require no pairing or integer
multiplicities.

## 4. All arbitrary competitors for generic menus

For any abstract system of \(d\) spanning trees as in §3 on at most
\(2k\) vertices, form the square linear system in their positions
relative to one fixed vertex. For an edge \(\{a,b\}\) of color \(i\)
its row is \(P_i(x_a-x_b)=0\), with scalar views. The determinant
is not the zero polynomial in the direction entries: assign \(P_i\)
to the \(r\)-th coordinate functional if color \(i\) is used by
tree \(r\), an assignment consistent by color disjointness. Every
coordinate is then constant along its spanning tree and hence zero
after translation. The finitely many such determinants, together
with the determinant of the first \(d\) directions, define a nonzero
product polynomial. Outside its zero set the stack is injective and
distinct sites on at most \(2k\) labels cannot fulfill partitions
as in (6).

Now fix \(\mu\in\mathcal A_k\) with support \(U_0\), and let \(\nu\)
be any positive probability law with the same projected marginals.
For each view it is supported on the preimage of \(P_i(U_0)\).
The intersection of these closed preimages is finite because the
stack is injective; there is at most one point for each tuple of
projected values. Thus \(\nu\) is actually supported on this finite
set, with no prior cap needed. If the support of \(\nu\) outside
\(U_0\) has size at least \(k\), choose \(k\) of those points, and
take their union with \(U_0\). This has size \(b=k+|U_0|\le2k\);
each of its scalar images uses at most \(|U_0|\) values, so each
fiber partition has rank at least \(k\ge b/2\). This is impossible
by §3 and the determinants. Otherwise the union of supports has
size at most \(2k-1\). Delete all zero weights from the signed
difference \(\mu-\nu\). If it is nonzero, it has at least two sites;
each projection fiber of this remaining support has signed weight
sum zero, so cannot be a singleton. Its ranks again satisfy (6),
another contradiction. This proves the asserted one-sided uniqueness.

The product of the nonzero determinant polynomials has degree at
most \(d+\sum_{\mathcal E} d(|W_{\mathcal E}|-1)\), summed over
the finite labeled tree systems. A simple upper bound on their
number is \(2k\,(m(2k)^2)^{d(2k-1)}\) by listing ordered edge endpoints
and colors. Thus the logarithm of a degree upper bound is polynomial
in \(d,k,m\). By the elementary polynomial grid-zero bound, sampling
each entry independently from an integer interval of size more than
twice that degree gives a good rational menu with probability at
least \(1/2\). This is an existence and sampling bound, not a
polynomial-time certification procedure.

For comparison, the classical dipole-cube construction [LS, Lemma 2.5] gives a
logarithmic lower bound even for equal weights on both sides:
partition \(m\) directions into \(t=\lceil m/(d-1)\rceil\) groups and
choose a nonzero vector in each group's common kernel. Rescale the
vectors to make subset sums distinct, by avoiding finitely many
scalar values at each step. Convolve their signed dipoles; the positive
and negative parity supports give a projected collision of size
\(2^{t-1}\) per side. The possible logarithm-of-logarithm gap in
(1) is not resolved here.

## 5. Convex reconstruction on an input-derived grid

Given the noisy list \(\eta\), select at most \(d\) views whose
stack \(A_0\) is injective, by adding a view only when it increases
the rank of the current stack. Find a rational left inverse \(J_0\).
Use the candidate set
\[
             G=J_0\left(\prod_{j\ {\rm selected}}\operatorname{supp}
                                  \eta_j\right).            \tag{9}
\]
For independent scalar views these sites are intersections. For
general vector-valued views, a tuple may not be an exact stack image;
a left inverse, not an assertion of consistency, defines its site.
There are at most the product of at most \(d\) input support sizes.

For any law \(\mu\) with finite \(\Delta=\Delta_p(\mu,\eta)\), snap
each source point to \(J_0\) applied to the tuple of nearest noisy
support points in the selected views, resolving ties by a fixed
label order. The resulting \(\mu'\) is supported in \(G\).
Distance from each source projection to the corresponding noisy
support is pointwise at most its assigned distance under any
coupling to \(\eta_j\). Applying (3) to this smaller stack and
integrating gives \(W_p(\mu,\mu')\le K_0\Delta\), with
\(K_0=\|J_0\|\) for the maximum product norm. Thus
\(\Delta_p(\mu',\eta)\le(1+BK_0)\Delta\) by the ordinary
triangle inequality and the forward bound.

Minimize \(\sum_j W_p((P_j)_\# v,\eta_j)^p\) over positive probability
laws \(v\) supported in \(G\), allowing zero weights. This is a
finite LP in a common mass vector on \(G\) and one coupling matrix
for each view: its first marginal is the common vector and its
second marginal is the supplied mass vector. Colliding projected
grid points can be labelled separately, since a coupling at the
merged site can be split proportionally among its source labels.
The objective coefficients are the rational costs
\(\|P_j g-u_j\|_1^p\). The LP is feasible even for arbitrary inconsistent
noisy inputs, since one may use product couplings, and is compact.
Its optimizer \(v\) satisfies
\[
 \Delta_p(v,\eta)\le(1+BK_0)\Delta,\qquad
 \Delta_p(v,\mu)\le(2+BK_0)\Delta .
\]
When \(\mu\in\mathcal A_k\), §2 applies although \(v\) was optimized
without a sparsity constraint. The result is (2). Exact data has
\(\Delta=0\); then \(v=\mu\), with no promise that the data was supplied
as an exact same-site grid. The construction says nothing about a
decomposition at a prescribed set of noisy atom sites.

For the bit bound, rank tests and a rational left inverse use
ordinary elimination. Each grid point has polynomial bit length in
the encoded input, as do all costs for fixed integer \(p\). For
fixed \(d\), the number of variables is
\(O(|G|(1+\sum_j|\operatorname{supp}\eta_j|))\), polynomial in
the support input sizes. Exact rational LP returns a rational
optimizer in polynomial bit time. There was no need to construct
the generic exception polynomial, to compute its stability
constant, to know the atom masses of \(\mu\), or to enumerate sparse
supports of \(v\).

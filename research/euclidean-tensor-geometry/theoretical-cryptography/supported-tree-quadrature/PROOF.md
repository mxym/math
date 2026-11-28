# Supported moment quadrature for low-rank tree observations

A centroid is an average, not necessarily the value of any legal run.
We show how to obtain a small law supported on actual runs, preserve
arbitrarily many fixed-order moments exactly, and retain a relative
Wasserstein guarantee even in orders higher than two.

## 1. The explicit model and theorem

An input is an explicit finite rooted occurrence tree with at most
two ordered children per node. Each node has finitely many states.
A rule fixes its state, the ordered child states, a nonnegative
rational weight, and, as appropriate for its arity, a rational vector
or rational linear/bilinear table. Rule labels are distinct. A run
selects compatible rules starting in a fixed root state; its weight
is the product of the rule weights. Evaluate the tree to a rational
vector Z, in the usual Euclidean norm at the root. Let μ be its law
under normalized positive run weights. Report zero total mass
separately. This is a tree of occurrences, not a circuit in which a
single sampled result is shared by different occurrences.

For node t in state s write U(t,s) for the real span of original
reachable inside values. The outside of t is a linear context C
from the inside vector space to the root vector space. The row rank
of all possible outside C, restricted to U(t,s), is h(t,s); let
h=max h(t,s). Only positive-weight complete runs are used in these
definitions. The number of nodes is m and the explicit binary input
length is L.

**Theorem.** Fix integers p≥q≥2 with q even. Given rational
0<ε≤1, a deterministic algorithm produces a finite rational law ν
on the original support, one legal run of positive weight for
each retained atom, and an exact rational certificate D such that
\[
 \int P\,d\nu=\int P\,d\mu\quad(\deg P\le p),\qquad
 W_q(\mu,\nu)^q\le D\le
 \varepsilon^q\,\mathbb E\|Z-\mathbb EZ\|^q.                 \tag{1}
\]
Here D is the exact cost of the exhibited conditional coupling, not
necessarily the optimal transport cost. The run witnesses may be
stored as local-rule back-pointers; an individual complete witness
has length at most m. The algorithm's bit time and number of atoms
are bounded by
\[
 \operatorname{poly}_{p,q}\!\left(L,\operatorname{bits}(\varepsilon),
        (1+\lceil\sqrt m\rceil/\varepsilon)^{h+1}\right).    \tag{2}
\]
More precisely, each coarsened cell at (t,s) stores at most
\(\binom{h(t,s)+p}{p}\) witnesses (the *uncentered* rank).
There are no dependencies on raw support size or range magnitude
other than through the explicit input and its bit length.
At q=2 the certificate is twice the difference between the trace
variances of the original law and the cell-center law. The
supported law ν itself has the **same** covariance as the original;
it need not be below it in convex order. No TV guarantee and no
exact atom-frequency or fibre enumeration is asserted.

## 2. Rational observable quotients and original exterior norms

Discard zero rule weights and nonproductive or globally inaccessible
states. At a fixed viable state the weighted inside and outside
choices factor: compatibility has already been fixed by the state,
and their factors in a full run weight are disjoint. The outside
defines C by plugging a vector into the one missing occurrence.
Let H=E(XX^T|s) for the original inside vector, and let G=E(C^TC|s)
for the original outside context. The range of H is U(t,s): a
quadratic form of H vanishes exactly on vectors orthogonal to all
positive-weight inside values. Similarly the simultaneous nullspace
on U is N=U∩ker G. The rank h(t,s) is the rank of GH. Choose from
the original rows of G the rows whose restrictions to U are
independent and span, by row elimination on GH. The resulting
rational linear map P(t,s) from U to a space of dimension h(t,s)
has kernel N. At the root N=0 on U, so P(root) determines the full
output linearly.

Each rule descends on those quotients. For a binary rule at the
parent, any positive-probability parent context and any original
legal right sibling produce a viable left context using this rule.
Thus, holding that right value fixed, the output difference from
replacing a left argument by an element of N(left) is in N(parent).
The image is in U(parent) by linearity and the definition of the
inside spans. Extend over the right span, and exchange sides.
For unary rules use the same argument without a sibling. Therefore
every polynomial of the parent quotient coordinates of degree at
most p composes to a polynomial separately of degree at most p in
each child's quotient coordinates. No claim that the full inside
vectors themselves are controlled is needed.

Compute the original root mean \(\bar z\). For the clustering only,
augment interior vectors by a homogeneous coordinate 1, carried
through a unary rule and multiplied at a binary rule. At the root
subtract \(\bar z\) times that coordinate from the original output.
The result on each original run is \(Y=Z-\bar z\). The final
linear readout can be folded into the root rules. Denote an
augmented/centered outside context by \(\widetilde C\), and put
\[
 \rho_{t,s}(v) =
  \left(\mathbb E_{\rm out\mid s}\|\widetilde C v\|^q\right)^{1/q}.
                                                              \tag{3}
\]
This is a seminorm by the triangle inequality in L^q. On the span
of the augmented original values its nullspace is exactly the
common kernel of the augmented positive-probability exterior rows.
Before the final readout, each such row is one original exterior
row minus a fixed component of \(\bar z\) times the same added
coordinate functional. Its rank is at most h(t,s)+1, also when
restricted to the augmented span (old coordinates project to U).
At the root the rank bound follows since the centered span lies
in U+span(\(\bar z\))=U. This argument applies even when the
centered exterior functional is identically zero.

For fixed q, the data for (3) are rational finite tensors.
The polynomial computed is the expectation of
\((\sum_i(\widetilde C v)_i^2)^{q/2}\).
Inside raw tensor moments of any fixed order k and total masses
are obtained by unnormalized summation, applying k copies of a
rule table, the product of independent child moment tensors,
and the rule weight only once. The exterior tensor is obtained
from the root polynomial \(\|v\|^q\), propagating it to one child
by substituting the rule and contracting its other argument against
the sibling's inside tensor of order q; sum with the rule weight
and the corresponding parent outside polynomial. Keep outside
mass independently and divide once by positive mass. This is
also the contraction at order two giving G and at order one
giving the mean. Rational powers \(\rho(v)^q\), not roots,
suffice for all calculations below.

## 3. Coarse cells and their centers

Fix an ordering for the rules, the generated candidate tuples and
ties. Put \(b=\lceil\sqrt m\rceil\), \(\tau=\varepsilon/(4qb)\).
Process nodes in postorder. At a state at the next node the
finer cells are indexed by a rule and its tuple of existing child
cell labels; their original masses are the rule weight times the
product of child cell masses. Their center x is the rule applied
to the associated child centers, or the leaf vector. Use the
augmented/centered tree and (3) for clustering these centers.
These finer cells are disjoint even when their centers agree.
A new cell is a union of finer cells defined as follows.

All centers of seminorm zero form one cell. Put other centers in
shells \(2^j\le \rho(x)<2^{j+1}\) for integral j. In each shell greedily
take seeds with mutual distance \(>\tau 2^j\), assigning each
candidate to one seed within \(\tau2^j\); this can be done by
the fixed sequential traversal. All decisions compare rational
q-th powers. Replace all centers in a new cell by their weighted
mean R, not their seed. The uncentered center for the witness
messages can be recorded separately. In the quotient by the
nullspace of (3), a shell has at most
\((1+4/\tau)^{h(t,s)+1}\) seeds: disjoint open norm balls of
radius \(\tau 2^{j-1}\) fit inside the norm ball of radius
\(2^{j+1}+\tau 2^{j-1}\), and compare Lebesgue volumes in this
finite-dimensional quotient. For each fixed cell its seed a
satisfies \(\rho(x-a)\le\tau\rho(x)\). Applying Minkowski and
Jensen to the within-cell law of x yields
\[
 \big(\mathbb E_{\rm in}\rho(x-R)^q\big)^{1/q}
 \le 2\tau\big(\mathbb E_{\rm in}\rho(x)^q\big)^{1/q}          \tag{4}
\]
after summing q-th powers over cells. Indeed
\(\rho(R-a)\le(\mathbb E[\rho(x-a)^q\mid\text{cell}])^{1/q}\).
The zero shell has zero left-hand cost in its quotient.

Let \(\mathcal F_j\) expose the original rules outside the
maximal processed subtrees and only the states and coarse
cell labels of those subtrees. Before processing the first
node, \(\mathcal F_0\) exposes the whole original run.
This is a decreasing filtration because a new cell is
determined from the local stated rule and already exposed
child labels. Conditional on the exposure the hidden
frontier subtrees are independent (compatibility is fixed,
and the cell condition is local in each subtree). Hence
\(Y_j=\mathbb E[Y\mid\mathcal F_j]\) is the evaluation of the
frontier conditional centers through the remaining rules.
At the current node a candidate x is the conditional mean
of the original inside vector given the finer cell, by
bilinearity under independent choices; after merging the
coarse center is its averaged conditional mean. All centers
thus belong to the appropriate augmented span.

At a replacement in state s, the exterior in the current
evaluation is the conditional mean of the original
\(\widetilde C\) given the exterior exposure and s, for the
same conditional independence reason. Conditional on s this
exposure is independent of the pair (x,R) generated by inside
choices. Conditional Jensen first in the outside, then for
x as a conditional inside mean, gives
\[
 \|Y_{j-1}-Y_j\|_{L^q}^q
 \le (2\tau)^q\,\mathbb E\|Y\|^q.                           \tag{5}
\]
In detail, fixing s, use (3) and (4) to bound the
conditional left side by
\((2\tau)^q\mathbb E_{\rm in\mid s}\rho(x)^q\); this is at
most \((2\tau)^q\mathbb E[\|Y\|^q\mid s]\). Average over s.
This is why the metric tensors are computed on the original
law and never recomputed on the quadrature.

For completeness, a finite Hilbert-valued martingale with
differences \(D_i\) satisfies
\[
 \left\|\sum_iD_i\right\|_{L^q}^{\,2}
 \le(q-1)\sum_i\|D_i\|_{L^q}^{\,2},\qquad q\ge2.              \tag{6}
\]
For a previous sum A and next difference B, differentiate
\(f(t)=(\mathbb E\|A+tB\|^q)^{2/q}\). The term involving the
square of the first derivative of the inner expectation is
nonpositive. The Hessian bound for \(\|x\|^q\) gives
\(f''(t)\le 2(q-1)\|B\|_{L^q}^2\) by Hölder; explicitly, the
inner second derivative is at most
\(q(q-1)(\mathbb E\|A+tB\|^q)^{(q-2)/q}\|B\|_{L^q}^2\).
The formula at zero can be regularized by adding a constant
δ>0 Euclidean coordinate to A and 0 to B and taking
δ to zero. The linear term at t=0 vanishes by the martingale
condition. Integrate and iterate from A=0. Apply (6) in the
increasing reversed filtration to \(Y-Y_m\) using (5):
\[
 \|Y-Y_m\|_{L^q}\le
 2\sqrt{q-1}\,\sqrt m\,\tau\,\|Y\|_{L^q}.                    \tag{7}
\]

## 4. Legal conditional quadrature packets

Now attach to each stored cell a second list: weighted original
inside vectors, with concrete positive-weight rule witnesses
all belonging to that cell. The total *packet* weight equals
the original cell mass, but individual weights are altered.
Maintain the exact original unnormalized moments of
\(P(t,s)X\) in that cell through total degree p.

For a finer cell, take Cartesian products of the child packets
and apply the rule to the original vectors, concatenating
their witnesses with the local rule label. Assign products
of packet weights times the local rule weight. This preserves
the correct fine-cell mass. By the quotient composition
from Section 2 and conditional independence for that fixed
rule and tuple, every required parent moment is preserved
exactly. Mix finer cells in the newly determined coarse cells;
this preserves moments by addition. The selected witnesses
remain in the respective original coarse cells; clustering is
a function of rule/child labels, not the numerical packet
atoms. The centers are computed separately by Section 3;
invisible components of a packet mean need not agree with
the raw inside mean. At the leaves the singleton candidates
have their original weights.

Reduce each resulting packet to at most
\(\binom{h(t,s)+p}{p}\) atoms. The column of an atom is its
monomial feature vector through degree p in the quotient
coordinates, including the constant 1. While positive
columns are dependent, choose a nonzero rational dependency,
clear denominators to an integer vector u, and change weights
\(w_i\) to \(w_i-\theta u_i\), where
\(\theta=\min_{u_i>0} w_i/u_i\). There are signs of both
kinds because the constant feature is 1. This maintains
nonnegativity and all feature sums, discards at least one
atom, and terminates with independent columns. Thus the
quadrature happens on the legal vectors themselves, with
no lifting of a synthetic atom. This is the finite
Carathéodory–Tchakaloff reduction, used locally rather than
on the full exponentially large support.

At the root first draw an original run and read its final
coarse label B. Independently within that label draw a packet
witness according to the normalized packet weights. Let its
uncentered output be \(Z^\star\). Its marginal is ν and
\(\mathcal L(Z\mid B)\), \(\mathcal L(Z^\star\mid B)\)
agree on polynomial moments through p: the root quotient
determines the full vector. If \(M_B=\mathbb E[Z\mid B]\),
then the conditional q-th powers of both distances to
\(M_B\) have the same expectation, because q is even and
p≥q. By Minkowski and (7),
\[
 \|Z-Z^\star\|_{L^q}\le 2\|Z-M_B\|_{L^q}
 \le 4\sqrt{q-1}\,\sqrt m\,\tau\,\|Z-\bar z\|_{L^q}
 \le\varepsilon\|Z-\bar z\|_{L^q}.
\]
The exact cost D of this coupling is computable by taking
two independent draws from the finite packet of each
label and averaging their costs with the original label
masses. This equality uses that \(\|z-z'\|^q\) is a
polynomial of degree ≤q separately in z and z' and that the
**first** true conditional law may be integrated using its
packet. For q=2 independence and equal conditional means
give \(D=2\mathbb E\|Z-M_B\|^2\); the law of total variance
gives the stated trace formula. Probability weights combine
when output atoms coincide, keeping one witness. Zero root
variance is included; the coupling then has zero cost.

## 5. Bit size and limitations

Choose a common integer denominator for all rational input
coefficients and weights. Each raw vector or exterior
polynomial coefficient is a sum of products with at most
one local coefficient per occurrence per tensor factor.
Thus denominators of all such terms and their sums divide
polynomial powers of one common denominator (for fixed p,q).
The logarithms of the numbers of terms and raw inside/outside
choices are polynomial in L. The same bound holds for
weight and moment sums restricted to *any* cell, including
sets not explicitly enumerated. Means of such cells,
centering and all tensors in Section 2 therefore have
polynomial bit length. The same applies to P selected from G,
raw witness vectors, their monomial features, and the true
target moment vector of each cell. Nonzero rational q-th
powers of norms are between \(2^{-\mathrm{poly}(L)}\) and
\(2^{\mathrm{poly}(L)}\), so there are polynomially many
possible shell indices. No separation promise is used.

At the end of each reduction, independent columns solve a
full-rank subsystem for their weights. Cramer's rule and
the true target bounds give polynomial bits independent of
the preceding stages. To see polynomial time within a
reduction, take a common denominator for the entering
positive weights (the product suffices). Each pivot can
choose an integer dependency of polynomial bit length in
the feature matrix by exact elimination and minors. If
the pivot's minimizing positive index is i, the new common
denominator may be taken as the old one times \(u_i\).
Each pivot adds only polynomial bits and there are at most
as many pivots as entering atoms; the weights are bounded by
total mass. Thus the intermediate sizes do not grow
exponentially. This distinction between uniform storage
size and the cost within a single reduction is needed for
iterated rational cubatures. Each local rule takes Cartesian
products of at most two bounded packets and two lists of
cells. Equation (2) follows from the packing bound, the
fixed p,q tensor sizes, and these polynomial bit bounds.

Standard finite moment compression alone gives a small
packet once its moment vector and candidates are known. It
does not imply a small supported approximation of the full
law in W_q. The key extra structure here is that every
cluster is on conditional centers in an **original exterior
norm**, so inside quotient cubatures can be replaced without
disturbing the partition; and the error from all replacements
is a reverse martingale rather than a sum of worst-case
local Lipschitz amplification factors. On the other hand,
conditional cubature masses need not be the true frequencies
of the retained values. For example, the equally weighted
law on \(\{0,1,2,3\}\) admits a quadratic-exact packet
on \(\{0,1,3\}\) with weights \(1/6,1/2,1/3\), which alters
every true frequency and omits 2. Shared random occurrences,
non-polynomial costs, arbitrary unbounded moment order, and
global optimality of the resulting quantization are outside
the theorem.

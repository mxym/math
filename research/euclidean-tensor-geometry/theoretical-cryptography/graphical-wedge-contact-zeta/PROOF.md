# Exact joint poles for graphical two-column minors

## 1. The reduced denominator

Let \(O\) be a valuation ring of a non-archimedean local field, with
uniformizer \(\pi\), normalized valuation \(v\), and residue size \(q\).
Let \(\Gamma=(V,E)\) be a finite simple graph, and let its independent
column vectors \(x_v\) be uniform in \(O^r\), with \(r\ge2\). Give each
edge its own variable \(Z_e\). For \(e=uv\), define
\[
      h_e=\min_{i<j}v(x_{iu}x_{jv}-x_{ju}x_{iv}),\qquad
      I_\Gamma(\mathbf Z)=\mathbb E\prod_{e\in E} Z_e^{h_e}.             \tag{1}
\]
The infinite-depth sets have measure zero and are discarded. We work
with the independently marked edge ideals, not the minimum depth of
their sum. If \(A\subseteq E\), write \(Z_A=\prod_{e\in A}Z_e\).
Isolated vertices may be deleted, and \(I_\varnothing=1\).

Put \(d=r-1\). For each subset \(W\subseteq V\) such that either \(W\)
spans a single edge on two vertices or \(\Gamma[W]\) is
2-vertex-connected on at least three vertices, put
\[
                       1-q^{-d(|W|-1)}Z_{E(\Gamma[W])}                 \tag{2}
\]
in the **direction list**. Here 2-vertex-connected means that the graph
is connected and remains connected after deletion of any one vertex.
For a vertex \(v\), write \(S(v)\) for its incident edge set. Add the
following **content list**:
1. If \(\deg v\ge2\), include \(1-q^{-r} Z_{S(v)}\), except if
   \(r=2,\ \deg v=2\), and its two neighbors are adjacent.
2. For every connected component consisting of a single edge \(e\),
   include one copy of \(1-q^{-r}Z_e\).

**Theorem A.** For every \(O\) the exact reduced denominator of (1),
normalized to have constant term one, is the product of (2) and the
content list. All these factors have multiplicity one. Ordinary
degree-one vertices in a component of at least three vertices
contribute no content factor. In a single-edge component one rather
than two copies survives. The omitted two-row triangle factors really
cancel as multivariate factors, not just on a real ray.

There is one numerator \(P(Q^{-1},\mathbf Z)\in
\mathbb Z[Q^{-1},\mathbf Z]\) that works in the reduced formula for
every residue cardinality \(q=Q\), including all characteristics
and ramification types. A finite formula uses vertex-set partitions;
no polynomial running-time claim at varying graph size is made.

For completeness there is also an exact positive-boundary
description. Let \(R(A)\) be the ordinary graphic rank of \(A\),
equal to \(|V|\) minus the number of connected components of
\((V,A)\) including isolated vertices. A graphic flat is an edge
set containing every edge whose endpoints it already connects.
The sets in (2) are the nonempty connected flats, where connected
means indecomposable into a direct sum of graphic ranks.
Call a family of them compatible if it is laminar as edge
sets and, at each node of the inclusion forest (including the
formal root), the union of its immediate children is a flat and
their ranks add to the rank of that union. Children may share
vertices. This is not a vertex-disjointness condition.

**Theorem B.** For positive \(\mathbf z\) the exact convergence region
of (1) is
\[
   q^{-d R(A)}z_A<1 \quad\text{for the direction list},\qquad
   q^{-r}z_{S(v)}<1 \quad\text{for every nonisolated }v .               \tag{3}
\]
The inequalities for cancelled content factors are redundant in this
open region. At a point satisfying the non-strict inequalities,
let \(\nu(\mathbf z)\) be the largest cardinality of a compatible
family of direction sets for which equality holds. Then the order
along \(\mathbf Z=t\mathbf z,\ t\uparrow1\), is
\[
             \nu(\mathbf z)+
              \#\{v\text{ nonisolated}:q^{-r}z_{S(v)}=1\}.              \tag{4}
\]
In (4) one counts **all** tight content scales, not just factors that
survive multivariate reduction. This does not add an unlisted
multivariate polar component. It is an order calculation along the
specified path. No complete statement about other one-variable
specializations or the zeta function of the sum of edge ideals is
implied.

## 2. Content and primitive directions

Write \(a_v=\min_i v(x_{iv})\), and \(x_v=\pi^{a_v}u_v\) with \(u_v\)
primitive. For a fixed \(a_v\) the scaled column is uniform in the
primitive shell, whose law does not depend on \(a_v\). Thus
\[
   \Pr(a_v=a)=(1-q^{-r})q^{-ra},\qquad
   h_{uv}=a_u+a_v+b_{uv},\qquad
   b_{uv}=\min_{i<j}v(u_{iu}u_{jv}-u_{ju}u_{iv}).                       \tag{5}
\]
Primitive shell directions \(p_v=[u_v]\) are independent of all
contents and are uniform in the projective sense specified below.
Unit changes of representative do not change \(b_{uv}\).
Let \(H_\Gamma\) denote the expectation with just \(b_e\) in
place of \(h_e\). Then
\[
             I_\Gamma(\mathbf Z)
                 =H_\Gamma(\mathbf Z)
                    \prod_{v\in V}\frac{1-q^{-r}}{1-q^{-r}Z_{S(v)}}.     \tag{6}
\]
An isolated vertex gives value one in this product.
The identity holds formally and as a nonnegative factorization at
positive points, allowing infinite values.

A primitive shell vector reduces to a nonzero residue vector,
uniformly. There are \(s_q=1+q+\cdots+q^{r-1}\) projective residues,
each with \(q-1\) vectors, so its direction has uniform reduction.
In each projective residue class we can choose a coordinate \(j\)
nonzero there and divide by that unit coordinate. This gives the
normalization \((1,z)\) in the chosen chart, with \(z\) uniform in
one coset of \(\pi O^d\). To see this directly, fix the value of the
unit coordinate \(u_j\); multiplying the remaining coordinates by
\(u_j^{-1}\) preserves their normalized Haar law and gives the same
coset for every compatible \(u_j\). Independence across columns
is retained. For two different projective residues \(b_{uv}=0\).
In the same class write \(z_u=z_*+\pi t_u,\ z_v=z_*+\pi t_v\).
The minor with normalized coordinate \(j\) and another coordinate
is a coordinate of \(z_u-z_v\), and every other minor is an integral
linear combination of those coordinates. Consequently
\[
                   b_{uv}=1+\min_i v(t_{iu}-t_{iv}).                  \tag{7}
\]
In particular \(b_{uv}\ge k\) means equality of the primitive
directions modulo \(\pi^k\), in the unit chart when \(k\ge1\).
This proof does not choose a ring section of the residue field.

For example, for prescribed integers \(k_e\ge0\) put
\(A_j=\{e:k_e\ge j\}\). Successively exposing projective digits gives the useful exact check
\[
       \Pr(b_e\ge k_e\text{ for every }e)
             =s_q^{-R(A_1)}q^{-d\sum_{j\ge2}R(A_j)}.
\]
At the first digit every connected component of \(A_1\) must choose
one common projective residue. At each later digit the required
subgraph is a subset of the previous one, so its components are
in a common chart and acquire independent uniform \(q^d\)-way
children before imposing the new equalities. This proves the
formula also in mixed characteristic. The raw replay uses these
lower probabilities and the clipped geometric content law, not
the partition-denominator recurrence.


Let \(F_{\Gamma,d}\) denote the centered linear contact zeta for
independent \(t_v\in O^d\) and edge blocks \(t_u-t_v\), with no
content factors. For a partition \(\mathcal P\) of \(V\), let
\(E_{\mathcal P}\) be the edges internal to its blocks and let
\(\Gamma_{\mathcal P}=(V,E_{\mathcal P})\); thus
\(F_{\Gamma_{\mathcal P},d}\) is a product over the blocks. Write
\((z)_k=z(z-1)\cdots(z-k+1)\). Conditioning on the partition into
equal first projective residues gives
\[
         H_\Gamma=
          \sum_{\mathcal P}
            \frac{(s_q)_{|\mathcal P|}}{s_q^{\,|V|}}\,
                       Z_{E_{\mathcal P}}\,F_{\Gamma_{\mathcal P},d}.
                                                                        \tag{8}
\]
These coefficients are all nonnegative for the actual integer
\(s_q\); an infeasible number of blocks contributes zero.
The all-equal term always has positive coefficient.
For \(r=2\), \(H_\Gamma\) is exactly the projective-line pair
integral already in Webster, with omitted graph edges assigned
exponent zero. Equation (8) is used here as the direction factor
of the full minor integral (6).

## 3. Direction factors and boundary orders

For the centered linear edge maps the row space of an edge is
\(\langle e_u-e_v\rangle\otimes K^d\) (with \(K\) the local fraction
field). Its rank on \(A\) is \(dR(A)\): a spanning forest gives
independent incidence rows in any characteristic and every
remaining row is a signed path sum. Closure under block rows
is therefore exactly graphic closure. Every such flat is active
in the centered linear system since the zero point is integral.

A connected nonempty graphic flat is supported on exactly one
nontrivial connected graph component, and contains all induced
edges on that vertex set. The direct-sum pieces of its graphic
matroid are the usual graph blocks, with bridges giving singleton
pieces. One way to see the assertion is that the equivalence
relation generated by being on the same simple cycle gives
exactly the indecomposable rank parts: paths in a spanning
forest express all cycle dependencies, and a circuit cannot
cross a cut vertex. In a connected graph on at least three
vertices with no cut vertex, any two edges can be joined within
one cycle block, for example by the usual two-connected
ear decomposition or the two-edge cycle characterization.
Thus connected flats on a single support are precisely the
induced two-connected sets or single edges. Multiplying ranks
by \(d\) changes none of these directness tests.

Apply the [centered affine-block theorem](https://github.com/mxym/math/blob/58e35166b32bfe347f11f919e502b330d746cc5c/research/euclidean-tensor-geometry/theoretical-cryptography/affine-block-contact-zeta/PROOF.md),
Theorems A–B, to \(F_{\Gamma,d}\). Its independent-variable
denominator is the product of (2); every factor can be isolated on
the positive boundary, and its order along the positive path is exactly
\(\nu(\mathbf z)\). The upper bounds from this theorem apply to
every part of (8): \(E_{\mathcal P}\) is a flat of \(\Gamma\),
because any connectivity it imposes stays inside one block of
\(\mathcal P\) and all such edges are present. A flat of a
restriction to a flat is a flat in the original graph,
and ranks agree. In particular the connected flats and every
compatible family of the restriction are also permitted
in the original description. This shows that (8) has no
additional factors and grows at most as
\((1-t)^{-\nu(\mathbf z)}\) on the non-strict angular region.
For the matching lower bound, the one-block term of (8)
is \(s_q^{1-|V|} Z_E F_{\Gamma,d}\) and its other factors are
positive and bounded away from zero near the specified \(\mathbf z\).
So its order is attained and it also proves sharp divergence
outside the strict angular region. Similarly each individual
angular factor is attained by exposing its boundary point
for \(F_{\Gamma,d}\), so the angular denominator is exactly (2).

Equation (6) now proves (3) and (4), prior to any algebraic
cancellation: each vertex factor is positive in the strict region
and has one real order at equality. If a leaf factor is removed,
its inequality \(z_e<q^r\) follows from \(z_e<q^{r-1}\).
In the two-row triangle exception \(z_{S(v)}<q^2\) follows
from the two single-edge inequalities \(z_e<q\).
These are the only redundant inequalities needed to account
for the cancellations below.

## 4. Which content factors cancel

There can be no common angular and content denominator binomial.
A star with at least two edges is a forest, so its graphic
restriction is a direct sum of singleton pieces and is not a
connected flat. At a single edge the two exponents are \(r-1\)
and \(r\), which differ. In a simple graph two vertices have the
same nonempty incident edge set only when their common component
is a single edge. All binomials here are irreducible over
\(\mathbb Q[\mathbf Z]\), since they are linear in a participating
variable with coprime coefficients.

### 4.1 Leaves, including the isolated edge

For a fixed primitive direction at one endpoint, the one-edge
direction factor, as a function of the other uniform direction,
is independent of the fixed point. Equations (7)–(8) give
\[
 U_r(Z)=1-\frac1{s_q}
       +\frac{Z}{s_q}\frac{1-q^{-d}}{1-q^{-d} Z}
     =\left(1-\frac1{s_q}\right)
                         \frac{1-q^{-r}Z}{1-q^{-d}Z}.                 \tag{9}
\]
The last identity follows from \(s_q=(q^r-1)/(q-1)\).
Integrating a leaf direction independently conditional on the
other columns factors out exactly \(U_r(Z_e)\); the remainder
does not involve that variable. For a leaf with a larger
component this cancels its sole content factor. For two leaves
in a single-edge component it cancels exactly one of the
two copies. This is a positive, nonzero remaining one-edge
integral, with no further \(1-q^{-r}Z_e\) cancellation.
For example the one-edge formula is
\((1-q^{-r})(1-q^{-d})/((1-q^{-r}Z_e)(1-q^{-d}Z_e))\).

### 4.2 All nonexceptional stars survive

Let \(v\) have \(k\ge2\) incident edges. Set all variables
outside \(S(v)\) equal to \(1\). On the primitive side the
remaining marginal is the integral on a star, and the
edges from its fixed center have conditionally independent
laws (9). Hence the specialized rational function is
\[
                               \prod_{e\in S(v)}U_r(Z_e).
\]
On the hypersurface \(\prod_{e\in S(v)}Z_e=q^r\), this is not
identically zero: each individual factor in its numerator
and denominator depends on just one variable, not on the
full product with \(k\ge2\).

We must ensure this specialization proves nonvanishing before
specialization. A factor of the angular denominator (2) can
become identically zero on the star hypersurface after setting
outside variables to \(1\) only if its intersection with the
star is the full star and its exponent satisfies \(dR(A)=r\).
Indeed on that hypersurface a monomial with exponents zero
or one on star variables is constant only for the empty
or full subset; the empty subset gives \(1-q^{-dR(A)}\ne0\).
The \(k\) star edges form a forest, so \(R(A)\ge k\).
The equality \(dR(A)=r\) with \(r\ge2,\ k\ge2\) would require
\(r=2,\ R(A)=k=2\). A connected graphic flat of rank two
containing the two star edges then has exactly their three
endpoints and must be a triangle: on three vertices a
two-edge forest is decomposable. Thus outside the stated
triangle exception every angular factor remains nonzero at
the generic point of the specialized star hypersurface.
If the angular numerator had vanished identically on the
original star hypersurface, its specialization would have
vanished there too. The computed nonzero product rules
this out. No other factor in (6) has the same binomial,
so the star factor survives.

### 4.3 The two-row triangle cancellation, with the third edge retained

Suppose \(r=2\), \(v\) has neighbors \(u,w\) only, and the
edge \(uw\) is in the graph. Denote \(Z_{vu}=X\), \(Z_{vw}=Y\);
the variable for \(uw\) is among the outside variables.
We prove cancellation in two ways to distinguish it from
one-variable cancellation.

First, use the actual column integral, conditioning on
all columns other than \(x_v\). Fix an outside profile of
finite depths, including \(h_{uw}=b<\infty\).
The linear map
\[
             x_v\longmapsto
                 (\det(x_v,x_u),\det(x_v,x_w))
\]
has a determinant of valuation \(b\), up to sign, and
image a full integral lattice \(L\) containing \(\pi^b O^2\)
by the adjugate formula. The pushforward of Haar is uniform
on \(L\). Split \(L\) into cosets modulo \(\pi^b O^2\).
In each coset the two coordinates are independently uniform
in their respective scalar cosets. For a scalar coset,
the valuation below \(b\) is fixed, or if the coset is zero
there is a geometric tail with denominator \(1-Z/q\).
Thus the conditional two-variable series has denominator
dividing \((1-X/q)(1-Y/q)\) and a numerator of bounded
bidegree (at most \(b+1\) in each variable), uniformly
over the neighboring columns. The assertion includes \(b=0\).
Integrating over the fixed outside profile preserves this
bound and gives a rational-coefficient numerator: the
coset data and the outside cutoff are determined on a
sufficiently fine finite quotient, or equivalently each
bounded coefficient is a finite-depth Haar probability.
Hence every coefficient of the series in the outside
variables is regular at the generic point \(XY=q^2\).
The rational expression (6), expanded at zero in the
outside variables, has its only possible factor supported
on both \(X,Y\) equal to this star: there is no other
star there, and the angular set consisting of two tree
edges is not connected. Factors involving other variables
have invertible constant term after reduction at \(XY=q^2\),
as do the one-edge factors over \(\mathbb Q(X)\) with \(Y=q^2/X\).
Multiplying (6) by \(1-XY/q^2\) and then restricting to the
hypersurface commutes with its outside formal series
because the remaining denominator has invertible constant
term there. The coefficientwise regularity just proved
gives all zero coefficients. Thus the rational restriction
is zero and the factor cancels. This uses the third
edge to bound the determinant valuation in each outside
coefficient, not an unjustified interchange of a divergent
sum with a meromorphic restriction.

Here is the same zero seen directly in the direction
law. In a one-dimensional affine chart let \(J_c(X,Y)\)
be the two-distance integral from a uniform point in \(O\)
to two fixed points with mutual depth \(c\).
Write \(F(Z)=(1-q^{-1})/(1-Z/q)\). The first residue gives
\[
 J_0=\frac{q-2+X F(X)+Y F(Y)}q,\qquad
 J_c=\frac{q-1+XY J_{c-1}}q\quad(c\ge1).                              \tag{10}
\]
For \(c=0\) the two distinct residues are treated separately;
for \(c\ge1\) there is one shared class and both depths add one
inside it. At \(XY=q^2\) and at the generic point of that
hypersurface, \(X F(X)+Y F(Y)=-(q-1)\), so \(J_0=-1/q\);
the recursion gives the same value for every \(c\).
On the projective line the first level has \(q+1\)
classes instead of \(q\). For a fixed distinct pair with
projective depth zero, the direction integral is
\((q-1+X F(X)+Y F(Y))/(q+1)=0\) at the hypersurface.
At positive projective depth it is
\((q+XY J_{c})/(q+1)=0\) for an appropriate \(c\ge0\).
With the direction of \(v\) alone integrated, every outside
direction-profile coefficient fixes the projective depth of
the third edge \(uw\); therefore this zero holds coefficientwise
in the outside variables for \(H_\Gamma\).
Its denominator at zero outside variables has only the
individual factors \(1-X/q,1-Y/q\), so this also proves that
the angular numerator has the factor \(1-XY/q^2\).
If the third edge is absent, the unrestricted tail over
mutual depth cannot be restricted in this way. Section 4.2
already proves noncancellation in that case.

Equations (9)–(10) and Section 4.2 exhaust the star factors
of (6). Together with Section 3 they prove the reduced product
and its stated multiplicities. Even a cancelled two-row
triangle star contributes to (4) when it is tight: the
geometric factorization (6) holds with positive mixed
values as \(t\uparrow1\), and the angular order is that
of its own positive sum, not obtained by simply counting
all tight directional denominator factors. Algebraic reduction
changes which factors appear; it does not remove its
asymptotic contribution from the positive factorization.

## 5. One numerator for all residue sizes

We show uniformity without appealing to an unspecified good-reduction
set. For a variable \(Q\) representing the residue size, the centered
linear functions \(F_{\Gamma,d}\) have the usual first-digit recursion,
now with \(Q^d\) colors. For the centered integral the chart variables are independent
uniform in \(O^d\); their residue
partition \(\mathcal P\) has weight
\((Q^d)_{|\mathcal P|}Q^{-d|V|}\in\mathbb Z[Q^{-1}]\).
For a connected graphic matroid supported on a vertex set \(W\), the
one-block term is exactly
\(Q^{-d(|W|-1)}Z_{E(\Gamma[W])}F_{\Gamma[W],d}\).
Move this term to the left. All other terms use proper vertex
subsets. For a matroid-disconnected graph, \(F_{\Gamma,d}\) already
factors across its cycle blocks: choose a spanning forest and use
its edge differences together with one vertex coordinate per
component as integral coordinates. This is a unimodular change,
and each graph block's edge observations use only the forest
edges in that block, by the fundamental cycle formula.
Thus their Haar variables are independent. These two steps terminate,
give a finite expression with disjoint factors below each split,
and put no duplicate angular binomial in any denominator.
Every subgraph in this recursion is a restriction to a flat,
or a graphic direct-sum block of such a restriction; each block
is itself a flat because all other edges have nonzero rows in
disjoint summands. Hence the product of all factors in
(2) clears the centered denominator, with numerator in
\(\mathbb Z[Q^{-1},\mathbf Z]\). This construction works also when
\(Q^d\) is smaller than the actual number of blocks in a partition:
the corresponding falling factorial specializes to zero.

In (8) the only additional coefficients are the projective partition
weights. Combining them with the numerator of (6), after removal
of isolated vertices, gives
\[
            \frac{(1-Q^{-r})^{|V|}(s_Q)_k}{s_Q^{|V|}}
                 = Q^{-r|V|}(Q-1)^{|V|}(s_Q)_k
                          \in\mathbb Z[Q^{-1}],
                 \qquad s_Q=1+\cdots+Q^{r-1}.                         \tag{11}
\]
Indeed the polynomial on the right before \(Q^{-r|V|}\) has
degree at most \(|V|+(r-1)k\le r|V|\).
The unreduced denominator (all angular factors and all vertex
factors with their multiplicities) therefore has a uniform
polynomial numerator \(P_0\) in \(Q^{-1},\mathbf Z\).
Let \(C_0\) be the product, with multiplicities, of the
cancelled factors listed in Section 4. It has constant term one
in the \(\mathbf Z\) variables. Form \(P_0/C_0\) as a formal series
over \(\mathbb Z[Q^{-1}]\). For every actual residue cardinality,
the specialized series is a polynomial by the proven
cancellations. Its degree in each individual \(\mathbf Z\)
variable is at most the corresponding degree in \(P_0\),
as degrees add in a nonzero polynomial product.
Thus all coefficients beyond the fixed multidegree box,
each a polynomial in \(Q^{-1}\), vanish at infinitely many
\(Q^{-1}=1/q\). They vanish identically. This proves that
the reduced numerator is one polynomial as asserted.

## 6. Explicit contrasts and scope

For two rows and a two-edge path, with variables \(X,Y\),
equation (6) and the star marginal give exactly
\[
 I_{P_3}(X,Y)=
 \frac{(1-q^{-1})^2(1-q^{-2})}
 {(1-X/q)(1-Y/q)(1-XY/q^2)}.                                          \tag{12}
\]
For a triangle on two rows, with variables \(X,Y,Z\),
\[
 I_{K_3}(X,Y,Z)=
 \frac{(1-q^{-1})^3(1-q^{-2})}
 {(1-X/q)(1-Y/q)(1-Z/q)(1-XYZ/q^2)}.                                  \tag{13}
\]
For (13), the centered triangle numerator has degree at
most one in each variable by its three-vertex first-digit
recursion: the other partitions have at most one internal
edge. After the outer projective step the common angular
numerator has degree at most two in each variable.
All three star factors divide it by Section 4.3 and their
product already has degree two in every variable.
The resulting numerator of the full integral is a constant,
then determined by \(I_{K_3}(\mathbf1)=1\). In contrast,
the three content factors survive for the same triangle
task with at least three rows, because the low-rank
exception no longer applies.

At the positive point \((q,q,1)\) for (13), the first two
single edges and the triangle are directional tight.
The two single edges are not a compatible pair because their
union is not a graphic flat. A single edge together with the
triangle is compatible, so the direction order is two.
The cancelled star of the common endpoint is tight and adds
the third order in (4); the other stars are not tight.
Indeed (13) has precisely three linear-in-\(t\) vanishing
denominator factors on that path. This is an exact example
of the difference between a multivariate component and its
contribution in a positive factorization.

The results give actual factors for a joint edge marking,
rather than just candidate factors from a simultaneous
resolution. Specializing variables can introduce coincident
factors or further cancellations, and taking the minimum
depth over all edges is a different generating function.
The angular first-partition recurrence for two rows and
the centered graphic integrals themselves have classical
antecedents recorded in UPSTREAM.md. The distinct content
here is the exact surviving and cancelled star factors of
the full column integral, and their interaction with positive
orders for independent edges. No threshold statement about
Frobenius powers or higher minors is used.

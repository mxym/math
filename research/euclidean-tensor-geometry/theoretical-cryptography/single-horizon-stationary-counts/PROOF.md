# One stationary occupation-count horizon for a finite Markov chain

We record the visits to each state but discard their order. An
open question of Pemmasani asks how many visits in **one** such
stationary count law are needed to determine the principal minors.
We give upper and lower bounds of the same linear order for chains
with positive holding probabilities. The generic answer is instead
exactly three visits. The positive-holding condition is explicit:
the boundary with zero holding is not covered by the worst-case
upper bound.

## 1. Setting and results

Let \(P\) be an irreducible row-stochastic matrix on state set
\([d]\), and let \(\pi\) be its stationary row vector. Thus
\(\pi_i>0\). For \(L\ge1\), under the stationary start let
\(C_i(L)\) count visits to \(i\) among \(X_1,\ldots,X_L\).
The law is the homogeneous polynomial
\[
     F_L(z)=\mathbb E_\pi\prod_i z_i^{C_i(L)}
       =\pi Z(PZ)^{L-1}\mathbf 1,\qquad Z=\operatorname{diag}(z_i).
       \tag{1}
\]
The states and their labels are known. All statements compare
complete exact count laws, not a single realized sample path.

**Worst case with positive holding.** Assume \(P_{ii}>0\) for
all \(i\) and \(d\ge2\). Let \(g\) be the largest cardinality of
a group of equal ratios \(P_{ii}/\pi_i\). For every
\[
                    L\ge \max\{d,3\min(g,d-1)\},               \tag{2}
\]
one law \(F_L\) determines all principal minors of \(P\) and
in fact determines every stationary \(F_n\). In particular,
\(3d-3\) is a universal sufficient horizon. Neither the ratios
nor the stationary law are additional observations. For every
\(d\ge6\) there are two such chains whose laws agree
simultaneously for **all** \(1\le L\le\lfloor d/2\rfloor\)
but whose principal minors differ. Thus the least universal
single horizon has order \(d\) on this class; no equality of
the two constants in these bounds is claimed.

**Generic answer.** For \(d\ge3\) and generic strictly positive
stochastic \(P\), the single law \(F_3\) determines \(P\)
up to stationary time reversal. Here generic means outside
a proper algebraic exceptional set in the interior of the
stochastic parameter space. The determination is explicit
by pair coefficients and triangle signs. Length two does
not determine the principal minors generically. For \(d=2\)
the universal least length is two; for \(d=3\) it is three,
in both cases also allowing zero diagonal entries.

For a generator \(Q\) with \(P=I+hQ\) at known \(h>0\),
the principal minors of \(Q\) and \(P\) determine each other
by the principal-subset expansion of the diagonal shift.
The strict range \(h\max_i(-Q_{ii})<1\) is covered by (2).
The boundary equality \(h\max_i(-Q_{ii})=1\) may have zero
holding and is not asserted for arbitrary \(d\).
This answers the order of the one-horizon question for the
strict range, not the exact worst-case threshold or the
boundary case.

The all-horizon equivalence, the corresponding continuous
occupation law, and the memoryless-block description of their
stationary fibre are already in [Pe]. The new issue here is
what can be deduced from one single homogeneous layer.

## 2. Multiaffine transfer data and the first changing support

Define \(D(z)=\det(I-PZ)\). The formal identity
\[
 G(z)=1+\sum_{n\ge1}F_n(z)
       =1+\pi Z(I-PZ)^{-1}\mathbf1
       =\frac{U(z)}{D(z)},\qquad
 U(z)=\det(I-(P-\mathbf1\pi)Z)                                \tag{3}
\]
follows from the geometric series and the rank-one determinant
lemma. Both polynomials are affine in each separate variable
and have constant coefficient one. The coefficients of \(D\)
are the signed principal minors. This transfer representation
is the discrete form of the known resolvent in [Pe, Lemma 4.1].
We do not need to reduce the fraction.

A single stationary law gives \(\pi_i=\mathbb E[C_i(L)]/L\).
For \(L\ge2\) its coefficient of \(z_i^L\) is
\(\pi_i P_{ii}^{L-1}\), so the nonnegative diagonal entry
\(a_i=P_{ii}\) is determined. Restricting (3) to this axis gives
\[
 D(x)=1-a_i x,\qquad
 U(x)=1+(\pi_i-a_i)x,\qquad
 G(x)=1+\frac{\pi_i x}{1-a_i x}.                               \tag{4}
\]

Suppose two chains give the same law \(F_L\) but some
coefficient of \(D,U\) differs from its primed counterpart.
Choose a support \(S\subseteq[d]\) of minimum cardinality with
a difference and put \(s=|S|\). After setting every variable
outside \(S\) to zero, write \(z_S=\prod_{i\in S}z_i\). By
multiaffinity and minimality,
\[
     D'-D=\Delta=\delta z_S,\qquad U'-U=\nu z_S,\qquad
     G'-G=z_S\frac{\nu-\delta G}{D'} .                         \tag{5}
\]
We know \(s\ge2\) by (4). For a formal series \(f\) write
\([f]_r\) for its homogeneous part of degree \(r\).
Since the observed laws agree, in the model with \(L\ge d\)
we have \(r=L-s\ge0\) and
\[
                      [(\nu-\delta G)/D']_r=0.               \tag{6}
\]

If \(\delta=0\), specializing (6) to any axis in \(S\)
gives \(\nu a_i^r=0\). Positive holding forces \(\nu=0\),
a contradiction. If \(S=[d]\), then \(D(\mathbf1)=
D'(\mathbf1)=0\) by row stochasticity and hence \(\delta=0\).
Thus it remains to consider proper \(S\), where \(r\ge1\).
For each \(i\in S\) extract the coefficient of \(x^r\)
after restricting (6) to its axis. By (4),
\[
                 0=(\nu-\delta)a_i^r
                        -\delta\,\pi_i r a_i^{r-1}.           \tag{7}
\]
Since \(\delta\ne0\), the ratios \(a_i/\pi_i\) all
coincide on \(S\), say at \(c>0\), and
\(\nu/\delta=1+r/c\). In particular \(s\le\min(g,d-1)\).
The bound (2) now implies \(r\ge2s\). We next eliminate
exactly this proportional-ratio case.

## 3. Separating a proportional group at the third support layer

In the restricted variables of \(S\) let
\(E=\sum_{i\in S}z_i\partial_{z_i}\) be the Euler operator,
and set
\[
                    H=U-D+(ED)/c.
\]
It is multiaffine with zero constant term, and
\(G=1-(ED)/(cD)+H/D\). First we show that \(H\) vanishes
on every proper coordinate face of \(S\). Restrict to
such a face; then \(D'=D\), and the known relation at degree
\(r\) becomes
\[
     0=[(\nu-\delta G)/D]_r
       =-\delta[H/D^2]_r .                                   \tag{8}
\]
Here the cancellation is
\([\,r D^{-1}-E(D^{-1})\,]_r=0\).
If \(H\) has a nonzero coefficient on a proper support \(T\),
take a minimal one. Then on that face it is \(b z_T\)
with \(b\ne0\), \(|T|\le r\), and \(T\ne\emptyset\).
Choose an axis \(i\in T\) after dividing out \(z_T\).
The coefficient of \(x^{r-|T|}\) in
\((1-a_i x)^{-2}\) is positive, contradicting (8).
Therefore \(H=b z_S\) for some \(b\).

Return to (6) on the full restricted support. Using
\([\,r/D'-(E(D'^{-1}))\,]_r=0\) and
\(ED'=ED+s\Delta\) gives
\[
   \left[z_S\left\{
        \delta\,\frac{ED-sD}{D(D')^2}
                    -\frac{cb}{DD'}
             \right\}\right]_r=0.                             \tag{9}
\]
To see the fraction in (9), subtract \(ED'/(D')^2\)
from \(ED/(DD')\); the difference is
\(\Delta(ED-sD)/(D(D')^2)\). Divide (9) by \(z_S\)
and restrict again to an axis \(i\). With \(u=r-s\ge0\),
the coefficient of \(x^u\) in
\[
   \frac{ED-sD}{D(D')^2}
       =\frac{-s+(s-1)a_i x}{(1-a_i x)^3}
\]
is \(-(u+1)(s+u/2)a_i^u\), whereas that of
\((DD')^{-1}\) is \((u+1)a_i^u\). Hence
\[
                         b=-\frac{L\,\delta}{2c}.            \tag{10}
\]

The next cancellation is symmetric in the two denominators.
From (10) and \(\nu/\delta=1+r/c\) we get
\[
 \frac{\nu-\delta G}{D'}
  =\frac{\delta}{2c}\frac{r(D+D')+ED+ED'}{DD'} .               \tag{11}
\]
Since
\[
 \frac{ED+ED'}{DD'}+E(D^{-1}+(D')^{-1})
       =\frac{\Delta^2(sD-ED)}{D^2(D')^2},
\]
the homogeneous part of degree \(r\) of (11) equals
\(\delta/(2c)\) times
\[
                 \left[\frac{\Delta^2(sD-ED)}
                                {D^2(D')^2}\right]_r.         \tag{12}
\]
For the displayed identity, subtract the two derivative
terms explicitly: the left side first reduces to
\(\Delta(D ED'-D' ED)/(D^2(D')^2)\), and the second
factor is \(\Delta(sD-ED)\).
The remaining Euler term on \(D^{-1}+(D')^{-1}\)
has zero degree-\(r\) contribution.

Because \(r\ge2s\), divide the claimed zero (12) by
\(\Delta^2=\delta^2 z_S^2\) and specialize to an axis.
For \(v=r-2s\ge0\), the relevant coefficient is
\[
 [x^v]\frac{s-(s-1)a_i x}{(1-a_i x)^4}
   =a_i^v\left\{s{v+3\choose3}-(s-1){v+2\choose3}\right\}>0.
\]
This contradicts (6). Thus (5) can never occur under (2).
All coefficients of \(D,U\) are determined, which proves both
the principal-minor and all-horizon assertions.

The proof is also an exact reconstruction prescription from an
explicit exact table. Once smaller supports are known, restrict to
a support \(S\) and treat the two missing top coefficients as
unknowns. The observed coefficient \(z_S z_i^r\) gives a nonzero
linear relation in them, by the calculation leading to (7);
comparison of two candidate choices cancels all other terms.
After eliminating one unknown, each coefficient equation from the
fixed layer is a univariate polynomial condition, obtained by
truncated formal division. When \(S\) is the full set, the
condition \(D(\mathbf1)=0\) fixes its top coefficient instead.
The preceding argument separates candidate polynomial pairs
without requiring that they arise from chains, because all
uses of positivity are in the known \(a_i,\pi_i\).
Thus one may select the unique common root in exact algebraic
arithmetic. We make no runtime claim in a compressed observation
model, no numerical stability claim, and no claim that \(P\)
itself is determined for every exceptional chain.

The location of the third support layer is algebraically visible.
For two multiaffine denominators differing only by
\(\delta z_S\), with arbitrary proper coefficients and
axis data (4) at a common ratio \(c\), prescribe
\(H=-L\Delta/(2c)\) and \(\nu/\delta=1+r/c\).
Then (11)–(12) show that the degree-\(L\) difference
vanishes for every fixed \(2s\le L<3s\) in this formal model,
with the transfer pair chosen for that \(L\). The analogous
comparison is nonzero at \(L=3s\).
These formal transfer pairs are not asserted to be realizable by
stationary Markov chains.

## 4. A linear lower bound from separated circulations

For \(d\ge6\), take a simple undirected cycle on \(d-2\)
vertices. Mark two disjoint portal edges so that, apart from
the two marked edges, the two corridors joining their endpoints
have lengths \(L_1,L_2\ge1\) differing by at most one.
Thus \(L_1+L_2=d-4\). Add one new vertex adjacent to each
endpoint of the first portal edge, and another for the second.
Each portal edge now lies in its own triangle, denoted \(A,B\).
The distance between the two triangle vertex sets is
\(h=\min(L_1,L_2)=\lfloor(d-4)/2\rfloor\).

Let the baseline matrix have value \(1/6\) in each direction
on each graph edge, diagonal \(1-\deg(i)/6\) at each vertex,
and zero elsewhere. It is symmetric and stochastic with
strictly positive diagonal. Put an oriented skew circulation
of size \(\epsilon=1/12\) on each triangle: add \(\epsilon\)
along its directed cycle and subtract \(\epsilon\) in the
opposite directions. Each vertex sees zero change to its
row and column sums, and all modified edges stay positive.
The resulting \(P\) and the matrix \(P'\) with only the
circulation on \(A\) reversed are irreducible, doubly
stochastic, and both have the same positive holding entries
and uniform stationary law.

Any walk that actually traverses an edge of both triangles
has at least \(h+2\) transitions: the two edge traversals and
a connecting path of length at least \(h\). For
\(L\le h+2=\lfloor d/2\rfloor\), walks have at most \(h+1\)
transitions and cannot do this. Among them, reverse every
walk that traverses an edge of \(A\), and leave every other
walk unchanged. This is an involution preserving visit counts.
A walk that does not use an edge of \(A\) has exactly the
same probability under the two chains. On walks that do,
there are no edges of \(B\); therefore reversing the walk
out of \(P\) gives the same probability in \(P'\), since
all used edges outside \(A\) are symmetric. The uniform
starting mass is unchanged. This proves equality of the
whole law \(F_L\) for each such \(L\).

On the other hand, take the principal submatrix on the
original cycle vertices, excluding the two new vertices.
In its determinant expansion every nontrivial permutation
cycle is a neighboring two-cycle or one of the two oriented
full cycles. There are no smaller simple cycles of length
at least three in the induced graph. The diagonal factors
and paired two-cycle weights are unchanged. Write \(u,v\)
for the forward and backward weights of the first marked
edge relative to the orientation of the outer cycle, and
\(w,x\) for those of the second. Both differences \(u-v\)
and \(w-x\) are nonzero. The sum of the two full-cycle
products changes by
\[
             \pm(1/6)^{d-4}(u-v)(w-x)\ne0 .
\]
Both full-cycle permutations have the same determinant sign,
so their change cannot cancel. This principal minor differs,
despite equality for every short horizon above. The
construction uses common zero off-diagonal entries; it is a
lower bound with strictly positive holding, not with all
transition entries strictly positive.

## 5. Three visits determine a generic chain

For a pair \(i,j\) write its symmetric stationary flow as
\(S_{ij}=\pi_iP_{ij}+\pi_jP_{ji}\) and its product as
\(T_{ij}=P_{ij}P_{ji}\). The first and pure coefficients of
\(F_3\) give \(\pi_i,a_i\) as before. For each pair,
\[
       [z_i^2z_j]F_3=a_i S_{ij}+\pi_i T_{ij},\qquad
       [z_i z_j^2]F_3=a_j S_{ij}+\pi_j T_{ij}.                \tag{13}
\]
These follow by sending the singleton symbol to an end
or to the middle of a three-letter walk. If \(a_i/\pi_i\)
are all distinct, (13) recovers \(S_{ij},T_{ij}\) for every
pair. In particular it gives the unordered set of the two
directed flow values through their sum \(S_{ij}\) and product
\(\pi_i\pi_j T_{ij}\). Let
\[
                       A_{ij}=\pi_iP_{ij}-\pi_jP_{ji}.
\]
This gives the absolute values of the skew entries.

For three distinct states \(i,j,k\), the coefficient of
\(z_i z_j z_k\) is the sum of six path weights. Group the
two reverse paths for each middle state. For example the
group with middle state \(j\) contributes
\[
       \frac{S_{ij}S_{jk}+A_{ij}A_{jk}}{2\pi_j}.
\]
After subtracting the known symmetric contributions,
the three terms are the signed products of the cyclic
edges \(ij,jk,ki\), with these positive denominators.
If the three absolute term sizes are positive and pairwise
distinct, the four possible values are distinct: for
positive \(u,v,w\) they are
\(u+v+w,\ u-v-w,\ -u+v-w,\ -u-v+w\).
The product of the three pair signs is \(1\).
Thus the coefficient specifies the three relative edge signs,
up to reversing all three. For \(d\ge4\), choose the sign on
\(A_{12}\); the triangles \(1,2,k\) determine all signs of
edges \(1k,2k\), then the triangles \(1,i,j\) give every other
edge. The opposite initial choice gives the stationary
time reversal \(P^*_{ij}=\pi_jP_{ji}/\pi_i\).
Each of these chains really has the same \(F_3\), by path reversal.
For a rational chain the magnitudes can be found by exact
rational square roots under the rational-output promise;
no real arithmetic stability is meant.

Here are the genericity details. On the strictly positive
stochastic parameter set, stationary masses are rational
functions of the transition entries by Cramer's rule,
with no vanishing denominator on this set. The forbidden
equalities become polynomial after clearing denominators,
including squared comparisons for the triangle sizes.
For any fixed triple of distinct states and \(d\ge4\),
the skew circulation space on the complete graph can
give the three edges of that triple arbitrary values:
use a fourth state to cancel the three row divergences;
its own divergence then also vanishes.
Start with a strictly positive symmetric baseline and
uniform \(\pi\), and add a sufficiently small such
circulation. This shows that the required unequal,
nonzero sizes on that triple are not identically forbidden.
The condition of unequal holding ratios is also nontrivial:
with uniform \(\pi\), take symmetric off-diagonal weights
\(b_i+b_j>0\) with distinct sufficiently small \(b_i\), and
complete the diagonals to give row sum one. The holding
probabilities are distinct for \(d\ge3\).
Each bad equality is therefore proper. The strictly positive
stochastic set is an open subset of affine space, so a finite
union of these proper polynomial zero sets is still proper.

At two visits the entire law consists of
\(\pi_i a_i\) on \(z_i^2\) and \(S_{ij}\) on \(z_i z_j\).
Changing the stationary flow matrix
\((\pi_i P_{ij})\) by a sufficiently small skew circulation
on a triangle preserves its row and column margins,
the diagonal, and the symmetric flows. It preserves strict
positivity and the two-visit law. A nonzero change in the
size of a skew entry changes the corresponding product
\(T_{ij}=(S_{ij}^2-A_{ij}^2)/(4\pi_i\pi_j)\), and hence
a principal minor. This argument works in the interior
for every \(d\ge3\), irrespective of the generic conditions
used for three visits.

For \(d=3\), all \(S_{ij}\) are determined even without the
ratio test: stationarity gives
\(\sum_{j\ne i}S_{ij}=2\pi_i(1-a_i)\), a nonsingular
three-equation system on the three unordered pairs.
Equation (13) then gives every \(T_{ij}\), with \(\pi_i>0\)
whether or not \(a_i=0\). The size-three principal minor
follows from \(D(\mathbf1)=0\).
In fact the three entries of any skew circulation on three
vertices have the same cyclic magnitude and orientation,
so all directed flows are determined up to simultaneous
reversal. For \(d=2\), stationarity and the pure terms of
\(F_2\) recover the diagonal and hence the entire matrix.
One visit only gives \(\pi\), which is not sufficient at
two states. This proves the exact small-size assertions
and completes the generic argument.

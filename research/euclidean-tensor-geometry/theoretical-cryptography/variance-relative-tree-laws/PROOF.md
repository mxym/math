# Variance-relative approximation of finite tree observation laws

A structured observation can have exponentially many exact outputs.
For rational tree evaluations we show that its law can nevertheless
be approximated by an explicit discrete law, with error scaled by
its own standard deviation rather than its maximum range. The
method uses the original exterior second moments to measure only
directions that the outside can see. Weighted centroid replacement
makes the global approximation a conditional expectation, and
provides an exact error certificate for the constructed coupling.

## 1. Model and theorem

Take an explicit finite rooted **occurrence** tree with zero, one, or
two ordered children per node, and finite state labels at each node.
A rule for a state fixes the child states, a rational nonnegative
weight, and respectively a rational vector, a rational linear map,
or a rational bilinear map as appropriate. Rule labels remain
distinguishable even when their coefficients coincide. A run
chooses compatible rule labels, starting from the distinguished root
state, and evaluates them to a rational output vector Z. Give each
run weight equal to the product of its rule weights, and normalize
over complete runs of positive weight. This is not an implicit
shared-circuit model in which a random occurrence can enter twice.
The integer m is the number of occurrence nodes; all coordinate
spaces carry their usual real coordinates. If total mass is zero,
report that no probability law is specified.

A constrained finite-domain problem may give this model by a bag
tree with a fixed local product order. The run weight can encode any
local rational nonnegative weight tables as well as hard constraints.
Only the explicit grammar length L, including rule/state lists and
all rational tables, is used in the bound below.

Let \(0<\varepsilon\le1\) be rational. There is a deterministic
algorithm returning an explicit rational discrete law \(\widehat\mu\)
with the same mean as the law \(\mu\) of Z, plus a rational number
\(\Delta\ge0\), such that
\[
 W_2(\mu,\widehat\mu)^2\ \le\ \Delta
 =\operatorname{tr}\big(\operatorname{Cov}(Z)
                       -\operatorname{Cov}(\widehat Z)\big)
 \ \le\ \varepsilon^2\,\operatorname{tr}\operatorname{Cov}(Z).
 \tag{1}
\]
The middle expression is exactly the squared error of the algorithm's
coupling, not necessarily the squared optimal transport distance.
The covariance difference is positive semidefinite, and every
integrable convex test function has expectation under
\(\widehat\mu\) at most its expectation under \(\mu\).

The bit running time, and the largest number of representative values
per state, are bounded by
\[
 \operatorname{poly}\big(L,\operatorname{bits}(\varepsilon),
            (1+\lceil\sqrt m\rceil/\varepsilon)^{h+1}\big),
 \tag{2}
\]
where h is the computable maximum observable row rank on the reachable
inside spans of the uncentered problem, as defined below. The exponent
h+1 can be replaced by h if the guarantee is expressed relative to
\(\mathbb E\|Z\|^2\) instead of centered variance. There is no dependence
on the number of distinct exact observations or their largest absolute
magnitude except through explicit coefficient bit length. For fixed h,
this is fully polynomial in input length and \(1/\varepsilon\). It
is neither an exact fibre counter nor a total-variation approximation.

## 2. The exterior metric, computed once on the original law

Discard zero-weight rules, unproductive states, and states that cannot
occur in a complete run. For any remaining state s at occurrence t,
condition on its presence. The weighted inside and outside choices
are independent: they are a Cartesian product because the specified
state is their only compatibility condition, and their weights
multiply. The outside choice induces a linear context C taking
the inside vector X to the original root output \(CX\).
It is linear because no occurrence is duplicated. Put
\[
 G_{t,s}=\mathbb E_{\rm outside\mid s}(C^\mathsf T C),\qquad
 \|x\|_{t,s}^2=x^\mathsf T G_{t,s}x.
 \tag{3}
\]
The matrices are positive semidefinite. On the reachable inside real
span \(U_{t,s}\), the rank of this seminorm equals the rank of all
original exterior rows restricted to U: a zero squared norm means
every positive-probability context sends the vector to zero.
Let h be the maximum of those ranks. The original weighted inside
second moment matrix \(H_{t,s}\) has range U, so the rank can
also be computed as \(\operatorname{rank}(G_{t,s}H_{t,s})\).

These quantities, the mean and the second moment of the original
root output are computable by polynomial-bit tensor messages.
Use unnormalized totals: inside messages carry total mass, sum
of weighted vectors, and \(\sum w X X^\mathsf T\). Through a fixed
rule, tensor multiplication of the two independent child moment
sums yields the second moment at a bilinear gate; a linear map
acts on both factors, and rule weights multiply the corresponding
message once. Add over the disjoint rule choices. Outside messages
carry outside mass and \(\sum w C^\mathsf T C\), starting at the
root with mass one and the identity. For a child's outside message,
sum over every compatible parental choice, contract its double
outside form against the other child's double inside form and
the two copies of the parent bilinear table, and multiply by
the rule weight. For a unary rule pull back its linear form in
each factor. Summing over the sibling choice yields this formula
since the parent exterior and that sibling are independent given
the rule and child state. Divide the computed double outside sum
by its positive outside mass to obtain (3). A state with all-zero
outputs is distinct from a zero-mass state.

For the centered version, compute the original mean \(\bar z\)
first. Append a homogeneous coordinate 1 to every actual
inside vector. For a unary gate transport this coordinate unchanged;
for a binary gate multiply the two extra coordinates. Immediately
at the root read out \(z-\bar z\,t\), where t is the homogeneous
coordinate. This is still an explicit rational tree of the same
occurrences (the final fixed linear readout can be absorbed into
each root rule). On any actual evaluation the coordinate t is 1,
and conditional means preserve it. Each centered exterior row
is an uncentered exterior row promoted to the extended space,
minus a fixed multiple of the extra-coordinate functional.
Thus the rank on the augmented inside span is at most h+1.
We may now prove the uncentered RMS statement for that centered
computation, adding the known mean back at the end.

## 3. Clustering by relative exterior energy

Process the occurrences bottom-up, replacing an occurrence and
its processed descendants by a finite table of class labels,
each with its positive unnormalized mass and one vector.
At occurrence t and state s, form the candidate atoms by taking
each local rule and ordered tuple of currently stored child
labels, and evaluating its map on their representative vectors.
Their masses multiply together with the rule weight. Keep
different candidates as disjoint sets of inside choices even
when their numerical values agree.

Let \(q=\lceil\sqrt m\rceil\) (computed as an integer)
and \(\tau=\varepsilon/q\). Cluster the candidates for each state
using its **original**, unchanging seminorm in (3).
All norm-zero candidates form one class. For each integer j,
group the rest into shells \(4^j\le\|x\|_{t,s}^2<4^{j+1}\).
Within one shell make a greedy net of seeds in the candidate
set, adding an unassigned candidate as seed if it is not within
distance \(\tau\,2^j\) of any existing seed. Allocate every
candidate to an eligible seed; allocate ties in a fixed order.
These decisions are exact rational comparisons of squares.
For a finished class, store its total mass and its **weighted
centroid** R, not its seed. A centroid minimizes the weighted
average of squared seminorm errors on that class; this follows
by expanding the squared form and using that the mass-weighted
sum of differences from the centroid is zero. Hence on the
finite candidate distribution at state s,
\[
 \mathbb E_{\rm in} \|X-R(X)\|_{t,s}^2
 \ \le\ \tau^2\,\mathbb E_{\rm in}\|X\|_{t,s}^2.
 \tag{4}
\]
For any candidate the seed error is at most \(\tau^2 4^j\),
which is at most \(\tau^2\|X\|_{t,s}^2\), so the estimate holds
without a lower bound on the norm sizes. The centroid need
not itself stay in the same shell.

All candidates live in U, as proved below. In the Euclidean
quotient of this space by the nullspace of G, a shell's seeds
have norm at most \(2^{j+1}\) and separation greater than
\(\tau 2^j\). Disjoint balls of half the separating radius
lie in the corresponding larger ball; comparing volumes gives
at most \((1+4/\tau)^{h_{t,s}}\) seeds in a shell, with h_{t,s}
the rank after centering if centering is used. This proof uses a
Euclidean factorization of the quadratic form, but the algorithm
does not compute a square root of its matrix. The norm-zero
shell needs just one class.

## 4. Why the centroid process is a reverse martingale

Work on the original finite run probability space; its probability
weights are never changed. At any time the maximal processed
subtrees are a frontier. Expose the original rules outside those
subtrees and, for each subtree on the frontier, only its state
and current class label. The resulting information is a
sigma-algebra \(\mathcal F_j\) after j replacements. Processing
the next node loses information, since its new class is a
function of its own exposed local rule and the old child
class labels. Hence
\(\mathcal F_0\supseteq\mathcal F_1\supseteq\cdots\supseteq
\mathcal F_m\), where j=0 exposes the whole run.

For fixed exposed information, the conditional laws of the
hidden choices in different frontier subtrees are independent.
The consistency constraints have already been determined by
the exposed rules and states; the additional class label in a
frontier subtree is a condition on its own hidden choices only.
The probability of each such completion factors by the subtrees.
Therefore the conditional mean of the original root output
is calculated by putting the conditional mean vector at
every frontier slot and evaluating the exposed tree above it.
Each exposed operation is linear in a hole, and bilinearity
and independence allow the expectation to pass through each
product. This also proves by induction that every momentary
candidate vector in Section 3 is the conditional mean of the
actual original inside vector given the candidate's finer
inside event: at the new node evaluate the fixed rule on the
conditionally independent child mean values. Summing their
normalised conditional means with their exact cell masses
then gives the new class centroid. In particular the vectors
belong to U, and the output after j replacements is
\[
 Z_j=\mathbb E[Z\mid\mathcal F_j].
 \tag{5}
\]

At one replacement, fix t and condition on its state s.
The exposed outside information depends only on the actual
outside choice. Its induced current exterior map is
\(\widetilde C=\mathbb E[C\mid\text{outside exposure},s]\).
Indeed the exterior contains independent frontier slots and
occurrence linearity lets us substitute their conditional mean
vectors just as in (5). The difference \(X-R(X)\) of the
inside candidate and new centroid depends only on the inside
choice at s. It is independent of that outside exposure and
of the original C conditional on s. By conditional Jensen,
\[
 \mathbb E[\widetilde C^\mathsf T\widetilde C\mid s]
 \preceq \mathbb E[C^\mathsf T C\mid s]=G_{t,s}.
\]
It follows using (4) that
\[
 \mathbb E[\|Z_{j-1}-Z_j\|^2\mid s]
 \le \tau^2\,\mathbb E[\|X\|_{t,s}^2\mid s].
\]
Also X is a conditional average of the original inside vector
\(X_\mathrm{raw}\), so the right-hand expectation is at most
\(\mathbb E[\|X_\mathrm{raw}\|_{t,s}^2\mid s]
=\mathbb E[\|Z\|^2\mid s]\), by (3) and independence.
Thus each replacement loses at most
\(\tau^2\,\mathbb E\|Z\|^2\) in **squared** mean error.
This is why recomputing the exterior seminorm after compression
is not needed for centroid replacement.

The reverse martingale differences are pairwise L2-orthogonal:
for j<k the k-th difference is measurable with respect
to \(\mathcal F_j\), and the j-th difference has conditional
mean zero there. Consequently
\[
 \mathbb E\|Z-Z_m\|^2
 =\sum_{j=1}^m\mathbb E\|Z_{j-1}-Z_j\|^2
 \ \le\ m\tau^2\,\mathbb E\|Z\|^2
 \ \le\ \varepsilon^2\mathbb E\|Z\|^2.
\]
The same quantity is exactly
\(\mathbb E\|Z\|^2-\mathbb E\|Z_m\|^2\) by (5) and orthogonal
projection. The law of \(Z_m\) is the final finite table,
normalizing its masses. Its mean is \(\bar z\), and
\(\operatorname{Cov}(Z)-\operatorname{Cov}(Z_m)
=\mathbb E[(Z-Z_m)(Z-Z_m)^\mathsf T]\).
This gives the claimed rational certificate and convex-order
statement by (5) and Jensen. Apply it to the centered readout
from Section 2 for (1). If the variance is zero then the
coupling has zero error and the output is exact.

## 5. Bit size, interpretation, and a failed shortcut

Let B clear the rational denominators of all rules and vectors,
including their weights. Every raw inside or outside value is
a polynomial sum of at most exponentially many products, and
each term uses at most one coefficient from each occurrence.
All denominator exponents and logarithms of absolute values
are polynomial in L. The weighted sums over arbitrary
subsets of inside or outside choices also have uniform bit
bounds: the denominators divide an appropriate fixed
polynomial power of B and the number of complete runs has
logarithm bounded by the sum of logs of per-node rule counts.
The same applies to doubled products for the Grams. In
particular a conditional mean over any nonempty positive-mass
cell is a ratio of two such rational objects with bit
length polynomial in L, independent of the preceding number
of replacements. Every stored weight, candidate value, and
centroid is exactly such a quantity. Centering uses a rational
mean computed from the same one-layer moments and does not
change the estimate.

Hence every nonzero squared norm used to locate a dyadic
shell has numerator and denominator of polynomial bit
length. Its shell index has polynomial absolute magnitude,
and can be found by exact comparisons of powers of two.
The number of different shells in a state is at most polynomial
in L. The cost of greedy allocation is polynomial in the
number of candidate atoms and their bit lengths; at a binary
rule the candidates are a pair product of two bounded
frontier summaries. Temporary arithmetic has polynomial bit
size in the same parameters. Combining the shell count and
packing estimate proves (2).

As a corollary, for a Borel event A and any d>0 let
\(A_{-d}=\{x:\operatorname{dist}(x,A^c)>d\}\) and
\(A^{+d}=\{x:\operatorname{dist}(x,A)\le d\}\). The explicit
law gives the pair of bounds
\[
 \widehat\mu(A_{-d})-\Delta/d^2
 \le \mu(A) \le \widehat\mu(A^{+d})+\Delta/d^2
\]
by Markov's inequality for the squared coupling distance.
These can be evaluated exactly for events whose neighborhoods
can be tested at rational points (for example halfspaces with
rational thresholds, using squared comparisons). No accuracy
for a point count without a margin is asserted.

Storing the selected seeds *instead* of centroids invalidates
the argument for using the original exterior metric. For
example take two independent vectors each equal to e_1 except
with probability \(p=1/(16M^4)\), when it is \(e_1+Me_2\),
and observe their dot product. In the original conditional
outside metric for either leaf the squared distance between
those two values is \(M^4p=1/16\); the two original squared
norms are 1 and \(1+(2M^2+M^4)p\), both in the same shell
for integers \(M\ge1\). For threshold \(\tau=1/4\) selecting
the rare value as seed for both leaves can replace both
values by the rare vector, yielding deterministic output
\(1+M^2\). Originally the output differs from 1 with probability
only \(p^2\), and the squared error of that deterministic law
is \(M^4(1-p^2)\), far larger than the original second moment.
The seed example involves no dependence in the raw input;
the missing ingredient is the conditional expectation property.
The proof here uses those seeds only to assign cells and then
stores their weighted centroids.

# Few scalar observation values do not imply fixed-parameter fibre counting

A small final range is a useful parameter, but it is not sufficient by
itself for fixed-parameter tractability when the internal vector dimension
is unbounded. This already occurs for a path of independently chosen
diagonal matrices and a scalar linear readout.

## 1. Model and result

At each position j choose one matrix from an explicit finite list
\((D_{j,v})_v\). List labels are different representations even if their
matrices agree. Multiply the chosen matrices and take a specified rational
linear functional of the product as the scalar observation. A fibre
count counts labelled choices, not distinct matrices. Let L be the input
bit length, and let r be the actual number of distinct observations
(or a supplied upper bound when stated).

For this problem, deciding whether a specified value is attained is
W[1]-hard with parameter r. Computing its exact count is #W[1]-hard.
Under ETH, neither can be done in time \(f(r)L^{o(r)}\) for arbitrary
computable f. These conclusions hold even for commuting diagonal
\(\{0,1\}\)-matrices and the unweighted trace readout. If signed rational
readouts are allowed they also hold for all matrices strictly positive
on their diagonal and invertible. No graph is encoded in the constraint
width: the choices at the different positions are entirely independent.

In contrast, with rational scalar observations, an \(L^{O(r)}\) bit
algorithm gives the full exact distribution without a supplied bound r.
This also holds for explicit rational finite occurrence trees of linear
and bilinear operations with locally compatible finite states. This
shows linear order of the exponent in the support parameter under ETH;
it is not a lower bound for all additional structural parameters.

## 2. A clique encoded by passing positions, not passing edges

For a simple undirected graph G on n vertices and 1<=k<=n, choose k labelled role
variables \(v_1,\ldots,v_k\) independently in V(G). Use a diagonal coordinate
for each pair (i,u) with \(1\le i\le k\) and \(u\in V(G)\). For the matrix
selected at position j, its entry at coordinate (i,u) is
\[
 (D_{j,v_j})_{i,u} =
 \begin{cases}
   1[v_j=u],&j=i,\\
   1[\{v_j,u\}\in E(G)],&j\ne i .
 \end{cases}
\]
After multiplying all k matrices, the coordinate equals one exactly when
\(v_i=u\) and every other chosen vertex is adjacent to u. For each role
i at most one coordinate can equal one. Its contribution to the trace is
one exactly when that role passes all its adjacency tests. The scalar
observation is therefore in \(\{0,\ldots,k\}\). It equals k exactly when
all pairs of distinct roles chose adjacent vertices, which also implies
that these vertices are different (the graph has no loops). The fibre
multiplicity at k is \(k!\) times the number of unordered k-cliques.
With disjoint role domains in the multicoloured clique problem, the same
construction is parsimonious: a colourful clique has one ordering
by its colours.

The dimension kn and all explicit matrix lists have polynomial size.
Even a dense listing of every off-diagonal zero is polynomial. This is
a parameterized reduction from clique (or, for counts, multicoloured
clique), with output support parameter at most k+1, linear rather than
quadratic in k. W[1]- and #W[1]-hardness follow from the standard hardness
of those source problems (one may divide by k! if starting from the
uncoloured counting problem). We use \(f(k)n^{o(k)}\) clique
intractability under ETH. If there were a fibre algorithm with
\(f(r)L^{g(r)}\) time where \(g(r)=o(r)\), the reduction would give such
a forbidden clique algorithm: replace f by its maximum up to k+1 and
use \(\max_{t\le k+1}g(t)=o(k)\). This proof treats r as the actual
parameter of an algorithm that need not be given its exact value, or
as an arbitrary supplied upper bound. In the latter case give k+1.

There is also a counting hardness statement when the **exact** r is
given as part of a promise. Append an independent final selector with
one actual branch and k+1 dummy branches. Enlarge the diagonal matrices
with a dummy block of size k+1 on which every old position is the
identity. In the actual selector choice preserve the old block and
kill the dummy block; in dummy choice t kill the old block and select
a single designated dummy coordinate. A fixed linear readout is the
old trace plus the dummy coordinate labels 0,...,k as coefficients.
Then all k+1 scalar outputs are known to occur. Additively subtract
\(\prod_j|V_j|\) from the count at k to recover the original count;
here V_j is the domain at position j. For an unweighted trace version,
use a dummy block of size k, and selector t keeps precisely the first t
dummy coordinates, so its trace is t for all 0<=t<=k. The input increases
only polynomially and all matrices remain idempotent 0/1. Empty role
domains are handled in the reduction as trivial no-instances, so the
dummy counts are positive. The exact r is k+1 irrespective of G.
This padding is for the count hardness; one must not use it for
the decision hardness because it deliberately fills every fibre.

## 3. Invertible factors with a signed scalar readout

Singular factors are not necessary for the compression responsible
for hardness. Replace each coordinate (i,u) by k+1 coordinates indexed
by integer \(\lambda=1,\ldots,k+1\). At each position put 1 in such
a coordinate if the old binary predicate holds and \(\lambda\) if it
does not. Each new matrix is diagonal with positive integer entries.
If the coordinate failed b times over the k positions, its product
is \(\lambda^b\). Set \(c_\lambda=(-1)^{\lambda-1}\binom{k+1}{\lambda}\).
Then for \(0\le b\le k\)
\[
 \sum_{\lambda=1}^{k+1}c_\lambda \lambda^b=1[b=0].
\]
This is the finite-difference identity for a polynomial of degree at
most k, with the \(\lambda=0\) term returned to the other side
(and \(0^0=1\)). The linear readout using c_\lambda on every replica
block reproduces the original scalar, its full range and all
multiplicities. The readout coefficients have O(k) bits.
This is compatible with efficient cancellation for an **entire**
invertible product: the observable here is a noninjective scalar
functional of that product, not the product itself. No assertion
of hardness for an unweighted trace with positive factors is made.

## 4. Matching exponent order for rational scalar outputs

Consider the more general explicit finite occurrence-tree model.
A rule at an occurrence chooses the child states and a rational
constant vector, linear map or bilinear map as appropriate. Start
a fixed root state; each compatible run contributes one count.
Let d be the maximum internal coordinate dimension, assumed positive
since zero-dimensional intermediate spaces can be treated as one
constant formal coordinate. For each j>=0 compute the exact tensor
\[
 M_{t,s,j}=\sum_{\text{runs below }(t,s)} X^{\otimes j}.
\]
The convention for j=0 is the scalar count. A leaf sums powers of
its local alternatives; a unary map acts in all j copies; at a
binary rule, pair the two child tensors and apply the bilinear map
in each of the j factors. Independence of the child runs for a
fixed rule is what factors the summation. Distinct rules sum.
A direct tensor implementation uses d^{O(j)} entries and operations
per stage. For fixed j all coordinates have polynomial bit length
in L and j: a doubled or repeated expansion uses each rational
coefficient at most j times per occurrence; there are at most
exponentially many runs with logarithmic count polynomial in L;
term counts for the tensor contractions similarly have logarithms
polynomial in L and j. Clearing input denominators once and taking
a polynomial power shows no denominator accumulation from joins.
This is exact arithmetic, not a sampling algorithm.

At the root let \(m_j=\sum_y n_y y^j\) be the scalar moment,
where \(n_y\) is the number of runs at y. If \(m_0=0\), return
empty. Otherwise guess D>=1 and compute up to order 2D. The matrix
\(H_{D+1}=(m_{i+j})_{0\le i,j\le D}\) is a Gram matrix over the reals
of rows of a Vandermonde matrix weighted by the square roots of
the positive counts. Its rank is \(\min(D+1,r)\).
If rank is D+1, prove r>D and double D. Otherwise r is exactly its
rank. Solve the standard r-by-r Hankel recurrence to obtain the
monic squarefree polynomial vanishing exactly at the r values;
it is the product over those values because the leading r-by-r
Vandermonde pairing is nonsingular. Factor over Q (all observed
values here are rational), and solve the Vandermonde linear system
at orders 0,...,r-1 for the exact n_y. The largest D is at most
2r and the rational linear operations are polynomial in the
available moment sizes. Thus the bound is \(L^{O(r)}\), and
one can recover ranks by prefix restriction and repeated counting
if needed. This upper bound uses positivity of the real Gram
for support discovery; no unmodified complex rank test is claimed.

The tensor powers are the usual transfer of a weighted tree
definition to moments. The new issue isolated here is the extent
to which the *actual output support* can replace internal
structural parameters. For fixed observable quotient dimension,
a complementary finite-context compiler can be better. The
two bounds can also be run in parallel and the earlier exact
answer used (only a polynomial simulation overhead is needed).
No quantification over cryptographic schemes or arbitrary
real-world representations is intended.

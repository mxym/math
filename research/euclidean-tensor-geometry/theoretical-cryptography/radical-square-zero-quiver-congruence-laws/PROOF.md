# Finite congruence laws for radical-square-zero quivers and circular complexes

## Part I. Arbitrary quivers with all products of length two zero

### I.1. Setting and statements

Fix a finite directed multigraph \(Q\) (loops and parallel arrows are
allowed) and nonnegative vertex dimensions \(n=(n_v)\). Let
\(R_L=O/(\pi^L)\) for a discrete valuation ring \(O\) with residue
field of cardinality \(q\). A level-\(L\) representation means a
tuple of maps \(d_e:R_L^{n_u}\to R_L^{n_v}\) for arrows \(e:u\to v\),
with
\[
                 d_f d_e=0\quad\text{for every composable pair }(e,f).
\]
In particular, both orders of any pair of loops at one vertex,
including a repeated loop, are constrained. Let \(N_L\) be the
number of tuples, not the number of simultaneous similarity
classes, and set \(N_0=1\). The same finite statements apply at
levels up to the length of any finite commutative chain ring.
No choice of coefficient field, unramifiedness or lower bound on
residue characteristic is imposed. The scheme uses these exact
equations; we do not add, for example, characteristic-polynomial
equations to force the reduced support.

The invariant governing the count is the type of the total
incoming image
\[
 U_v=\sum_{e:u\to v}\operatorname{im}(d_e)\ \subseteq R_L^{n_v}.
\]
Write its sorted elementary lengths, including zero summands, as
\(\ell_{v,i}\in[0,L]\), and let \(a_{j,v}\) be the number of lengths
at least \(j\) for \(1\le j\le L\). Thus the vectors form a decreasing
sequence \(n\ge a_1\ge\cdots\ge a_L\ge0\) coordinatewise, and
\(a_{L+1}=0\). Define, for \(0\le a,b\le n\),
\[
 \sigma_v(b)=\sum_{e:u\to v}(n_u-b_u),\qquad
 F(a,b)=\sum_v a_v(n_v-a_v+\sigma_v(b)).
\]
Every arrow is counted with its own label in the sum. Use
\(g_j=\prod_{i=1}^j(1-q^{-i})\), \(g_0=1\). Put
\[
 \Xi(a)=\prod_v \frac{g_{n_v}}{g_{n_v-a_v}},\qquad
 \Phi(a,c\mid b)
    =\prod_v\frac{1}{g_{a_v-c_v}}
          \prod_{i=c_v}^{a_v-1}(1-q^{\,i-\sigma_v(b)})
       \quad (0\le c\le a\le\sigma(b)).
\]
An empty product has value 1. If an \(a_j\) violates
\(a_j\le\sigma(a_{L+1-j})\), its full profile is impossible.
Otherwise its exact cardinality is
\[
 \Xi(a_1)\prod_{j=1}^L
 \left[q^{F(a_j,a_{L+1-j})}
        \Phi(a_j,a_{j+1}\mid a_{L+1-j})\right].                 \tag{I.1}
\]
All factors are strictly positive on this domain.

Define a finite state set
\[
 \mathcal X=\{(a,b):0\le b\le a\le n,\
                      a\le\sigma(b),\ b\le\sigma(a)\}.
\]
For \(x=(a,b)\) and \(y=(c,d)\), put \(x\rightsquigarrow y\) when
\(b\le d\le c\le a\). This is the nesting order, with repetitions
allowed. Let \(H(x)=F(a,b)+F(b,a)\), \(H_*=\max_{x\in\mathcal X} H(x)\).
Call states attaining \(H_*\) critical, and let \(\beta_*\) be one
less than the largest number of critical states on a strict
nesting chain. The zero state is feasible, and every feasible state
can start or end a profile of either parity. The following hold.

* The entire finite count and type law are given by (I.1), or
  equivalently by a fixed finite triangular transfer in §I.3.
  Its diagonal consists of the positive weights \(q^{H(x)}\).
  The generating function in \(L\) is rational, in fact over
  \(\mathbb Q(q)\) with \(q\) treated as an indeterminate.
* At fixed \(q,Q,n\) the leading finite count is
  \[
       N_L\sim A_{L\bmod2}\,L^{\beta_*}q^{(H_*/2)L},
       \qquad A_0,A_1>0.                                      \tag{I.2}
  \]
  The constants are explicit in §I.4. Under a uniform solution,
  when the two-sided profile is read from outside to the middle,
  its strict skeleton converges to the given positive mixture.
  Conditioned on a leading skeleton, normalized critical loop
  times converge to a uniform simplex, and noncritical loop times
  to independent geometric distributions, independent of that simplex.
* For the actual equation scheme over an algebraically closed
  field, in every characteristic the respective \((L-1)\)-jet
  dimensions, denoted by \(J_L\), are
  \[
  J_{2m}=mH_*,\qquad
  J_{2m+1}=
      \max_{\substack{x=(a,b)\in\mathcal X\\
                      b\le u\le a,\ u\le\sigma(u)}}
                   \big(mH(x)+F(u,u)\big).                  \tag{I.3}
  \]
  Set \(J_0=0\) formally. The log canonical threshold in
  characteristic zero is \(\sum_{e:u\to v}n_u n_v-H_*/2\)
  (zero if all the equations vanish identically).

Part II gives a second mechanism for circular and ordinary
complexes, in terms of the intrinsic residue-rank cancellation
history rather than the incoming-image Smith profile. It
also handles independent products of such relation components
when only the stated subset of length-two pairs is constrained.

### I.2. From incoming images to exact surjections

For fixed submodules \(U_v\), all incoming maps into \(U_v\)
must jointly span \(U_v\) and all outgoing maps from \(v\)
must kill \(U_v\). This is exactly the set of independent
surjections, one for each target,
\[
             \bigoplus_{e:u\to v} R_L^{n_u}/U_u
                             \ \twoheadrightarrow\ U_v.       \tag{I.4}
\]
An individual map is its relevant summand map, followed by the
inclusion. Every representation determines its \(U_v\) uniquely;
conversely (I.4) implies all products vanish and yields the specified
images. This remains literal for a loop: its source quotient
and target submodule are already fixed before choosing the map.

First, the number of submodules \(U\subset R_L^n\) of type
\((\ell_i)\), with columns \(a_j=\#\{\ell_i\ge j\}\), is
\[
 q^{\sum_j a_j(n-a_j)}
     \frac{g_n}{g_{n-a_1}\prod_{j=1}^L g_{a_j-a_{j+1}}}.        \tag{I.5}
\]
This is the rectangular-ambient Birkhoff count; a short
direct proof also works in all the rings here. Smith reduction
gives a single \(\mathrm{GL}_n(R_L)\) orbit with representative
\(\bigoplus_i \pi^{L-\ell_i}R_L e_i\). An invertible matrix \(B\)
preserves this submodule if and only if \(B_{ij}\) lies in
\(\pi^{\max(0,\ell_j-\ell_i)}R_L\). Indeed these conditions
give inclusion of the two submodules, and equality follows
from equal cardinality. Among all matrices the conditions
cost \(q^{\sum_{i,j}\max(0,\ell_j-\ell_i)}
     =q^{\sum_j a_j(n-a_j)}\), where each unit of positive
difference is counted by one column layer. Modulo \(\pi\)
the constrained entries are exactly a block triangular pattern
in the blocks of equal lengths. The block sizes are \(n-a_1\)
and \(a_j-a_{j+1}\) for \(1\le j\le L\). The remaining entries
reduce independently uniformly. The conditional probability of
invertibility is the product of the \(g\)'s at the block sizes.
Divide \(|\mathrm{GL}_n(R_L)|=q^{Ln^2}g_n\) by the resulting
stabilizer count to obtain (I.5).

Second, the quotient \(R_L^n/U\) has lengths \(L-\ell_i\),
so its \(j\)th column is \(n-a_{L+1-j}\). Thus the \(j\)th
column length of the source in (I.4) is
\(s_j=\sigma_v(a_{L+1-j})\), for the fixed target \(v\).
Let \(b_j=a_{j,v}\) be the target columns in this paragraph.
For cyclic summands of lengths \(s,t\), a homomorphism has
\(q^{\min(s,t)}\) choices. It induces a uniform entry on
the target top modulo \(\pi\) if \(s\ge t\), and a forced
zero entry if \(s<t\), because a source of length \(s<t\)
is sent into \(\pi^{t-s}\) times the target. Therefore the
full module has \(q^{\sum_j b_j s_j}\) homomorphisms, and
their eligible top entries are independent uniform coordinates.
Nakayama says surjectivity is precisely full row rank on the
target top. Read the target rows in decreasing order of their
lengths. A row of length \(j\) is uniform on \(s_j\) eligible
source coordinates and all earlier rows are supported there.
For the group of \(b_j-b_{j+1}\) such rows the successive
conditional probabilities are \(1-q^{i-s_j}\) for
\(i=b_{j+1},\ldots,b_j-1\). If some \(b_j>s_j\), the
\(b_j\) rows of lengths at least \(j\) lie in too small a
space, so surjectivity is impossible. Otherwise all these
probabilities are positive. This establishes the exact
surjection factor, including zero source or target.
Multiplying over targets and using (I.5) at all vertices
gives (I.1), with the indicated \(F\) and \(\Phi\).

### I.3. Reflecting the profile

For \(L=2m+b_0\) with \(b_0\in\{0,1\}\) and \(m\ge1\),
pair the columns \(a_j,a_{L+1-j}\) for \(1\le j\le m\),
taken in this order from the outside in. Call the first
member of a pair its left column and the second its right
column. Feasibility of (I.1) is exactly membership of each
pair in \(\mathcal X\), nesting at each step, and, for odd
\(L\), one center \(u\) between the two innermost columns
with \(u\le\sigma(u)\). The inequalities and transitive
nesting are all necessary and sufficient.
For any \(x=(a,b)\in\mathcal X\), the center \(u=b\) is
feasible, since \(b\le\sigma(a)\le\sigma(b)\).
It follows in particular that all allowed starts and ends are
positive for both parities.

The initial row \(I\), matrix \(M\), and end vectors \(V_i\)
are as follows:
\[
\begin{split}
 I(a,b)&=\Xi(a)\Phi(b,0\mid a)\,q^{H(a,b)},\\
 M\big((a,b),(c,d)\big)
   &=q^{H(c,d)}\,\Phi(a,c\mid b)\Phi(d,b\mid c)
       \quad((a,b)\rightsquigarrow(c,d)),\\
 V_0(a,b)&=\Phi(a,b\mid b),\\
 V_1(a,b)&=\sum_{\substack{b\le u\le a\\ u\le\sigma(u)}}
               q^{F(u,u)}\Phi(a,u\mid b)\Phi(u,b\mid u).
\end{split}
\]
Set \(M(x,y)=0\) when nesting fails. To see the indexing,
the step \((a,b)\to(c,d)\) pays the left transition
\(a\to c\) with reflected column \(b\), and the right
transition \(d\to b\) with reflected column \(c\).
The very last right column \(b\) of the outermost pair
still transitions to \(0\), paid in \(I\).
The innermost gap is exactly \(V_0\) or \(V_1\).
Thus no \(\Phi\) factor is lost or repeated:
\[
       N_{2m+b_0}= I M^{m-1} V_{b_0}\qquad(m\ge1).             \tag{I.6}
\]
At \(L=1\) one uses (I.1), with the only column its own
reflection. The ordinary generating function is
\[
      1+z N_1+z^2 I (1-z^2 M)^{-1}(V_0+z V_1).
\]
Here \(1\) in \(1-z^2M\) denotes the identity matrix.
The matrix is triangular in any linear extension of the partial
order. Since \(\Phi(a,a\mid b)=1\), its diagonal is \(q^{H(x)}\)
as asserted. There are at most \(\prod_v(n_v+1)^2\) states,
independent of \(L\); this is an explicit fixed-dimension
description, not a uniform claim of polynomial size as \(Q,n\)
vary.

### I.4. Leading constants, conditional law, and a branching example

Track the strict skeleton \(p=(x_0,\ldots,x_s)\) by ignoring
loops in a length-\((m-1)\) walk. Its skeleton weight at
parity \(b_0\) is \(B(p)=I(x_0)V_{b_0}(x_s)
\prod_{j<s}M(x_j,x_{j+1})\), and the remaining weight of
loop counts \(k_i\ge0\) with \(\sum k_i=m-1-s\) is
\(\prod q^{H(x_i) k_i}\).
Let \(\Lambda=q^{H_*}\). A skeleton with no critical state
is exponentially negligible relative to \(\Lambda^m\) times
any fixed polynomial factor. For a skeleton with \(u\) critical
states, at fixed noncritical counts the number of critical
loop allocations is
\(\binom{m-1-s-\sum_{\rm noncritical}k_i+u-1}{u-1}\),
or zero when the available total is negative. Divide by
\(m^{u-1}\) and dominate by a constant times the summable
geometric product for the noncritical counts. The limit after
summing is \(1/(u-1)!\) times their geometric normalizers.
Therefore the coefficient of \(m^{\beta_*}\Lambda^m\) equals
the sum of the following positive weights, over the skeletons
with exactly \(u=\beta_*+1\):
\[
 W_{b_0}(p)=
 \frac{B(p)\Lambda^{-s-1}}{\beta_*!}
 \prod_{i:H(x_i)<H_*}(1-q^{H(x_i)}/\Lambda)^{-1}.
\]
All feasible transitions and boundaries are positive, so at
least one maximal skeleton contributes. This proves (I.2) with
\[
           A_{b_0}=2^{-\beta_*}q^{-b_0 H_*/2}\sum_p W_{b_0}(p).
\]
The normalized skeleton weights are exactly proportional to
\(W_{b_0}(p)\). The same domination gives the conditional
product of geometric masses at noncritical states with parameters
\(1-q^{H(x_i)}/\Lambda\). Given those integer counts, all
critical allocations with the remaining total are equally
likely; their grid Riemann sums converge to uniform measure on
the simplex (or to a point at \(u=1\)). A geometric tail bound
allows the joint limit, independently of that simplex. This is
a statement about the reflected Smith profile, not about
particular bases or similarity classes.

For a single vertex of dimension \(n\) with \(r\ge1\) loops,
\(H(a,b)=(r+1)n(a+b)-a^2-b^2-2rab\) on the feasible interval
\(0\le b\le a\le n\). When \(r=1\) its maximum is \(n^2\)
at \(a+b=n\); these pairs are all feasible and form a nesting
chain of length \(\lfloor n/2\rfloor+1\).
For \(r\ge2\), put \(x=n-a,\ y=b\), so \(x+y\le n\). Then
\[
 r n^2-H(a,b)
     =(r-1)\big(n(x+y)-2xy\big)+(x-y)^2
     \ \ge\ (r-1)(x^2+y^2)+(x-y)^2.
\]
Thus the unique maximum is \(H_*=r n^2\) at \((a,b)=(n,0)\),
which is always feasible. Hence \(\beta_*=0\), unlike one loop
for \(n\ge2\), and the leading exponent is \(rn^2/2\).
Moreover, the sorted lengths \(\ell_i(U)-\lfloor L/2\rfloor\)
of the total incoming image converge to an explicit
parity-dependent lattice distribution with geometric tails.
Indeed, any leading skeleton starts at \((n,0)\), since no
other feasible state can precede it. After that state all
holding times have the preceding geometric law. Inserting one
more outer loop at \((n,0)\) adds one left column \(n\) and
one right column \(0\), so increases all lengths and
\(\lfloor L/2\rfloor\) by one. The centered vector is therefore
a fixed function of the strict skeleton, the noncritical
counts and, at odd depth, its center. Conditional on the last
state, the center weights are the individual terms of \(V_1\),
independent of the earlier loops. The function grows at most
linearly in their sum plus the bounded skeleton length. The
explicit mixture and geometric tails prove the asserted
discrete limit. In fact convergence is in total variation,
since probabilities converge on the countable discrete state
set with total limiting mass one, and then so do the
probabilities of its image under this fixed function.

### I.5. Geometry and the exact dimension formula

One can compute dimensions without assuming point-count
comparison across characteristics. Over an algebraically closed
field \(k\), write \(A=k[t]/t^L\). For fixed vertex types, the
space of \(t\)-stable subspaces of \(A^{n_v}\) of the specified
types is one orbit of \(\mathrm{GL}_{n_v}(A)\). Its orbit
dimension is \(\sum_j a_{j,v}(n_v-a_{j,v})\).
Indeed the module Smith reduction is the same, and the
submodule stabilizer is open in the linear space with the
entry constraints in §I.2, whose codimension is this number.
The dimension formula for an orbit follows from the fibre
dimension theorem; it does not require a separable orbit
quotient. The orbit is locally closed and irreducible
as the image of an irreducible group.

Over a fixed tuple of submodules, the choices (I.4)
are open (joint surjectivity) in an affine space of
dimension \(\sum_{j,v} a_{j,v}\sigma_v(a_{L+1-j})\).
It is nonempty exactly under the same column inequalities,
by the eligible-row construction over \(k\).
The space of all pairs of submodules and such maps is a
constructible incidence in the suitable product of
Grassmannians and matrix spaces, and its projection to the
map variables is one-to-one on geometric points: the total
incoming image recovers every submodule. On the fixed
\(k\)-rank loci it is even recovered by the ordinary
Grassmannian image map of the joint incoming matrix
viewed as a matrix over \(k\) on the underlying vector
spaces. Thus the dimension of the prescribed Smith-profile
stratum is exactly
\(\sum_j F(a_j,a_{L+1-j})\). This reasoning only computes
topological dimensions of the raw jet scheme; it does not
justify replacing the equation scheme itself by its reduction
before taking jets.

For even depth there are \(m\) paired contributions,
each at most \(H_*\), and a constant maximal state is
feasible. For odd depth any given sequence contributes
\(\sum H(x_j)+F(u,u)\), with center \(u\) in the interval
of every pair. Choose among the used states one maximizing
\(H\), and repeat it instead. The same center is feasible
and the dimension sum cannot decrease. Thus all maxima
are realized by a constant state with its permissible center,
which proves (I.3) for \(m\ge1\); for \(m=0\) every feasible
center has pair \((u,u)\), so the same formula holds.
Now \(2F(u,u)=H(u,u)\le H_*\) for each feasible center.
Consequently \(J_L/L\le H_*/2\) with equality for positive
even \(L\). Apply the characteristic-zero jet characterization
of the global log canonical threshold (Mustaţă, Corollary 0.2)
to get the asserted expression.

## Part II. Unit-pair cancellation for circular complexes

### II.1. Setup and results

Let \(O\) be a discrete valuation ring with uniformizer \(\pi\) and
residue field of size \(q\). Only its quotients are used; neither
completeness nor a choice of coefficient field is required. The finite
counts also apply to an arbitrary finite commutative chain ring at all
levels up to its length, by the identical proof. Fix a period \(\ell\ge1\)
and a vector \(n=(n_i)_{i\in\mathbb Z/\ell}\) of nonnegative integers.
At level \(L\ge1\), a circular complex is a tuple of maps
\[
 d_i:(O/\pi^L)^{n_i}\longrightarrow(O/\pi^L)^{n_{i+1}},
 \qquad d_{i+1}d_i=0 .
\]
Write \(Z_L(n)\) for the number of such tuples, with \(Z_0(n)=1\)
by convention. The equation scheme, with this exact list of equations,
is denoted by \(X_n\). In particular, \(\ell=1\) means the entries of
\(D^2\), with no trace, characteristic-polynomial or rank equations
added. Finite solutions need not lift to exact DVR solutions. A linear
chain is included by inserting a zero-dimensional vertex into the cycle.

For nonnegative vectors \(x\), put
\[
 S(x)=\sum_i x_i^2,\qquad E(x)=\sum_i x_i x_{i+1},\qquad
 D(x)=S(x)-E(x)=\tfrac12\sum_i(x_i-x_{i+1})^2 .
\]
In this notation, \(D(x)\) is a nonnegative integer, not the matrix
differential. A rank vector \(r\) at \(x\) is admissible when its entries
are nonnegative integers and \(y_i=x_i-r_{i-1}-r_i\ge0\) for all \(i\).
Write \(x\to_r y\), \(x\to y\) if such an \(r\) exists (including
\(r=0\)), \(o(x,y)=(S(x)-S(y))/2\), and
\[
 g_j=\prod_{a=1}^j(1-q^{-a}),\quad
 G(x)=\prod_i g_{x_i},\quad
 C(x,r)=q^{o(x,y)}\,\frac{G(x)}{G(y)G(r)}\quad (x\to_r y).
\]
All \(o(x,y)\) are integers: \(x_i^2-y_i^2\equiv x_i-y_i\pmod2\)
and the sum of the latter terms is \(2\sum_i r_i\). The operation is
transitive because successive rank removals simply add. If \(r\ne0\)
it strictly decreases \(\sum_i x_i\).

**Theorem 1 (exact finite law).** The number of residue complexes of
rank vector \(r\) is \(C(n,r)\). At every \(L\ge2\) the number in this
residue-rank stratum is
\[
 C(n,r)\ q^{(L-1)o(n,y)+E(y)}\,Z_{L-2}(y).                         \tag{1}
\]
More precisely, above each individual residue complex in the stratum
there is a bijective chart with \((L-1)o(n,y)+E(y)\) free residue digits
in count and an arbitrary level-\((L-2)\) complex of shape \(y\).
The isomorphism type of that smaller complex is intrinsic. Applying
the chart recursively gives intrinsic successive rank vectors, and
the full finite law of these vectors is obtained by iterating (1).
The counts and profile laws depend on the ring only through \(q,L\).

**Theorem 2 (all depth asymptotics).** For fixed \(q,n\), put
\[
 d_*=\min_{n\to y}D(y),\qquad
 \alpha=\frac{S(n)-d_*}{2}.
\]
A state is critical if \(D(y)=d_*\). A strict skeleton is a sequence
\(p=(x_0=n,x_1,\ldots,x_s)\) of strict transitions \(x_i\to x_{i+1}\)
with no repetitions; \(s=0\) is allowed. Put
\[
 \beta=\max_p\#\{x_i:D(x_i)=d_*\}-1 .
\]
Then \(\beta\) is a nonnegative integer, and
\[
 Z_L(n)\sim A_b(q,n) L^\beta q^{\alpha L},\qquad L\equiv b\pmod2,
                                                                    \tag{2}
\]
with explicit positive constants in §II.3. There is an exact rational
generating function, with no cancellation required to determine this
leading scale. Under a uniform level-\(L\) complex, compressed
successive shapes converge to a specified finite mixture of the
skeletons attaining the maximum. Conditional on such a skeleton, the
normalized times spent at its critical states tend to the uniform
simplex law (Dirichlet with every parameter 1), while the unscaled
times spent at its other states tend to independent geometric random
variables and are asymptotically independent of the simplex.
All these statements are along a fixed parity. The one- and two-vertex
constants are given explicitly in §II.4.

**Theorem 3 (all jet dimensions).** Let \(k\) be an algebraically
closed field of any characteristic. Let \(J_L(n)\) denote the
dimension of the scheme of \(k[t]/t^L\) solutions, i.e. the
\((L-1)\)-jet scheme of \(X_n\) for \(L\ge1\), with \(J_0(n)=0\).
Put \(\nu(y)=\min_{y\to z}S(z)\). Then
\[
 \begin{split}
 J_{2m}(n)&=m(S(n)-d_*),\\
 J_{2m+1}(n)&=\frac{(2m+1)S(n)}2
       -\min_{n\to y}\left(mD(y)+\frac{\nu(y)}2\right).
 \end{split}                                                       \tag{3}
\]
In characteristic zero the global log canonical threshold of the
specified equation ideal in \(\mathbb A^{E(n)}\) is
\[
                  E(n)-\frac{S(n)-d_*}{2}.                       \tag{4}
\]
The zero ideal is included with threshold zero. These formulas for
jets and (4) concern the actual equation ideal, not its replacement
by a reduced orbit-closure ideal.

The rank history here is compatible with Part I when the quiver
is a cycle, or is a linear path closed by a zero-dimensional vertex.
There is only one incoming arrow per vertex, so its image Smith
columns are the \(a_j\) of Part I (shift indices by one to attach them
to the arrows). The initial residue rank is \(a_L\).
In a split form for one arrow there is an identity block for its
own \(r_i\) unit pairs, its minimal remainder, and zero rows/columns
from the other pairs. Thus cancelling the unit block removes exactly
its length-\(L\) elementary factors. Division of the remaining map
by \(\pi\) and truncation to level \(L-2\) lower each positive
remaining elementary length by one, truncating at zero.
The new column \(a'_j\) is \(a_{j+1}-a_L\) for \(1\le j\le L-2\).
Hence the successive residue ranks are the initial descending
length multiplicities \(a_{L-k}-a_{L-k+1}\), for precisely the steps
\(0\le k\le\lfloor(L-1)/2\rfloor\). The chart also identifies the
smaller complex up to isomorphism, which is more than just numerical
rank data. Since the two formulas count exactly the same objects
in this common case, their exponential and polynomial exponents
agree.

The finite-rank orbit description and its dimension formula over a
field are classical. We give the counting argument because its exact
finite-ring normalization is needed in (1)–(2).

### II.2. Explicit unit cancellation at every finite depth

Think of the direct sum of all vertices as a graded free module and
write \(d\) for its degree-one square-zero operator (degree modulo
\(\ell\)). Over the residue field write
\(B_i=\operatorname{im}(d_{i-1})\subseteq K_i=\ker(d_i)\). Their
dimensions are \(r_{i-1},n_i-r_i\), respectively. Choose a complement
of \(B_i\) in \(K_i\), and a complement of \(K_i\) in the vertex.
The latter maps isomorphically onto \(B_{i+1}\). Thus all complexes
of that rank are in one orbit, and a standard basis decomposes them
as \(r_i\) pairs \(e\mapsto f\) at arrow \(i\) and \(y_i\) other
basis elements of degree \(i\) with zero differential. Equivalently,
choose the two-step flag \(B_i\subseteq K_i\) and the isomorphism
from the quotient by \(K_i\) onto \(B_{i+1}\) at each arrow. The flag
count at vertex \(i\) is
\[
 \frac{|\mathrm{GL}_{n_i}(\mathbb F_q)|}
 {|\mathrm{GL}_{r_{i-1}}(\mathbb F_q)|\,|\mathrm{GL}_{y_i}(\mathbb F_q)|
  \,|\mathrm{GL}_{r_i}(\mathbb F_q)|
  \,q^{r_{i-1}y_i+r_{i-1}r_i+y_i r_i}}.
\]
Multiply by all \(|\mathrm{GL}_{r_i}(\mathbb F_q)|\) for the
isomorphisms. Using \(|\mathrm{GL}_{j}|=q^{j^2}g_j\) gives \(C(n,r)\).
Indeed the exponent is
\(\sum_i[y_i(r_{i-1}+r_i)+r_i^2+r_{i-1}r_i]\),
which is \(o(n,y)\) since \(\sum_i r_{i-1}^2=\sum_i r_i^2\).
The flags and isomorphisms also give this dimension for the
residue rank orbit over an algebraically closed field.

Lift a change of residue basis to an invertible degree-preserving
basis change over the quotient, possible since an invertible residue
determinant is a unit. We can therefore study a fixed standard
residue differential. Choose a pair \(e\mapsto f\) therein. Let
\(u=d e\) and let \(a=f^*/u_f\), where \(f^*\) is the original
coordinate row and \(u_f\equiv1\bmod\pi\). Put \(b=a d\). Then
\[
 a(e)=0,\quad a(u)=1,\quad b(e)=1,\quad b(u)=0,\qquad
 P(v)=e b(v)+u a(v),\qquad Pd=dP .
\]
The last identity follows from \(d e=u,\ d u=0,\ a d=b,\ b d=0\).
This is a degree-zero projection onto a copy of the standard
two-term contractible complex. Its kernel has basis
\(w-e b(w)\), where \(w\) runs over the original basis vectors other
than \(e,f\). These vectors lie in both row kernels; replacing \(f\)
by \(u\) and changing the other columns has unit determinant
because reduction gives the original basis. The construction works
without change when \(e\) and \(f\) lie in the same graded piece:
they are distinct columns.

The inverse chart is also explicit. Choose \(u\) of the degree of
\(f\), reducing to \(f\), and the scalars \(b(w)\equiv0\bmod\pi\)
for the remaining vectors in the degree of \(e\) (others are zero).
Extend \(a\) as above and \(b\) by \(b(e)=1,\ b(u)=0\).
These are independent prescriptions in the basis \(e,u,w\);
in particular, when the two degrees coincide, only the constraint
on \(u\) determines the missing \(b(f)\). Choose any residual
differential \(d'\) on the remaining ranks with the prescribed
standard residue. In the new basis put \(d(e)=u,\ d(u)=0\) and let
the complement differential be \(d'\). This is square-zero.
The rows read back exactly \(a\) and \(b=a d\), since \(a\) vanishes
on the complement and \(a(u)=1\). Thus the reconstruction neither
omits solutions nor counts any twice.

For \(\ell>1\), the number of independent coordinates with fixed
residues in this cancellation is \(x_{i+1}+x_i-1\) at an arrow \(i\);
for \(\ell=1\) it is \(2x_i-2\). Each is precisely half the decrease
in \(S\) after deleting the two vectors. Repeating for all the
standard pairs, in any fixed order, telescopes to \(o(n,y)\).
The remaining differential \(d'\) has all coefficients in \((\pi)\),
and has shape \(y\). Multiplication by \(\pi\) identifies its
coefficients with coefficients over the level \(L-1\) ring.
The equations of degree 2 on the divided differential are imposed
only modulo \(\pi^{L-2}\). Its highest digits are unrestricted,
giving \(q^{E(y)}\) times the level-\((L-2)\) count. At \(L=2\)
there are simply no equations on the divided differential. This
proves (1).

Here and below a choice of uniformizer is allowed. The isomorphism
type of the smaller complex at a step does not depend on the choices
of unit cancellation. Indeed, any two minimal remainders (zero
residue differential) obtained from the same complex are
chain-homotopy equivalent by inclusion and projection past
contractible summands. For degree-zero maps the ordinary homotopy
identity is \(f-g=dh+hd\), with \(h\) of degree \(-1\), also in
period one. Reducing any homotopy equivalence between minimal
complexes modulo \(\pi\) shows that the comparison maps are
mutual inverses there. Hence they are invertible over the local
ring, so the minimal complexes are actually isomorphic. Dividing
the intertwining identity by \(\pi\), which loses only one digit,
and then reducing to level \(L-2\) proves the claimed invariance.
Repeating gives the intrinsic rank history. Changing the uniformizer
merely rescales a divided differential by a central unit. Such a
rescaling preserves all ranks and commutes, up to the natural
contractible rescalings, with taking a minimal complement: the same
projection and complement work. Thus the rank history itself does
not depend on this choice either.

### II.3. Transfer, leading constants and profile limits

For \(b=0,1\) and \(m\ge0\), use the entirely rational normalization
\[
 V_{b,m}(x)=\frac{Z_{2m+b}(x)}{G(x)q^{m S(x)}} .
\]
For a fixed initial shape \(n\), the state space \(\{x:n\to x\}\) is
finite and contains every future shape. Define the matrix \(K_b\),
with the row index the state before removal, by
\[
 K_b(x,y)=q^{b o(x,y)-D(y)}
              \sum_{r:x\to_r y}\frac1{G(r)}\quad (x\to y),
 \qquad K_b(x,y)=0\quad\text{otherwise},
\]
and \(v_b(x)=Z_b(x)/G(x)\). Dividing (1) by the displayed
normalization gives \(V_{b,m}=K_b^m v_b\). In particular the full
ordinary generating function is
\[
 \sum_{L\ge0}Z_L(n)z^L=
 G(n)\sum_{b=0}^1 z^b
  \left[(I-q^{S(n)}z^2 K_b)^{-1}v_b\right](n).                  \tag{5}
\]
Every \(v_b(x)>0\). Both matrices are triangular in size order;
their diagonal is \(\lambda_x=q^{-D(x)}\). This diagonal arises
only from \(r=0\), including zero shapes, because any nonzero rank
strictly decreases size. When \(\ell\) is even, distinct nonzero
rank vectors can lead to the same next shape; the sum defining
\(K_b\), not just one of its terms, is necessary.

For a strict skeleton \(p=(x_0,\ldots,x_s)\), let
\[
 a_b(p)=v_b(x_s)\prod_{j=0}^{s-1} K_b(x_j,x_{j+1}).
\]
For a length-\(m\) history with this skeleton, let \(k_i\ge0\) be
the number of loops taken at \(x_i\), so \(\sum k_i=m-s\).
There is one order for its steps, and its contribution to
\(V_{b,m}(n)\) is \(a_b(p)\prod_i\lambda_{x_i}^{k_i}\).
This follows either by expanding \(K_b^m\), or by multiplying
the successive numbers in (1) and dividing by one common
normalizer for all histories. The final \(b=1\) residue stage is
summed in \(v_1\), and conditional on its shape its rank
probabilities are \(C(x_s,r)/Z_1(x_s)\).

Put \(\lambda=q^{-d_*}\). A skeleton with no critical node contributes
exponentially less than \(\lambda^m\) times any fixed power of \(m\),
since the number of its loop tuples is polynomial. If the number
of critical nodes is \(u\ge1\), then, holding the noncritical loop
counts fixed, the critical counts are equiprobable weak compositions
of \(m-s-\sum_{\rm noncritical}k_i\) into \(u\) parts. Their number
is \(\binom{m-s-\sum_{\rm noncritical} k_i+u-1}{u-1}\), taken to be
zero when the available sum is negative. After division by
\(\lambda^m m^{u-1}\) the summand of the noncritical counts is bounded
by a constant times \(\prod_{\rm noncritical}(\lambda_{x_i}/\lambda)^{k_i}\),
a summable family. For fixed noncritical counts the binomial divided
by \(m^{u-1}\) tends to \(1/(u-1)!\). Dominated convergence yields
\[
 W_b(p)=\frac{a_b(p)\lambda^{-s}}{\beta!}
             \prod_{i:D(x_i)>d_*}(1-\lambda_{x_i}/\lambda)^{-1}
 \quad\text{when }u=\beta+1 .
\]
Every such \(W_b(p)>0\), and there is at least one. Skeletons with
\(1\le u<\beta+1\) are lower by their powers of \(m\). Therefore
the constant in (2) is
\[
 A_b(q,n)=2^{-\beta}G(n)q^{b d_*/2-b S(n)/2}
                \sum_{p:\,u=\beta+1}W_b(p).                       \tag{6}
\]
Indeed \(Z_{2m+b}=G(n)q^{mS(n)}V_{b,m}\),
\(q^{mS(n)}\lambda^m=q^{\alpha(L-b)}\), and \(m/L\to1/2\).
The leading constant may have two parities, even if \(q\) is fixed.

The mixture weight of a leading skeleton is \(W_b(p)/\sum W_b\).
Conditional on it, the preceding dominated convergence calculation
gives the product of geometric distributions with mass
\((1-\lambda_{x_i}/\lambda)(\lambda_{x_i}/\lambda)^j\) at \(j\ge0\)
for each noncritical \(i\). Given bounded values of these loop
counts, the uniform weak composition of the remaining total
has normalized limit uniform on the simplex in \(\mathbb R^{u}\).
For \(u=1\) it is a point. For \(u>1\), project to the first \(u-1\)
coordinates; the mesh of compositions is an ordinary grid of
spacing inverse to the total in a fixed simplex, and Riemann sums
give the result for every continuous test. The remaining total
divided by \(m\) tends to 1, and the geometric tail bound above
makes the same convergence hold jointly with the random
noncritical counts, independently of them. If one also records
the individual arrow ranks of the strict steps, each edge splits
into the possible \(r\)'s with weights proportional to \(1/G(r)\);
this only refines the finite mixture and does not change the
conditioned loop laws.

### II.4. Checkable examples

For \(\ell=1\) of size \(n\) write \(j=\lfloor n/2\rfloor\) and
\(\epsilon=n\bmod2\). Every state is critical and in a leading
skeleton each strict step removes one pair. The unique such shape
skeleton ends at \(\epsilon\). Its terminal field count is 1.
Equations (2) and (6) simplify to
\[
 Z_L((n))\sim
 \frac{g_n\,q^{-b\epsilon/2}}{g_{\epsilon}\,2^j j!(1-q^{-1})^j}\,
       L^j q^{n^2 L/2},\qquad b=L\bmod2 .
\]
For \(n=1\) the exact count is \(q^{\lfloor L/2\rfloor}\), explaining
the odd parity factor already at a scalar. Formula (3) has
\(J_{2m}(n)=mn^2,\quad J_{2m+1}(n)=((2m+1)n^2-\epsilon)/2\).

For \(\ell=2\) and shape \((a,c)\), put \(j=\min(a,c)\) and
\(\epsilon=|a-c|\). The difference of the two dimensions is
preserved by every removal, so all states again are critical.
A leading strict step removes one pair from either arrow,
two options with the same remaining shape. The terminal field count
is 1 with shape \((\epsilon,0)\) or \((0,\epsilon)\).
Equations (2) and (6) now give
\[
 Z_L((a,c))\sim
 \frac{g_a g_c}{g_{\epsilon}\,j!(1-q^{-1})^j}\ L^j q^{acL}.
\]
There is no parity factor here. In the scalar case \((1,1)\),
conditioning on the valuation \(j<L\) of the first map gives
\((1-q^{-1})q^L\) pairs for every such \(j\), plus \(q^L\) pairs
with first map zero. Thus the exact total is
\(q^L(1+L(1-q^{-1}))\). In all two-vertex cases (3) gives \(J_L=acL\)
because \(D=\epsilon^2\) and \(\nu=\epsilon^2\) on all states.

If all \(\ell\) initial dimensions are \(w\), the critical shapes
are exactly the reachable constant ones. For odd \(\ell\), a
constant decrease \(w-w'\) requires all \(r_i=(w-w')/2\),
hence \(\beta=\lfloor w/2\rfloor\); for even \(\ell\), alternating
ranks give every decrease and \(\beta=w\).
The criterion follows by iterating \(r_i+r_{i-1}=w-w'\);
odd cyclic parity forces equality of alternating values and even
parity does not. For \(\ell\ge3\) noncritical shape steps can
appear while retaining these maximum critical counts. Their
weights must not be discarded when computing (6).
For a nonconstant example, \(n=(0,1,1,1)\) retains critical energy
1 and is strictly comparable to \((0,0,0,1)\) at the same energy;
equal-energy chains need not have differences that are constant
vectors.

### II.5. Geometry of the same charts

For \(k[t]/t^L\), over a fixed residue normal form the inverse chart
of §II.2 is an algebraic isomorphism: the inverse of a unit with fixed
nonzero constant term is polynomial in the other truncated
coefficients. Thus the fibre above each point of the field rank
orbit is isomorphic to
\[
 \mathbb A^{(L-1)o(n,y)+E(y)}\times
       \{\text{level-}(L-2)\text{ complexes of shape }y\}.
\]
This assertion can be read functorially in coefficient algebras
in each fixed fibre, since the polynomial inverses and
reconstruction identities hold there. The change of residue
form needed to apply it at an arbitrary \(k\)-point can be taken
constant in \(t\). The rank orbit has dimension \(o(n,y)\) by
the field flag argument. Taking dimensions over all residue rank
strata therefore gives
\[
 J_1(n)=\tfrac12(S(n)-\nu(n)),\qquad
 J_L(n)=\max_{n\to y}\{L o(n,y)+E(y)+J_{L-2}(y)\}\quad(L\ge2).
\]
The fibre dimension theorem applies on each locally closed
residue-rank stratum; all its fibres have the same dimension.
No assumption of reducedness is used in computing dimensions.
The recurrence telescopes: along any sequence of \(m\) transitions
ending at \(x_m\), the normalized dimension is the maximum of
\(-\sum_{j=1}^{m}D(x_j)\) at even depth and
\(-\sum_{j=1}^{m}D(x_j)-\nu(x_m)/2\) at odd depth, after
subtracting \(L S(n)/2\). Each state is reachable directly
from \(n\); hence in the even case one can jump immediately to
a minimizer and repeat it. In the odd case, choose among the
visited target states one with least \(D\). Its \(\nu\) is
no larger than \(\nu(x_m)\), since from it one can reach
\(x_m\) and every descendant of \(x_m\). Repeating that chosen
state is no worse than the entire sequence. This also covers
\(m=0\) by \(\min_{n\to y}\nu(y)=\nu(n)\). We obtain both
formulas in (3).

For every reachable \(y\), \(\nu(y)\ge d_*\): each descendant
\(z\) has \(S(z)\ge D(z)\ge d_*\). Thus \(J_L(n)/L\le\alpha\)
for every \(L\ge1\), with equality at every positive even
depth. The jet characterization of the global threshold
(Mustaţă, Corollary 0.2 or Corollary 3.4 with \(Z=X\) in his
notation) gives the ambient dimension minus the supremum of
these ratios, proving (4).

### II.6. Independent equation components

More generally, consider a finite list of quiver arrows, each
assigned the full rectangular matrix of its source and target
dimensions, with equations only of the form \(d_b d_a=0\) for
specified composable pairs. Assume each arrow occurs as first
in at most one specified pair and second in at most one. In the
directed graph on the arrows themselves with those pairs as
edges, every component is a directed path or a directed cycle
(including loops and isolated vertices). The coordinate variables
of different components are disjoint. Hence the equation scheme
is exactly the product of the path/cycle equation schemes over
any base, even if original quiver vertices occur in more than
one component. Realize a path by closing it through a
zero-dimensional vertex, with two zero matrices. This proves
multiplicativity of the finite counts and additivity of the jet
dimensions and of the threshold (in characteristic zero, apply
the even-depth equality simultaneously). It also proves the
product law for uniform finite solutions. It does not claim
that similarity classes under the original shared vertex
basis changes factor. The orbit-dimension and gentle
representation-variety antecedents of this observation are
credited in UPSTREAM.

# Exact initial-law fibres of periodic Markov occupation counts

## 1. Result

Fix a finite irreducible nonnegative stochastic matrix \(P\) on a
labelled state set. Its period is \(q\), its cyclic classes are
\(C_a\) for \(a\in\mathbb Z/q\mathbb Z\), and transitions go from
\(C_a\) to \(C_{a+1}\). The positive stationary distribution
conditional on \(C_a\) is denoted by \(\pi_a\), extended by zero
outside its class when viewed as a row on the state set. Let \(N_i\)
count visits to label \(i\) among the first \(n\ge1\) visits.

When \(q\ge2\), call a phase \(a\) a reversible cut if its incoming
one-step kernel \(P_{a-1,a}\) is the adjoint of the complementary
\((q-1)\)-step kernel \(P^{q-1}_{a,a-1}\). Adjoints are taken with
the conditional stationary inner products. Equivalently,
\[
  \pi_{a-1}(u)P(u,v)=\pi_a(v)P^{q-1}(v,u)
             \quad(u\in C_{a-1},\ v\in C_a).                   \tag{1}
\]
Write \(\mathcal R\) for the set of these cuts. The notation in
(1) does not say that the original chain itself is reversible.

**Theorem.** For this known \(P\), the first and second raw moments
of the labelled count vector have exactly the same initial-law
fibres as the full count law, at every single horizon \(n\).
More explicitly:

* If \(q\) does not divide \(n\), the initial distribution is
  uniquely determined.
* If \(q\ge2\) divides \(n\), the linear kernel on signed start
  differences of total mass zero is
  \[
             \left\{\ \sum_{a\in\mathcal R}m_a\pi_a:
                               \sum_{a\in\mathcal R}m_a=0\ \right\}.
                                                                    \tag{2}
  \]
  Thus the fibre is the corresponding affine space intersected
  with the probability simplex. Its linear kernel dimension is
  \(\max(|\mathcal R|-1,0)\); the affine fibre on the boundary
  of the simplex can be smaller.
* For \(q=1\), the first moments already distinguish all starts.
  In general the first-moment kernel alone has dimension
  \(\gcd(n,q)-1\).

At nonzero residue only second products of neighbouring **class**
totals, together with the first moments, are needed. At residue
zero, first moments and the second products between labels in
neighbouring classes suffice. The criterion (1) and a kernel basis
for rational \(P\) take polynomial bit time in the encoded matrix
and \(\log(n+1)\); this is a claim about computing the kernel,
not about writing forward moments whose sizes can grow with \(n\).

If there are at least two incoming rank-one blocks, then the
reversible cuts are precisely all such blocks. Otherwise a
nontrivial fibre at residue zero can only be the one-dimensional
exchange between exactly two non-rank-one cuts. In particular,
for \(q=2\) a nontrivial kernel exists exactly for a reversible chain.
For \(q\ge3\) sparse chains can have the non-rank-one exchange even
though the original chain, having period at least three, cannot
itself satisfy detailed balance. The setting here keeps \(P\)
fixed throughout, unlike a fibre comparing two different transition
matrices or a chain to its ordinary time reversal.

## 2. First moments lock the conditional starts

Put \(S_n(P)=I+P+\cdots+P^{n-1}\).
For the signed difference \(\nu\) of two starts, the first-moment
difference is \(\nu S_n(P)\). Its vanishing implies \(\nu P^n=\nu\)
by multiplication by \(I-P\). Hence also \(\nu P^{nq}=\nu\).
The restriction of \(P^q\) to each cyclic class is irreducible
aperiodic, and so are its positive powers. Its left fixed vectors
are multiples of the conditional stationary row. Thus
\[
                           \nu=\sum_a m_a\pi_a.                \tag{3}
\]
The conditional rows satisfy \(\pi_aP=\pi_{a+1}\).
The relation \(\nu P^n=\nu\) says that the phase masses \(m_a\)
have period dividing \(g=\gcd(n,q)\), and their total sum is zero.
Conversely such masses make \(\nu S_n(P)=0\), because every
consecutive interval of \(n\) phases contains \(n/g\) complete
periods of length \(g\). This proves the first-moment statement
(including \(q=1\)).

Suppose \(n=kq+r\) with \(0<r<q\). Put
\(B_a=\sum_{i\in C_a}N_i-k\), which is always 0 or 1. Along
an individual path the 1's form a cyclic run of length \(r\)
starting at its initial phase. Hence
\[
                B_a(1-B_{a-1})
                ={\bf1}\{\text{initial phase is }a\}.
\]
The expectation uses only first moments and adjacent class
second products. Equality of these observations gives \(m_a=0\)
for every \(a\) in (3). We now assume \(n=kq\), \(k\ge1\),
and \(q\ge2\).

## 3. Adjacent class moments force local reversibility

Fix the neighbouring classes \(C_{a-1}, C_a\).
Use function-space notation: a stochastic row kernel from source
class \(X\) to target \(Y\) is an operator
\(L^2(\pi_Y)\to L^2(\pi_X)\). Let \(U=P_{a-1,a}\) and
\(V=P^{q-1}_{a,a-1}\). Under any of the conditional stationary
starts in (3), the states at fixed times have their corresponding
conditional stationary distributions. In a window of \(kq\)
visits there are \(k\) visits to each class. Their within-period
order is \(C_{a-1}\) first, \(C_a\) second except when the
starting phase is \(a\), when it is reversed.

For phase order \(C_{a-1}\) then \(C_a\), the ordered pairs of
visits from \(C_{a-1}\) forward to \(C_a\) have lags \(1+jq\)
with multiplicities \(k-j\), \(0\le j<k\), and the reverse
lags \((q-1)+jq\) have multiplicities \(k-j-1\).
For the reverse phase order these multiplicities switch.
Multiplying by the starting conditional stationary weights, the
difference of the two matrices of raw cross count products is
therefore the entrywise stationary weighting of
\[
                       \sum_{j=0}^{k-1}(UV)^j U
                         -\left(\sum_{j=0}^{k-1}(VU)^j V\right)^* .
                                                               \tag{4}
\]
This count includes all \(k^2\) pairs, one visit to each of the
two different classes. In a signed mixture with total mass zero,
the coefficient of this difference is \(-m_a\). Thus if the
adjacent second observations vanish and \(m_a\ne0\), the two
sums in (4) are adjoints.

Form the bipartite Markov operator on the two function spaces
\[
                  M=\begin{pmatrix}0&U\\V&0\end{pmatrix}.
\]
It preserves the probability distribution that gives each
class mass one half and uses the conditional stationary rows
inside. In particular it is a contraction in the corresponding
Hilbert norm. Its square has diagonal blocks equal to the
restrictions of \(P^q\); these are primitive, so the only possible
peripheral eigenvalues of \(M\) are \(1,-1\).
Equation (4) states that \(f_k(M)\) is self-adjoint for
\[
                            f_k(z)=\sum_{j=0}^{k-1} z^{2j+1}.
\]
This polynomial is strictly increasing on the real axis. For
\(0<\theta<\pi\),
\[
                   \operatorname{Im} f_k(e^{i\theta})
                     =\frac{\sin^2(k\theta)}{\sin\theta}\ge0.
\]
The imaginary part vanishes on the real diameter. By the strong
minimum principle it is strictly positive in the open upper
half of the unit disk; the lower-half statement follows by
conjugation. Spectral mapping for \(f_k(M)\) therefore forces
all eigenvalues of \(M\) to be real. Since \(f'_k\) is positive
at all real points, a nontrivial Jordan block of \(M\) would
remain nontrivial for \(f_k(M)\), which is impossible.
The real polynomial interpolating the inverse of \(f_k\) on
this finite real spectrum now makes \(M\) a polynomial in its
self-adjoint image, so \(M=M^*\). Thus \(U=V^*\), precisely
condition (1). This proves the necessity of (2) for the second
moments, not just for the full count law. The exclusion of non-real
peripheral eigenvalues matters: a deterministic four-cycle operator
is not self-adjoint, but the sum of its first and third powers is.

## 4. Two reversible cuts exchange whole segments

Take distinct reversible cuts \(a,b\). Segment \(A\) runs from
\(a\) through \(b-1\), and segment \(B\) from \(b\) through \(a-1\),
in directed phase order. An internal path of a segment is an
allowed word containing its one state in each constituent class.
Write \(R_A,R_B\) for the Markov operators of its first-to-last
endpoint transitions, with the identity used for a one-class
segment. Let \(U\) be the bridge from the last class of \(A\)
to the first class of \(B\), and \(V\) the other bridge.
The two instances of (1) say
\[
                   U=(R_B V R_A)^*,\qquad
                   V=(R_A U R_B)^*.                           \tag{5}
\]
Consequently \(U=(R_A^*R_A)U(R_B R_B^*)\). The two outer
operators are positive self-adjoint contractions. In their two
orthonormal eigenbases a nonzero matrix entry of \(U\) can occur
only between eigenvalues whose product is 1, hence both are 1.
In particular \(U\)'s columns are in the equality subspace
of \(R_A\), and its weighted rows are in the equality subspace
of \(R_B^*\).

Here is the pointwise meaning of that equality. For any Markov
kernel \(R:L^2(\pi_Y)\to L^2(\pi_X)\) with the specified
stationary marginals, Jensen's inequality gives
\(\|Rf\|\le\|f\|\); equality holds exactly when \(f\) is constant
on the support of each row \(R(x,\cdot)\). All source weights
are positive. If \(u(y_A,x_B)=U(y_A,x_B)/\pi_{\mathrm{first}\,B}(x_B)\)
is the stationary density of the bridge, the column assertion
makes it constant in \(y_A\) for any fixed first endpoint
\(x_A\) of \(A\), among endpoints reachable from \(x_A\).
The row assertion makes it constant in \(x_B\) for a fixed
last endpoint \(y_B\) of \(B\), among endpoints from which
\(y_B\) is reachable. This second statement applies Jensen
to the reverse kernel \(R_B^*\).
Thus for any two internally allowed paths with those endpoints,
\[
 u(y_A,x_B)=
 \frac{(R_A U R_B)(x_A,y_B)}{\pi_{\mathrm{last}\,B}(y_B)}
 =\frac{V(y_B,x_A)}{\pi_{\mathrm{first}\,A}(x_A)}.               \tag{6}
\]
The first equality is the conditional averaging over reachable
last endpoints of \(A\) and reverse-reachable first endpoints
of \(B\); all averaged densities are equal. The second is
(5).

Give each allowed segment word the probability of its corresponding
internal path from its starting conditional stationary law.
These strictly positive probabilities are the stationary
conditional marginals of the Markov chain on whole segment words
that alternates \(A,B\). Its transition from one word to the
next uses the boundary bridge and the next word's internal
probabilities. In (6) the two sides, times the product of the
two within-segment probabilities, give the two opposite joint
flows between those words. Thus this segment chain satisfies
detailed balance. A path of \(2k\) segments from the conditional
\(A\) start and the reversed path from the conditional \(B\)
start have equal probability. Reversing the list of segments
leaves all original labelled counts unchanged; the interior of
each segment word is not reversed. Therefore starts \(\pi_a,\pi_b\)
give identical count laws at \(kq\) for every \(k\ge1\).
Any zero-total linear combination on \(\mathcal R\) is a
linear combination of such differences. This proves sufficiency
of (2) for the full law and completes the fibre assertion.

## 5. When can several cuts be reversible?

An incoming rank-one block is exactly a kernel with identical
rows, necessarily the normalized target conditional stationary
law. With two such cuts, each complementary path crosses the
other rank-one block and hence is rank one as well, so both
cuts are reversible. If one of two reversible cuts has rank
one, the other's complementary path crosses it, forcing
the other incoming block to have rank one too.

Suppose \(m=|\mathcal R|\ge3\), and cut the cycle at all these
phases. Treat each internally allowed word in a segment as a
state of that segment's cyclic class, with transitions based on
the original bridges. This new \(m\)-class chain is strongly
connected: concatenate any original allowed path from the last
vertex of one word to the first vertex of another, and extend
it by the second word. The classes of all vertices along the
connecting path determine precisely its decomposition into
intermediate segments. The segment conditional stationary
distributions are positive.

At horizon \(q\) there is exactly one segment of each type.
The count identifies the tuple of segment words, since it
identifies the one vertex in each original class. By §4 the
\(m\) possible conditional starting laws give identical tuple
laws. Every legal \((m-1)\)-edge path in this new chain must
close, meaning that there is also a closing edge from its
last vertex to its first. Otherwise the corresponding tuple
has only one legal rotation as a path of \(m\) vertices,
and that rotation has strictly positive probability for its
own start. This contradicts equality for the other starts.

A strongly connected directed graph on \(m\ge3\) cyclic layers
with this closure property has **complete consecutive support**.
To see it, let \(u,u'\) in one layer share a predecessor \(w\),
and let \(v\) be any successor of \(u'\). Extend
\(w\to u'\to v\) by \(m-3\) arbitrary edges to a vertex \(y\).
Closure gives \(y\to w\). Now start at \(v\), use the same
tail to \(y\), then \(w\to u\); this is another
\((m-1)\)-edge path, so \(u\to v\) is present.
Thus \(u,u'\) have the same successor set.
Every directed length-\(m\) path from \(u\) to \(u'\)
has a penultimate vertex \(w\) that is such a common predecessor,
by closing its prefix of length \(m-1\). Strong connectivity
implies that steps of length \(m\) connect each layer to itself,
so all vertices in a layer have the same successor set.
Since every vertex of the next layer has a predecessor, the
set is the entire next layer.

On this complete-support segment chain write its consecutive
kernels as \(T_i(x_i,x_{i+1})>0\), and its conditional stationary
rows as \(\rho_i\). For a tuple \(x=(x_i)\), the probability
from the phase \(i\) start is
\[
       \left(\prod_j T_j(x_j,x_{j+1})\right)
             \frac{\rho_i(x_i)}{T_{i-1}(x_{i-1},x_i)} .
\]
All phase probabilities agree. Comparing neighbouring starts
shows that the displayed ratio for phase \(i\) is independent
of \(x_{i-1}\), by fixing all other coordinates: the ratio
for phase \(i+1\) uses only \(x_i,x_{i+1}\), and their source
classes are distinct because \(m\ge3\). Positivity of
\(\rho_i\) now makes \(T_{i-1}\) row-independent.
Taking the first-state marginal of the next segment word
shows that every corresponding original incoming block is
also rank one. All original boundary states occur as endpoints
of some allowed segment word, so no row is omitted.

The alternatives in §1 follow. For \(q=2\), (1) for one cut
is its adjoint equation for the other, and is ordinary
reversibility with the two stationary class weights equal.
For rational matrices, the cyclic classes are found by graph
reachability and the gcd of cycle-length labels (equivalently
the gcd of \(d(u)+1-d(v)\) over edges for path-depth labels
from one root). The conditional stationary rows come from
rational linear systems; the \((q-1)\)-step kernel in (1)
has polynomial degree of multiplication since \(q\) is at most
the number of states. This gives the stated polynomial kernel
computation after reducing \(n\) modulo \(q\).

## 6. Examples and relation to earlier results

For period \(q>1\) with every class a singleton the chain is a
deterministic cycle. All cuts are rank one, so at multiples of
\(q\) the start is entirely invisible. At other residues,
if \(\gcd(n,q)>1\) the first moments are insufficient although
the second class products remove the ambiguity.

For a sparse period-three example with two labels in each
class, let the successive blocks be \(T,T^\top,I_2\), where
\(T=\left(\begin{smallmatrix}3/4&1/4\\1/4&3/4\end{smallmatrix}\right)\).
The chain is irreducible of period three since \(T^2>0\)
on each three-step class. The first two blocks are reversible
cuts (in the incoming indexing); each has rank two. The last
one is not a reversible cut since \(T^2\ne I_2\). This yields
a one-dimensional exchange between two truly non-rank-one
phases, whereas the original period-three chain is not reversible.

The result concerns unknown starts of a fixed, fully labelled
transition matrix, with equality of a finite count observation.
It is distinct from the continuous occupation results of [Pe],
which compare distinct generators and identify starts that hide
ordinary time reversal, as well as from the earlier long-horizon
result [H] for unknown matrices which determines the principal
minors and the residue subsequence. No statistical or stability
claim is made; the inputs here are exact moment values.

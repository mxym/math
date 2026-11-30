# Exact symmetries of finite divisibility graphs

For a positive integer $N$, let $P_N$ be the divisibility poset on
$[N]=\{1,\ldots,N\}$. Let $G_N$ be its undirected comparability graph:
distinct $a,b$ are adjacent if either divides the other. Let $C_N$ be
its undirected cover graph: $a<b$ are adjacent if $b/a$ is prime.

For each integer $m\ge 1$, put
$$
B_m(N)=\{p:\ p\text{ is prime},\ \sqrt N<p\le N,\ \lfloor N/p\rfloor=m\},
\qquad
A_N=\prod_{m\ge1}\operatorname{Sym}(B_m(N)).
$$
Only nonempty bins matter. For $N\ge6$, write $Q=2^{\lfloor\log_2 N\rfloor}$,
and let $\epsilon_N=1$ if $Q\le N<3Q/2$ and $\epsilon_N=0$ otherwise.
In particular $\epsilon_6=\epsilon_7=0$.

**Theorem.**

1. For every $N$, $\operatorname{Aut}(P_N)=A_N$ under the action that
   permutes the primes in each bin and preserves exponents.
2. For $N\ge8$, $\operatorname{Aut}(G_N)=A_N\times C_2^{\epsilon_N}$.
   When $\epsilon_N=1$, the extra factor acts by the single
   transposition of $Q/2$ and $Q$. For $N\ge6$, the number of transitive
   orientations of the *fixed-vertex* graph $G_N$ is $2^{2+\epsilon_N}$.
3. $\operatorname{Aut}(C_N)=\operatorname{Aut}(P_N)$ as permutation
   groups, except at $N=2,4,6$. At each of those three cutoffs the cover
   graph group is $C_2$ and the poset group is trivial.
4. With natural logarithms, each of $X_N=P_N,G_N,C_N$ satisfies
   $$
   \log|\operatorname{Aut}(X_N)|
   =N-\frac{N}{\log N}\left(\log\log N+H_*\right)
     +o\!\left(\frac{N}{\log N}\right),
   \qquad
   H_*=\sum_{m\ge2}\frac{2\log m}{m^2-1}.
   $$
   These common asymptotic terms do not imply equality of the groups
   or their orders at every $N$.

## 1. The ordered relation

A poset automorphism fixes $1$ and permutes the atoms, which are the
primes. The nonunit elements whose only atom below them is $p$ form
the chain of positive powers of $p$. Order preservation thus sends
$p^j$ to $\sigma(p)^j$, where $\sigma$ is the permutation on atoms.
An arbitrary element is determined by the powers below it, so this
also determines its image. The cardinality of the principal
up-set of $p$ is $\lfloor N/p\rfloor$, hence is invariant.

If $p\le\sqrt N$ and $q>p$ are both primes with $p\ge3$, then
$q\ge p+2$ and
$$
N/p-N/q\ \ge\ p(q-p)/q\ \ge\ 2p/(p+2)>1.
$$
For $p=2$ the comparison with $q=3$ gives distinct floors for
$N=4,5$ by inspection, and difference at least $1$ for $N\ge6$.
Larger $q$ only decrease $N/q$. This proves that any prime at
most $\sqrt N$ has a floor distinct from every other prime:
for a smaller competitor the same argument applies with the
smaller prime first. Thus these primes are fixed.

An element of $[N]$ divisible by a prime $p>\sqrt N$ has the
unique form $pu$, with $u\le\lfloor N/p\rfloor$ and no prime
factor exceeding $\sqrt N$ in $u$. If $p$ is replaced by
another prime in the same bin, the value $pu$ remains in
$[N]$. The inverse substitution also stays in $[N]$.
Since the substitution permutes entire prime exponent
coordinates, it preserves divisibility in both directions.
This proves part 1, including the action of each factor.

## 2. Comparability graph: forcing classes and orientations

A transitive orientation of a simple graph directs every edge so that
$x\to y\to z$ entails the edge $x\to z$. Two edges of an induced
three-vertex path must both point into its middle vertex or both
point away from it. Let the *forcing classes* be the components on
undirected edges when edges whose union is such a path are joined.
This is the usual implication-class relation with the two global
choices of sign identified; see [Gallai (1967)](https://doi.org/10.1007/BF02020961).
Relative to the usual divisor-to-multiple orientation, every
transitive orientation has a single sign on each such class.
Independent realizability of those signs needs a separate check.

For $N\ge3$ the vertex $1$ is the only universal vertex. Indeed
$N-1,N$ are distinct incomparable maximal vertices; any other vertex
comparable to both must divide their gcd, which is $1$. The
incomparability graph on $[N]\setminus\{1\}$ is connected: its
edge $\{N-1,N\}$ meets or has an edge to every other vertex,
because no other vertex there is comparable to both. Therefore
the edges at $1$ form one forcing class. No such edge can be
joined by the forcing relation to an edge of $G_N-\{1\}$,
since $1$ is adjacent to every other endpoint.

Assume $N\ge6$. We claim that the edges of $G_N-\{1\}$ form one
nontrivial forcing class, except that there is one additional
singleton edge precisely when $\epsilon_N=1$.

* If $b$ has at least two distinct prime factors, the incomparability
  graph on its proper nonunit divisors is connected. In fact the full
  powers $p^{v_p(b)}$ are pairwise incomparable and each is a proper
  divisor. Any proper pure power divisor is incomparable to one
  of these on a different prime. If a proper divisor $a$ has
  at least two prime factors, choose a prime $p$ whose exponent in
  $a$ is smaller than in $b$. Then neither $a$ nor $p^{v_p(b)}$
  divides the other. Thus all incoming edges to a mixed $b$ lie
  in one forcing class.
* For even mixed $b$, the edge $(2,b)$ lies in the class of $(2,Q)$:
  $b$ cannot divide $Q$ and cannot be a multiple of $Q$, since
  an even mixed multiple of $Q$ is at least $3Q>N$. The edges
  $(2,Q)$, $(2,6)$, and $(3,6)$ show that this class has at
  least three edges. If $b$ is odd and mixed, choose a prime
  $p\mid b$. The vertices $b$ and $2p$ are incomparable
  multiples of $p$, with $2p\le N$. The edge $(p,b)$ is
  consequently in the class of the even mixed target $2p$.
* For $b$ an odd prime power and $1<a<b$ dividing $b$, the
  incomparable multiple $2a\le N$ is again an even mixed
  target. For $b$ a power of $2$, use instead $3a$ whenever
  $3a\le N$. This is an incomparable even mixed target.
  If $3a>N$, then $b=2a$ (otherwise $b\ge4a$) and
  there is no larger power of $2$ in $[N]$. Thus the only edge
  not yet covered is $(Q/2,Q)$ when $N<3Q/2$.

In the exceptional range the two indicated vertices have identical
neighbors outside their pair. Their proper neighbors outside the
pair are exactly the lower powers of $2$, including $1$: $Q$ has
no multiple in the graph, and $Q/2$ has no multiple other than
$Q$. Their mutual edge is therefore a singleton forcing class.
The transposition is a graph automorphism; applied to the natural
orientation it changes only that edge.

On $G_N-\{1\}$ the sign of the nontrivial class can be changed by
reversing the orientation of the whole induced graph. The possible
singleton sign is independent by the transposition just proved.
Finally, placing the universal vertex $1$ as an all-out source or
an all-in sink always extends a transitive orientation of that
induced graph: a two-edge directed path through an endpoint $1$
already has the required edge at $1$, and $1$ is never the middle
of such a path. All $2^{2+\epsilon_N}$ sign choices are thus
realized. This counts orientations on fixed vertices, not graph
automorphisms or isomorphism classes of oriented graphs.

## 3. Comparability graph: automorphism group

For $N\ge8$ every automorphism fixes $1$ and preserves each internal
forcing class, since the main class has at least three edges and
there is at most one singleton. It cannot reverse the sign of the
main class. In the usual orientation of that class, $2$ has
outdegree $\lfloor N/2\rfloor-1$; no edge from $2$ is omitted
from the class because the possible singleton starts at $Q/2\ge4$.
Every vertex $b\le7$ has at most two proper nonunit divisors.
For $b\ge8$ the possible proper nonunit divisors range from $2$
through $\lfloor b/2\rfloor$, and at least one candidate is
missing: $2$ if $b$ is odd; $b/2-1$ if $b$ is even, since that
number is greater than $2$ and would have to divide $2$. Hence
every vertex has indegree strictly less than $\lfloor N/2\rfloor-1$.
This rules out a relabeling that reverses all main edges.

Consequently, after composing with the optional transposition
if the singleton sign is reversed, the automorphism preserves
the divisor-to-multiple orientation on every edge. It is then a
poset automorphism. Since $2$ and its powers are fixed by
$\operatorname{Aut}(P_N)$ at these cutoffs, the optional
transposition commutes with that subgroup and is not in it.
This proves the stated direct product.

For completeness, the remaining comparison graphs are elementary:

| $N$ | $G_N-\{1\}$ | $\operatorname{Aut}(G_N)$ | Transitive orientations of $G_N$ |
|---:|:---|:---|---:|
| 1 | Empty | Trivial | 1 |
| 2 | One vertex | $C_2$ | 2 |
| 3 | Two isolated vertices | $C_2$ | 2 |
| 4 | One edge and one isolate | $C_2$ | 4 |
| 5 | One edge and two isolates | $C_2\times C_2$ | 4 |
| 6 | A four-vertex path and one isolate | $C_2$ | 4 |
| 7 | A four-vertex path and two isolates | $C_2\times C_2$ | 4 |

For $N=6,7$ the path in the table is $4-2-6-3$; its reversal
is precisely a small-cutoff exception to the main-sign argument.

## 4. Cover graph and its small exceptions

For any vertex $v$,
$$
\deg_{C_N}(v)=\omega(v)+\pi(N/v),
$$
where $\omega(v)$ counts distinct prime divisors and $\pi$ is the
prime-counting function. In particular $\deg(1)=\pi(N)$.
For $v>1$ let $k=\omega(v)$ and $M=\lfloor N/v\rfloor$.
Then $v\ge2^k$ and $\lfloor N/2\rfloor\ge2^{k-1}M$.
Each of the $k-1$ disjoint intervals
$(2^i M,2^{i+1}M]$ for $0\le i<k-1$ contains a prime by
Bertrand's postulate (at $M=1$ the first interval contains $2$).
Thus
$$
\deg_{C_N}(v)\le1+\pi(N/2).
$$
[Ramanujan's bound](https://ramanujan.sirinudi.org/Volumes/published/ram24.html)
$\pi(N)-\pi(N/2)\ge2$ for $N\ge11$ proves that $1$ is the
unique maximum-degree vertex in that range.

When the graph automorphism fixes $1$, it preserves distance
from $1$. Each edge changes the total prime multiplicity $\Omega$
by one, and a chain multiplying by one prime at a time reaches
$v$ in $\Omega(v)$ edges. Thus the distance is exactly $\Omega(v)$,
and directing edges by increasing distance recovers the cover
relation of $P_N$. Conversely every poset automorphism preserves
the cover graph. This proves equality of the groups whenever $1$
is fixed.

For $N=1$ the root is automatic; for $N=3,5,7,8,9$ it is
the unique maximum-degree vertex. At $N=10$ the only other
degree-four vertex is $2$. The degrees of the neighbors of
$1$ are $4,3,2,1$, whereas for $2$ they are $4,2,2,2$;
again $1$ is fixed. For $N=2$ the graph is one edge. For $N=4$
it is the path $3-1-2-4$. For $N=6$ it is the four-cycle
$1-2-6-3-1$ with one leaf at $1$ and another at $2$.
These last three graphs have the claimed nontrivial reflection
moving $1$, and no further automorphisms.

## 5. Asymptotic group order

Let $a_m=|B_m(N)|$, $A=\sum_m a_m=\pi(N)-\pi(\sqrt N)$ and
$w_m=a_m/A$ for large $N$. For each fixed $m$, the prime number
theorem gives $w_m\to z_m=1/(m(m+1))$. This pointwise limit
alone would not justify convergence of entropies.

For a dyadic block $2^j\le m<2^{j+1}$, its $w$-mass is at
most $\pi(N/2^j)/A$ if the block is nonempty. Then
$N/2^j\ge\sqrt N$; the prime number theorem upper bound
$\pi(x)=O(x/\log x)$ and $A\sim N/\log N$ bound that mass
uniformly by $O(2^{-j})$. A block of mass $\alpha$ and
at most $2^j$ entries contributes at most
$\alpha\log(2^j/\alpha)$ to the entropy (by concavity, with
the zero-mass contribution defined to be zero). Thus the
$w$-entropy of this block is uniformly $O((j+1)2^{-j})$;
the same bound holds for $z$. Summing the tails justifies
$$
H(w)\to H(z)=-\sum_{m\ge1}z_m\log z_m
=\sum_{m\ge2}\frac{2\log m}{m^2-1}=H_*.
$$
The last expression collects the coefficients of $\log m$
in $\sum(\log m+\log(m+1))/(m(m+1))$.

There are $O(\sqrt N)$ possible nonempty bins. Stirling's formula
with the cumulative error $O(\sqrt N\log N)=o(A)$ gives
$$
\sum_m\log(a_m!)=A\log A-A-AH_*+o(A).
$$
Writing $L=\log N$, the classical quantitative prime number
theorem (e.g. [Montgomery and Vaughan, Chapter 6](https://www.cambridge.org/core/books/abs/multiplicative-number-theory-i/prime-number-theorem/9373CF81784ED6539A5C77F8861E5287))
yields $A=N/L+N/L^2+o(N/L^2)$. It follows that
$A\log A=N-(N/L)\log L+N/L+o(N/L)$; the $N/L$
term cancels against $-A$. The comparison graph differs from
the poset by at most $\log 2$ in log order, and the cover graph
has the same order for all sufficiently large $N$. This proves
the stated common asymptotic terms. No short-interval estimate
for individual bins with growing $m$ is used.

## Scope and checks

The comparison graph is the one in [Shekatkar, Bhagwat, and
Ambika (2015)](https://doi.org/10.1038/srep14280) and [Abiya and
Ambika (2020 preprint)](https://arxiv.org/abs/2010.12153).
The former already notes that the primes in $(N/2,N]$ are
exactly the isolated vertices after removing $1$, the $m=1$
part of the action here. The latter gives degree and other
graph statistics in terms of the divisor and floor functions,
not the full automorphism classification. The use of induced
three-vertex paths and the distinction between orientations and
automorphisms are standard in comparability-graph theory; see
also [Klavík and Zeman, Section 3](https://arxiv.org/abs/1506.05064).
The prime-quotient cover graph itself is the graph studied
spectrally by [Shaik, *Prime-Star Localization and Second-Order Spectra of Finite Divisibility Cover Graphs*](https://shaikidris.github.io/).
The calculations here concern exact symmetry groups of these
specific integer truncations and their order asymptotics.

As finite checks separate from the proofs, exact adjacency
preservation was enumerated for all three structures at the 45
consecutive cutoffs $1\le N\le45$, using invariant degree and
iterated neighbor-color classes to reduce the permutation
enumeration. Every edge orientation of $G_N$ was tested for
transitivity directly for $1\le N\le11$; the counts were
$1,2,2,4,4,4,4,8,8,8,8$. These are finite checks, not
arguments for any infinite range.

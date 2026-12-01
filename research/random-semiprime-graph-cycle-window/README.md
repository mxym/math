# The critical cycle window of a Bernoulli prime-product graph

Research draft. The proof and checks are as described below; no independent whole-proof or external peer review is claimed.

For $x\ge2$, put a graph on primes at most $x$, allowing the edge $pq$ between distinct primes $p,q$ if $pq\le x$. Independently retain each allowed edge with probability $t_x\in[0,1]$, producing $G_x$. Equivalently, independently retain squarefree semiprimes at most $x$, with prime endpoints specified by the model. There are no loops. For a multigraph, a cycle of length two is an unordered pair of different parallel edges. Longer simple cycles have distinct vertices and are counted with edge multiplicities.

## Theorem

Let $t_x/\sqrt{\log x/x}\to c\in[0,\infty)$. Let $H_c$ be the countable random multigraph on all primes with independent edge multiplicities
$$
 Z_{pq}\sim\mathrm{Poisson}(c^2/\max(p,q)),\qquad p<q .
$$
Almost surely $H_c$ has finitely many simple cycles, and their expected total number is finite for every finite $c$. Subdivide every individual edge once, using different new vertices; denote the resulting simple graph by $S(H_c)$. The joint law of the vector of all simple-cycle counts by length, and the dimension of the cycle space over $\mathbb F_2$, in $G_x$ tends in total variation to that law in $S(H_c)$. For a countable graph, the cycle space here consists of finite-support even subgraphs. In particular,
$$
 \mathbb P(G_x\text{ is a forest})\ \longrightarrow\
 F(c):=\mathbb P(H_c\text{ has no finite cycle}).
$$
The function $F$ is continuous and strictly decreasing on $[0,\infty)$, $F(0)=1$, $0<F(c)<1$ for all $c>0$, and $F(c)\to0$ as $c\to\infty$. If $t_x/\sqrt{\log x/x}\to\infty$, the forest probability tends to zero. Thus $\sqrt{\log x/x}$ is the cycle scale, with a nondegenerate window, not a step cutoff at a finite multiplier.

There is an explicit distinct limit for four-cycle avoidance:
$$
 \mathbb P(G_x\text{ has no four-cycle})\longrightarrow
 \prod_{q\ {\rm prime}}\left[e^{-c^2/q}(1+c^2/q)\right]^{\pi(q)-1}.
 \tag{1}
$$
The product is strictly greater than $F(c)$ when $c>0$. For the squarefree semiprime set this is also the limit probability of being multiplicative Sidon (unique unordered two-fold products, with repetitions allowed).

## 1. Split at the square root and project fixed prime labels

Call primes at most $\sqrt x$ hubs and the others large vertices. The large vertices form an independent set in the host graph. In a simple cycle the hub vertices are distinct and each transition between hubs is either a direct edge or a two-edge path through a single large vertex, and the large vertices used for different transitions are distinct. At least two hubs are needed. Fix $M$, independent of $x$, and call $B_M$ the primes at most $M$. For large $x$ this is a subset of the hubs.

In the restricted graph consisting of these hubs and the large vertices, all direct edges between the fixed hubs are absent with probability $1-O_M(t_x)$. The probability that some large vertex has at least three neighbours in $B_M$ is at most
$$
 \pi(x)\binom{|B_M|}{3}t_x^3=o(1).
$$
The bound follows from $\pi(x)\ll x/\log x$ and $t_x=O(\sqrt{\log x/x})$. Remove large vertices of degree less than two and suppress large vertices of degree two. On the complementary event these operations preserve the cycle space, with simple projected cycles of length $k$ corresponding to simple original cycles of length $2k$. In general, define the projected graph by recording only large vertices with exactly two neighbours in $B_M$, not by treating three-neighbour vertices as triangles.

For each large prime $\ell$, the number $k_\ell$ of allowed neighbours in $B_M$ is deterministic and bounded by $|B_M|$. Its projected-edge mark is independent of the marks for other large vertices. The probability of mark $\{p,q\}\subset B_M$ is zero unless $\ell\le x/\max(p,q)$, and otherwise equals $t_x^2(1-t_x)^{k_\ell-2}$. Thus the intensity for this pair tends to
$$
 t_x^2\big(\pi(x/\max(p,q))-\pi(\sqrt x)\big)(1+O_M(t_x))
 \ \longrightarrow\ c^2/\max(p,q).
$$
The first display denotes the intensity up to the indicated uniform multiplicative error; the exact expression is the sum of the mark probabilities over $\ell$. For a large vertex with total mark probability $\delta_\ell$, the total variation distance from an independent vector of Poisson variables with identical coordinate means is $O(\delta_\ell^2)$. One way to see this is that the independent vector has total $\mathrm{Poisson}(\delta_\ell)$, and conditional on the total being one the coordinate law equals that of the single categorical mark. Summing these errors gives $O_M(\pi(x)t_x^4)=o(1)$. Summing Poisson coordinates then gives independent Poisson variables with the intensity limits above. This proves joint total variation convergence on the fixed hub set.

## 2. Uniform square-summable weight bounds

Embed all matrices in $\ell^2$ on the primes, setting entries outside the hubs to zero. For distinct hubs $p,q$, let
$$
 A_x(p,q)=t_x,\qquad
 B_x(p,q)=t_x^2\big(\pi(x/\max(p,q))-\pi(\sqrt x)\big),\qquad
 W_x=A_x+B_x .
$$
Their diagonals are zero. In asymptotic inequalities we may assume $t_x/\sqrt{\log x/x}\le C<\infty$, with fixed $C$. Then
$$
 \|A_x\|_{\rm HS}^2\ll_C(\log x)^{-1},\qquad
 0\le B_x(p,q)\ll_C\frac1{\max(p,q)}.
$$
The first follows from $\pi(\sqrt x)\ll\sqrt x/\log x$; for the second, $\log(x/\max(p,q))\ge\tfrac12\log x$, so a uniform upper bound for $\pi$ suffices. The same entrywise bound holds for $W_\infty(p,q)=c^2/\max(p,q)$ off the diagonal. With $P_{>M}$ the projection onto primes above $M$, for $M\ge3$ one has
$$
 \|P_{>M}W_x\|_{\rm HS}^2
 \ll_C \frac1{\log x}+\sum_{q>M,\ q\ {\rm prime}}\frac{\pi(q)}{q^2}
 \ll_C \frac1{\log x}+\frac1{\log M}.
 \tag{2}
$$
In the middle term, first order each pair $p<q$ and count both positions, so any pair contributing has $q>M$. On a dyadic interval $(Q,2Q]$, the summand sum is $O((\log Q)^{-2})$, since both the count of $q$ and the value $\pi(q)$ are $O(Q/\log Q)$. Summing proves (2); for $W_\infty$ the term $1/\log x$ is absent. In particular all these Hilbert–Schmidt norms are bounded in this range by a constant depending on $C$.

For $G_x$, the expected number of cycles supported on any specified cyclic ordering of $k\ge2$ distinct hubs is bounded above by the product of its $k$ weights $W_x(p,q)$, including both adjacent transitions if $k=2$. Each valid simple cycle uses distinct original edges, so its presence probability is the product of the respective $t_x$ or $t_x^2$. Expanding the product of weights sums over all options, and hence upper bounds the sum over the valid ones. Invalid products, for example reusing a single direct edge for both transitions when $k=2$, only increase this bound. For $H_c$ the corresponding bound is the product of $W_\infty$ weights: for a specified simple $k$-cycle, $k\ge3$, edge-pair coordinates are distinct and independent, and for a two-cycle use $\mathbb E\binom{Z_{pq}}2=W_\infty(p,q)^2/2\le W_\infty(p,q)^2$. The countable graph and all nonnegative sums can be treated by monotone limits of finite restrictions.

## 3. A marked-tail estimate for cycles of every length

Here $W$ is either of the two preceding weight matrices. Fix $M_0$ sufficiently large in terms of $C$, and then $x$ sufficiently large, so that for $B=B_{M_0}$ and its complement $T$ one has $\|W_{TT}\|_{\rm op}\le\eta<1$, say $\eta=1/2$. This follows from (2). This argument does not assume $\|W\|_{\rm op}<1$. Let $H\subseteq T$ be the primes above $M\ge M_0$. For cycles entirely in $T$ that hit $H$, rotating the cyclic order to start at a marked member of $H$ and dropping all simplicity restrictions gives the upper bound
$$
 \sum_{k\ge2}\sum_{v\in H}(W_{TT}^k)_{vv}
 \le \frac{\|P_H W_{TT}\|_{\rm HS}^2}{1-\eta}.
 \tag{3}
$$
Indeed $(W_{TT}^k)_{vv}\le\eta^{k-2}\|W_{TT}e_v\|^2$, by self-adjointness and the operator norm, while each matrix entry of every power is nonnegative. Orientations and different marked starts can only overcount.

A simple cycle meeting $B$ visits some $a\in\{1,\ldots,|B|\}$ distinct base vertices, which can be anchored and written in cyclic order. Between consecutive base vertices, all internal hubs are in $T$; possibly there are none. Put $R=(I-W_{TT})^{-1}$, whose Neumann series has nonnegative entries. The matrix for all allowed-length segments, without simplicity restrictions, is
$$
 K=W_{BB}+W_{BT} R W_{TB}.
$$
A segment that also hits $H$ is bounded by the entry of
$$
 J=W_{BT}R P_H R W_{TB}.
$$
The product counts walks with a marked visit to $H$; a segment hitting several vertices of $H$ may contribute repeatedly. This remains an upper bound when $a=1$, in which case the single segment returns to its base vertex. There are at most $|B|^a$ choices of ordered base vertices and at most $a$ choices for the marked segment. The entries of $K$ are uniformly bounded. Moreover
$$
 \begin{aligned}
 \|J\|_{\rm op}
 &\le \|P_H R W_{TB}\|_{\rm HS}^2\\
 &\le\big(\|P_H W_{TB}\|_{\rm HS}
       +\|P_H W_{TT}\|_{\rm HS}\|R W_{TB}\|_{\rm op}\big)^2
 \ \ll_C \|P_H W\|_{\rm HS}^2 ,
 \end{aligned}
$$
where the identity $R=I+W_{TT}R$ and the uniform norm bounds were used. Summing over the finitely many possible lists of base vertices gives a constant depending on $C$ (through $M_0$) times $\|P_H W\|_{\rm HS}^2$. Together with (3) and (2), this proves that the expected number of cycles using a hub above $M$ is at most
$$
 O_C\!\left(\frac1{\log x}+\frac1{\log M}\right)
 \quad\text{for }G_x,\qquad
 O_C\!\left(\frac1{\log M}\right)
 \quad\text{for }H_c .
 \tag{4}
$$
These estimates hold for all $M\ge M_0(C)$ and all sufficiently large $x$ along a bounded scaling ratio. In particular $H_c$ has finite expected total cycle count: take $M=M_0$ in (4); the remaining simple cycles, in a fixed finite vertex set, have finite expectation by the finite Poisson moments.

## 4. Limit laws and the shape of the window

Fix $M$, keep only cycles whose hub labels all belong to $B_M$, and then let $x\to\infty$. Step 1 gives total variation convergence of the length-count vector (all lengths at once) and cycle-space dimension of this restriction to their values on the once-subdivided induced multigraph $H_c[B_M]$. The cycle space is spanned by simple cycles: split any nonempty finite even subgraph along a simple cycle and iterate on its decreasing edge count. Subdivision sends even subgraphs bijectively to even subgraphs, because the two edges at each inserted degree-two vertex are chosen together or not at all. If no cycle touches the removed hub set, both the full count vector and the cycle-space dimension equal their restricted values. Markov's inequality with (4), followed by $M\to\infty$, proves the total variation assertion. In particular $G_x$ has no odd cycle with probability tending to one in any fixed finite window; no such assertion is made above the window.

For continuity of $F(c)$, the forest probabilities in $H_c[B_M]$ are continuous in $c$ by finite-dimensional Poisson continuity, and by (4) converge locally uniformly to $F$. For strict positivity, enumerate the events that the given pair is doubled or that a given distinct-vertex cycle of length at least three is present. The sum of their probabilities is finite by the expected-cycle bound, and each probability is strictly less than one. Their complements are decreasing in independent Poisson coordinates. The product-measure Harris inequality, followed by a limit over finite lists, bounds their intersection below by the product of their probabilities, which is strictly positive. A two-cycle on $2,3$ alone gives $F(c)<1$ if $c>0$, and gives $F(c)\le e^{-c^2/3}(1+c^2/3)\to0$. Also, if $0\le c_1<c_2$, add an independent Poisson multigraph of new means $(c_2^2-c_1^2)/\max(p,q)$ to $H_{c_1}$. For the union to be a forest, the first must be a forest and at most one new $2,3$ edge can be added. Consequently $F(c_2)<F(c_1)$. Subcritical and supercritical statements now follow from the finite-window theorem at $c=0$ and monotone comparison with arbitrary large fixed $c$, respectively.

In the limit model, every four-cycle comes exactly from a two-cycle. Their absence is the intersection of the independent events $Z_{pq}\le1$, giving (1); the infinite product is positive by $\sum_{p<q}q^{-2}<\infty$. Strict separation from $F(c)$ follows because, conditioning on no parallel edges, any fixed three vertices still have all three edges with positive probability. This can also be seen by requiring exactly one edge on each of three specified pairs and no parallel edges on all others. A four-cycle of the original graph gives the equality of two products from its alternate edges. Conversely if an unordered pair of distinct squarefree semiprimes overlaps at a prime, their multiset of prime factors has a unique partition into two squarefree edges; doubles also have a unique partition. Any nontrivial collision therefore uses four different primes in two different matchings of the same four vertices, their union a four-cycle. This proves the multiplicative-Sidon equivalence including repeated choices in a two-fold product.

## 5. Source comparison and limitations

- [Liu and Pach, The number of multiplicative Sidon sets of integers, JCTA 165 (2019), 152–175](https://arxiv.org/abs/1808.06182), especially §§2.2, 3.1 and 3.2.3, use four-cycle-free graphs of product representations in deterministic enumeration. The product-graph connection is standard. Their count over arbitrary subsets of the initial interval is not the Bernoulli law in this theorem, and addresses four-cycles rather than the whole cycle space.
- [Bollobás, Janson and Riordan, The phase transition in inhomogeneous random graphs, RSA 31 (2007), 3–122](https://www2.math.uu.se/~svantejs/papers/sj178.pdf), Remark 2.5 and §17, especially Theorem 17.1 and Proposition 17.3, give neighboring Poisson-multigraph and Hilbert–Schmidt cycle-count methods. Here fixed prime labels survive as atoms of nonvanishing pair means after suppression; there is no claimed independence or Poisson distribution of the cycle counts themselves. The marked-tail argument uses only a sufficiently late tail norm below one, then handles arbitrary finite critical multiplier $c$ by separating finitely many heavy labels.
- [Croot, Granville, Pemantle and Tetali, Annals 175 (2012), 1507–1550](https://annals.math.princeton.edu/2012/175-3/p10) and [Balister, Bollobás and Morris, Annals 188 (2018), 49–143](https://annals.math.princeton.edu/2018/188-1/p02) consider a different random arithmetic model with uniform integers and a random hypergraph. The result here concerns only cycles in the fixed prime-product host with independent edge retention. No conclusion is made about those other sampling models.
- Targeted queries for random prime-product graphs and Bernoulli multiplicative-Sidon semiprime families did not locate this critical-window law. This is not an exhaustive novelty claim.

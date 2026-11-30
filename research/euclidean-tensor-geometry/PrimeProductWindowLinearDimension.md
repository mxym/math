# Linear dimension in prime product windows

We study an exact finite-dimensional space of counting functions on a prime-pair incidence graph. The observations count only prime vertices in two specified, disjoint boxes. In particular they omit both \(1\) and the product itself. The dimension statements are about linear spans of functions, not about identification of individual inputs.

## 1. Model and statements

Let \(H\) be large and let \(J_H=[3H^2/2,8H^2/5]\). For \(U\in J_H\) and \(W>0\), use the boxes
\[
 P=\mathbb P\cap[H,6H/5],\qquad
 Q(U)=\mathbb P\cap[U/(6H/5),(U+W)/H].
\]
They are disjoint. Write \(G_{U,W}\) for the bipartite graph on these vertices with edge \((p,q)\) whenever \(U\le pq\le U+W\). For a real interval \(I\), the counting function on its edges is
\[
 C_I(p,q)={\bf 1}_{p\in I}+{\bf 1}_{q\in I}.
\]
These are counts of the nontrivial prime divisors in the boxes, not general divisor counts. Fix any coefficient field and let \(D(U,W)\) be the dimension of the span of all \(C_I\) as functions on the edge set.

Two dimensions of the problem are different:
* **Uniform short windows.** Fix \(1/20<\omega<1\), and suppose \(W\asymp H^{1+\omega}\), with fixed comparison constants. For every fixed \(B>0\), uniformly in \(U\in J_H\), the number of components including isolated vertices satisfies
  \[
      c(G_{U,W})=O_{B,\omega}(H/(\log H)^B).
      \tag{1}
  \]
  Consequently \(D(U,W)=|P|+|Q(U)|-O_{B,\omega}(H/(\log H)^B)\).
* **Average and very thin windows.** Uniformly for \(1\le W\le H^2/100\) and \(U\) uniform on \(J_H\) in the Lebesgue sense,
  \[
      \mathbb E_U D(U,W)\asymp
        \min\!\left(\frac H{\log H},\frac W{(\log H)^2}\right).
      \tag{2}
  \]
  In particular, if \(W=o(H\log H)\), then for all but a vanishing fraction of \(U\) the dimension is \(o(H/\log H)\). Formula (2) is an average scale, not a statement of near-full dimension for each or almost every \(U\) between the two regimes.

## 2. The standard rank identity and the component structure

The span is the image of the linear map \(w\mapsto((p,q)\mapsto w(p)+w(q))\), where \(w\) ranges over weights on the vertices. Every interval function uses its indicator weight, while singleton intervals provide the coordinate weights. The map is the transpose of the usual unsigned incidence matrix under one convention. On each bipartite component its kernel has dimension one: a kernel weight is a constant on the left part and its negative on the right part. Isolated vertices each give one free weight. This proof works over every field, including characteristic two. Thus the standard identity is
\[
 D(U,W)=|P|+|Q(U)|-c(G_{U,W}).
 \tag{3}
\]
See also [Godsil–Royle, §8.2](https://doi.org/10.1007/978-1-4613-0163-9_8) for the general incidence-matrix context. If a list of scalar functions on the edge set linearly spans every count in this model, its size is at least \(D(U,W)\). The identity imposes no restriction on nonlinear representations.

There is also an exact description of the active components. Order the nonisolated left vertices by increasing \(p\). Their neighborhoods are contiguous intervals in the ordered right vertex set, with both endpoints decreasing in \(p\), since the real neighbor interval is \([U/p,(U+W)/p]\). A break between two consecutive active left vertices occurs exactly when their neighborhoods are disjoint. Indeed, if they overlap, a shared right vertex joins them. If they are disjoint, both monotone endpoints imply that all left vertices through the first have neighborhoods strictly above all left vertices starting at the second; no component can cross the break. Thus the number of components meeting an edge is one plus the number of breaks when the active left side is nonempty, and zero otherwise. This structural fact is elementary; quantitative control of the breaks uses prime intervals.

## 3. Proof of the uniform component bound

Fix \(1/20<\theta<\omega\). [Jia (1996), p. 21](https://doi.org/10.4064/aa-76-1-21-84) implies that, for every fixed \(B>0\), all but \(O_{B,\theta}(H/(\log H)^B)\) integer starts \(a\asymp H\) have a prime in \((a,a+a^\theta]\). The assertion uniformly on a fixed range of \(a/H\) follows by covering that range by finitely many dyadic intervals. We only use existence, not the number of primes in a good interval.

Take consecutive primes \(p<p'\) in all of \(P\), including possible isolated vertices in the ordering. If \(p'-p\le W/(4H)\), the common real interval of possible right vertices beginning at \(U/p\) has length
\[
 \frac{U+W}{p'}-\frac{U}{p}
 =\frac{W}{p'}-\frac{U(p'-p)}{pp'}
 \ \ge\ \left(\frac56-\frac25\right)\frac WH.
 \tag{4}
\]
It lies within the real \(Q(U)\) box. Its length is of order at least \(H^\omega\), so it contains \((a,a+a^\theta]\) with \(a=\lceil U/p\rceil\) for all large \(H\). The map from integer \(p\) in its box to \(a\) has bounded fibers: the magnitude of the derivative of \(U/p\) is bounded below by a fixed positive constant. Thus only \(O_{B,\theta}(H/(\log H)^B)\) such consecutive pairs can fail to share a prime \(q\) for short-interval reasons. The number of consecutive gaps larger than \(W/(4H)\) is \(O(H^2/W)=O(H^{1-\omega})\), by summing their disjoint lengths, and is absorbed by the same bound.

An auxiliary path on the left vertices, keeping edges between consecutive left vertices whenever they share some right vertex, therefore has \(O_{B,\theta}(H/(\log H)^B)\) components. Adding each right vertex incident with the prime-pair graph attaches it to at least one left component and cannot raise this count. It remains to bound isolated right vertices. Except for two fringes of total length \(O(W/H)\), the real right box lies in
\[
 [(U+W)/(6H/5),\,U/H].
\]
For a right vertex \(q\) in this interior, all of \([U/q,(U+W)/q]\) lies within the left box and has length \(\gg H^\omega\). The same application of Jia at \(a=\lceil U/q\rceil\), again with bounded fibers, leaves at most \(O_{B,\theta}(H/(\log H)^B)\) isolated right vertices in the interior. The fringe lengths bound their remaining number by \(O(1+H^\omega)\), also absorbed because \(\omega<1\). This proves (1), uniformly in \(U\). By the prime number theorem, the total number of vertices is of order \(H/\log H\).

## 4. Proof of the average scale

For the upper bound in (2), the vertex bound is \(O(H/\log H)\) uniformly. The dimension is also at most the number of edges. All possible vertices \(q\) lie in a fixed interval of length \(O(H)\) at scale \(H\). Integrating over \(U\), each fixed pair of primes in the two boxes contributes to the edge count on a set of length at most \(W\). Since \(|J_H|\asymp H^2\), the mean number of edges is \(O(W/(\log H)^2)\).

For the lower bound fix \(p\in P\). Restrict \(q\) to primes with \(pq\in[153H^2/100,157H^2/100]\). There are \(\asymp H/\log H\) such \(q\), uniformly in \(p\), by the prime number theorem on intervals of comparable lengths and bounded scaled endpoints. For each such \(q\), the interval \([pq-W,pq]\) lies in \(J_H\); for any \(U\) in it, this pair is an edge of \(G_{U,W}\). Let \(r_p(U)\) count these intervals covering \(U\). Its first moment on \(J_H\) is \(\asymp WH/\log H\). In the second moment two different intervals can overlap only when their primes differ by at most \(W/p\), and their overlap has length at most \(W\).

The standard upper-bound sieve for prime pairs gives, for even \(0<h\le H\), \(O(H\mathfrak S(h)/(\log H)^2)\) pairs at scale \(H\) with difference \(h\), where \(\mathfrak S\) is the two-point singular series and \(\sum_{1\le h\le L}\mathfrak S(h)\ll L\); odd differences give zero. See [Evans (2023), Lemma 2.1](https://doi.org/10.1017/S0305004122000251). It follows that
\[
 \int_{J_H}r_p(U)^2\,dU
   \ll \frac{WH}{\log H}
       \left(1+\frac{W}{H\log H}\right).
\]
Cauchy–Schwarz then shows that the fraction of \(U\) for which \(p\) is active is at least a constant times
\[
       \frac{W/(H\log H)}{1+W/(H\log H)}.
\]
For any graph in the model, the columns belonging to active left vertices have pairwise disjoint, nonempty supports on edges and are linearly independent over the coefficient field. Thus the dimension is at least the number of active left vertices. Averaging and summing the preceding probability over \(p\in P\) gives the lower bound of (2). The very thin-window consequence follows by Markov's inequality.

The argument gives no location-uniform transition near \(W\asymp H\log H\); (1) and (2) quantify different senses of a large dimension. The classical inputs are the incidence identity, Jia's short-interval theorem, and the prime-pair sieve. The comparison in this note concerns dimension estimates for product-window incidence, not priority for any of those inputs. Exact finite checks matched the component formula on 500 windows and the incidence dimension in 1,500 checks across characteristics 2, 3 and 5; they are not used in the proofs.

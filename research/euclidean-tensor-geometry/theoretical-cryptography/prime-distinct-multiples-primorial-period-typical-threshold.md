# A sharp typical threshold for matching distinct multiples of primes

This theorem concerns the prime-moduli variant with a starting point sampled uniformly over one primorial period. It determines the limiting distribution and a two-term asymptotic for the mean asked for by Erdős and Pomerance in §6. It does not concern the worst start in Erdős Problem #711 or the diagonal start in Problem #710.

## 1. Statement and scope

For an integer \(n\ge3\), let \(P_n=\prod_{p\le n}p\) and draw \(m\) uniformly modulo \(P_n\). Let \(H_{\mathbb P}(n,m)\) be the least nonnegative integer \(H\) such that one can choose distinct \(a_p\in\{m+1,\ldots,m+H\}\) for all primes \(p\le n\), with \(p\mid a_p\). Write
\[
 D=n^{2/3}(\log n)^{2/3}.
\]
Then for each fixed \(t\ge0\),
\[
 \Pr\bigl(H_{\mathbb P}(n,m)\le 2n-tD\bigr)
 \ \longrightarrow\ \exp(-t^3/24). \tag{1}
\]
For \(t<0\) the limit is 1. Equivalently \((2n-H_{\mathbb P}(n,m))/D\) converges in law to a nonnegative random variable with survival function \(\exp(-t^3/24)\). In addition,
\[
 \mathbb E H_{\mathbb P}(n,m)
 = 2n-24^{1/3}\Gamma(4/3)D+o(D). \tag{2}
\]
Integer parts can be inserted in (1) without changing the result. Uniformity over a full period means that the result is also an asymptotic density in \(m\) for each fixed \(n\) before sending \(n\to\infty\). There is no asserted transfer to ranges of \(m\) short relative to \(P_n\).

[Erdős–Pomerance, Matching the natural numbers up to \(n\) with distinct multiples in another interval (1980)](https://math.dartmouth.edu/~carlp/PDF/matching.pdf) study the **all-integer** periodic mean in Theorems 5–6. In §6 they ask for the average of precisely the prime-only function above with a uniform start over its primorial period, denoting it by \(g_P(n)\); there they deduce the upper bound \(n^{1+o(1)}\) from their Theorem 6. Their all-integer periodic mean is superlinear and is a different question. [Chen–Korsky, Improved Bounds for Distinct Multiples in Intervals, Theorem 1.2, v2](https://arxiv.org/html/2607.26450v2) prove the uniform-in-start upper bound \(h_{\mathbb P}(x)\ll x^{4/3}/(\log x)^{1/3}\). We use this as a deterministic small-prime reserve. Their Theorem 1.3 gives a superlinear lower bound for worst starts even for prime moduli; it does not conflict with a typical threshold near \(2n\). In particular, this result is not a worst-start upper bound for the prime-only variant, much less for the all-integer [Erdős Problem #711](https://www.erdosproblems.com/711). For short prime intervals, use the classical [Huxley \(7/12+\epsilon\) prime number theorem](https://doi.org/10.1007/BF01418933) (the uniform interval-count form is also recalled in [Heath-Brown, The Differences Between Consecutive Primes, V](https://academic.oup.com/imrn/article/2021/22/17514/5676434)). It gives the required uniform \(h/\log x\) estimate for \(x^{7/12+\epsilon}\le h\le x\); no small-prime-gap conjecture or prime-pair asymptotic enters.

## 2. The first-two-choice graph, with forced marks

For each \(p\le n\), let \(U_p\) be the first positive offset divisible by \(p\) after \(m\), so \(U_p\) is uniform on \(\{1,\ldots,p\}\). The \(U_p\)'s are independent over primes by CRT, even after a fixed shift of \(m\). Suppose \(H\ge n\) so all first choices are present. A prime \(p\) has exactly one available multiple if and only if \(U_p+p>H\), i.e. if and only if its offset \(U_p\) is in
\[
 J_p=(H-p,p]\cap\mathbb Z.
 \tag{3}
\]
This is empty when \(2p\le H\). In this case of exactly one multiple, represent the prime by a forced mark on vertex \(U_p\). Otherwise use only the first two multiples, represented by the edge \(\{U_p,U_p+p\}\) of length \(p\) on offset vertices \([1,H]\). (There may be other available offsets; discarding them is permissible for a sufficient condition.) Edge labels are primes, at most one edge per prime. Edges cannot be parallel between two given vertices because their length is unique. Marks have prime labels, independent of other labels, but a single prime is either an edge or a mark, never both.

An orientation of each edge toward the vertex used by its prime and the forced assignments for all marks are feasible exactly when no connected component of the unmarked simple graph contains more than one cycle, every unicyclic component contains no mark, and every tree component, including an isolated vertex, contains at most one mark. For necessity count the chosen edges and marks against the number of vertices of the component. For sufficiency orient a tree away from its marked vertex, or from any root if unmarked. In an unmarked unicyclic component orient the unique cycle consistently and all attached trees away from the cycle. This assigns all edges and marks to distinct vertices. In particular duplicate marks at a single position are an actual obstruction, not an artifact of discarding choices.

## 3. Why all other graph obstructions are negligible

Put \(T=\lfloor n^{1/2}(\log n)^{1/4}\rfloor\). We apply the first-two-choice graph only to primes \(T<p\le n\) and to \(H=2n-O(D)\) with \(H\ge n\). At \(H\ge2n\) the same argument applies with no marks. For a fixed current vertex \(x\) and a given prime label \(p\), there is at most one permitted other endpoint in this graph: if \(1\le x\le p\) it is \(x+p\), while if \(p<x\le 2p\) it is \(x-p\); outside \([1,2p]\) none. The probability for that edge is at most \(1/p\). For fixed endpoints the label is determined by their difference, and if allowed has edge probability at most \(1/T\). Write
\[
 \Lambda=\sum_{T<p\le n}1/p=\log2+o(1)<0.8
 \tag{4}
\]
for large \(n\), by Mertens. The graph is independent in its prime labels, subject to each label occurring at most once. When bounding a valid embedding, use this independence for its distinct labels. An upper bound can then sum over all label choices for tree edges, including those later discarded for repetitions.

**Two or more cycles.** Any connected component with at least two independent cycles contains a connected subgraph with \(v\) vertices, \(v+1\) edges, and minimum degree at least two. For example take a spanning tree plus two extra edges and iteratively delete leaves. The sum of \(\deg(x)-2\) is then 2, so the subgraph is a subdivision of one of the three shapes: two cycles joined at a vertex, two disjoint cycles joined by a path, or three internally disjoint paths joining two branching vertices. Thus for each \(v\) there are \(O(v^3)\) combinatorial shapes with a specified canonical root, tree, and ordered traversal. Start this tree at any of at most \(2n\) possible offsets (all endpoints are in \([1,2n]\), even if \(H>2n\)). Each outgoing tree edge costs at most \(\Lambda\) after summing its label because there is at most one endpoint for that label. The two remaining edges, with endpoints now fixed, have distinct labels from each other and the tree in any valid embedding; each costs at most \(1/T\). The probability any such subgraph exists is bounded by
\[
 O\left(\frac n{T^2}\sum_{v\ge1}v^3\Lambda^{v-1}\right)
 =O(n/T^2)=o(1).
 \tag{5}
\]

**A mark in a component with a cycle.** If a mark is connected to a cycle, the two are joined by a path meeting the cycle first at its endpoint, with length zero allowed. Use this marked, rooted lollipop as the counted subgraph. There are \(O(v^2)\) shapes for \(v\) graph vertices, a spanning tree of \(v-1\) edges, and one extra closing edge. The sum of probabilities over all choices of initial mark label and position is its expected count
\[
 M:=\sum_{H/2<p\le n}|J_p|/p\ll D^2/(n\log n),
 \tag{6}
\]
since \(|J_p|\ll D\) and there are \(O(D/\log n)\) primes in the top \(O(D)\) interval by the short-interval PNT. Thus the probability of such an obstruction is \(O(M/T)=o(1)\) after the same convergent \(\Lambda\)-sum.

**Two marks at distinct vertices in one component.** Take a simple path of length \(j\ge1\) joining two marks. Start from the first mark, at cost \(M\) after summing labels and positions. Its offset \(x\) is at least \(H-n+1=n-O(D)\), since \(J_p\subset[H-n+1,n]\). Thus the first graph edge out of \(x\) must have \(p\ge x/2>n/3\) for large \(n\). Its total probability after summing labels is at most \(\sum_{n/3<p\le n}1/p=O(1/\log n)\); all later edges cost at most \(\Lambda^{j-1}\). For a given endpoint the total chance of the last mark over its allowed prime labels is at most
\[
 \sum_{H/2<p\le n}1/p=O(D/(n\log n)).
\]
Any valid embedding uses different labels for its two marks and all intermediate edges. The total probability for this type of obstruction is therefore
\[
 O\left(M\frac{D}{n(\log n)^2}\sum_{j\ge1}\Lambda^{j-1}\right)
 = O\left(\frac{D^3}{n^2(\log n)^3}\right)=o(1).
 \tag{7}
\]
This first-edge saving is why we restrict the edges to the **first two** choices, not to arbitrary pairs among the multiples.

It follows from (5)–(7) and the orientation criterion that the large-prime first-two-choice graph can be assigned its representatives with probability
\(\Pr(C_H=0)+o(1)\), where \(C_H\) counts pairs of singleton primes at the same offset. The errors here hold uniformly for \(0\le 2n-H=O(D)\); when \(H\ge2n\) there are no marks and (5) alone bounds failure. All singleton primes are \(>H/2>T\), so \(C_H\) is also the singleton collision count in the full prime problem.

## 4. Singleton collisions and the constant \(1/24\)

Let \(\Delta=2n-H\) with \(\Delta\sim tD\) and fixed \(t>0\). Singletons are only at primes \(p>H/2\); each integer interval \(J_p\) in (3) has size \(2p-H\), and these intervals are nested. Because the \(U_p\)'s are uniform and independent, the probability that distinct primes \(p,q\) have the same singleton is exactly \((\min(2p-H,2q-H))/(pq)\). Put \(u_p=(n-p)/\Delta\) at the eligible primes, so \(u_p\in[0,1/2)\). The short-interval PNT implies weak convergence of the measures
\[
 \frac{\log n}{\Delta}\sum_{H/2<p\le n}\delta_{u_p}
 \ \Longrightarrow\ du\big|_{[0,1/2]}.
\]
Indeed every fixed subinterval of positive relative length maps to a length \(\asymp\Delta\gg n^{7/12+\epsilon_0}\) interval with \(x\asymp n\), where one may fix \(\epsilon_0<1/12\); partition into such intervals to test continuous functions. Thus \(p,q\sim n\) uniformly, and summing unordered distinct pairs gives
\[
 \mathbb E C_H\ \sim\
 \frac{\Delta^3}{2n^2(\log n)^2}\int_0^{1/2}\!\!\int_0^{1/2}
       (1-2\max(u,v))\,du\,dv
 =\frac{\Delta^3}{24 n^2(\log n)^2}\ \longrightarrow\ t^3/24 .
 \tag{8}
\]
The double integral is \(2\int_0^{1/2}u(1-2u)\,du=1/12\). The removal of the diagonal in the pair sum is negligible since the number of eligible primes tends to infinity. Integer endpoints do not affect (8).

For every fixed \(j\), expand \(\mathbb E(C_H)_j\) over ordered \(j\)-tuples of distinct unordered prime pairs, where \((x)_j=x(x-1)\cdots(x-j+1)\). For tuples whose \(2j\) prime labels are distinct the probabilities multiply. Their sum tends to \((t^3/24)^j\): the product-of-marginals sum from all ordered \(j\)-tuples is \((\mathbb E C_H)^j\), and the contribution to that product from tuples using at most \(2j-1\) labels is at most \(O_j(L^{2j-1}(\Delta/n^2)^j)=o(1)\), with \(L=O(\Delta/\log n)\) the number of eligible primes. For any actual joint event with repeated labels, build the graph on its prime labels with pair events as edges. Every component on \(s\) labels requires all \(s\) singletons to coincide at one offset, which has probability at most \(O_j(\Delta/n^s)\), and different components are independent. There are \(O_j(L^s)\) choices for that component's prime labels, giving a component contribution
\[
 O_j(L^s\Delta/n^s)=
 O_j\bigl(\Delta^{s+1}/(n^s(\log n)^s)\bigr).
\]
This is bounded for \(s=2\) and tends to zero for \(s\ge3\); at fixed \(j\), only finitely many graph patterns occur, and some component has \(s\ge3\) for any repeated label. All factorial moments therefore converge to the Poisson ones, or equivalently one can apply even/odd Bonferroni to the resulting limiting factorial sums and then send the truncation length to infinity. In particular
\(\Pr(C_H=0)\to\exp(-t^3/24)\).
For \(\Delta=o(D)\), \(\Delta\ge0\), monotonicity of the nested singleton windows bounds \(\mathbb E C_H\) by the mean at any wider \(\eta D\); (8) and \(\eta\downarrow0\) give \(\Pr(C_H=0)\to1\). For \(H>2n\), \(C_H=0\) identically.

## 5. The small-prime reserve and the exact threshold

By Chen–Korsky Theorem 1.2 the primes \(p\le T\) always admit distinct multiples in a block of
\[
 H_0=O(T^{4/3}/(\log T)^{1/3})=O(n^{2/3})=o(D)
\]
consecutive positions. Take an integer upper bound independent of \(m\), using their theorem, and reserve the first \(H_0\) positions of the full interval. The tail of length \(H-H_0\) begins at \(m+H_0\), still uniform modulo \(P_n\). It need not be conditioned on which small-prime representatives were used, since they are in a disjoint block. With \(H=\lfloor 2n-tD\rfloor\), the tail has asymptotically the same \(\Delta/D\); in it use the large-prime first-two-choice graph. If \(t\ge0\), §§3–4 give success probability \(\exp(-t^3/24)+o(1)\) for this sufficient construction, including \(t=0\). Conversely any singleton collision in the full interval forbids an assignment even with all choices available, and its absence has the same limiting probability. If \(t<0\), \(H-H_0\ge2n\) eventually, so the tail absence of marks and (5) show success with probability \(1-o(1)\). This proves (1). The open-interval version instead produces an additive change of one in \(H_{\mathbb P}\), negligible here.

## 6. Integrating the two tails gives the expectation

For the positive deficiency tail, fix \(D\le\Delta\le n\), take the top primes \(p\in[n-\Delta/4,n]\), and choose a common integer subinterval \(J\subset J_p\) of length \(\asymp\Delta\) for every such \(p\). For example using the smallest integer at least \(n-\Delta/4\) as the lower bound for \(p\) gives a common interval of length \(\ge\Delta/2-O(1)\). The short-interval PNT applies uniformly because \(\Delta\ge D\), and supplies \(\gg\Delta/\log n\) primes. The number \(K\) whose singleton positions fall in \(J\) is a sum of independent Bernoulli variables with mean
\(\mu_J\gg\Delta^2/(n\log n)\) and \(\mu_J\ll\Delta\).
An elementary lower Chernoff bound gives \(\Pr(K<\mu_J/2)\le e^{-c\mu_J}\). Conditional on the set of primes hitting \(J\), their positions are independent uniform in \(J\). With at least \(\mu_J/2\) positions, the probability they are all distinct is at most \(\exp(-c\mu_J^2/|J|)\) by the birthday product (and zero if more positions are chosen than slots). Hence uniformly in this range,
\[
 \Pr(H_{\mathbb P}\le 2n-\Delta)
 \ll \exp(-c\Delta^3/[n^2(\log n)^2])=\exp(-c(\Delta/D)^3).
 \tag{9}
\]
For \(n<\Delta\le 2n\), monotonicity gives a bound by the right side of (9) at \(\Delta=n\), hence by the right side at \(\Delta\) with \(c\) replaced by \(c/8\), since \(n^3\ge\Delta^3/8\). Beyond \(2n\) the event is empty. This supplies uniform integrability for the positive part of the normalized deficiency.

For the excess-length tail, let \(u\ge1\). If \(2n+uD\) is beyond the deterministic \(h_{\mathbb P}(n)\), the probability of failure is zero. In the remaining range, choose
\[
 T_u=\left\lfloor c_0(uD)^{3/4}(\log n)^{1/4}\right\rfloor
\]
with fixed absolute \(c_0>0\) sufficiently small. By \(h_{\mathbb P}(n)\ll n^{4/3}/(\log n)^{1/3}\), one can ensure \(n^{1/2}<T_u\le n\) uniformly in this nontrivial range for large \(n\). Also \(\log T_u\asymp\log n\), and its deterministic small-prime block costs \(h_{\mathbb P}(T_u)\le uD/2\) after shrinking \(c_0\). The remaining block therefore has at least \(2n\) positions (integer rounding is absorbed in the slack), with no singleton primes. The same proof of (5), with \(\sum_{p>T_u}1/p\le\log2+o(1)\), gives
\[
 \Pr(H_{\mathbb P}>2n+uD)\ll n/T_u^2
 \ll u^{-3/2}(\log n)^{-3/2}.
 \tag{10}
\]
The entire integral over \(u\ge1\) is \(o(1)\); the integral over \(0\le u\le1\) is \(o(1)\) by the convergence statement for \(t<0\) and dominated convergence. So the negative part of the normalized deficiency has mean \(o(1)\). Integrating (1) using (9) for the positive part gives its mean \(\int_0^\infty e^{-t^3/24}\,dt+o(1)=24^{1/3}\Gamma(4/3)+o(1)\), proving (2).

Prime labels, not actual edge endpoint events, are independent. The two endpoint positions within a label are deterministic functions of the same residue. The common-period random offset is part of the theorem. The graph argument uses only the first two multiples as a **sufficient** condition, sandwiches its error against genuine singleton necessity, and does not approximate the perfect matching event by independent bins without controlling the other Hall obstructions.

## 7. Finite sanity checks

Two independent finite comparisons give partial checks of the argument, not substitutes for the asymptotic proof.

- For all \(\binom 52\) possible edges on a labelled five-vertex set, enumerate every simple graph and each assignment of 0, 1, or 2 forced marks to each vertex. This yields \(2^{10}3^5=248{,}832\) instances. In each case compare the test “edges plus marks are at most the number of vertices in each component” with exhaustive orientation feasibility. In the latter test, first reject coincident marks, reserve their vertices, and try each endpoint of each successive edge if free. The two tests agreed in every instance.
- For \(n\in\{3,4,5,6,7,8,11,13,17\}\), enumerate every \(H=n,\ldots,2n\) and every \(0\le m<P_n\). This is 83 \((n,H)\)-windows and \(9{,}641{,}334\) triples \((n,H,m)\). For each triple take the first positive multiple offset as \(p-(m\bmod p)\), retain it when adding \(p\) would exceed \(H\), and count unordered collisions by adding the previous number of retained offsets at the same vertex. For each window, the total agreed exactly with the independent formula \(\sum_{p<q\le n}\max(0,2p-H)P_n/(pq)\), the sum running over primes.

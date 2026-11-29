# Prime-difference constraints with prescribed incidences

This note studies an abstract question about short integers with divisibility relations. The input is an **explicit list of pairwise coprime edge moduli**, not an integer whose factors are unknown. We give a deterministic construction governed by a graph parameter, and a quantitative obstruction to choosing all incidences independently at random.

## 1. A constructive weighted-degeneracy bound

Let a bipartite graph have $m$ vertices on each side, and attach a modulus $M_e\ge2$ to each edge. All edge moduli are pairwise coprime. Edge $uv$ asks for $M_{uv}\mid z_u-z_v$. We want $2m$ distinct positive integers, all left labels greater than all right labels, so every left-minus-right difference is positive.

Give edge $e$ weight $\log M_e$, using natural logs. For a vertex order, its cost is the maximum, over vertices, of the sum of incident weights going to earlier vertices. Define $D$ to be the minimum order cost. Then
$$
D=\max_{\emptyset\ne U\subseteq V}\;\min_{v\in U}
         \sum_{u\in U:\,uv\in E}\log M_{uv}.
\tag{1}
$$
Indeed, the last vertex in any order restricted to $U$ pays its full degree in $U$. Conversely, repeatedly remove a minimum weighted-degree vertex, and reverse the removal order. At each removal the removed degree is at most the right side of (1), and it is exactly that vertex's earlier degree in the reverse order. Degree comparisons can be done by comparing integer products of moduli, without numerical logarithms.

For this order, let $B_0=2m\exp(D)$, an integer. Process vertices in order. At vertex $v$, the requirements to earlier neighbors give one CRT residue class modulo the product of the corresponding edge moduli, at most $\exp(D)$. The right-side interval $[1,B_0]$ and left-side interval $[B_0+1,2B_0]$ each contain at least $2m$ points in that residue class. Fewer than $2m$ labels have been used, so an unused point exists in the correct interval. Future edges will be handled at their later endpoint. Thus
$$
\log\max_v z_v\le D+\log(4m),
$$
with deterministic polynomial bit cost in the explicit graph and moduli. This is an upper bound, not a lower bound on the labels of all possible simultaneous solutions.

A useful constructive application is when only the distinct primes in a list $\mathcal P\subseteq[X,2X]$ are prescribed, and each prime can be assigned to any edge. Put $W=\sum_{p\in\mathcal P}\log p$. Assign the primes to the $2m-1$ edges of an alternating path, placing each prime into the currently least-loaded edge and multiplying its modulus by that prime. Just before an edge's last addition its load is at most $W/(2m-1)$; thus no final edge weight exceeds $W/(2m-1)+\log(2X)$. Every nonempty induced subgraph of a path has a vertex of degree at most one, so (1) bounds $D$ by the maximum edge weight. In particular there are explicit lists with
$$
\log\max_v z_v\le \frac{W}{2m-1}+\log(2X)+\log(4m)
$$
that realize all assigned divisibilities. An unused edge can be omitted. This is sharp in its leading weight for the order-cost method: for every assignment and order the total earlier weight is $W$, and the first vertex pays zero, so some vertex pays at least $W/(2m-1)$.

## 2. An obstruction to independently random incidences

Fix $X>1$, $B\ge2$ integral, a nonempty set $\mathcal P$ of $K$ primes in $[X,2X]$, and choose independently for each prime $p$ a uniform prescribed pair from $[m]\times[m]$. The probability that this assignment is realizable by two lists with all entries in $[1,B]$ and every cross difference nonzero is at most
$$
\min\left\{1,\ B^{2m}
\left(\frac{\log B}{K\log X}\right)^K\right\}.
\tag{2}
$$
This even allows nonpositive differences and repetitions within either list.

To prove (2), fix the lists. Write $k_p$ for the number of cross differences divisible by $p$. Each of the $m^2$ nonzero differences has absolute value less than $B$, hence has at most $\log B/\log X$ distinct prime divisors in the interval. Consequently $\sum_p k_p\le m^2\log B/\log X$. The independent assignment succeeds for the fixed lists with probability $\prod_p(k_p/m^2)$, bounded by the $K$th power of the mean by AM--GM. The union bound over at most $B^{2m}$ ordered lists gives (2). The zero-difference exclusion is essential.

For $\mathcal P$ the full set of primes in $[X,2X]$, fix $0<\beta<1$ and put $m=\lfloor X^\beta\rfloor$. The prime number theorem gives $K\log X=(1+o(1))X$. For fixed $0<\delta<\beta/2$ and $\log B\le(\beta/2-\delta)X/m$, (2) is at most $\exp((-2\delta+o(1))X)$. Indeed the two logs in the bound are at most $(\beta-2\delta)X$ and $-\beta X+o(X)$ respectively. At the other end, with probability $1-o(1)$ the largest number of primes incident to any one left vertex is $(1+o(1))K/m$: each such count is binomial with mean $K/m\gg\log X$, so a multiplicative Chernoff bound and a union bound apply. Place all right vertices before the left vertices. Their largest earlier weight is at most $(1+o(1))(K/m)\log(2X)=(1+o(1))X/m$. The construction in Section 1 therefore realizes independently prescribed pairs with logarithmic height $\Theta(X/m)$ with probability tending to one. In particular a height exponent $\alpha<1-\beta$ cannot be attained by first choosing independent uniform incidences and then solving for the integer labels, regardless of how the simultaneous congruences are solved.

## 3. Scope and checks

- [Umans and Wang, Conjectures 3.2–3.3](https://arxiv.org/abs/2511.10851) ask for difference covers of all integers in an interval, with no independently prescribed prime incidences. Their prime-product argument yields the unrestricted necessary bound $\alpha+2\beta\ge1$. Equation (2) uses that argument inside a random-assignment union bound; it **does not** strengthen the necessary bound for their unrestricted conjecture. The [one-progression obstruction](https://arxiv.org/abs/2608.06681) assumes a different restriction on the actual differences; we make no progression assumption.
- The constructive part requires explicit moduli or an explicit prime list. Even generating the entire prime interval and writing its incidences costs at least its output length, so this does not yield a bit-polynomial construction taking only an unrelated binary integer $N$, or a general factoring result.
- Exact finite controls compared greedy peeling with both all vertex orders and the induced-subgraph expression in (1) for 240 graphs, and checked the CRT solutions and positivity. The incidence count and prime-product divisibility were separately checked on 2,192 small nondegenerate list pairs. No asymptotic conclusion depends on these controls.

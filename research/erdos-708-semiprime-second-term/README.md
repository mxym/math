# The second-order term in the interval product-cover problem for semiprimes

Research note with a written proof and exact finite checks. This version has not received independent whole-proof review or external peer review.

For a nonempty finite set $A\subseteq\mathbb Z_{\ge2}$ of distinct integers, put $M=\max A$. If $I$ is an interval of $M$ consecutive positive integers, define
$$
 \tau(A,I)=\min\left\{|B|:B\subseteq I,\quad
                  \prod_{a\in A}a\ \bigm|\ \prod_{b\in B}b\right\}.
$$
The convention is “at most” when taking uniform upper bounds; each selected location is used at most once. Write $\Omega(a)$ for the number of prime factors with multiplicity. Let $g_2(n)$ be the largest $\tau(A,I)$ over all $|A|=n$ with $\Omega(a)=2$ for all $a\in A$. Let $g_2^{\mathrm{sf}}(n)$ impose also that the inputs be squarefree, and let $g_{\le2}(n)$ instead allow $\Omega(a)=1$ as well as $2$.

**Theorem.** All three extremal functions satisfy
$$
 g_2^{\mathrm{sf}}(n),\ g_2(n),\ g_{\le2}(n)
     = 2n-\sqrt{6n}+O(1),\qquad n\to\infty.                       \tag{1}
$$
The upper bound holds uniformly in the prime sizes and the position of the interval, with no restriction on $M$ in terms of $n$. For $g_2(n)$, the proof gives $g_2(n)\le 2n-\sqrt{6n}+17$. The lower bound is constructed with distinct products of two different primes. This addresses a restricted class in [Erdős Problem #708](https://www.erdosproblems.com/708); it does not give the $2n$ bound or the second-order term for unrestricted inputs. If intervals of signed integers are allowed, reflection covers an entirely negative interval, and an interval containing zero has $\tau=1$.

## 1. Selecting one multiple per input, then using available squares

Assume first that all inputs have $\Omega(a)=2$. For each prime $p$ in the input set let
$$
 d_p=\sum_{a\in A}v_p(a),\qquad \sum_p d_p=2n.
$$
The whole interval has enough valuation in every coordinate: $\prod_{a\in A}a\mid M!$, and $M!\mid\prod_{b\in I}b$ by the binomial coefficient identity for a consecutive interval.

Assign each $a\in A$ to an arbitrary multiple $b(a)\in I$, not necessarily injectively. This is possible because $a\le M$. Let $B_0$ be the set of occupied locations and $A_b$ the input group assigned to $b\in B_0$. Put
$$
 m_{b,p}=\max_{a\in A_b}v_p(a),\qquad
 c_b=\sum_p m_{b,p},\qquad c_p=\sum_{b\in B_0}m_{b,p},\qquad
 S_0=\sum_{b\in B_0}(c_b-1).
$$
Thus $c_b=\Omega(\operatorname{lcm}(A_b))$, in particular $c_b\ge2$. These are **credited** valuations: selecting $B_0$ supplies at least $c_p$ at each $p$, and $c_p\le d_p$ since the groups partition $A$. Further,
$$
 \sum_p c_p=\sum_b c_b\le 2S_0.                                  \tag{2}
$$
For any selected positions with prescribed nonnegative credits $u_p\le d_p$ that do not exceed their actual valuations, one can finish with at most $\sum_p(d_p-u_p)$ additional positions. Indeed, while a prime has a positive **actual** deficit, some unselected multiple of it exists, by the full valuation supply of $I$. Each addition reduces the total actual deficit by at least one, and the initial actual deficit is at most the deficit in the credits.

A prime is called small if $p^2\le M$, and good if $d_p-c_p\ge2$. Let $Q$ be the set of small good primes for which $p^2\notin A$, and write $q=|Q|$. For each $p\in Q$, choose a position in $I$ divisible by $p^2$. If this position is already in $B_0$, it has at most one previously credited unit at $p$, since $p^2\notin A$. Credit one more unit there, at no cost in positions. If the position is outside $B_0$, credit two units there at a cost of at most one position. Distinct choices for these primes may coincide; this helps, since credits at different prime coordinates can be paid by the same position. Goodness ensures the credits never exceed $d_p$. Thus each prime in $Q$ adds at least one to the difference between total credits and the number of selected positions. Applying the finishing argument gives
$$
 \tau(A,I)\le 2n-C,\qquad C:=S_0+q.                             \tag{3}
$$
A small good prime with $p^2\in A$ is deliberately excluded from the bonus. Its square may already have both units credited at its only square-multiple location, and the separate accounting below handles that case.

## 2. A graph bound on the necessary saving

View $A$ as a graph whose vertices are the primes in $A$, with one edge for each product $pq$, and with a loop for each square input $p^2$. There are no parallel edges. Loops contribute two to the vertex demand $d_p$. Delete all vertices that are not good, and let $n'$ be the number of remaining edges, loops included. Every original vertex has $c_p\ge1$, so (2) gives
$$
 n-n'\le\sum_{\{p:\ d_p-c_p\le1\}}d_p
       \le\sum_p c_p+\#\{p:d_p>0\}\le4S_0.                       \tag{4}
$$

For a group $A_b$, let $v_b$ be the number of different prime labels in that group. Let $\ell$ be the total number of square inputs. In this semiprime setting
$$
 S_0=\sum_{b\in B_0}(v_b-1)+\ell .                               \tag{5}
$$
Indeed $m_{b,p}=2$ exactly when the unique possible input $p^2$ is assigned to that group; otherwise each positive $m_{b,p}$ is 1. The ordinary graphic rank of the remaining graph, with loops ignored, is at most $\sum_b(v_b-1)$: put a tree on each group's $v_b$ labels. The union of these trees connects the endpoints of every original non-loop edge, hence has rank at least that of the surviving graph, while its rank is at most its total number of tree edges. This reasoning also permits single-vertex components supporting a loop.

In each remaining connected component $i$ write $v_i$ for its total number of vertices and $s_i$ for its number of small vertices, and put $C_i=v_i-1+s_i$. Every remaining small vertex either belongs to $Q$ or has its own square among the inputs, so by (5)
$$
 \sum_i C_i\le \sum_b(v_b-1)+q+\ell=C .
$$
Vertices that are not small form an independent set even in the original graph: the product of any two such primes exceeds $M$, and no loop is possible there. Hence the number $e_i$ of edges in component $i$ satisfies
$$
 \begin{aligned}
 e_i
 &\le s_i(v_i-s_i)+\binom{s_i}{2}+s_i\\
 &=s_i C_i-\tfrac32s_i^2+\tfrac32s_i
 \le C_i^2/6+\tfrac32s_i .
 \end{aligned}                                                  \tag{6}
$$
The last inequality is completion of the square, with the quadratic optimized at $s_i=C_i/3$. Summing (6) and using (4) yields
$$
 n\le C^2/6+\tfrac32 C+4S_0\le C^2/6+\tfrac{11}{2}C .
$$
Therefore $C\ge\sqrt{6n+(33/2)^2}-33/2\ge\sqrt{6n}-33/2$. Together with (3) this proves the asserted uniform upper bound.

The same argument applies to semiprime targets contained in $[2,M]$ when $M$ need not itself be a semiprime. Thus for a general set of $n$ inputs with $\Omega\le2$, first cover the $m$ semiprimes at cost at most $2m-\sqrt{6m}+17$, taking zero positions if $m=0$. The extra $n-m$ prime inputs create total actual deficit at most $n-m$, so they can be filled with at most that many further locations. For $n\ge6$, $(n-m)+\sqrt{6m}\ge\sqrt{6n}$: the left side is concave as a function of $m$ on $[0,n]$ and has endpoint values $n$ and $\sqrt{6n}$. This proves the upper half also for $g_{\le2}$.

## 3. Two prime boxes give the matching lower bound

For large $n$, take
$$
 s=\left\lceil\sqrt{2n/3}\right\rceil+1 .
$$
Then $\binom{s}{2}+s^2\ge n$ and $s\le n$. Choose $s$ primes in each of the two fixed relative boxes $[Y,1.01Y]$ and $[1.50Y,1.51Y]$, for sufficiently large $Y$; the prime number theorem suffices. Refer to the primes in these boxes as lower-box and upper-box primes. Take $n$ distinct pair products with at least one lower-box endpoint, excluding squares. Require a perfect matching between the two boxes to be among the chosen edges; this is possible by the preceding capacity inequalities, and ensures every prime appears. Let $M$ be the largest selected pair product. We have
$$
  1.50Y^2\le M\le 1.5251Y^2 .
$$
Thus every product of two distinct relevant primes, and every lower-box prime square, exceeds $M/2$. Every upper-box prime square exceeds $M$ by a fixed positive multiple of $Y^2$.

Choose a positive center $x$ by CRT. For a lower-box prime $p$ impose $x\equiv p^2\pmod{p^3}$, so that $v_p(x)=2$. For an upper-box prime $p$ impose $x\equiv p\lfloor p/2\rfloor\pmod{p^2}$, so that $v_p(x)=1$ and the distance from $x$ to the nearest multiple of $p^2$ is at least $(p^2-p)/2>M/2$ for large $Y$. All these moduli are pairwise coprime. Increase $x$ by a multiple of their product as needed to put the whole interval
$$
 I=\{x-\lfloor(M-1)/2\rfloor,\ldots,x+\lceil(M-1)/2\rceil\}
$$
in the positive integers. Its displacement from the center is at most $M/2$ on either side.

Every product of two distinct relevant primes divides $x$ and cannot divide another position at nonzero displacement at most $M/2$. The same holds for each lower-box prime square. All upper-box squares are absent from $I$ by their separate CRT conditions. Consequently **each noncentral position contributes at most one unit of total relevant valuation**, while the center contributes exactly $3s$ units. Any cover avoiding the center needs at least $2n$ positions; one containing it needs at least $1+2n-3s$. Both therefore need at least
$$
 2n-\sqrt{6n}-O(1)
$$
positions, since $3s=\sqrt{6n}+O(1)$. This proves the lower bound for squarefree inputs and hence for all three classes.

The split at $\sqrt M$ is important for the second-order coefficient. With all primes in a single close box, almost every relevant square must occur somewhere in $I$, whether or not it occurs at the center. The two-box construction pays for one extra square unit per lower-box prime but makes the upper-box squares genuinely absent. Its two boxes have equal limiting size, as suggested by the optimal small-vertex fraction in (6).

## Prior work and checks

- P. Erdős and J. Surányi, [*Megjegyzések egy versenyfeladathoz*](https://users.renyi.hu/~p_erdos/1959-07.pdf#page=9), *Mat. Lapok* 10 (1959), 39–48, §9, printed p. 44, use all pair products of one close prime box, including squares, and place the exceptional high-valuation sites by congruences. At $n=\ell(\ell+1)/2$ their construction needs $\ell(\ell-1)+1=2n-2\ell+1$ sites; this proves the classical leading lower bound. The use of valuations and a congruence construction is not new here. The two boxes, absence of the upper-box squares, and matching graph-cost upper bound supply the different $\sqrt{6n}$ loss.
- The preprint [*Partial Progress Toward the Asymptotic 2n Upper Bound for Erdős Problem #708*](https://aixiv.science/pdf/aixiv.261127.000002v1.0.pdf), §4, Theorem 4, gives a sharp **leading** constant $k/(k-1)$ for products of $k$ primes in a common scale. Its lower-bound construction (Part 3, p. 13) also centers a short interval at a common multiple. For $k=2$ it counts $2r$ units at the center from $r$ primes in one close box and gives the bound $2n-2r$; even taking all pairs, this has loss $2r=\sqrt{8n}+O(1)$. It does not give the sharp second-order coefficient in (1); the upper bound of (1) is also not subject to a common-scale hypothesis. For general integer inputs, [the coefficient-six preprint](https://hexagonmath.org/pdf/2611.01306v1) is a separate unrestricted bound. This note makes no claim on that coefficient or on priorities not resolved by the cited sources.
- Exact checks tested the upper valuation bookkeeping and graphic inequality on 2,750 finite interval assignments, including 2,231 with a square input and 47 instances of a loop vertex with residual demand at least two. For the lower construction, literal valuation lists of all occupied positions in three CRT intervals with $n=5,11,20$ and lengths $16{,}171$, $17{,}441$, $18{,}203$ showed that every noncentral occupied position has exactly one unit, and verified cover minima $5,14,29$ respectively. These are finite checks, not inputs to the proof.

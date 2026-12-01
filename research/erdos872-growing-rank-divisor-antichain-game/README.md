# Growing-rank lower bounds for the divisor-antichain game (Erdős #872)

In this game two players alternately choose integers from $\{2,\ldots,n\}$, keeping the chosen set an antichain under divisibility. The game ends when the antichain is maximal. Prolonger maximizes the total number of moves, and Shortener minimizes it. Write $L(n)$ for the value when Prolonger starts and $L_{\mathrm S}(n)$ when Shortener starts.

**Theorem.** For either value $V(n)\in\{L(n),L_{\mathrm S}(n)\}$ and each fixed integer $r\ge1$,
$$
V(n)\gg_r \frac{n(\log\log n)^{r-1}}{\log n}.
\tag{1}
$$
In fact, writing $\log_j$ for the $j$-times iterated natural logarithm,
$$
\liminf_{n\to\infty}
\frac{\log\bigl(V(n)\log n/n\bigr)}
     {(\log_3 n)(\log_4 n)}
\ \ge\ \frac{1}{\log 2}.
\tag{2}
$$
The lower bound is strictly larger in order than the bounds from every fixed $r$. It does not determine the true order of $V(n)$, nor does it give a linear lower bound.

The combinatorial step lets the rank grow: when a reply can destroy many live targets, the strategy covers the labels that occur in almost every target of the largest weighted star. It uses neither a fixed-rank case split nor a strategy that must win every target.

## 1. A weighted bank for independent targets

Consider the independent-set game on a finite simple graph, in which players add one legal vertex (one not yet chosen and not adjacent to a chosen vertex) on each turn, with opposite objectives for the total length. Let $T_0$ be an independent set of **targets** present in the initial legal graph, and suppose that each target has at most $K$ neighbors there. If the next player is Prolonger and $K\ge1$, Prolonger can force at least
$$
\frac{|T_0|}{(K+2)^K}
\tag{3}
$$
target selections in the rest of the game, counting targets selected by either player. For $K=0$ all targets will be selected, so the same bound holds.

At any position write $T$ for the targets still legal. The *labels* are the currently legal non-target vertices. For $t\in T$ let $d(t)$ be its number of legal neighbors, all of which are labels by independence. Set $R=K+2$, $w(t)=R^{-d(t)}$, and
$$
\mathcal B=(\text{number of targets already selected in this continuation})
             +\sum_{t\in T}w(t).
\tag{4}
$$
Legality can only be lost. Hence the weights of surviving targets never decrease. Choosing a target removes only that target from $T$ and scores one, replacing its weight by $1$; this also holds for a target chosen by Shortener. Initially $\mathcal B\ge |T_0|R^{-K}$.

Now consider a Prolonger turn with $T\ne\varnothing$. If no legal label is adjacent to a live target, Prolonger chooses any live target and no possible Shortener reply can reduce the bank. Otherwise choose a legal label $a$ with largest live star weight, say $H>0$, and put $S=\{t\in T:t\sim a\}$. Thus $\sum_{t\in S}w(t)=H$. Call a currently legal label $b$ heavy if
$$
\sum_{\substack{t\in S\\t\sim b}}w(t)>\frac{K}{K+1}H .
\tag{5}
$$
The heavy labels include $a$. Summing the left side of (5) over all legal labels gives $\sum_{t\in S}d(t)w(t)\le KH$, so there are at most $K$ heavy labels. Each heavy label misses less than $H/(K+1)$ of the weight of $S$. By the union bound there is a target $t_*\in S$ adjacent to every heavy label: the common part has weight at least $H/(K+1)>0$.

Prolonger chooses $t_*$. This disables all the heavy labels, in particular $a$. Every remaining target in $S$ then has at least one fewer legal neighbor, so its new weight is at least $Rw(t)$. The selected target itself had $d(t_*)\ge1$, so its contribution of one also increases its old weight by at least $(R-1)w(t_*)$.

It remains to check all possible replies. If Shortener chooses a target, or a label that is not adjacent to a remaining target, the bank cannot decrease on that reply. If Shortener plays a legal label $b$ deleting targets, it was legal before Prolonger's move and was not heavy, because every heavy label is now illegal. It is not adjacent to $t_*$ either. Let $D$ be the live targets that this reply removes. The *old* weight of $D$ is at most $H$, by the choice of the largest star. The old weight of $S\setminus D$, including $t_*$, is at least $H/(K+1)$ by (5). Thus between the positions before Prolonger's turn and after the reply, the gain from $S\setminus D$ is at least
$$
(R-1)\frac{H}{K+1}=H,
$$
which pays for the entire old loss on $D$. Any intermediate gains on targets in $D$ are omitted from this comparison, not counted as surviving gain. Other surviving contributions can only increase. Consequently $\mathcal B$ does not decrease over a full turn pair. If the game ends immediately after a Prolonger move, its bank on that move does not decrease either.

At game end there are no live targets, and the bank counts target selections. If all targets run out earlier, this count can no longer decrease and subsequent play is irrelevant. This proves (3) on the original graph without replacing the rules by an auxiliary game with deletions of exact targets.

## 2. Application to products of a growing number of primes

Take the graph in which two different board integers are adjacent if one divides the other. All vertices in $(n/2,n]$ are pairwise nonadjacent, and have no proper multiple on the board. If such a target is squarefree and has exactly $r$ prime factors, its only neighbors are its proper divisors other than $1$. The number of these neighbors is
$$
K=2^r-2.
\tag{6}
$$
An exact target move is always a real move and scores one in (4). A non-target move, even one with many divisors of its own, can defeat a live target only by being one of that target's proper divisors. This is why (3) applies without any restriction on Shortener's moves.

Put $B=\log\log n$, and for $r\ge2$ let $h=r-1$, $w=\log n$ and $z=n^{1/(4r)}$. For every product $d$ of $h$ distinct primes in $(w,z]$, take all targets of the form $d q$ for $q$ prime in
$$
\frac{n}{2d}<q\le\frac{n}{d}.
$$
As $d\le z^h<n^{1/4}$, the lower endpoint is at least $n^{3/4}/2$, and $q>z$ for all sufficiently large $n$ uniformly for the range of $r$ below. Thus different pairs $(d,q)$ yield different targets, and each is squarefree with exactly $r$ prime factors. Here and below, the upper endpoint is inclusive and the lower endpoint is strict.

The prime number theorem on dyadic intervals gives, uniformly in $d\le n^{1/4}$, at least $c n/(d\log n)$ choices for $q$, with an absolute $c>0$. For the sum over $d$, let $A=\sum_{w<p\le z}1/p$. Mertens' theorem gives
$$
A=B-\log(4r)-\log B+O(1)
$$
uniformly when $2\le r\le C\log\log B$ with any fixed $C>0$. This follows simply by subtracting the two prime reciprocal sums. For $h\ge2$, the non-distinct terms in the ordered expansion of $A^h$ have weight at most
$$
\binom{h}{2}\left(\sum_{w<p\le z}p^{-2}\right) A^{h-2}
$$
by selecting some pair of equal coordinates. The case $h=1$ has no repeated coordinates. Dividing the distinct ordered sum by $h!$ and using $h(\log B+\log(4r))/B=o(1)$ gives
$$
\sum_d\frac1d=(1+o(1))\frac{B^{r-1}}{(r-1)!},
$$
with the error uniform in this range. The constructed family $T_0$ therefore satisfies
$$
|T_0|\ \ge\ c_0\frac{n}{\log n}\frac{B^{r-1}}{(r-1)!}
\tag{7}
$$
for an absolute $c_0>0$ for all sufficiently large $n$ in that range with $C$, say, fixed at $3$.

If Shortener moves first, either the move is a target, or it eliminates targets by divisibility. In the second case it cannot eliminate any unless it contains a prime factor greater than $w$, since all the primes in every target exceed $w$. Such a move is then itself greater than $w$ and eliminates at most $n/w$ multiples in the entire board. Both kinds of first moves remove at most $n/\log n$ targets for large $n$. For $r\ge2$ this is $o(|T_0|)$ uniformly in the stated range: $B^{r-1}/(r-1)!\ge B$ there. Apply (3) to the remaining legal targets just before Prolonger's first move; their degrees can only have decreased.

From (3), (6), and (7), for either starting order,
$$
V(n)\ \ge\ c_1\frac{n}{\log n}\,
\frac{B^{r-1}}{(r-1)!}\,(2^r)^{-(2^r-2)}
\tag{8}
$$
throughout the range with $C=3$, for an absolute $c_1>0$. This proves (1) for every fixed $r\ge2$. For $r=1$, every rational prime in $(n/2,n]$ must eventually be selected, giving the result directly for both starting orders.

To prove (2), set $\ell=\log B=\log_3 n$ and, for sufficiently large $n$, choose
$$
r=\left\lfloor\frac{\log\ell-2\log\log\ell}{\log 2}\right\rfloor.
$$
This lies in the range just proved. Taking the log of (8) after dividing by $n/\log n$ gives a main lower-bound term $(r-1)\ell$, with losses bounded by $O(r\log r+r2^r+1)$. Now $2^r\le \ell/(\log\ell)^2$, and the main term is $(1/\log 2+o(1))\ell\log\ell$. All of the losses are $o(\ell\log\ell)$. This proves (2).

## 3. Prior work and verification boundary

* Erdős posed the divisor-antichain game in [*Some of my forgotten problems in number theory*, p. 47](https://hrj.episciences.org/125), now [Problem 872](https://www.erdosproblems.com/872). The graph version with these legal moves is the competition-independence game of Phillips and Slater; see also [Worawannotai and Ruksasakchai](https://doi.org/10.3390/math8030359) for the model and its distinction from ordinary domination games.
* Om Buddhdev's [unconditional rank-three lower-bound note](https://github.com/xa8zz/erdos-harness/blob/8d0da3cd6495dd1f5cad36f4a74a0ddcbf460976/erdos-872/RESULT_UNCONDITIONAL_RANK_THREE.md) uses top-layer products and weighted accounting to prove a lower bound of order $n(\log\log n)^2/\log n$. It also identifies why selecting an exact target must be credited to the actual game score. The contribution here is the all-$K$ selector (5) and the growing-rank arithmetic consequence. The rank-three note and the later [sublinear upper-bound manuscript](https://zenodo.org/records/21545919) are not premises of the proof above. The latter reports a Lean verification modulo a separately supplied analytic estimate; this note does not audit that upper bound or claim a matching order.
* As a finite stress check of the one-turn bank inequality, incidental labels were modeled on three possible labels, with up to two copies of each target type, each current legal-label subset, and $K=1,2,3$. Exact integer-scaled weights gave 70,608 nonempty states and 446,229 reply-or-pass checks with no decrease. A mathematical proof, independent of that check and valid for unbounded $K$, is given in §1. This note is not externally refereed or fully formalized.

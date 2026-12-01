# Prime-multiple caps: an asymptotic reduction of Erdős Problem 538 to Turán densities

Research note, 1 December 2026. Proof below, with finite consistency checks distinguished from the theorem. No external refereeing or formalization is claimed.

## 1. Statement

For integers $X\ge1$ and $r\ge2$, put
$$
M_r(X)=\max\left\{\sum_{a\in A}\frac1a:
 A\subseteq[1,X]\cap\mathbb N,\quad
 \#\{p\text{ prime}:p\mid m,\ m/p\in A\}\le r
 \ \hbox{for every }m\ge1\right\}.
$$
The condition counts representation pairs $(p,a)$, not prime occurrences. This is the extremum of [Erdős Problem 538](https://www.erdosproblems.com/538).

Let $\pi_{k,r}$ be the limiting maximum edge density of a $k$-uniform hypergraph in which any $k+1$ vertices span at most $r$ edges. In the notation of Sidorenko and Pikhurko–Yang–Zhu this is $\pi(H^k_{r+1})$ for $2\le r\le k$. Set $\pi_{k,r}=1$ for $0\le k<r$ (no restriction). All logarithms are natural.

**Theorem.** Write $L=\log\log X$, $\rho=\min\{1,(r-1)/L\}$, and let $K_L$ have Poisson law of mean $L$. As $X\to\infty$, uniformly for all integers $r\ge2$,
$$
\boxed{\displaystyle
\frac{M_r(X)}{\log X}
=
\mathbb E\,\pi_{K_L,r}
+
O\!\left(\rho\,\frac{\log L}{\sqrt L}\right).
}\tag{1}
$$
The implied constant is absolute. In particular, for every fixed $r\ge2$ both of the following equalities hold, separately for $\liminf$ and $\limsup$:
$$
\boxed{\displaystyle
\liminf_{X\to\infty}\frac{L M_r(X)}{\log X}
=\liminf_{k\to\infty}k\pi_{k,r},
\qquad
\limsup_{X\to\infty}\frac{L M_r(X)}{\log X}
=\limsup_{k\to\infty}k\pi_{k,r}.
}\tag{2}
$$
Thus the existence and value of the fixed-cap leading constant are exactly equivalent to the corresponding question about the uniformity-asymptotic Turán density. These statements do not evaluate that constant.

As a separate unconditional consequence of (1) and the quantitative Turán estimate of [Pikhurko, Yang and Zhu, Theorem 1.2](https://arxiv.org/abs/2610.11757), for integers $r\ge \max(2,\log L)$ one has
$$
\boxed{\displaystyle
\frac{M_r(X)}{\log X}
=\min\{1,r/L\}
\left(1+O\!\left(\frac{\log L}{\sqrt L}
                     +\sqrt{\frac{\log L}{r}}\right)\right).
}\tag{3}
$$
In particular this gives an asymptotic equivalent whenever $r/\log L\to\infty$, including the transition $r\asymp \log\log X$. No asymptotic equivalent in the range of bounded $r$ or the whole range $r=O(\log L)$ is asserted.

## 2. Two elementary hypergraph facts

**Density and links.** Induced restriction to a uniformly sampled vertex subset proves that the finite extremal density is nonincreasing in the number of vertices, so the limit defining $\pi_{k,r}$ exists. At fixed $r$, taking a vertex link and averaging over the vertex also proves $\pi_{k+1,r}\le\pi_{k,r}$: a parent consisting of $k+1$ link vertices and the linked vertex would contain the extensions of all violating link edges. The average link density equals the original density.

The standard codegree second-moment bound here is
$$
0\le\pi_{k,r}\le \min\{1,(r-1)/k\}\qquad(k\ge1).\tag{4}
$$
For completeness let $F$ be a $k$-graph with $e>0$ edges on $t>k$ vertices, satisfying the cap, and let $d(U)$ count extensions of a $(k-1)$-set $U$. The sum of $d(U)$ is $ke$, and
$$
\sum_U d(U)(d(U)-1)=\sum_{|T|=k+1}e(T)(e(T)-1)
 \le (r-1)(t-k)e.
$$
Cauchy–Schwarz applied on the left then gives $e/\binom tk\le [(r-1)(t-k)+k]/[k(t-k+1)]$. Taking $t\to\infty$ gives (4).

**Weighted blow-up.** Suppose $F$ is any finite $k$-graph with the cap and the vertices have nonnegative weights $w_i$ summing to one. Then
$$
k!\sum_{S\in E(F)}\prod_{i\in S}w_i\le\pi_{k,r}.\tag{5}
$$
To see this, clone the vertices in proportions tending to $w_i$, including all choices of one clone from each of the $k$ distinct colors of an edge. A set of $k+1$ clones with distinct colors inherits the cap. If colors repeat, a facet with distinct colors is possible only if there is a single repeated pair and no other repetition. Then only deletion of one member of that pair can produce such a facet, giving at most two edges, allowed because $r\ge2$. The density of the blow-up tends to the left side. For $k=0$, interpret (5) as the trivial bound on the empty edge. This weighted statement does not assert an analogous blow-up for $r=1$.

## 3. The arithmetic lower bound retains every multiplicity

Write $\Omega(a)=\sum_p v_p(a)$. Use the finite set of symbols
$$
\mathcal V_X=\{(p,j):p\ {\rm prime},\ j\ge1,\ p^j\le X\}.
$$
Associate to $a\le X$ the $\Omega(a)$-set $S(a)=\{(p,j):1\le j\le v_p(a)\}$. For each $k$ for which there is an $a\le X$ with $\Omega(a)=k$, take a cap-$r$ $k$-graph of maximal density on $\mathcal V_X$, and uniformly permute its vertices. The inclusion probability for any $S(a)$ of size $k$ is at least $\pi_{k,r}$, by the defining limiting density; for $k=0$ keep $1$.

For each permutation choice this gives a valid layer of integers. In fact, if $\Omega(m)=k+1$, then the quotient by a prime $p\mid m$ is represented by the facet $S(m)\setminus\{(p,v_p(m))\}$. These facets are distinct for different $p$. There is a minor ground-set issue because $m$ is not restricted to $X$. If there are two distinct candidate quotients $m/p,m/q\le X$, then every label in $S(m)$ occurs in one of these two facets and so is in $\mathcal V_X$. With fewer than two candidate quotients the cap holds without a hypergraph argument. All quotients of any fixed $m$ lie in the same $\Omega$-layer, so the union of the selected layers also satisfies the cap.

Define $H_X=\sum_{1\le a\le X}1/a$, and let $\mathbb P_X$ be the measure giving $a\le X$ probability $1/(aH_X)$. The expected mass of the union proves the exact one-sided bound
$$
M_r(X)/H_X\ \ge\ \mathbb E_X \pi_{\Omega(a),r}.\tag{6}
$$
The separate labels $(p,1),(p,2),\ldots$ are essential: taking ordinary prime supports instead would not preserve the facet relation at repeated primes.

## 4. A harmonic middle-prime model and the upper bound

Assume $X$ is sufficiently large, put $Y=L^4,\ Z=X^{1/L^4}$, and let $\mathcal P=\{p:Y<p\le Z\}$. Write
$$
\Lambda=\sum_{p\in\mathcal P}1/p,\quad
 B=\sum_{\substack{b\le X\\p\nmid b\ (p\in\mathcal P)}}1/b,\quad
 K(a)=\#\{p\in\mathcal P:p\mid a\}.
$$
Mertens's prime reciprocal theorem gives
$$
\Lambda=L-O(\log L),\quad 0\le L-\Lambda\ll\log L,\quad
\sum_{\substack{p\le X\\p\notin\mathcal P}}\frac1p\ll\log L.
\tag{7}
$$
Indeed $\log\log Z=L-4\log L$ and $\log\log Y=\log(4\log L)$. Under $\mathbb P_X$, the probability of any $p^2\mid a$ with $p\in\mathcal P$ is $O(Y^{-1})$, since the weight of multiples of an integer $d$ divided by $H_X$ is $H_{\lfloor X/d\rfloor}/(dH_X)\le 1/d$, with $H_0=0$.

Consider a model with independent cofactor $b$ of distribution $1/(bB)$ over the displayed cofactors, and multiplicities $J_p$ independently Poisson of means $1/p$ for $p\in\mathcal P$. Let
$$
J=\sum_{p\in\mathcal P}J_p\sim{\rm Pois}(\Lambda),\qquad
a'=b\prod_{p\in\mathcal P}p^{J_p}.
$$
Put $C=B e^\Lambda$. This is an exact probability model in which an outcome with every $J_p\le1$ has probability $1/(Ca')$. Such outcomes correspond one-to-one to their integers in the model, by unique prime factorization. The total probability of any repeat $J_p\ge2$ is $O(Y^{-1})$, by $\sum_p 1/(2p^2)$. If also $J\le\lceil2L\rceil$, then $a'\le X Z^{\lceil 2L\rceil}$. The excluded Poisson tail is $O(e^{-cL})$. Consequently
$$
 C(1-O(Y^{-1}+e^{-cL}))\le H_{\lfloor XZ^{\lceil2L\rceil}\rfloor}
 =H_X(1+O(L^{-3})).
$$
It also holds that $C\ge H_X(1-O(Y^{-1}))$, since all integers $a\le X$ without a middle-prime square occur as distinct square-free-in-$\mathcal P$ outcomes. Thus $C/H_X=1+O(L^{-3})$. Conditioning either law on these same good outcomes (in the model also requiring $a'\le X$) identifies the two measures exactly. In particular
$$
d_{\rm TV}\bigl(\mathcal L_{\mathbb P_X}K,{\rm Pois}(\Lambda)\bigr)=O(L^{-3}).\tag{8}
$$
The harmonic normalization and the cutoff $X$ are both included in this comparison; it is not a claim about independent divisibilities under counting measure.

For an admissible $A$, ignore the integers with a middle-prime square, at a cost of $O(H_X/Y)$ in mass. For each cofactor $b\le X$ in the sum for $B$, and each $k$, form the $k$-graph on $\mathcal P$ with edges precisely the supports $S$ for which $b\prod_{p\in S}p\in A$. It obeys the cap: if some $k+1$-set gives too many edges, its product times $b$ is a single parent integer with too many distinct prime quotients in $A$. Apply (5) with $w_p=(1/p)/\Lambda$. The mass from that $b,k$ is at most $b^{-1}\Lambda^k\pi_{k,r}/k!$. Summing exactly these bounds yields
$$
\frac{M_r(X)}{H_X}\le \frac C{H_X}\,\mathbb E\pi_{J,r}+O(Y^{-1})
                    =\mathbb E\pi_{J,r}+O(L^{-3}).\tag{9}
$$

## 5. Comparing indices at the scale needed for the constant

Let $f(k)=\pi_{k,r}$. It is nonincreasing and takes values in $[0,1]$. For $b_0=\lfloor L/2\rfloor$, replace $f$ below $b_0$ by the constant $f(b_0)$, and call the resulting sequence $\widetilde f$. Its total variation is at most $f(b_0)\ll\rho$ by (4). Replacing $f$ by $\widetilde f$ in expectations at $K(a)$, $\Omega(a)$, ${\rm Pois}(\Lambda)$ or ${\rm Pois}(L)$ costs $O(L^{-3})$: use (8), Poisson exponential tails, and $\Omega(a)\ge K(a)$ in the arithmetic case.

Under $\mathbb P_X$ put $R(a)=\sum_{p\notin\mathcal P}v_p(a)$. For a fixed $t=3/2$,
$$
\mathbb E_X t^{R(a)}
\le\prod_{\substack{p\le X\\p\notin\mathcal P}}
 \left(1+\sum_{j\ge1}(t^j-t^{j-1})p^{-j}\right)
=\prod_{\substack{p\le X\\p\notin\mathcal P}}\left(1+\frac{t-1}{p-t}\right)
\le L^{C_0}
$$
with an absolute constant $C_0$ for large $X$. Here one expands into a sum of nonnegative functions $1_{d\mid a}$ and uses the harmonic divisibility bound above; no independence under $\mathbb P_X$ is needed. The last bound follows from (7) and the convergence of $\sum_p p^{-2}$. Thus for $h=\lceil A\log L\rceil$, with $A$ a sufficiently large absolute constant, $\mathbb P_X(R>h)=O(L^{-4})$. Outside this event and the middle-prime square event, $0\le \Omega(a)-K(a)\le h$.

For any integer cut $j$, the probability that $K(a)<j\le\Omega(a)$ is therefore bounded by
$$
\mathbb P_X(j-h\le K(a)<j)+O(L^{-4})
\ll h/\sqrt L+L^{-3}.
$$
This uses (8) and the Poisson bound $\sup_k\mathbb P(J=k)\ll L^{-1/2}$, by Stirling at the mode. Summing this cut bound with weights $\widetilde f(j-1)-\widetilde f(j)$, the total of which is $O(\rho)$, proves
$$
\mathbb E_X f(\Omega(a))=\mathbb E f(J)
   +O(\rho\log L/\sqrt L+L^{-3}).\tag{10}
$$
We also have $\mathbb E f(J)=\mathbb E f(K_L)+O(\rho\log L/\sqrt L+L^{-3})$. Indeed couple $K_L=J+W$, with $W$ independent and Poisson of mean $L-\Lambda$; (7) and $\mathbb E t^W=\exp((t-1)(L-\Lambda))$ give the same $O(L^{-4})$ tail at $h$ after increasing $A$. Now apply the same cut argument. Together (6), (9), (10), $H_X=\log X+O(1)$ and $\rho\ge 1/L$ prove (1).

## 6. No loss at the limsup and liminf

Fix $r\ge2$. The sequence $a_k=k\pi_{k,r}$ is bounded by (4); set $a_0=0$. On $K_L\ge L/2$, the replacement of $L/K_L$ by 1 when multiplying $a_{K_L}$ costs $O_r(\mathbb E|K_L-L|/L)=O_r(L^{-1/2})$; the other Poisson tail is exponentially small, even after multiplication by $L$. Hence
$$
L\mathbb E f(K_L)=\mathbb E a_{K_L}+o(1).
$$
This puts the limit inferior and superior of the left side inside those of $a_k$. To prove the reverse inequalities, choose large integers $k$ realizing the corresponding subsequential extrema. When $L=k-k^{2/3}+o(1)$, with probability $1-O(e^{-c k^{1/3}})$ a Poisson variable of mean $L$ is at most $k$. By monotonicity, $L\mathbb E f(K_L)\ge (1-o(1))a_k$. With $L=k+k^{2/3}+o(1)$, with the same probability the variable is at least $k$; hence $L\mathbb E f(K_L)\le(1+o(1))a_k+o(1)$. Both choices of $L$ can be realized to $o(1)$ by integer $X$ (round $\exp(\exp(k\pm k^{2/3}))$). This gives (2) by (1), without any regularity hypothesis on $k\pi_{k,r}$.

For example [Pikhurko–Yang–Zhu, Theorem 1.1](https://arxiv.org/abs/2610.11757) and (4) now give
$$
c_{\lfloor r/2\rfloor}\le\liminf_X \frac{L M_r(X)}{\log X}
\le\limsup_X \frac{L M_r(X)}{\log X}\le r-1,
\qquad
c_j=\sup_{u>0}u e^{-u}\sum_{i=0}^{j-1}\frac{u^i}{i!}.
$$
In particular the cap-two normalized endpoints are in $[e^{-1},1]$. This is a transfer of the known combinatorial bounds, not an evaluation of $\pi(H^k_3)$.

## 7. Growing caps

In Pikhurko–Yang–Zhu Theorem 1.2 substitute uniformity $k$, forbidden edge count $r+1$, and $s=\min(r-1,k-r+1)$. When $2\le r\le k$, the result gives
$$
\pi_{k,r}\ \ge\ \frac{r-1}{k}
 -\frac4k\left(\sqrt{s\log(ek/s)}+\log(ek/s)\right).
$$
For $r\ge k+1$ the density is 1 exactly. Define $u_r(k)=\min(1,r/k)$ for $k\ge1$ and $u_r(0)=1$. On $L/2\le k\le 2L$, if $r\ge \max(2,\log L)$, the quoted lower bound and (4) give
$$
0\le u_r(k)-\pi_{k,r}
   \ll u_r(k)\sqrt{\log L/r}.
$$
Indeed for $r\le k$, bound $\log(ek/s)$ by $O(\log L)$, $s\le r-1$, and absorb $1/r$ and $(\log L)/r$ into the displayed square root. The trivial case has zero difference. On the same central interval $u_r(k)\asymp u_r(L)$ and
$\lvert u_r(k)-u_r(L)\rvert\ll u_r(L)\lvert k-L\rvert/L$, uniformly in $r$, by the piecewise function $u_r(x)=\min(1,r/x)$ for real $x>0$. Thus $\mathbb E u_r(K_L)=u_r(L)(1+O(L^{-1/2}))$, using $\mathrm{Var}(K_L)=L$ and the exponentially small tails. Substitution into (1), where $\rho\le u_r(L)$, proves (3).

## 8. Provenance and checks

* [Erdős, *Problems and results on combinatorial number theory*, §4, (4.5), printed p. 124](https://www.renyi.hu/~p_erdos/1973-21.pdf#page=8) states the cap and its reciprocal-mass upper bound with an unspecified constant.
* [Colin Snyder / Star Fleet, #538 write-up and public Lean artifact announcement](https://www.starfleetmath.com/) gives the matching order for fixed $r\ge2$, links the arithmetic constraint to the same partial-simplex hypergraph on squarefree layers, and describes the palette-to-prime transfer. That matching order and its formalization claim are not contributions of this note. The public write-up inspected there does not state the two-sided formula (1), endpoint equivalence (2), or growing-cap equivalent (3).
* [Jeff Pickhardt, *The Turán density of the partial simplex*](https://paratelligent.com/research/papers/turn-density-of-h-r-t-is-t1r-nQHYqk7S) independently gives the fixed-edge-count hypergraph order by algebraic constructions (see also the attribution in Pikhurko–Yang–Zhu). This is a combinatorial result, not the arithmetic transfer.
* [A. Sidorenko, *Turán numbers of $r$-graphs on $r+1$ vertices*](https://doi.org/10.1016/j.jctb.2024.06.004), especially the density bound in its introduction and the pair-covering blow-up in Lemma 2.2, is the direct combinatorial precedent for (4)–(5). Those elementary facts are reproduced here for clarity.
* [O. Pikhurko, J. Yang and X. Zhu, *Turán densities of hypergraph augmentations*, arXiv:2610.11757v2](https://arxiv.org/abs/2610.11757), Theorems 1.1, 1.2 and Corollary 1.3, supplies the combinatorial lower bounds used in §§6–7. See also the fixed-cap-two asymptotic question in its final remarks. The new assertions here concern the two-sided arithmetic transfer and its consequences. We did not find those assertions in the direct sources checked.
* The finite consistency checks verified the occurrence-facet identity in 11,738 prime-deletion cases with $2\le m\le5000$, including parents with repeated prime factors, and the cap in six finite complete-multipartite test families. They also checked 9,822 repeated-color parent profiles, and compared four exact rational middle-prime mass decompositions against direct integer sums. These checks are not used to prove the asymptotics.

# A summable-divisor-cover criterion for Behrend sequences of bounded order

Research note with a written proof and author checks. This version has not received independent whole-proof review or external peer review. All results concern arithmetic densities or their product-measure models.

For $A\subseteq\{2,3,\ldots\}$ let $\mathcal M(A)=\{m\ge1:\exists a\in A,\ a\mid m\}$. Say $C\subseteq\{2,3,\ldots\}$ covers $A$ by divisors if every $a\in A$ has a divisor in $C$; the divisor may be $a$ itself, but may not be 1. Write
$
\mathcal C(A)=\inf_{C\ \mathrm{covers}\ A}\sum_{d\in C}\frac1d.
$
An empty family has cost 0; infinite costs are allowed. Use $\delta(A)=1-\underline d(\mathcal M(A))$. Davenport–Erdős gives $\delta(A)=\lim_{F\uparrow A}\delta(F)$, where $F$ is a finite exhaustion. Consequently $A$ is Behrend, i.e. $\mathcal M(A)$ has natural density $1$, precisely when $\delta(A)=0$. This use does not presume existence of natural density away from density 1.

**Theorem.** Suppose $A$ has at most $D$ nontrivial divisors per element: $\tau(a)-1\le D$ for every $a\in A$, with fixed $D\ge1$. Then
$
 \frac12\log\frac1{\delta(A)}
 \ \le\ \mathcal C(A)\
 \le D(D+1)\log\frac1{\delta(A)}. \tag{1}
$
At $\delta(A)=0$ the left side is $+\infty$, and at $\delta(A)=1$ both sides are 0. In particular $A$ is Behrend exactly when every divisor cover has divergent reciprocal sum. This includes, for every fixed $r$, all $A$ with $\Omega(a)\le r$, with $D=2^r-1$, including repeated primes. Equivalently in this scope, $A$ is Behrend if and only if for every $M$ there exists a finite supported array $y_a\ge0$ on $A$ with total exceeding $M$, subject to $\sum_{a\in A:d\mid a}y_a\le1/d$ for every $d\ge2$.

**Scope against the literature.** For two prime factors with multiplicity the qualitative criterion is equivalent to the theorem of I. Z. Ruzsa and G. Tenenbaum, *A note on Behrend sequences*, Acta Math. Hung. 72 (1996), 327–337, Theorem 1 and (1.11), https://tenenb.perso.math.cnrs.fr/PPP/pq-Behrend.pdf; see §5 below. The older work of Erdős, Hall and Tenenbaum, *On the densities of some sequences of integers*, Theorem 3, https://tenenb.perso.math.cnrs.fr/PPP/dens-som.pdf, proves natural-density existence for bounded $\Omega$ and records the criterion for $\Omega=2$ in (1.4), but does not give a criterion for general bounded $\Omega$. Tenenbaum's survey *Some of Erdős' unconventional problems in number theory, thirty-four years later*, § on sets of multiples, printed p. 15, https://tenenb.perso.math.cnrs.fr/PPP/Erdos-100.pdf, still makes that distinction. No matching general bounded-order criterion was found in the checked sources; no claim about precedence beyond those checks. §4 gives an unrestricted counterexample to the cover criterion itself, so (1) does not solve the full unrestricted [Erdős #691](https://www.erdosproblems.com/691).

## 1. Two ways to use the finite divisibility probability space

For a finite set $F$, taking $n$ uniformly modulo $\operatorname{lcm}(F)$ makes the events $E_a=\{a\mid n\}$, $a\in F$, have joint probabilities $1/\operatorname{lcm}(a_1,\ldots,a_t)$. Equivalently use, independently for each prime $p$ dividing a modulus in $F$, an independent stack of Bernoulli bits of probability $1/p$. The event $E_a$ requires its first $v_p(a)$ bits to be 1 for every relevant prime. This yields the same joint probabilities including repeated prime factors. Countably many primes and bits give the increasing-limit version if desired.

Every cover of a finite $F$ can be restricted to its (finitely many) divisors; periods can then include all the cover divisors. Avoiding all those divisors implies avoiding $F$. By positive association of decreasing events in the product model (Behrend's inequality),
$
\delta(F)\ge \prod_{d\in C}(1-1/d)\ge\exp\!\left(-2\sum_{d\in C}1/d\right).
$
The last inequality uses $1/d\le1/2$. This proves the left side in (1) for finite families, with no rank restriction. More generally the same inequality for every finite restriction of $A$ still holds with the total cost of a single infinite cover, since each restriction can use just the finitely many covering divisors that divide an element of the restriction.

## 2. Finite cover by dual weights and an exponential estimate

For nonempty finite $F$, let $\mathcal D_F=\{d\ge2:d\mid a\text{ for some }a\in F\}$. Use the finite linear program
$
\min_{\substack{x_d\ge0\\ \sum_{d\mid a,\ d\in\mathcal D_F}x_d\ge1}}
     \sum_{d\in\mathcal D_F}x_d/d
\ =\
\max_{\substack{y_a\ge0\\\sum_{a\in F:d\mid a}y_a\le1/d}}
     \sum_{a\in F}y_a .
\tag{2}
$
The left program is feasible by taking $x_a=1$ at the members; the dual feasible box has $0\le y_a\le1/a$ from the constraint $d=a$, and both optima are attained. Denote the common value by $\mu$. For an optimal cover vector, collect those $d$ with $x_d\ge1/D$. Each $a$ has at most $D$ eligible entries, so the collected set covers it. This gives $\mathcal C(F)\le D\mu$.

For the dual vector add one extra independent coin of probability $a y_a\le1$ for every $a$. Let $I_a$ be the indicator that both $a\mid n$ and its coin succeeds. These are principal up-sets in a product space by §1; if $a,b$ are coprime and distinct they involve disjoint variables. The mean of $\sum I_a$ is $\mu$, and for $a\ne b$
$
\mathbb E I_a I_b=(a y_a)(b y_b)/\operatorname{lcm}(a,b)=y_a y_b\gcd(a,b).
$
Use the ordered, off-diagonal dependency sum $\Delta$ of the usual Janson inequality. It satisfies
$
\begin{aligned}
\Delta
&\le \sum_{a\in F}y_a
     \sum_{\substack{b\in F\\b\ne a,\ (a,b)>1}} y_b(a,b)\\
&\le \sum_{a\in F} y_a\sum_{\substack{d\mid a\\d>1}}d\sum_{\substack{b\in F\\d\mid b}}y_b
 \le D\mu .
\end{aligned}
\tag{3}
$
The middle inequality just uses the term $d=(a,b)$, all terms nonnegative; the last uses the constraint in (2).

Taking the zero-count case of Janson, for example Riordan–Warnke, *The Janson inequalities for general up-sets*, Theorem 1, (4) with $t=\mu$ and $\phi(-1)=1$, https://arxiv.org/pdf/1203.1024, gives
$
\delta(F)\le\Pr\Big(\sum I_a=0\Big)\le \exp(-\mu^2/(\mu+\Delta))\le e^{-\mu/(D+1)} .
$
The first inequality is in this direction because avoidance of all unthinned events implies avoidance of all thinned events. This and $\mathcal C(F)\le D\mu$ prove the upper bound in (1). Every nonempty finite $F$ has $0<\delta(F)<1$, since $n=1\bmod\operatorname{lcm}(F)$ avoids it, and any one of its events has positive probability. The $F=\varnothing$ case is trivial.

An elementary, weaker check that suffices for finiteness dispenses with Janson. Without additional coins set $V=\sum_{a\in F}a y_a1_{a\mid n}$. Then $\mathbb E V=\mu$ and
$
\operatorname{Var}(V)=\sum_{a,b\in F}y_a y_b(\gcd(a,b)-1)
=\sum_{d\ge2}\varphi(d)\left(\sum_{a:d\mid a}y_a\right)^2\le D\mu ,
$
where $\gcd(a,b)-1=\sum_{1<d\mid a,b}\varphi(d)$, $\varphi(d)\le d$, and (2) bounds one factor from each square. Since $V=0$ when all moduli are avoided, Cauchy–Schwarz on $V>0$ gives $\mu\le D(1-\delta(F))/\delta(F)$.

## 3. Infinite exhaustion

Let $F_j$ be increasing finite sets with union $A$. The quantity $\mathcal C(F_j)$ is nondecreasing. In fact
$\mathcal C(A)=\sup_j\mathcal C(F_j)$, even without the divisor-count restriction. One inequality is monotonicity. If the supremum is finite, choose finite optimal covers for the $F_j$, and use a subsequence of their indicator functions converging at each coordinate $d\ge2$ (diagonal compactness). Every $a\in A$ is eventually in the restrictions, and has only finitely many divisors. Once all their indicators have stabilized, at least one is 1, so the limiting indicator covers $A$. Fatou bounds its reciprocal cost by the supremum. If the supremum is infinite, the opposite inequality is tautological. In the finite case the infimum is therefore attained. In particular no interchange of an infinite constraint with a nondiagonal limit is needed.

The classical Davenport–Erdős theorem, *On sequences of positive integers*, J. Indian Math. Soc. 15 (1951), 19–24, https://users.renyi.hu/~p_erdos/1951-07.pdf, gives the limiting identity for $\delta$ stated at the outset. Apply it and (1) for finite $F_j$ to prove (1) for $A$. The equivalent divergence-of-dual-mass assertion follows from (2) and $\mu\le\mathcal C(F)\le D\mu$ on finite sets. Natural-density existence for bounded $\Omega$, which follows from Erdős–Hall–Tenenbaum, is not needed for the equivalence with density $1$.

## 4. Why the same criterion fails without the bounded-order assumption

Take pairwise disjoint finite sets of primes $P_{k,1},\ldots,P_{k,k}$, for all $k\ge1$, with $1\le S_{k,j}:=\sum_{p\in P_{k,j}}1/p\le2$. This is possible by the divergence of the reciprocal prime sum: use sequential disjoint segments and stop each as soon as its sum reaches 1. Define $A_k$ to consist of all products with one prime from each of its $k$ sets, and set $A=\bigcup_{k\ge1}A_k$. Elements are squarefree. Within each block all elements have the same number of prime factors and hence are incomparable for divisibility; across blocks any two elements are coprime. Thus $A$ is primitive.

For a fixed block, the event of divisibility by some $a\in A_k$ is the event that every one of its $k$ prime boxes is hit. The chance that a box is empty is at least $\exp(-2S_{k,j})\ge e^{-4}$. The boxes and the blocks are independent, since they use disjoint primes. Thus the block hit probability is at most $\rho^k$, where $\rho=1-e^{-4}<1$, and
$
\delta(A)\ \ge\ \prod_{k\ge1}(1-\rho^k)>0 .
$
One can also first apply this estimate on complete finite sets of blocks and then use Davenport–Erdős. Thus $A$ is not Behrend.

However, for each $k$ choose a random element of $A_k$ by drawing its prime in $P_{k,j}$ with probabilities $(1/p)/S_{k,j}$ independently for each box. For any nontrivial divisor $d$ of a block element, the probability it divides the random element is at most $1/d$, since it selects one prescribed prime in each of its used boxes and every box sum is at least 1. The mass of the dual vector on $A_k$ is exactly 1. Any divisor cover of that block must have cost at least 1 (by the union bound in this auxiliary distribution, or weak LP duality). A nontrivial divisor cannot serve two blocks, so every cover of the whole $A$ has infinite cost. This shows a genuine failure of our criterion in the general setting, not just loss of constants in the proof. No assertion about a full criterion for unbounded order is made.

## 5. Exact comparison with the 1996 two-prime-factor criterion

Assume all members of $A$ are $pq$ with primes $p,q$, allowing $p=q$. The squares have total reciprocal sum at most $\sum_p p^{-2}<\infty$, so in the cover criterion they can be covered by themselves. Thus a finite-cost divisor cover exists exactly when a set $P_0$ of primes has $\sum_{p\in P_0}1/p<\infty$ and the edges $pq\in A$ with both endpoints outside $P_0$ have finite reciprocal sum. Necessity follows since uncovered-by-prime members can only be covered by themselves; sufficiency takes those members plus $P_0$. This is precisely the partition criterion recorded in Erdős–Hall–Tenenbaum (1.4).

For the published Ruzsa–Tenenbaum threshold formulation write $\alpha_p=\sum_{q:pq\in A}1/q$. Their Theorem 1 says $A$ is Behrend if and only if for **every** $z>0$ the sum of the reciprocal weights of high vertices $\alpha_p>z$ and the weights $1/(pq)$ of low-low edges $p<q,\alpha_p,\alpha_q\le z$ diverges. If that sum is finite for some $z$, take the high vertices plus the residual edges and squares as the cover. Conversely suppose a prime set $P_0$ as above exists, with reciprocal weight $B$, and the residual off-diagonal edge sum is finite. Take $z>B+1$. For $p\notin P_0$, the contribution to $\alpha_p$ from $q\in P_0$ is at most $B$. The remaining weighted degrees, summed over such $p$ with weight $1/p$, are at most twice the residual off-diagonal edge sum plus $\sum_p1/p^2$. Thus the high vertices outside $P_0$ have finite reciprocal mass, as do those inside. The total weight of low-low edges incident to $P_0$ is at most $\sum_{p\in P_0,\alpha_p\le z}\alpha_p/p\le zB$; the weight of the other low-low edges is finite by assumption. This gives the identical qualitative criterion for $\Omega=2$, with the fixed higher-order extension and the two-sided quantitative comparison in (1) separated from that precedent.

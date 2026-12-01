# Prime spacing in the four-factor Sylow divisor condition

Research note with a written proof and finite checks. This version has not received independent whole-proof review or external peer review.

A positive integer $n$ satisfies the **Sylow divisor condition** if, for every prime $p\mid n$, there is a divisor $d>1$ of $n$ with $d\equiv1\pmod p$. This is the condition in [Erdős Problem #768](https://www.erdosproblems.com/768). The results here concern a restricted local question: how close together the prime factors of a squarefree four-factor solution can be.

**Theorem.** Let $n$ be squarefree with exactly four different prime factors, and put $p=\min_{\ell\mid n}\ell$ and $H=\max_{\ell\mid n}\ell-p$, with extrema over primes. If $n$ satisfies the Sylow divisor condition, then
$$
                    H^2\ \ge\ 2(p-1).                           \tag{1}
$$
Moreover, for every fixed $C>0$ and $\epsilon>0$, the number of such $n$ with $Y\le p\le2Y$ and $H\le C\sqrt Y$ is
$$
                    O_{C,\epsilon}(Y^{1/2+\epsilon}).            \tag{2}
$$
The exponent in (2) is only an upper bound; neither sharpness of that exponent nor an infinite family at this spacing scale is claimed.

## 1. How many primes require a proper witness?

Call a divisor $d>1$ with $d\equiv1\pmod\ell$ a witness for $\ell$, and call it full if $d=n/\ell$. No witness can contain its target prime $\ell$. In a squarefree four-factor product a proper witness has one or two primes. Throughout this section the primes are odd and lie in $[p,p+H]$ with $H=o(p)$; the inequalities below also give an explicit sufficient range when needed for (1).

A one-prime witness $q$ for $\ell$ would give $q-\ell\equiv1\pmod\ell$. But $q-\ell$ is even, and its magnitude is less than $\ell-1$ when $H<p-1$. Thus every proper witness consists of two primes.

At least two target primes have a proper witness in a sufficiently close cluster. In fact, suppose that three targets $q_1,q_2,q_3$ have full witnesses, and denote the fourth prime by $s$. With $Q=q_1q_2q_3$, the three full congruences show that
$$
 K=\frac{s(q_1q_2+q_1q_3+q_2q_3)-1}{Q}
   =\sum_{j=1}^3\frac{s}{q_j}-\frac1Q
$$
is an integer: modulo $q_j$, the numerator reduces to the full witness at $q_j$ minus one. Since all primes are odd, the numerator is even and the denominator odd, hence $K$ is even. But $K$ tends uniformly to $3$ in these clusters. For sufficiently large $p$, no three target primes can have full witnesses. If fewer than two target primes had proper witnesses, at least three would have full witnesses, so this proves the assertion.

Two different primes cannot use the same two-prime product as a proper witness in such a cluster. Otherwise if their targets are $s,t$ and their common witness is $q r$, then $s t\mid q r-1$. The positive quotient $(qr-1)/(st)$ tends uniformly to $1$ as $H/p\to0$; if integral it must equal $1$ for sufficiently large $p$. This would give $q r-1=s t$, contrary to parity.

## 2. A uniform spacing obstruction

Suppose, contrary to (1), that $H^2<2(p-1)$. If $p\le19$, this precludes four distinct primes in the interval: when $p$ is odd there must be three even gaps totaling at least $6$, while $H<6$; when $p=2$ there is not even room for the two smallest odd primes above it. Assume therefore that $p\ge19$ and that all primes are odd. Set $\delta=H/p$. Then $\delta<\sqrt{2/p}\le\sqrt{2/19}$. The proof about three full witnesses above works at every such $p$, since
$$
 3(1-\delta)-p^{-3}\ \le\ K\ \le\ 3(1+\delta),
 \qquad 3\delta+p^{-3}<1.
$$
The assertion about a common witness also holds, since $(qr-1)/(st)$ is positive and at most $(1+\delta)^2<2$. And $H<p-1$, so all proper witnesses have exactly two primes.

For a proper witness $qr$ at $\ell$, define the odd integer
$$
 U_\ell=\frac{(q-\ell)(r-\ell)-1}{\ell}.
$$
The definition is valid by the witness congruence, and $U_\ell$ is nonzero since its numerator is odd. Thus $|(q-\ell)(r-\ell)|\ge\ell-1\ge p-1$. Each difference has magnitude at least $(p-1)/H>H/2$, so both witness primes must be on the other side of the midpoint of the entire four-prime interval from their target. The two differences have the same sign, and $H^2<2(p-1)$ gives $|U_\ell|<2$. Consequently $U_\ell=1$.

Take two primes having proper witnesses. If they were on the same side of the midpoint, their witnesses would both consist of the only two remaining primes, which has just been excluded. Thus they are on opposite sides. Since each needs two witnesses in the opposite half, the four primes split two and two and each target must occur in the other's witness. Write the two targets as $x,x+a$, and their extra witness primes as $x+b,x+c$, respectively. Their quotients are both $1$, so
$$
     ab=x+1,\qquad a(a-c)=x+a+1.
$$
Subtracting yields $a-b-c=1$. All the differences are even, a contradiction. This proves (1).

## 3. Counting at the square-root scale

Fix $C$ and assume $Y\le p\le2Y$ and $H\le C\sqrt Y$, so that $H/p\to0$. Every proper witness again uses two primes, and its odd quotient $U_\ell$ satisfies $1\le|U_\ell|\le C^2+1$. Among two target primes with proper witnesses, exactly one target can belong to the witness at the other. If neither did, both witnesses would use the same remaining pair, excluded in Section 1. To rule out mutual inclusion, write the targets as $x,x+a$ and the extra witnesses as $x+b,x+c$; the latter can coincide in this mutual case. Writing $u,v$ for their respective odd quotients, one has
$$
       ab=ux+1,\qquad a(a-c)=v(x+a)+1.
$$
Multiplying these equations by $v$ and $u$, respectively, then subtracting, gives $a\mid (u-v)$. If $u\ne v$, then $|a|\le2(C^2+1)$, contrary to $|ab|\ge x-1\ge Y-1$ since $|b|\le H=O_C(\sqrt Y)$. If $u=v$, the equations give $a-b-c=u$, which is impossible by parity. This proves exact one-way inclusion.

Choose two proper witnesses and orient the labels so that the first target's witness uses the second target but not conversely. Write the four primes as $x,x+a,x+b,x+c$ with $a,b,c$ signed differences of absolute value at most $H$, so the witnesses at $x$ and $x+a$ are the products of the pairs $(x+a,x+b)$ and $(x+b,x+c)$, respectively. Then
$$
          ab=ux+1,\qquad (b-a)(c-a)=v(x+a)+1.
$$
Eliminate $x$ to obtain the exact relation
$$
 (b-a)\bigl[u(c-a)-va\bigr]
    = v a^2+uv a+u-v.                                           \tag{3}
$$
For each of $O_C(1)$ possible ordered pairs $(u,v)$ and each of $O_C(\sqrt Y)$ signed choices of $a$, the polynomial on the right of (3) is $O_C(Y)$. Whenever it is nonzero, $b-a$ is one of its signed nonzero divisors, giving $O_{C,\epsilon}(Y^\epsilon)$ choices by the standard divisor bound. For each such choice, $c$ is uniquely determined because $u\ne0$ and $b-a\ne0$; then $x$ is uniquely determined. If the polynomial vanishes, any integer root $a$ is bounded in terms of $C$ by the usual polynomial root bound, since $v\ne0$ and the coefficients range over a finite set. Again this contradicts $|ab|\ge Y-1$ for large $Y$. Counting these labeled possibilities upper bounds the number of unordered solutions, and proves (2).

## 4. Two smaller comparisons

For any fixed number $k\ge3$ of different prime factors, a general bound without the factor $2$ in (1) is $H^{k-2}\ge p-1$ when $p>k$. Indeed, all full witnesses would give the integer $\sum_{\ell\mid n,\ \ell\ \mathrm{prime}}1/\ell-1/n$, strictly between $0$ and $1$. Therefore some proper witness uses at most $k-2$ primes. Reducing its factors by its target prime yields an even product congruent to one modulo that odd target, whose magnitude must be at least $p-1$. The four-factor improvement (1) uses the extra constraint from a second proper witness.

With exactly three different prime factors and squarefree $n$, the only solutions are $30$ and $105$. In fact, write the primes as $s<t<u$. The largest prime $u$ must use $st$, since the one-factor alternatives are between $1$ and $u$. Write $st-1=h u$, with $1\le h<s$. A witness at $t$ is $u$ or $su$. The first would give $h\equiv-1\pmod t$, which is impossible; the second gives $h\equiv-s\pmod t$, hence $h=t-s$ and $t<2s$. For $s=2$ this yields $(2,3,5)$. For odd $s$, the congruence $t u\equiv-1\pmod s$ follows from $h\equiv t\pmod s$, so the witness at $s$ is either $t$ or $u$. Here $t\equiv1\pmod s$ is impossible, since $s<t<2s$ and $s+1$ is even. Thus $u\equiv1\pmod s$, forcing $t\equiv-1\pmod s$ and $(t,u)=(2s-1,2s+1)$. Modulo $3$ one of these three primes is divisible by $3$, so $s=3$. Both displayed triples directly satisfy the witness condition.

## Prior work and verification

P. Erdős defined the set with the all-prime witness condition as $V$ in [*Remarks on some problems in number theory*](https://users.renyi.hu/~p_erdos/1974-27.pdf), *Math. Balkanica* **4** (1974), 197–202, §I. Eric Li's [*A Resolution of Erdős Problem 768: the Sylow Divisor Condition*](https://arxiv.org/abs/2606.24872), v2, Theorem 1.1, gives the unrestricted counting law, with leading constant $1/(2\sqrt{\log 2})$ in the exponent, and a linked Lean formalization. Its proof also bounds a noncritical range of small fixed factor counts (Lemma 8.2, using a largest-prime witness), but it does not state the four-factor exclusion radius or the square-root-window estimate here. [OEIS A352287](https://oeis.org/A352287) already lists $30$ and $105$ and gives explicit witnesses for $105$. No priority is claimed for those examples or for general #768.

Finite checks enumerated all 2,934,870 distinct prime quadruples with $p\le2{,}500$ and $H\le8\sqrt p$. It directly tested all possible witnesses; eight quadruples satisfied the condition, none of the 11,108 below the exclusion radius. Seventeen one-way pairs of two-prime witnesses among these examples also directly satisfied (3). Some of the small examples permit other witness orientations, which are excluded in Section 3 only for sufficiently large $Y$ with fixed $C$. These checks are not part of the proof.

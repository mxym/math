# Arbitrarily large models of the mixed-row equations with coprime integer labels

**Unconditional obstruction to a proof that omits primality.** Here a label may be a composite integer. This changes the problem. The construction below gives no new EAC in the prime graph.

The starting set and the constant 25 come from the repository's [finite trial-divisor obstruction](../EACBalancedEscape.md). We allow the number of labels to grow, impose pairwise coprimality of *all* labels, and arrange that every outside label is composite. The argument shows which extra information is needed to go beyond the simultaneous comparisons of the row identities.

**Proposition.** For every even $k=2s\ge16$ and every finite set of primes $\mathcal Q$, there are arbitrarily large even $N$ and $k$ distinct pairwise coprime odd integers $x>1$, each coprime to $N$, satisfying all of the following.

* For each label $x$, $N-x$ is a monomial in the other labels with nonnegative integral exponents. At least two distinct labels occur in each monomial. The directed graph given by these occurrences is strongly connected.
* Eight labels are $P_0=\{3,5,7,11,13,19,23,47\}$. None of the remaining labels has a prime factor in $\mathcal Q$.
* The first $s$ labels form a fixed set $P$ as $N$ grows. The other $s$ labels are all composite and can all exceed $N^{9/10}$. Every row uses a product of distinct labels from $P$ bounded by $\prod_{p\in P}p$, when each such label is counted only once.

Thus this construction persists in the size regime of [Theorem 4](MovingHalf.md) for arbitrarily large $s$. The distinction between prime labels and pairwise coprime labels is essential.

## 1. Building the small labels

Put $v_p=2p+1$. Start with $P=P_0$. The $v_p$ in order are $7,11,15,23,27,39,47,95$. All are products of labels in $P_0$, and the nonzero differences $25-v_p$ are $18,14,10,2,-2,-14,-22,-70$. Their prime factors lie in $\{2\}\cup P_0$.

While $|P|<s$, write $F=\prod_{p\in P}p$. Form the finite set of odd primes $\ell\nmid F$ that belong to $\mathcal Q$ or divide at least one previous $25-v_p$. Choose a positive $a$ divisible by all their $\ell-1$, and adjoin
$$
 u=\frac{3F^{2a}-1}{2},\qquad v_u=3F^{2a}.
$$
This odd integer exceeds the previous labels and is coprime to $F$. For each specified $\ell$ we have $v_u\equiv3$ and $u\equiv1\pmod\ell$. In particular $\ell\nmid25-v_u$ since the only odd prime dividing 22 is already in $P_0$. All $v$'s remain products of labels, and no $v_p$ uses $p$ itself. Two properties are preserved at every step of the induction.

1. No added label is divisible by any prime of $\mathcal Q$.
2. For every odd prime $\ell\nmid F$, at most one $v_p$ is congruent to 25 modulo $\ell$. For $\ell\in\mathcal Q$ there are none.

## 2. Building the outside labels

Let $\mathcal L$ consist of all odd primes $\ell\nmid F$ belonging to $\mathcal Q$ or dividing some $p-p'$ for distinct $p,p'\in P$. Choose $m$ a sufficiently large multiple of all $\ell-1$ for $\ell\in\mathcal L$. Define
$$
 W=25F^{2m},\quad N=(W-1)/2,\quad R_p=(W/v_p-1)/2 .
$$
Use $m$ large enough that each formal quotient $W/v_p$ is a product of the labels in $P$ with every exponent positive. We have $W\equiv1\bmod4$ and $v_p\equiv3\bmod4$, so $N$ is even and each $R_p$ is odd. Each $R_p$ is coprime to $F$. They are distinct and grow linearly in $N$ for this fixed $P$.

If an odd prime $\ell$ divides both $R_p$ and $R_{p'}$, then $W\equiv v_p\equiv v_{p'}\pmod\ell$ and $\ell\mid p-p'$. Hence $\ell\in\mathcal L$ and $W\equiv25\pmod\ell$, contrary to property 2. The same property excludes all trial primes in $\mathcal Q$ from the outside labels.

To force compositeness, first take one admissible $m_0$ with all $R_p(m_0)>1$. Let $D$ be the product of those outside integers. Since $F$ is coprime to $D$, some positive $b$ satisfies $F^{2b}\equiv1\pmod D$ by finiteness of the group of units. For $m=m_0(1+bt)$, $t=1,2,\ldots$, all the earlier congruences persist. For each $p$, the equality
$$
 2R_p(m)+1=(2R_p(m_0)+1)F^{2(m-m_0)}
$$
gives $R_p(m_0)\mid R_p(m)$ and $R_p(m)>R_p(m_0)$. Every outside label is now composite.

## 3. Checking the equations and the limitation

The exact rows are
$$
 N-p=v_p R_p,\qquad N-R_p=p\,W/v_p.
$$
Each small source reaches its own outside label and at least one other small label. Each outside source reaches every small label. These factorizations prove strong connectivity and coprimality to $N$ using pairwise coprimality. All rows are mixed in the stated formal sense. Also $x<N/3$ since each label occurs in a product with another odd label.

Every comparison valid for arbitrary integral tensors remains valid on the tensors formed from these integers. Thus a contradiction using only the displayed monomial equations, pairwise coprimality, connectivity, sizes, and a fixed finite trial list would contradict this construction. An argument exploiting individual prime valuations may distinguish the two situations. For example, a composite $R_p$ actually sends the prime graph to its prime factors, while the formal graph treats it as one vertex. The result places no restriction on how much a different tensor construction can infer using primality.

## 4. A reproducible example

For $s=8$, use $F=308393085$ and $W=25F^{58}$, so $N=(W-1)/2$ has 1,640 bits. All eight $R_p$ have no prime divisor $\le37$. In the order of $P_0$ above, one proper divisor of each $R_p$ is given by
$$
 2203,\quad 53,\quad 599,\quad 83,\quad 5171,\quad 163,\quad 9767,\quad 1061 .
$$
This example has 16 formal labels, every pair coprime. It can be verified without a primality test on any large integer. Running `python3 -B -O check_mixed.py` checks this example and four more formal systems of sizes 18, 20, 22 and 24. In those four finite tests the script checks the equations, size ordering, trial primes and coprimality. The general compositeness argument in Section 2 is separate.

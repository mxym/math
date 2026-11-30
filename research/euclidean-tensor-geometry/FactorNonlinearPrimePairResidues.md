# Nonlinear residue correlations of two large primes

This note proves an unconditional order-of-magnitude count for a sparse arithmetic promise on semiprimes. It also explains why the promise gives a deterministic polynomial-time reconstruction from the integer alone. The reconstruction theorem for a known divisor residue class is classical; the point here is to supply a finite family of nonlinear residue relations and prove that many genuinely separated prime pairs satisfy it. This is not an algorithm for arbitrary semiprimes.

## Statement and quantifiers

Fix a rational \(1/4<\alpha<1/2\), put \(\theta=2\alpha\), and fix an integer \(K>8/(1-\theta)\). Define
\[
T(u)=u+4u^2,\qquad S(N)=2^{\lfloor\alpha\log_2 N\rfloor}.
\]
The promise on an odd semiprime \(N=pq\) with distinct primes is that, for some ordering of the primes and some \(1\le j<K\),
\[
q\equiv T^j(p)\pmod{S(N)} ,
\tag{1}
\]
where \(T^j\) means composition, not exponentiation. For fixed \(\alpha,K\), the promise is sufficient for deterministic polynomial-time reconstruction from \(N\), with no given \(p,q,j\), or scale parameter.

Fix \(0<2\gamma<\delta<1-\theta\), and put \(\epsilon=(1-\theta)/64\). For every sufficiently large \(X\), there are
\[
\asymp_{\alpha,K,\delta,\gamma}\frac{X^{2-\theta}}{(\log X)^2}
\tag{2}
\]
distinct products \(N=pq\) with \(X<p,q\le 2X\) satisfying (1), even with all of the following additional restrictions:

* \(|p-q|>\epsilon X\);
* \(|a q-b p|>X^{1-\delta}\) for every pair of positive integers \(a,b\le X^\gamma\);
* \(a q\not\equiv b p\pmod{S(N)}\) for every coprime pair of positive integers \(a,b\le X^\gamma\).

The lower bound in (2) is attained using a single \(j=j_X\) at each scale \(X\), which need not be the same at different scales. Consequently one fixed \(j\) satisfies the lower bound along an infinite subsequence of dyadic scales \(X=2^m\). There is no claim of a lower bound for any prescribed \(j\) or that one fixed \(j\) works on all sufficiently large scales. The finite family in the reconstruction is fixed independently of \(N\); the modulus there depends on \(N\).

Both factors are of order \(\sqrt N\). Along this family \(v_2(q-p)=2+v_2(j)\) once the modulus has sufficient precision. The exclusions are stronger than simply ruling out a small absolute gap or many identical low bits.

## Local algebra

For all integers \(u,v\),
\[
T(v)-T(u)=(v-u)(1+4(u+v)),
\]
and the second factor is odd. Thus \(T\) is a permutation of the residues modulo every \(2^k\) and preserves odd residues. Every iterate is congruent to the identity modulo \(4\) as a polynomial. In particular, the polynomial
\[
F_j(u)=uT^j(u)
\]
is congruent to \(u^2\) coefficientwise modulo \(4\). For distinct odd integers \(u,v\) in the same class modulo \(4\), the quotient
\((F_j(v)-F_j(u))/(v-u)\) is congruent to \(u+v\equiv2\pmod4\). Therefore
\[
v_2(F_j(v)-F_j(u))=1+v_2(v-u).
\tag{3}
\]
For \(k\ge2\) each of the two odd classes modulo \(4\) contains at most two roots of \(F_j(u)\equiv N\pmod{2^k}\): if there is a root, every other root in that class is congruent to it modulo \(2^{k-1}\). The bound of four odd roots holds at every level, including \(k=1\). These root sets are obtained by keeping each residue extension that satisfies the next congruence. There are only a constant number of modular evaluations per level for fixed \(j\).

For the no-fixed-point and linear-congruence claims, write \(e_j=2+v_2(j)\). In fact
\[
T^j(u)=u+2^{e_j}uH_j(u),\qquad H_j\in\mathbb Z[u],\quad H_j(u)\equiv u\pmod2
\tag{4}
\]
coefficientwise. To see this, suppose \(A(u)=u+2^eQ(u)\) with \(e\ge2\) and \(Q\equiv u^2\pmod2\). Expanding \(A(A(u))\) gives displacement \(2^e(Q(u)+Q(u+2^eQ(u)))\); the parenthesis is congruent to \(2Q(u)\) modulo \(2^e\), coefficientwise. Thus doubling the number of iterates raises this coefficientwise power of \(2\) by one and preserves the reduced polynomial \(u^2\). An odd number of iterates of \(A\) preserves the same reduced displacement polynomial, because each argument is congruent to \(u\) modulo \(2\). Starting at \(T\) proves the normalization for arbitrary \(j\) by writing \(j\) as a power of \(2\) times an odd integer. The normalized displacement has zero constant term, so dividing by \(u\) gives (4). Hence \(v_2(T^j(u)-u)=e_j\) for odd \(u\). Also \(H_j(v)-H_j(u)\) is \(v-u\) times an odd integer, so \(H_j\) permutes all residue classes modulo \(2^k\).

## Why the residue promise is sufficient

If (1) holds, \(p\bmod S(N)\) is an odd root of \(F_j(u)\equiv N\pmod{S(N)}\). Thus \(N\) alone supplies at most \(4(K-1)\) candidate residue classes by (3). With fixed rational \(\alpha=A/B\), the exponent in \(S(N)\) can be computed exactly by taking the integer bit-length of \(N^A\), subtracting one and taking the integer quotient by \(B\). No approximate logarithm is needed.

Use [Coppersmith, Howgrave-Graham and Nagaraj, *Divisors in Residue Classes, Constructively*](https://doi.org/10.1090/S0025-5718-07-02007-8): for a fixed \(\beta>1/4\), given \(0\le r<s<N\), \(\gcd(r,s)=1\), and \(s\ge N^\beta\), the divisors of \(N\) in \(r\bmod s\) are computable in deterministic polynomial time. Here the residues are odd, \(s=S(N)\), and for \(\beta=(\alpha+1/4)/2\) we have \(S(N)>N^\alpha/2\ge N^\beta\) for sufficiently large \(N\). This verifies the strict exponent margin including the rounding. The bounded exceptional input range does not affect the asymptotic. Checking the candidate lists for a divisor strictly between \(1\) and \(N\) proves sufficiency. No arbitrary-input success is inferred.

## Supply and exclusions

Let
\[
L_0=2^{\lfloor\theta\log_2 X\rfloor},\qquad L=4L_0,\qquad m_L=\varphi(L)=L/2.
\]
For \(N=pq\) in the stated prime range, \(L_0\mid S(N)\mid L\), since \(X^2<N\le 4X^2\) and \(2\alpha<1\). Count first modulo \(L\). For odd \(u\bmod L\) let \(w(u)\) be the number of primes in \((X,2X]\) in class \(u\). Let \(P=\sum_u w(u)\) and \(M=\max_u w(u)\). The prime number theorem gives \(P\sim X/\log X\). The [Montgomery–Vaughan form of Brun–Titchmarsh, Theorem 2, (1.10)](https://doi.org/10.1112/S0025579300004708) bounds a single reduced class in an interval of length \(Y>L\) by \(2Y/(\varphi(L)\log(Y/L))\). Thus eventually \(M\le B_0P/m_L\) for \(B_0=4/(1-\theta)\).

Write \(C_j=\sum_u w(u)w(T^j(u))\). By Cauchy–Schwarz and the permutation property,
\[
K C_0+2\sum_{j=1}^{K-1}(K-j)C_j
=\sum_u\left(\sum_{i=0}^{K-1}w(T^i(u))\right)^2
\ \ge\ K^2P^2/m_L.
\]
Since \(C_0\le MP\), the largest nonzero-index \(C_j\) is at least
\[
\frac{K-B_0}{K-1}\,\frac{P^2}{m_L}>\frac{P^2}{2m_L}.
\tag{5}
\]
Fix a maximizing index \(j_X\) for this scale. Formula (4) ensures that, for large \(X\), no pair counted by \(C_{j_X}\) has \(p=q\); the exponents \(e_j\) are bounded for this fixed finite family. The count is of ordered pairs. Any product of distinct primes is counted at most twice.

The following bounds are uniform in \(1\le j<K\).

1. For each \(p\), a \(q\) with \(|q-p|\le\epsilon X\) lies in an interval of length \(2\epsilon X+1\) in one prescribed reduced class modulo \(L\). By Brun–Titchmarsh the total number of these pairs is at most
   \[
   \left(\frac{4\epsilon}{1-\theta}+o(1)\right)\frac{P^2}{m_L}.
   \]
   This is eventually less than \(P^2/(8m_L)\).

2. For fixed \(p,a,b\), the condition \(|a q-bp|\le X^{1-\delta}\) restricts \(q\) to an interval of length at most \(2X^{1-\delta}+1\), still in one reduced class modulo \(L\). The length chosen for the bound exceeds \(L\), because \(1-\delta>\theta\). Brun–Titchmarsh and summation over at most \(X^{2\gamma}\) coefficient pairs give \(O_{\alpha,\delta}(P X^{1-\delta+2\gamma}/(m_L\log X))\) excluded ordered pairs. Relative to \(P^2/m_L\) this is \(O(X^{2\gamma-\delta})=o(1)\).

3. If a coprime coefficient pair satisfies \(a q\equiv b p\pmod{S(N)}\), it satisfies that congruence modulo \(L_0\). Both coefficients must be odd. Substitute the prescribed residue for \(q\) and cancel the odd \(p\) to obtain
   \[
   a(1+2^{e_j}H_j(p))\equiv b\pmod{L_0}.
   \]
   By (4) there are at most \(2^{e_j}\) classes for \(p\bmod L_0\), and at most \(4\cdot 2^{e_j}\) classes modulo \(L\). Each contributes at most \(M^2\) pairs; the \(q\) class is fixed by the \(p\) class. The union over coefficients removes \(O_K(X^{2\gamma}M^2)\) pairs, a relative \(O_{\alpha,K}(X^{2\gamma}/L)=o(1)\). Indeed \(2\gamma<1-\theta<\theta\).

So a positive constant times \(P^2/m_L\) pairs remain in (5). This gives the lower bound in (2). For the matching upper order, reduce (1) modulo \(L_0\). For each \(p,j\) the \(q\) class is fixed, and Brun–Titchmarsh gives \(O_\alpha(X/(L_0\log X))\) possibilities, even without the exclusions. This gives the upper bound in (2). The main count concerns a fraction of order \(X^{-\theta}\), not a positive fraction of all products of two primes from the interval.

## Checks and relation to prior work

A bounded arithmetic audit checked \(3\le k\le12\), \(1\le j\le32\), and every odd residue modulo \(2^k\): 320 permutation checks, 130,944 root-fiber insertions checking the bound of four, and 130,624 displacement-valuation checks in cases with \(e_j<k\). One may reproduce the counts by starting at \(u\), iterating \(v\gets v+4v^2\) modulo \(2^k\), grouping \(uv\bmod 2^k\) by value, and checking the valuation of \(v-u\bmod 2^k\) when \(e_j<k\). For illustration, the unfiltered correlation identity at \(\alpha=1/3,\ K=25\) gives the following counts from direct prime enumeration:

| \(X\) | \(L\) | \(P\) | \(\max w\) | A maximizing \(j\) | \(C_j\) |
|---:|---:|---:|---:|---:|---:|
| 4096 | 1024 | 464 | 3 | 4 | 440 |
| 32768 | 4096 | 3030 | 5 | 5 | 4544 |
| 262144 | 16384 | 20390 | 7 | 19 | 51225 |

These finite checks test the formulas; they are not evidence needed for the asymptotic proof.

The input-residue reconstruction is the cited classical result. The identity relation \(q\equiv p\) modulo a large power of two is also classical; see [Steinfeld and Zheng, §3](https://doi.org/10.1007/s00200-004-0164-6). For context on prime-count moments at a single large modulus, see [Leung, *Moments of primes in progressions to a large modulus*](https://doi.org/10.1515/forum-2024-0292); no asymptotic moment theorem or uniform prime-tuple conjecture is used here. Direct searches for nonlinear residue correlations of semiprime factors and prime-pair counts along power-of-two residue permutations did not locate the particular statement above. This is a limited prior-art check, not a priority claim. The proof uses one classical sieve upper bound plus an elementary shifted second moment; it makes no claim about individual residue classes beyond that upper bound.


## Appendix: coverage limits of the low-residue model

Here a candidate list is said to *cover* a product if it contains the residue of either prime. This is only a model of candidate generation; it is not the unrestricted integer factorization problem.

**A fixed low-residue modulus.** Fix \(0<\theta<1\) and let \(s\asymp X^\theta\) be a power of two. Suppose a rule takes \(N\bmod s\) and returns at most \(B\) candidate prime residues modulo \(s\). The rule can depend on \(X,s\) and can use unbounded computation on that low-residue input. It covers at most
\[
O_\theta\!\left(\frac{B X^2}{s(\log X)^2}\right)
\tag{6}
\]
products of distinct primes in \((X,2X]\). Indeed, for each odd product residue \(z\) and each candidate odd residue \(a\), the other prime must lie in the single class \(za^{-1}\bmod s\). There are at most \(\varphi(s)B\) such ordered class pairs. Each class contains \(O_\theta(X/(s\log X))\) primes by Brun–Titchmarsh, so each pair contains at most the square of this bound as ordered prime pairs. An unordered product covered using either factor has at least one such ordered representation. This proves (6).

For the particular choice \(s=S(N)\), there are at most two possible values of \(s\) when \(X^2<N\le4X^2\), both of order \(X^\theta\). Summing (6) for those values proves the same order of bound, even when the rule knows \(s\). If in addition the rule obtains a side datum taking at most \(H\) possible values at that scale, taking the union over those values replaces \(B\) by \(BH\). For a constant-size list from the low residue alone, (2) thus attains the order of the model bound. No bound in (6) holds for an unbounded-range additional datum without the factor \(H\); in particular this is not an obstruction to a selector reading the full integer.

**A growing family and a time/coverage tradeoff.** For this paragraph allow fixed rational \(0<\kappa<\alpha<1/2\), set \(\theta=2\alpha\), and choose \(0<2\gamma<\min(\delta,\theta)\) with \(0<\delta<1-\theta\). Permit the exponent in (1) to range over \(1\le j\le\lfloor N^\kappa\rfloor\). Then, still with all three exclusions in the statement, the number of covered distinct prime products in the same window is
\[
\asymp_{\alpha,\kappa,\gamma,\delta}
\frac{X^{2-\theta+2\kappa}}{(\log X)^2}.
\tag{7}
\]
For the lower bound, set \(K_X=\lfloor X^{2\kappa}\rfloor\) and reuse the classes modulo \(L\) and their weights. Use \(K_X\) terms in the squared sum preceding (5). Since \(C_0\le B_0P^2/m_L\) and \(K_X-j\le K_X\), it gives
\[
\sum_{j=1}^{K_X-1}C_j\ \ge\ \frac{K_X-B_0}{2}\frac{P^2}{m_L},
\]
which is at least \(K_X P^2/(4m_L)\) for sufficiently large \(X\). The terms represent disjoint ordered-pair sets: on any odd residue the least positive period of \(T\) modulo \(L=2^k\) is \(2^{k-2}\) by (4), and \(K_X=o(L)\). Every counted exponent is allowed at the corresponding \(N\).

Fix an integer \(h\) with \(B_0/2^h<1/16\). Each \(C_j\le MP\le B_0P^2/m_L\), and at most \(K_X/2^h\) positive indices in this sum are divisible by \(2^h\). Removing these indices loses at most \(K_X P^2/(16m_L)\). All remaining indices have \(e_j<h+2\), so the third exclusion has a uniform bound, replacing the old dependence on \(K\) by a dependence on \(h\). The first exclusion loses less than \(K_XP^2/(8m_L)\), and the other two together lose \(o(K_XP^2/m_L)\) by the estimates above, which are now uniform. A fixed positive fraction of the lower order of magnitude survives. Passing from ordered prime pairs to products costs at most a factor of two. For the upper bound, use \(S(N)\) or its common divisor \(L_0\), one \(q\) class per \(p,j\), and \(O(X^{2\kappa})\) possible \(j\) over the window. This proves (7); equivalently, its density within the window is of order \(X^{-2(\alpha-\kappa)}\).

The individual iterates can be evaluated without a loop of length \(j\). Write \(G(z)=z+z^2\); then \(T^j(u)=G^j(4u)/4\) as a polynomial. Its coefficient of \(u^d\) is divisible by \(4^{d-1}\), so modulo \(2^k\) only degrees \(d\le\lceil k/2\rceil\) are needed. These truncated iterates can be composed and squared using ordinary polynomial arithmetic, because they have no constant term and substitution cannot make a discarded degree smaller. Binary powering under truncated composition therefore takes polynomial time in \(k\) and \(\log j\). The argument (3) for a constant root count per iterate still applies.

For the reconstruction cost, [Gao–Feng–Hu–Pan, *On Factoring and Power Divisor Problems via Rank-3 Lattices and the Second Vector*, Theorem 3.1](https://arxiv.org/abs/2512.19076) gives \(\widetilde O(1+N^{1/4}/s)\) bit operations for divisor search in a known residue class modulo \(s\) coprime to \(N\) (the \(r=1\) case). Here \(s=S(N)\) and \(N\) is odd. Applying that bound to the at most four candidates per iterate gives, on this promise,
\[
\widetilde O\!\left(N^\kappa(1+N^{1/4-\alpha})\right)
\]
with suppressed factors polynomial in \(\log N\). This same reference with a fixed iterate family also permits \(\alpha=1/4\) in the polynomial-time conclusion and extends the fixed-family counting argument to \(0<\alpha<1/2\) with the revised exclusion parameters above. Within this particular tradeoff, writing the density exponent in terms of \(N\) as \(-\rho=-(\alpha-\kappa)\), the time-bound exponent \(\tau=\kappa+\max(0,1/4-\alpha)\) satisfies \(\tau+\rho\ge1/4\). Thus using these bounds to get \(\tau<1/5\) leaves a class of density \(N^{-\rho}\) with \(\rho>1/20\). This compares only to the classical exponent-\(1/5\) benchmark and is not a lower bound for algorithms outside this construction or an assertion about general-input factorization.

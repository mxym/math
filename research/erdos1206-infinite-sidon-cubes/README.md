# One infinite Sidon subset of cubes at exponent 7/8 in the roots

**Research note.** The proof below has been checked internally. It is not a resolution of the positive-density question in [Erdős Problem 1206](https://www.erdosproblems.com/1206), nor a claim of a new best *finite* exponent.

**Theorem.** There exists a single infinite set \(A\subseteq\mathbb N\) such that the sums of two members of \(\{n^3:n\in A\}\), with repeated summands allowed, are unique up to permutation, and
\[
 |A\cap[1,N]|\ge N^{7/8-o(1)}
 \qquad(N\to\infty).
\]
The inequality holds for every sufficiently large \(N\), not just along a subsequence. Equivalently, there is an infinite Sidon set of positive cubes with counting function at least \(x^{7/24-o(1)}\) in terms of the cube values \(x\).

Two ingredients deal with collisions between different scales: prefix-separated \(5\)-adic classes force the four roots to occur in two same-scale pairs, and a fixed-gap binary quadratic calculation gives a useful bound when the two scales differ. Independent thinning followed by deletion then acts on all scales at once.

## 1. Two-scale collision count

Write any nontrivial equality of positive cube sums in the order
\[
 a^3+d^3=b^3+c^3,\qquad a<b<c<d .
\]
In fact, a common summand would force equality of the two pairs. A repetition confined to one pair could only give a nonconstant progression of three cubes, excluded by Euler's theorem \(x^3+y^3=2z^3\Rightarrow x=y=z\) for positive integers (see Theorem 3.3.2 in [Klazar, *Mihăilescu (proof of Catalan’s conjecture)*](https://kam.mff.cuni.cz/~klazar/Mihailescu.pdf#page=16)). Given four distinct roots, monotonicity leaves only the displayed pairing.

Let \(X\ge Y\ge1\), with \(X/2<c<d\le X\) and \(Y/2<a<b\le Y\). The number \(E(X,Y)\) of such quadruples satisfies, uniformly for each fixed \(\varepsilon>0\),
\[
 E(X,Y)\ll_\varepsilon X^\varepsilon
             \min\{X^{4/3},Y^4/X^2\}. \tag{1}
\]
For the first bound use [Heath-Brown, *The density of rational points on cubic surfaces*, Corollary, p. 19](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf#page=3). At most \(O_\eta(x^{4/9+\eta})\) values up to \(x\) have two distinct representations as positive cube sums. For a value \(m\), the sum of its two roots divides \(m\), and that sum determines the product of the roots by \(m=(a+d)^3-3ad(a+d)\). There are therefore at most \(\tau(m)\) unordered representations. Taking \(x=2X^3\) and using the divisor bound for the number of pairs of representations gives \(O_\varepsilon(X^{4/3+\varepsilon})\).

For the second bound put \(u=d-c\) and \(v=b-a\). Since \(c>X/2\),
\[
 1\le u\le 4Y^3/(3X^2),\qquad 1\le v\le Y.
\]
Here \(u<v\); otherwise \((c+u)^3-c^3>(a+v)^3-a^3\), since \(c>a\). In particular
\[
 3u(2c+u)^2-3v(2a+v)^2=v^3-u^3\ne 0. \tag{2}
\]
For each \(u,v\), define \(T=3u(2c+u)\), \(S=2a+v\), \(D=9uv\), \(m=3u(v^3-u^3)>0\). Equation (2) gives \(T^2-DS^2=m\), and the map to \((T,S)\) is injective for fixed gaps. The variables, \(D\), and \(m\) are all of size at most a fixed power of \(X\).

For clarity, the resulting bound \(O_\varepsilon(X^\varepsilon)\) is uniform over these gaps, not a fixed-discriminant assertion. If \(D\) is square, factor \((T-\sqrt D S)(T+\sqrt D S)=m\). Otherwise write \(D=D_0h^2\) with squarefree \(D_0>1\). The algebraic integer \(\alpha=T+hS\sqrt{D_0}\) generates an ideal of norm \(m\) in the real quadratic field. Unique factorization of ideals gives at most \(\prod_{\ell^e\parallel m}(e+1)=\tau(m)\) ideals of given norm: split primes yield \(e+1\) choices and non-split primes at most one. Generators of a fixed ideal differ by units. The two real absolute embeddings of \(\alpha\) are bounded by a fixed power of \(X\), and since their product is \(m\ge1\), both are also bounded below by an inverse fixed power of \(X\). Multipliers with a positive real embedding \(U>1\) satisfy \(U\ge(1+\sqrt5)/2\), because the unit has norm \(1\) or \(-1\) and integral trace. Thus two distinct positive absolute values from one ideal are separated by at least this fixed multiplicative factor. Each absolute value has at most two signs. There are \(O(\log(2X))\) generators per ideal in the allowed interval, uniformly in the field. This proves the desired bound by \(\tau(m)\ll_\eta m^\eta\). Multiplying by the number \(O(Y^4/X^2)\) of possible gaps completes (1); if the bound for \(u\) is less than one there are no gaps. For a related use of binary quadratic forms in counting equal cube sums, see [Wooley, *Sums of two cubes*](https://www.math.purdue.edu/~twooley/publ/1995%20T3P.pdf), (7)–(11).

## 2. Restricting an arbitrary collision to two pairs of scales

Use \(X_j=4^j\), \(j\ge1\), and the disjoint intervals \(I_j=(X_j/2,X_j]\). Construct one prefix-free binary word per index \(j\): if \(j\) has \(\ell_j\) binary digits, take \(\ell_j-1\) zeroes, a \(1\), and the last \(\ell_j-1\) digits of \(j\). Distinct lengths are distinguished by the first \(1\); words of a fixed length are distinct and equally long. Prepend a common \(1\) and view the resulting word as the digits of \(\rho_j\) from **least** to most significant in base \(5\). It has \(t_j=2\ell_j\) digits for purposes of fixing a residue modulo \(5^{t_j}\), even if the most significant specified digit is zero. Set
\[
 B_j=\{n\in I_j\cap\mathbb N:n\equiv\rho_j\bmod 5^{t_j}\}.
\]
The first digit \(1\) makes these units. The lengths \(t_j\) are nondecreasing, \(5^{t_j}\le25 j^{2\log_2 5}\), and consequently
\[
 |B_j|\asymp X_j/5^{t_j}=X_j^{1-o(1)}. \tag{3}
\]
Distinct specified words disagree among their common digits.

Suppose \(a<b<c<d\) is a collision in the union of the \(B_j\), and \(d\in B_j\). If \(c\) belonged to an earlier interval, then \(b^3+c^3\le2(X_j/4)^3<(X_j/2)^3<d^3\). Thus \(c\in B_j\) and \(d^3\equiv c^3\pmod{5^{t_j}}\), so \(a^3\equiv b^3\pmod{5^{t_j}}\). On units, cubing is injective modulo \(5^t\), since \(3\) is coprime to \(4\cdot5^{t-1}\), the group order. Thus \(a\equiv b\pmod{5^{t_j}}\). Their block indices are at most \(j\); because the specified word lengths are nondecreasing and prefix-separated, the two indices must be the same \(i\le j\). This includes \(i=j\).

## 3. Independent thinning and deletion in the top block

For each \(j\), choose \(D_j\ge1\) so that for every \(1\le i\le j\), the right side of (1) at \((X_j,X_i)\), with \(X_j^\varepsilon\) and its implicit constant replaced by \(D_j\), is an upper bound. For example, take the maximum of \(1\) and the finitely many ratios \(E(X_j,X_i)/\min(X_j^{4/3},X_i^4/X_j^2)\). Then for every \(\varepsilon>0\), \(D_j=O_\varepsilon(X_j^\varepsilon)\). Independently retain each \(n\in B_j\) with probability \(p_j=X_j^{-1/8}/H_j\), where
\[
 H_j=(j+1)^5 5^{t_j}D_j.
\]
The expected retained size \(\mu_j=|B_j|p_j\) is \(X_j^{7/8-o(1)}\).

Let \(Z_j\) count the collisions wholly retained with largest root in \(B_j\). By §2 every collision consists of two distinct roots in \(B_j\) and two distinct roots in a common \(B_i\), so it is retained with probability \(p_j^2p_i^2\), including \(i=j\). For \(X=X_j\), \(Y=X_i\) the elementary inequality
\[
 X^{-1/4}Y^{-1/4}\min(X^{4/3},Y^4/X^2)\le X^{7/8} \tag{4}
\]
follows by splitting at \(Y=X^{5/6}\): below the split the left side increases with \(Y\), and above the split it decreases. Dropping \(H_i^{-2}\le1\), equations (1) and (4) yield
\[
 \mathbb E Z_j\le j D_j X_j^{7/8}/H_j^2,
 \qquad
 \mathbb E Z_j/\mu_j\ll j D_j 5^{t_j}/H_j\ll (j+1)^{-4}.
\]
Markov's inequality gives summable probabilities for \(Z_j>\mu_j/4\). The variance of the number of retained vertices at scale \(j\) is no larger than its mean \(\mu_j\), hence Chebyshev also gives summable probabilities of retaining fewer than \(\mu_j/2\) vertices there. By first Borel–Cantelli, some outcome satisfies both bounds at every large \(j\).

In that outcome delete the largest root of each retained nontrivial collision in the whole union. Deletions in block \(j\) are at most \(Z_j\), and deleting vertices creates no collision. The resulting set \(A\) therefore has at least \(\mu_j/4=X_j^{7/8-o(1)}\) elements per sufficiently large block. For \(X_j\le N<X_{j+1}=4X_j\), block \(j\) already lies in \([1,N]\), giving the stated bound for all large \(N\).

## Scope and relation to prior results

- [Tait, *Connections between graph theory, additive combinatorics, and finite incidence geometry*, Theorem 5.1.3, p. 61](https://www.math.cmu.edu/~mtait/thesis.pdf#page=73) gives a finite lower bound with exponent \(8/9\) in the roots. Separate finite subsets are not necessarily nested; the result here is about a single subset, not an improvement of that exponent.
- [Garaev, Garayev and Konyagin](https://doi.org/10.1007/s10476-026-00184-y) address Sidon sets consisting of all cubes from a short interval, a different constraint. [Kiss and Sándor](https://arxiv.org/abs/2006.02783), Corollary 1, obtain infinite sets of perfect powers with bounded distinct-term representation multiplicity. Their general multiplicity statement does not imply multiplicity one. [Croot, Mao, Pohoata, Sheffer and Yip](https://arxiv.org/html/2606.17487v2#S1.SS3) distinguish #1206 from their bounds for \(B_3[g]\) subsets of cubes.
- The exponent \(7/8\) comes from the two upper bounds in (1) and their crossover in (4). This is not a matching upper bound on the maximum growth rate of any construction. In particular, it does not show positive relative density or rule it out.

A separate finite arithmetic check examined the fixed-gap identity in 944 nontrivial equal-sum occurrences for roots at most 700, and checked all 499,500 pairs of cubic residue prefixes for the first 1,000 labels. These checks are not used in the proof.

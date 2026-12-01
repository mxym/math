# The largest squarefree noncoprime family containing an odd member

Research note. This is an eventual exact result and has not been externally refereed.

For an integer \(N\), let \(S_N\) be the squarefree positive integers at most \(N\) and \(E_N\) its even members. A family \(F\subseteq S_N\) is admissible if \((a,b)>1\) for every \(a,b\in F\), including \(a=b\). Equivalently no product of members is squarefree. In the original problem on all of \([1,N]\), every nonsquarefree integer can be added for free, so it suffices to study \(S_N\).

Let \(a_N\) be the largest odd primorial at most \(N\), taking consecutive primes starting with 3, and for odd \(a\) define
\[
 C_N(a)=\#\{m\in E_N:(m,a)=1\}.
\]

**Theorem.** For all sufficiently large \(N\), among admissible families containing at least one odd squarefree member the unique largest family is
\[
 \{a_N\}\ \cup\ \{m\in E_N:(m,a_N)>1\}.
 \tag{1}
\]
Thus its deficit relative to \(|E_N|\) is exactly \(C_N(a_N)-1\), with
\[
 C_N(a_N)-1\sim \frac{e^{-\gamma}}2\,\frac{N}{\log\log N},
 \tag{2}
\]
where \(\gamma\) is Euler's constant. In particular \(E_N\) itself is the unique largest admissible family for all sufficiently large \(N\).

The requirement to contain an odd member is essential here: simply deleting one even number gives a different family of size \(|E_N|-1\), which is not in the constrained class.

## 1. Stability at the even family

We first prove the following uniform estimate. There are absolute constants \(C,\eta>0\) such that, for sufficiently large \(N\), if \(D\ge0\), \(D\le\eta N\) and \(|F|\ge |E_N|-D\), then
\[
 |F\mathbin{\triangle}E_N|
 \le C\left(D+\frac{N}{\log N\log\log N}\right).
 \tag{3}
\]
The argument is a product-measure spectral bound followed by a uniform squarefree CRT transfer. In particular it does not assume the exact finite maximum-size theorem for the squarefree graph.

Let \(T=c\log N\), with \(c>0\) a sufficiently small absolute constant, and \(Q=\prod_{p\le T}p\). The Chebyshev bound allows \(Q^2\le N^{1/4}\). For a residue \(r\bmod Q^2\) with \(p^2\nmid r\) for every \(p\le T\), Möbius inversion over \(d\) coprime to \(Q\) gives
\[
 \#\{n\in S_N:n\equiv r\bmod Q^2\}
 =\frac{N}{Q^2}\prod_{p>T}(1-p^{-2})+O(\sqrt N).
 \tag{4}
\]
Indeed one counts multiples of \(d^2\) in the given class by CRT for \(d\le\sqrt N\), with \(O(1)\) error each, then extends the main term by the absolute tail. Since the Euler product is bounded below, every such class is nonempty for large \(N\) and has relative error \(O(Q^2/\sqrt N)\) in (4).

For \(n\in S_N\) record the vector of bits \((\mathbf{1}_{p\mid n})_{p\le T}\). Let \(\mu\) be the independent product distribution on these bits with coordinate means \(\theta_p=1/(p+1)\). The distribution of the bits of a uniform member of \(S_N\) differs from \(\mu\) by a uniform multiplicative factor \(1+O(Q^2/\sqrt N)\) at each vector. This follows from (4): modulo \(p^2\), among the \(p^2-1\) allowed residues there are \(p-1\) divisible by \(p\). All patterns are therefore present, and the average of any bounded nonnegative test differs by at most \(O(Q^2/\sqrt N)\) in absolute value. Also, summing (4) over the allowed residues gives \(|S_N|=N/\zeta(2)+O(Q^2\sqrt N)\), so \(|S_N|\asymp N\). In particular
\[
 \frac{|E_N|}{|S_N|}=\frac13+O(Q^2/\sqrt N).
 \tag{5}
\]

Couple two \(\mu\)-vectors \(U,V\) by taking their \(p\)-th bits jointly as \((1,0),(0,1),(0,0)\) with probabilities \(\theta_p,\theta_p,1-2\theta_p\), independently in \(p\). They cannot share a prime at most \(T\). Conditional on these two vectors, sample \(n,m\) independently and uniformly from the corresponding squarefree classes of integers at most \(N\).

For \(q>T\) prime, the conditional probability that either sampled integer is divisible by \(q\) is \(O(1/q+Q^2/N)\), uniformly in its bit vector. To see this, first condition on its residue \(r\bmod Q^2\): the number divisible by \(q\) is at most \(N/(Q^2 q)+1\) by CRT, while (4) bounds the number of squarefree choices in the class below by a constant times \(N/Q^2\). The same upper bound holds after mixing over residues of the bit vector. Conditional independence and the elementary estimates for prime sums yield
\[
 \Pr((n,m)>1)
 \ll \sum_{T<q\le N}\left(\frac1q+\frac{Q^2}{N}\right)^2
 \ll \frac{1}{T\log T}
      +\frac{Q^2}{N}\log\log N+\frac{Q^4}{N}
 \ll \epsilon_N ,
 \qquad
 \epsilon_N=\frac{1}{\log N\log\log N}.
 \tag{6}
\]
The sum is over primes. The first term uses the prime-counting upper bound and the last uses at most \(N\) terms.

Write \(f(u)\in[0,1]\) for the fraction of \(F\) within the squarefree integers of pattern \(u\). If both sampled integers are in \(F\), their gcd exceeds 1, so
\[
 {\mathbb E}[f(U)f(V)]\ll\epsilon_N .
 \tag{7}
\]
This statement includes the possibility that the two sampled integers are equal.

Here are the product spectral details. Let \(\alpha={\mathbb E}_\mu f\), \(g={\mathbb E}_\mu[f\mid U_2]\), and \(R={\mathbb E}_\mu[(f-g)^2]\). On one coordinate, the centered variance-one bit has correlation \(-\theta_p/(1-\theta_p)=-1/p\) under the coupling. Consequently the products of centered variance-one coordinate bits form an orthonormal basis in which the pairing in (7) has eigenvalue \((-1)^{|J|}/\prod_{p\in J}p\) at index set \(J\). The constant eigenvalue is 1. The unique eigenvalue \(-1/2\) is the singleton \(\{2\}\), and every other nonconstant eigenvalue is at least \(-1/3\). Expanding \(f\) gives
\[
 \begin{split}
 {\mathbb E}[f(U)f(V)]
 &\ge \alpha^2-\tfrac12\big({\mathbb E}_\mu f^2-\alpha^2\big)+\tfrac16 R\\
 &=\frac{\alpha(3\alpha-1)}2+
      \tfrac12{\mathbb E}_\mu[f(1-f)]+\tfrac16 R.
 \end{split}
 \tag{8}
\]
The last two terms are nonnegative. The size assumption, the uniform marginal comparison and (5) give \(\alpha\ge 1/3-O(D/N+\epsilon_N)\). Equations (7)–(8) also give \(\alpha\le1/3+O(\epsilon_N)\). Hence
\[
 {\mathbb E}_\mu[g(1-g)]
 ={\mathbb E}_\mu[f(1-f)]+R
 \ll D/N+\epsilon_N.
\]
The two values of \(g\), at even and odd parity, are each within \(O(D/N+\epsilon_N)\) of 0 or 1, since each parity has probability at least \(1/3\). Their weighted mean is near \(1/3\). For sufficiently small fixed \(\eta\), the only rounding compatible with these facts is \(g=1+O(D/N+\epsilon_N)\) on even parity and \(g=O(D/N+\epsilon_N)\) on odd parity. The marginal comparison from (4) carries those two estimates back to the proportions of missing even and included odd squarefree members. This gives (3).

## 2. The cheapest odd member

For odd squarefree \(a\le N\), put
\[
 r(a)=\prod_{p\mid a}\frac{p}{p+1}.
\]
A uniform count is
\[
 C_N(a)=\frac{2N}{\pi^2}r(a)+O\!\left(\sqrt N\,2^{\omega(2a)}\right)
       =\frac{2N}{\pi^2}r(a)+O(N^{3/4}).
 \tag{9}
\]
For the first equality, write an even squarefree member as \(2t\) with \(t\le N/2\), \(t\) squarefree and \((t,2a)=1\). Expand \(\mu^2(t)\) as a sum over \(d^2\mid t\), \((d,2a)=1\), and count the remaining integers coprime to \(2a\) with error \(O(2^{\omega(2a)})\) by inclusion–exclusion. Extending the absolutely convergent \(d^{-2}\) main term gives
\[
 \frac{N}{2}\frac{\varphi(2a)}{2a}\prod_{p\nmid 2a}(1-p^{-2})
 =\frac{2N}{\pi^2}r(a).
\]
The second equality in (9) uses \(2^{\omega(2a)}\ll a^{1/4}\), which follows by absorbing the finitely many primes with \(p^{1/4}<2\) into the constant.

Write \(3=q_1<q_2<\cdots\) for the odd primes, and \(a_N=q_1\cdots q_j\), so \(\prod_{i\le j}q_i\le N<\prod_{i\le j+1}q_i\). The prime number theorem implies \(q_j\sim q_{j+1}\sim\log N\). Mertens' product theorem gives
\[
 r(a_N)=\prod_{3\le p\le q_j}(1-1/p)\prod_{3\le p\le q_j}(1-p^{-2})^{-1}
 \sim \frac{3}{2}\zeta(2)\frac{e^{-\gamma}}{\log\log N}.
 \tag{10}
\]
These imply (2) once (1) is proved.

In fact, for every odd squarefree \(a\le N\) other than \(a_N\) there is a uniform gap
\[
 C_N(a)-C_N(a_N)\gg \frac{N}{(\log N)^2\log\log N}.
 \tag{11}
\]
No such \(a\) has more than \(j\) distinct primes. If it has fewer, then \(r(a)/r(a_N)\ge 1+1/q_j\), by monotonicity of \(p/(p+1)\). If it has \(j\) distinct primes but is not \(a_N\), its largest is at least \(q_{j+1}\), and its other ordered primes are at least the first \(j-1\) odd primes. Consequently
\[
 \frac{r(a)}{r(a_N)}\ge 1+\frac{q_{j+1}-q_j}{q_j(q_{j+1}+1)}
       \ge 1+\frac{1}{q_j(q_{j+1}+1)} .
\]
Together with (9)–(10) this proves (11), as the main-term gap dominates the uniform \(O(N^{3/4})\) error.

## 3. The exact constrained optimum

Let \(F\) maximize size under the requirement of an odd member. The family in (1) is admissible, so
\[
 |F|\ge |E_N|-C_N(a_N)+1 .
\]
We have \(C_N(a_N)\asymp N/\log\log N\). Apply (3) with \(D=C_N(a_N)-1\); it follows that \(F\) omits \(O(N/\log\log N)\) even members. Every odd \(a\in F\) forbids all the \(C_N(a)\) even members coprime to it. Thus \(C_N(a)\ll N/\log\log N\) for **every** odd member, and (9) gives \(r(a)^{-1}\gg\log\log N\), uniformly.

These odd members are extremely rare. In detail, suppose \(r(a)^{-1}\ge c_1\log\log N\) with \(c_1>0\) fixed. Take \(W=(\log N)^{\eta_1}\), where \(\eta_1>0\) is a sufficiently small constant depending only on \(c_1\). The factors \(1+1/p\) from primes \(p\le W\) multiply to at most \(C_1\log W\le (c_1/2)\log\log N\), by Mertens' bound. Hence the product over prime divisors \(p>W\) is at least 2. Because \(\log(1+1/p)\le1/p<1/W\), this requires \(\omega(a)\ge W\log2\). The elementary estimate
\[
 \sum_{n\le N}2^{\omega(n)}
 =\sum_{n\le N}\ \sum_{d\mid n}\mu^2(d)
 \le N(1+\log N)
\]
bounds the number of possible odd members by \(O(N\exp(-c_2(\log N)^{\eta_1}))\) for some \(c_2>0\). In particular their number is \(o(N/((\log N)^2\log\log N))\).

If any odd \(a\in F\) were different from \(a_N\), then by (11) already that single anchor would force the omission of \(C_N(a_N)+\Omega(N/((\log N)^2\log\log N))\) even members. The odd members just counted cannot compensate for this gap. That contradicts the size of (1). Thus the only odd member is \(a_N\), and all allowed even members must be used in a maximum family. This proves (1) and uniqueness in the constrained problem. Since the positive deficit in (2) tends to infinity, it proves eventual uniqueness of \(E_N\) in the unrestricted problem as well.

## 4. Literature and scope

[Erdős's original note, *Le Matematiche* 47 (1992), problem 23 on p. 239](https://lematematiche.dmi.unict.it/index.php/lematematiche/article/view/587) records the question with Sárközy, now [#844](https://www.erdosproblems.com/844). Weisenberg obtained the maximum size by applying Chvátal's shift-closed intersecting-family theorem. [Alexeev, Mixon and Sawin, arXiv:2507.01928v2](https://arxiv.org/html/2507.01928v2) prove the stronger clique partition theorem and explicitly ask about uniqueness in §5. The uniform coprime-neighborhood count in (9) is classical and also treated there (Sections 3–4).

In fact, eventual uniqueness alone follows from the strict inequalities in the proof of their Lemma 4 for \(N\ge10^{10}\). If an admissible family has an odd member, choose one with maximum even coprime-neighborhood size \(k\) among its odd members. For \(k\) at most their cutoff, their strict small-tail bound gives fewer than \(k\) odd vertices with neighborhood size at most \(k\); above the cutoff, their strict large-degree bound gives fewer than \(k\) odd vertices sharing a factor with the chosen one. In either case the family contains fewer odd members than the even members already excluded by this one odd vertex. The new conclusion here is the exact **best family subject to an odd member**, including the explicit deficit and single optimizing anchor, with an independent stability proof.

The spectral idea is a special instance of the biased disjointness method in [Friedgut (2008)](https://doi.org/10.1007/s00493-008-2318-9); the unequal coordinates, squarefree transfer, and finishing arithmetic are written out above. A [related note on fixed prescribed prime supports](../prescribed-support-noncoprime-extrema-stability/) uses a coprimality coupling for families of all integers with fixed type constraints, not the squarefree graph or the moving odd anchor used here. The constrained theorem is for all sufficiently large \(N\); it does not classify the finite exceptional cutoffs and supplies no explicit threshold for (1).

# Near-linear totient multiples with a logarithmically larger least prime

Research note. All assertions proved here are unconditional; the note has not been externally refereed.

Write \(P(n)\) for the least prime congruent to \(1\bmod n\), and write \(M(n)\) for the least positive integer \(m\) for which \(n\mid\varphi(m)\). These are the two quantities in [Erdős problem #456](https://www.erdosproblems.com/456). They exist by Dirichlet's theorem, and \(M(n)\le P(n)\).

**Theorem.** There are absolute constants \(c_1,c_2,C>0\) such that, for every sufficiently large \(X\), at least
\[
 c_1\frac{X\log\log X}{\log X}
\]
**distinct** integers \(n\in(X/2,X]\) satisfy
\[
 1<\frac{M(n)}n\le 1+\frac{C}{\log X},
 \qquad \frac{P(n)}{M(n)}\ge c_2\log n .
\]
The integers can all be taken to be totients of products of two distinct primes.

More precisely, set \(L=\log X\), \(B=\exp(L^{1/10})\), and
\[
 {\cal T}_X=\{n\in (X/2,X]: n=(\ell-1)(r-1),\
        \ell,r\text{ prime},\ L\le\ell\le B\}.
\]
Then
\[
 |{\cal T}_X|\sim \frac{X\log L}{20L}.
 \tag{1}
\]
For every integer \(1\le K\le L\), with an absolute uniform implied constant,
\[
 \#\{n\in{\cal T}_X: kn+1\text{ is prime for some }1\le k\le K\}
 \ll \frac{X\log L}{L^2}(K+L^{2/5}).
 \tag{2}
\]
In particular, if \(K=o(L)\), the proportion of this specific family with \(P(n)>Kn\) tends to one.

## 1. Sieve input and a divisor weight

For positive \(v\), put \(J(v)=(v/\varphi(v))^2\). For two primitive integer affine forms with nonzero leading coefficients \(a_1,a_2\), put \(D=|a_1a_2(a_1b_2-a_2b_1)|\), where \(b_1,b_2\) are the constant terms. If \(D\ne0\) and the forms are admissible (for each prime \(p\), some residue mod \(p\) avoids both zeros), the number of \(1\le t\le Y\) at which both forms are prime is
\[
 \ll \frac{Y}{(\log Y)^2}J(D)\qquad(Y\ge 3).
 \tag{3}
\]
We use [Ford, *Sieve Methods Lecture Notes*, Theorem 2.5](https://ford126.web.illinois.edu/sieve2023.pdf#page=19), whose implied constant is uniform in the forms. The same notes state the Brun–Titchmarsh inequality in [Theorem 2.7](https://ford126.web.illinois.edu/sieve2023.pdf#page=22).

We also use the elementary bound
\[
 J(v)\ll (\log\log(3v))^2.
 \tag{4}
\]
For \(v\) large, put \(z=\log(3v)\). Mertens' product estimate bounds the contribution of primes up to \(z\) by \(O((\log z)^2)\). There are at most \(\log v/\log z\) prime divisors exceeding \(z\), each contributing \(O(1/z)\) to the logarithm of \(J(v)\). This bounds the remaining product, and the small cases are absorbed by the constant.

## 2. Counting distinct values

Let \({\cal B}=\{\ell-1:L\le\ell\le B,\ \ell \text{ prime}\}\). For each \(b\in{\cal B}\), the second prime ranges over
\[
 X/(2b)+1<r\le X/b+1 .
\]
The prime number theorem gives \((1+o(1))X/(2bL)\) choices uniformly in \(b\), since both endpoints tend uniformly to infinity, their ratio tends uniformly to two, and their logs are \(L+O(L^{1/10})\). In particular \(r>\ell\) for all sufficiently large \(X\). The reciprocal prime estimate and the convergent sum of \(1/(\ell(\ell-1))\) give
\[
 \sum_{b\in{\cal B}}\frac1b
 =\log\log B-\log\log L+O(1)
 =(\tfrac1{10}+o(1))\log L .
\]
The pair count thus has the main term in (1).

For distinct \(b,b'\in{\cal B}\), write \(d=(b,b')\), \(u=b/d\), \(v=b'/d\), and \(h=[b,b']\). A shared value is \(ht\), where \(ut+1\) and \(vt+1\) are both prime. These forms are primitive. They avoid a simultaneous local obstruction at \(2\) because both are odd at every even \(t\); a prime greater than \(2\) cannot have all its residue classes covered by two roots. The determinant factor in (3) is \(uv|u-v|\le B^3\). Since \(h\le B^2=X^{o(1)}\), (3) and (4) bound the number of shared values by
\[
 \ll \frac{X(\log L)^2}{hL^2}.
\]
To sum this, write \(b=du,\ b'=dv\), drop coprimality on \(u,v\), and obtain
\[
 \sum_{b,b'\le B}\frac1{[b,b']}
 \le \sum_{d\le B}\frac1d
       \left(\sum_{u\le B/d}\frac1u\right)^2
 \ll (1+\log B)^3 .
\]
Consequently the total number of unordered colliding pairs of representations is \(O(X(\log L)^2L^{3/10}/L^2)=o(X/L)\). Every repeated value loses at most its number of colliding pairs under deduplication; within a fixed \(b\) the value determines \(r\). This proves (1).

## 3. Excluding short multipliers

For given \(b\in{\cal B}\) and \(1\le k\le K\), apply (3) to the two forms
\[
 r,\qquad kb(r-1)+1 .
\]
They are primitive and admissible. At \(2\) the second form is always odd since \(b\) is even for large \(X\), and the first is odd at odd \(r\). The determinant factor is \(kb(kb-1)>0\). The number of candidate values for this \(k,b\) is therefore
\[
 \ll \frac{X}{bL^2}J(kb(kb-1)).
 \tag{5}
\]

Here is a uniform average of the weight. Submultiplicativity gives \(J(kb(kb-1))\le J(b)J(k)J(bk-1)\). Writing \(J(v)^2=\sum_{d\mid v}\eta(d)\), with \(\eta\) supported on squarefree integers and multiplicative there, gives
\[
 \eta(p)=(1-1/p)^{-4}-1=4/p+O(p^{-2}).
\]
Hence \(\sum_d \eta(d)/d<\infty\), and
\[
 \sum_{d\le Z}\eta(d)\le\prod_{p\le Z}(1+\eta(p))\ll \log^4(2Z)
\]
by Mertens' theorem. Counting multiples of \(d\) first proves \(\sum_{k\le K}J(k)^2\ll K\). For \(J(bk-1)^2\), there are no solutions to \(bk\equiv1\bmod d\) unless \((b,d)=1\), and at most \(K/d+1\) solutions otherwise. Summing over \(d\le bK\) proves
\[
 \sum_{k\le K}J(bk-1)^2\ll K+\log^4(2bK)\ll K+L^{2/5}.
\]
Cauchy–Schwarz now gives, for all \(b\in{\cal B}\) and \(K\le L\),
\[
 \sum_{k\le K}J(kb(kb-1))\ll J(b)(K+L^{2/5}).
 \tag{6}
\]

We need only an upper bound on the remaining weighted prime reciprocal sum. Expand \(J(v)=\sum_{d\mid v} w(d)\), where \(w\) is nonnegative, multiplicative on squarefree integers, zero otherwise, and \(w(p)=(1-1/p)^{-2}-1=2/p+O(p^{-2})\). This gives \(\sum_d w(d)/\varphi(d)<\infty\), and \(w(d)\ll_\varepsilon d^{-1+\varepsilon}\) for every fixed \(\varepsilon>0\), by absorbing the finitely many prime factors for which \(pw(p)>p^\varepsilon\). For primes \(\ell\le Z\), the divisors \(d\mid\ell-1\) up to \(\sqrt Z\) contribute
\[
 \ll \frac{Z}{\log Z}\sum_{d\le\sqrt Z}\frac{w(d)}{\varphi(d)}
 \ll \frac{Z}{\log Z}
\]
to \(\sum_{\ell\le Z,\ \ell\ {\rm prime}}J(\ell-1)\), by Brun–Titchmarsh (the modulus \(1\) case also follows from the prime number theorem). Above \(\sqrt Z\), there are at most \(Z/d\) positive multiples of each \(d\) that could be \(\ell-1\). Their total contribution is at most \(Z\sum_{d>\sqrt Z}w(d)/d\ll_\varepsilon Z^{1/2+\varepsilon/2}\) for \(0<\varepsilon<1\). Partial summation, using \(1/(\ell-1)\le 2/\ell\), yields
\[
 \sum_{b\in{\cal B}} \frac{J(b)}b\ll 1+\log\log B\ll\log L .
 \tag{7}
\]
Summing (5) using (6) and (7) gives (2). This is a union bound, so multiple \(b\) or \(k\) for the same bad value cannot undercount that value.

## 4. The threshold comparison

Every \(n\in{\cal T}_X\) has the witness \(\varphi(\ell r)=n\) with distinct primes. Thus
\[
 1<\frac{M(n)}n\le\frac{\ell r}{n}
  =\left(1+\frac1{\ell-1}\right)\left(1+\frac1{r-1}\right)
  =1+O(1/L).
\]
The strict lower bound uses \(n>1\) and \(\varphi(m)\le m-1\) for \(m\ge2\). Choose a sufficiently small fixed \(c_0>0\) and \(K=\lfloor c_0 L\rfloor\). Relative to the main term in (1), the upper bound in (2) is \(O(c_0+L^{-3/5})\), so at least a fixed positive proportion of \({\cal T}_X\) has no such prime. For these \(n\), the least prime in question is larger than \(Kn\), and dividing by the upper bound on \(M(n)\) proves the theorem.

## Literature and scope

Erdős sets out the comparison problem in [*Some unconventional problems in number theory* (1979), pp. 79–80](https://www.numdam.org/item/AST_1979__61__73_0/). Products \((\ell-1)(r-1)\) and the use of upper-bound sieves to control collisions already occur in his [*Some remarks on Euler's phi function and some related problems* (1945), Lemma 1 and pp. 542–543](https://doi.org/10.1090/S0002-9904-1945-08390-6). The distinct semiprime-totient count is not claimed as a new general counting method. The point here is the simultaneous quantitative comparison: a restricted semiprime-totient family supplies near-linear witnesses for \(M(n)\), and the short-multiplier deletion leaves a logarithmic lower bound for \(P(n)/M(n)\) on a quantitatively large subset of that family.

David Turturean's [separate preprint on #456](https://github.com/davidturturean/erdos-456/blob/main/manuscript/source/main.tex) studies a positive-density equality set and a Dickson-conditional uniqueness result. Its upper-bound-sieve arguments also involve averaging coefficient weights, but its principal inequalities and input family differ. The present proof does not rely on that preprint. This family has only \(o(X)\) members in \((X/2,X]\); it proves neither an almost-all statement nor the uniqueness-prime assertion, and no priority claim is made.

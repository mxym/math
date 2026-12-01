# An odd prime-square cover for doubly exponential translates

Research note, 1 December 2026. Author checked.

Put \(U_k(n)=n+2^{2^k}\) for \(k\ge0\). There is an explicit reduced residue class \(n\equiv a\bmod M\) such that **every** \(U_k(n)\) in that class has an odd prime-square divisor. The class contains a positive-density set of integers for which both \(n\) and \(n+1\) are squarefree, and a positive relative density of primes \(n\) for which \(n+1\) is squarefree. For these subfamilies, no fixed prime square divides all sufficiently late \(U_k(n)\). In particular the obstruction can be a genuine cover by different square divisors, not just a single square that is present forever.

An explicit prime shift of this type is
\[
 n_*=269364548828945677452099791988810839822609.
\]
Its short primality and squarefreeness certificate is in §4.

This is an opposite-direction family for the fixed sequence in [Erdős Problem 1209](https://www.erdosproblems.com/1209) ([Erdős, 1980, p. 111](https://combinatorica.hu/~p_erdos/1980-03.pdf#page=23)). It does **not** decide whether some other \(n\) gives infinitely many squarefree terms, or makes every term squarefree. The covering classes and their witness primes come from [Sierpiński's 1960 cover](https://www.e-periodica.ch/cntmng?pid=edm-001%3A1960%3A15%3A%3A132#page=2) for the different sequence \(m\,2^k+1\). Here a prime-square order lift applies that cover to an additive shift and a doubly exponential term. The squarefree-prime count uses the classical shifted-prime theorem, not a new result about that count.

## 1. Exact prime-square periods

Let \(F_j=2^{2^j}+1\). Suppose that \(q\) is an odd prime dividing \(F_{j-1}\) exactly once, with \(j\ge1\). Then \(\operatorname{ord}_{q}(2)=2^j\), because \(2^{2^{j-1}}\equiv-1\bmod q\). Also
\[
 v_q(2^{2^j}-1)=1
\]
by splitting the difference of squares, since its other factor is \(2^{2^{j-1}}-1\equiv-2\bmod q\). Thus \(\operatorname{ord}_{q^2}(2)=q\,2^j\): the \(2^j\)-th power of 2 is \(1+cq\bmod q^2\) for \(q\nmid c\), which has order \(q\) by the binomial theorem. In particular, for \(k,k'\ge j\),
\[
 2^{2^k}\equiv2^{2^{k'}}\pmod{q^2}
 \iff 2^k\equiv2^{k'}\pmod q
 \iff k\equiv k'\pmod{2^j}.                                \tag{1}
\]
The \(2^j\)-part of the exponent congruence is automatic because each exponent is divisible by \(2^j\). The values in (1) are always \(1\bmod q\), but never \(1\bmod q^2\), since their exponent \(2^k\) is not divisible by \(q\).

Use the first five Fermat primes \(3,5,17,257,65537\) and the two distinct prime factors \(641,6700417\) of \(F_5\). Their valuations in the corresponding Fermat number are all one. For \(k\ge1\), the classes
\[
 k\equiv1\bmod 2,\quad 2\bmod4,\quad 4\bmod8,\quad
 8\bmod16,\quad16\bmod32,\quad32\bmod64,\quad0\bmod64
\]
partition the positive integers. Their least positive members \(t\) are \(1,2,4,8,16,32,64\); for each class the least member is at least the corresponding \(j=1,2,3,4,5,6,6\). So there is no need to extend (1) to an index before its periodic range.

## 2. The residue class and genuine changing square obstruction

Impose \(n\equiv -2^{2^t}\bmod q^2\) for the seven entries of the following table, and also \(n\equiv1\bmod4\) and \(n\equiv -2\bmod 7^2\) (the latter covers the index \(k=0\)).

| Prime \(q\) | \(j\) | Index representative \(t\) | \(n\bmod q^2\) |
|--:|--:|--:|--:|
| 3 | 1 | 1 | 5 |
| 5 | 2 | 2 | 9 |
| 17 | 3 | 4 | 67 |
| 257 | 4 | 8 | 8223 |
| 65537 | 5 | 16 | 268439551 |
| 641 | 6 | 32 | 153198 |
| 6700417 | 6 | 64 | 43492735067432 |

Every positive index \(k\) is in a period class of the table, hence \(q^2\mid U_k(n)\) for the assigned \(q\), by (1). The additional congruence modulo 49 covers \(U_0(n)=n+2\). Congruences are pairwise coprime as moduli, so by CRT they define exactly one class. The product of the seven primes of the table is \(\prod_{j=0}^5 F_j=2^{64}-1\), giving
\[
 \begin{aligned}
 M&=196(2^{64}-1)^2
   =66695343916503938831590299379732425212100,\\
 a&=2583173162929922125738594469881138974209,
 \end{aligned}
\]
where \(0\le a<M\). All residues for \(n\) are units at their underlying prime, so \(\gcd(a,M)=1\). In the seven table moduli, \(n+1\equiv0\bmod q\) but \(n+1\not\equiv0\bmod q^2\), by the last part of §1. Also \(n+1\equiv2\bmod4\), and \(n+1\equiv-1\bmod49\). There is therefore no forced square divisor of either \(n\) or \(n+1\) among the primes dividing \(M\).

If \(n\) is odd and a prime square \(q^2\) divides \(U_k(n)\) for every sufficiently large \(k\), then \(q\) is odd and \(2^{2^k}\equiv-n\bmod q^2\) throughout that tail. As successive values are related by squaring and are units modulo \(q^2\), the only possible constant value is \(1\bmod q^2\). Thus \(q^2\mid n+1\), impossible when \(n+1\) is squarefree. This does not assert that the terms share no prime to the first power: the seven table primes all divide every sufficiently late term in this construction. With indexing from \(k=0\), the gcd of the first two terms is \(1\), since both are odd and differ by \(2\).

More generally, for odd \(n\), the gcd of the tail terms eventually equals the largest divisor \(d\) of \(n+1\) for which \(\operatorname{ord}_d(2)\) is a power of two, with the even factor of \(n+1\) excluded and \(\operatorname{ord}_1(2)=1\). Necessity follows by the same fixed-point argument at any common divisor, and sufficiency from \(2^{2^k}\equiv1\bmod d\) once \(2^k\) is divisible by this order. The largest such divisor exists: the order for the least common multiple of two admissible divisors is the least common multiple of their orders, also a power of two.

## 3. Positive densities inside the class

The number of \(n\le X\) in this particular class with \(n,n+1\) both squarefree is
\[
 \left(\frac1M\prod_{q\nmid M}(1-2/q^2)+o(1)\right)X.         \tag{2}
\]
Indeed the finitely many conditions at primes \(q\le Y\) outside the modulus cut the CRT density by \(\prod_{q\le Y,\ q\nmid M}(1-2/q^2)\). The error from all larger primes, even ignoring the modulus condition, is at most
\[
 2\sum_{Y<q\le\sqrt{X+1}}(X/q^2+1)\ll X/Y+\sqrt X.
\]
Take \(X\to\infty\) first and then \(Y\to\infty\). The product in (2) is positive.

For the prime subfamily, the number of \(n\le X\) prime in the class with \(n+1\) squarefree is
\[
 \left(\frac1{\varphi(M)}
        \prod_{q\nmid M}\left(1-\frac1{q(q-1)}\right)
        +o(1)\right)\operatorname{Li}(X).                   \tag{3}
\]
This is a specialization of the [Clary–Fabrykowski theorem, §4](https://dml.cz/bitstream/handle/10338.dmlcz/127940/CzechMathJ_54-2004-4_8.pdf#page=7), generalizing Mirsky. Here is also a direct verification of the specialization. For each \(q\nmid M\), exactly one of the \(q(q-1)\) reduced classes modulo \(q^2\) gives \(q^2\mid n+1\). The prime number theorem in fixed progressions gives the product of these factors for \(q\le Y\). For \(Y<q\le X^{1/4}\), the simultaneous conditions \(n\equiv a\bmod M\), \(n\equiv -1\bmod q^2\) specify a reduced class modulo \(Mq^2\). The Brun–Titchmarsh inequality bounds its prime count by \(O_M(X/(\varphi(M)q(q-1)\log X))\), once \(M\) is fixed and \(X\) large, since \(Mq^2\le MX^{1/2}\). The sum is \(O_M(X/(Y\log X))\). For \(X^{1/4}<q\le\sqrt{X+1}\), the integer count bound is \(O(X^{3/4}+\sqrt X)=o(X/\log X)\). Again let \(X\to\infty\) then \(Y\to\infty\). The constant in (3) is strictly positive. Neither (2) nor (3) purports to count all shifts with no squarefree terms, only these subfamilies in the exhibited class.

## 4. Explicit prime witness and reproducibility

The displayed \(n_*\) is \(a+4M\), and
\[
 n_*+1=2\cdot3\cdot5\cdot17\cdot257\cdot641\cdot8329
        \cdot65537\cdot6700417\cdot319699\cdot2741931364517 .
\]
All factors are distinct primes. The following certificate proves the primality of \(n_*\) and of all its indicated successor factors at least \(10^6\), together with any large primes needed to verify the certificate rows. The table was independently checked using only integer arithmetic. In a row \((m,b,D)\), the factored divisor \(D\) divides \(m-1\), \(D^2>m\), \(b^{m-1}\equiv1\bmod m\), and \(\gcd\bigl(b^{(m-1)/r}-1,m\bigr)=1\) for each prime \(r\mid D\). The table checks use modular exponentiation and Euclid's algorithm.

| \(m\) | \(b\) | \(D\), factored |
|--:|--:|--|
| \(n_*\) | 2 | \(170465845189837561153\cdot7596958017764456917\) |
| 170465845189837561153 | 2 | \(93930481\cdot929\) |
| 93930481 | 2 | \(18637\) |
| 7596958017764456917 | 2 | \(633079834813704743\) |
| 633079834813704743 | 2 | \(467562654958423\) |
| 467562654958423 | 2 | \(3705344927\) |
| 3705344927 | 2 | \(24359\cdot4003\) |
| 6700417 | 3 | \(17449\) |
| 2741931364517 | 2 | \(4305337\) |
| 4305337 | 2 | \(523\cdot7^3\) |

Primality of the smaller entries is checked by trial division up to their integer square roots. For the certificate implication, any prime \(p\mid m\) must have \(b\) of order modulo \(p\) dividing \(m-1\) but not \((m-1)/r\) for every \(r\mid D\); hence \(D\mid p-1\), so \(p>\sqrt m\). This is impossible for a composite \(m\). The table's CRT values can be regenerated by starting from \(2\bmod q^2\) and squaring \(t\) times, then negating. In addition to the symbolic period proof, direct modular checks of the assigned squares were made for each of the first 201 indices \(k=0,\ldots,200\).

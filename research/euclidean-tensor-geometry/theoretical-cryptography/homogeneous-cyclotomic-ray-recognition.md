# Recognizing homogeneous cyclotomic values along short rational relations

This note concerns ordinary positive integers. Its increment is **recognition when the order and both integer coordinates are unknown**. The cyclotomic and Aurifeuillian splitting identities are classical. The promise is restrictive: there is no claim about representing a general composite, about prime factors of the outputs, or about a general polynomial-time integer-factorization algorithm.

## Statement

Let \(N\ge2\), \(L=\lfloor\log_2 N\rfloor+1\), and write
\[
C_m(A,B)=B^{\varphi(m)}\Phi_m(A/B),\qquad m\ge2.
\]
Fix an integer \(c_0\ge1\), and let \(H=L^{c_0}\). In deterministic bit time polynomial in \(L\) (with \(c_0\) fixed), one can list exactly all representations
\[
N=C_m(a,b),\quad a>b\ge1,\quad \gcd(a,b)=1
\]
for which some integers \(u,v,h\) satisfy
\[
0\le u\le v\le H,\qquad 1\le v,\qquad \gcd(u,v)=1,\qquad
|h|\le H,\qquad ua-vb=h. \tag{1}
\]
The coefficients in (1) and \(m,a,b\) are not supplied to the procedure. More generally, the time is polynomial in \(L\) and the **numerical** height bound \(H\), not claimed polynomial in the bit length of an arbitrary \(H\).

For any representation on the list, let \(s\) be the positive squarefree representative of \(a/b\) up to rational square multiples. Suppose \(a>m^3\) and the classical Aurifeuillian criterion holds:
\[
s\mid m,\quad
\begin{cases}
s\equiv1\pmod4,\ m\text{ odd};\quad\text{or}\\
s\equiv3\pmod4,\ v_2(m)=1;\quad\text{or}\\
s\text{ even},\ v_2(m)=2 .
\end{cases} \tag{2}
\]
The same bit-polynomial computation then yields a **nontrivial integer split** of \(N\). This second conclusion finds factors, not necessarily primes and not necessarily a complete prime factorization. Neither phase needs a zero hypothesis. The height restriction (1) and the splitting condition (2) are separate; an identified representation need not split by this method.

## 1. Finite search range without a known order or coordinate

For \(\zeta\) of exact order \(m\ge2\),
\[
|a-b\zeta|^2=(a-b)^2+2ab(1-\mathrm{Re}\,\zeta).
\]
Of the pairs under consideration, \(a=2,b=1\) minimizes both terms on the right simultaneously. Multiplying over all primitive roots (complex roots pair with their conjugates, and \(m=2\) has a single positive real factor) therefore gives \(C_m(a,b)\ge\Phi_m(2)\).

Set \(d=\varphi(m)\). Möbius inversion gives
\[
\Phi_m(2)=2^d\prod_{k\mid m}(1-2^{-k})^{\mu(m/k)}
\ \ge\ 2^d\prod_{k\ge1}(1-2^{-k})
\ \ge\ 2^{d-2}.
\]
In the first inequality, factors with exponent \(-1\) can be dropped, and adding factors in \((0,1)\) only decreases the product. The last inequality follows from the first factor \(1/2\) and \(\prod_{k\ge2}(1-2^{-k})\ge1-\sum_{k\ge2}2^{-k}=1/2\). Consequently \(d\le L+1\). Prime-power multiplication shows \(\varphi(m)^2/m\ge1/2\): every odd prime-power contribution \(p^{j-2}(p-1)^2\) is at least \(1\), and the only contribution below \(1\) is \(1/2\) at the single prime power \(2^1\). Thus
\[
2\le m\le 2(L+1)^2. \tag{3}
\]

The same root product gives a short bit-length bound on the coordinates. For every primitive root, \(|a-b\zeta|\ge a-b\), and
\[
|a-b\zeta|\ge 2b\sin(\pi/m)\ge 4b/m .
\]
Indeed \(ab\ge b^2\), and the smallest positive angular distance from \(1\) is at least \(2\pi/m\); \(\sin x\ge 2x/\pi\) for \(0\le x\le\pi/2\). With \(K=\lceil N^{1/d}\rceil\) computed by integer root, we obtain
\[
1\le b\le mK/4,\qquad a-b\le K,\qquad a\le (m+1)K. \tag{4}
\]

## 2. Monotone exact recognition

Enumerate \(m\) in (3), skipping orders with \(d>L+1\), and the \(O(H^3)\) triples in (1). Extended gcd gives an integer point \((a_0,b_0)\) on the affine line. All integer points on it are
\[
(a,b)=(a_0+v t,\ b_0+u t),\quad t\in\mathbb Z.
\]
The coordinate and cone conditions from (4) and \(a>b\ge1\) cut out an explicit integer interval. It is enough to use the weaker common upper bound \((m+1)K\). On that interval \(a-b\) is nondecreasing and \(ab\) is strictly increasing, since \(v\ge1\) and \(b\ge1\). Hence every \(|a-b\zeta|\) above is strictly increasing, including for \(u=0\) and for \(u=v=1\). Exact integer comparisons and bisection give at most one equality per line. Check \(\gcd(a,b)=1\) on a hit and keep it. Deduplicate identical tuples arising on several lines.

All the polynomials through the bound (3) can be constructed by the exact divisor identity \(X^m-1=\prod_{k\mid m}\Phi_k(X)\). Their coefficient magnitudes are at most \(2^{\varphi(m)}\) by the unit-modulus root product. During monic exact divisions the degrees are polynomial in \(L\); polynomial bit size is also immediate either by dividing off each previously known divisor successively (every quotient remains a product of a subset of the roots of \(X^m-1\)) or by using the identity separately for each \(m\). The bisection intervals need \(O(L+\log H)\) bits. For each evaluation the integers in homogeneous Horner arithmetic have polynomial bit length, since \(d\le L+1\) and \(a,b\le (m+1)K\). Thus the number of searches, every comparison, and the result listing all have deterministic polynomial bit cost. Existence of a representation alone has not been used as a selection oracle.

## 3. The known splitting identity becomes available on a recognized representation

The square class \(s\) need not be computed for a general large integer. Under (2), it lies among the squarefree divisors of the small integer \(m\). Enumerate these divisors, and for each check whether \(ab/s\) is an integer square by exact division and square root. On success it is the square class because \(a/b=ab/b^2\). Split \(s=s_a s_b\) using \(s_a=\gcd(s,a)\), \(s_b=\gcd(s,b)\). Coprimality implies \(a=s_a A^2,\ b=s_b B^2\) for positive integers \(A,B\).

For \(s\) meeting (2), the [Granville–Pleasants criterion, in Allombert–Belabas, Proposition 1.1](https://www.math.u-bordeaux.fr/~kbelabas/research/aurifeuille.pdf) gives \(\eta\in\mathbb Q(\zeta_m)\) with \(\eta^2=(s_a/s_b)\zeta_m\). Consider the explicitly constructed primitive polynomial
\[
G(Z)=C_m(s_a Z^2,s_b).
\]
It is primitive because its leading and constant coefficients are \(s_a^d\) and \(s_b^d\), respectively, and are coprime. In \(\mathbb Q[Z]\), taking norms in
\[
(\eta Z-\zeta_m)(\eta Z+\zeta_m)=\zeta_m((s_a/s_b)Z^2-\zeta_m)
\]
gives a product decomposition of \(G\) into two positive-degree rational factors, up to the indicated constant. Gauss's lemma gives a product of primitive integer factors. Deterministic [rational polynomial factorization of Lenstra–Lenstra–Lovász](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1982f/art.pdf) applies to \(G\), of degree \(2d\) and coefficient bit length \(O(d\log(2m))\); this is not an appeal to polynomial-time *integer* factorization. Homogenize each nonconstant irreducible factor by its own degree and evaluate at \((A,B)\). These integer values multiply to \(C_m(a,b)=N\), up to a sign.

To ensure that no evaluated factor is a unit, every root \(\xi\) of \(G\) has modulus \(\sqrt{s_b/s_a}\) and imaginary part of absolute value at least \(\sqrt{s_b/s_a}\sin(\pi/m)\). If \(b\ge a/4\), then
\[
|A-B\xi|\ge B\,|\Im \xi|
\ge \frac{2}{m}\sqrt{b/s_a}>1
\]
by \(a>m^3\) and \(s_a\le m\). If \(b<a/4\), then
\[
|A-B\xi|\ge (\sqrt a-\sqrt b)/\sqrt{s_a}>\tfrac12\sqrt{a/s_a}>1.
\]
For an integer factor its leading coefficient has magnitude at least \(1\), so its homogenized value is the product of factors of modulus \(>1\) times that leading coefficient. There are at least two such polynomial factors, and their integer values are all proper in absolute value. This gives the asserted split and its bit bound. For \(a\le m^3\) the exact same evaluations can be checked individually, but no general nonunit assertion is needed.

## 4. Coverage and arithmetic checks

The ray promise strictly goes beyond bounded smaller coordinate or bounded absolute gap: for an ordinary positive integer example take \(m=5\), \(a=4805=5\cdot31^2\), \(b=2401=49^2\), \(a-2b=3\). The product is \(1032257125839181\), and the two homogenized polynomial values in absolute value are \(8733671\) and \(118192811\). Both can be checked directly using
\[
\Phi_5(5Z^2)=
(25Z^4-25Z^3+15Z^2-5Z+1)(25Z^4+25Z^3+15Z^2+5Z+1).
\]

The enlargement persists with unbounded order and height. Let \(m\) tend to infinity through positive odd multiples of \(5\), and define
\[
t+w\sqrt{10}=(2+\sqrt{10})(19+6\sqrt{10})^m.
\]
Norm gives \(t^2-10w^2=-6\); \(t\) is even by the recurrence. Put \(a=5w^2\), \(b=(t/2)^2\), so \(a-2b=3\). The recurrence preserves \(t\equiv2,w\equiv1\pmod3\), hence any common divisor of \(a,b\) would divide \(3\) but \(3\) divides neither. The class is \(s=5\), and the factor criterion holds. Both \(b\) and \(a-b=b+3\) grow exponentially in \(m\), whereas \(\log N=O(m^2)\) by the root product. Thus neither the smaller coordinate nor the gap is bounded by any fixed power of \(\log N\) along this family. Here the quadratic-unit identity only witnesses a family; forming the N-only recognition list does not require a unit, class number, or regulator.

Exact checks of the recognition proof used all \(2\le m\le18\), \(1\le b<a\le20\), \(\gcd(a,b)=1\), yielding \(2{,}159\) values and \(15{,}113\) reconstructions on the seven primitive slope pairs \(0\le u\le3\), \(1\le v\le4\), \(u\le v\), with the resulting \(h=ua-vb\). These test the exact interval bisection on known test rays, not exhaustiveness beyond the proof. The infinite-family construction was checked at \(m=5,15,25,35,45\); all five reconstructed on the indicated ray and exact integer polynomial factorization gave two nonunit factors whose evaluated product agreed with the test input (218, 1,273, 5,282, 8,856 and 11,375 bits respectively). This is pure mathematical data, not performance evidence for any unrestricted problem.

## Prior scope

[Brent, *On computing factors of cyclotomic polynomials*](https://maths-people.anu.edu.au/~brent/pd/rpb135i.pdf), especially §3.2, and [Allombert–Belabas, *Practical Aurifeuillian factorization*](https://jtnb.centre-mersenne.org/articles/10.5802/jtnb.641/), Proposition 1.1 and §4, supply classical splitting identities and address known cyclotomic order and argument, including rational arguments. No novelty is attributed to those identities or to the polynomial-factorization subroutine. The two-coordinate N-only recognition under (1), in combination with the restricted split above, is the point here. This differs from the repository's [quartic norm family](rough-quartic-norm-pairs.md), which uses a specific quartic box and a different recovery bound, and its [fixed-radix trace promise](factor-bare-n-cyclotomic-trace-promise/README.md), which constrains the digit polynomials of otherwise unknown primes. Familiar one-coordinate cases such as known denominator \(1\) do not constitute the two-unknown extension.

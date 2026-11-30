# The full-class-number divisibility premise in Schnorr–Lenstra §4

This is a mathematical audit of a sufficient condition used in the 1984
paper, not a modification of a factoring method or a lower bound on its
running time. The obstruction concerns the **entire class number** and
the prime-power cap. It does not concern ordinary smoothness of the
class number or of its odd part.

## 1. The source and the precise event

In [Schnorr and Lenstra, Math. Comp. 43 (1984), 289–311][SL], §2,
p. 291 defines the prime powers used in Stage 1. If the prime cutoff is
\(y\), the product of those prime powers has 2-adic valuation at most that
of
\[
 B_y=\prod_{\substack{p\le y\\p\text{ prime}}}
                 p^{\lfloor 2\log y/\log p\rfloor},
 \qquad
 v_2(B_y)=\lfloor 2\log_2 y\rfloor\quad(y\ge2).
\]
Indeed a prime power at the largest permitted prime cutoff \(p_t\le y\)
is at most \(p_t^2\), and the displayed right side even allows the factor
at \(p=2\) to be as large as that cap permits. All logarithms without
a subscript are natural.

The hypothesis in §4, display (4.3), takes a fixed \(n\), counts
multipliers \(s\le m\), and places a positive lower bound on the
frequency of the event \(h(-ns)\mid\prod_i p_i^{e_i}\) in the
whole-class-number reading of that display. Here \(h(D)\) is the
number of proper classes of positive primitive binary quadratic forms
of discriminant \(D\); we only count admissible discriminants. The
specified cutoff is \(y=(nm)^{1/(2r)}\) with
\(r\le\sqrt{\log n/\log\log n}\). Section 4 takes \(r\) at that
upper scale and a multiplier bound of order \(r^r\) for its time
conclusion. Counting over multiples of each fixed \(n\) is not
Corollary 4's count over discriminants in one ambient interval.
The bit-cost accounting in §4, p. 301 is not merely a count of group
compositions. The issue below arises before that accounting can be
applied uniformly: at the prescribed scale the counted set can be empty.

Page 291 also discusses a divisibility condition with an **additional
power of 2**. That is a different event from the whole class number
dividing the capped product alone. The statement below allows either
inclusion or omission of 2 in the capped product; it does not allow
an extra power outside the cap.

## 2. A uniform obstruction for a fixed input

Write \(\omega_{\rm odd}(n)\) for the number of distinct odd prime divisors.
For every negative discriminant \(D\) divisible by \(n\), genus theory gives
\[
 v_2(h(D))\ \ge\ \dim_{\mathbf F_2}\mathrm{Cl}(D)[2]\
 \ge\ \omega_{\rm odd}(|D|)-1\ \ge\ \omega_{\rm odd}(n)-1 .
 \tag{1}
\]
The middle inequality is exactly the lower bound from the three cases
of [SL, Appendix I, Theorem III, pp. 302–303][SL]. These are the
proper primitive form classes also for nonfundamental discriminants.
The first inequality follows from the order of the subgroup of elements
annihilated by 2. In particular, replacing a field discriminant by an
order discriminant cannot evade the displayed lower bound.

It follows that a necessary condition for even a single admissible
multiplier to meet the full-class-number event, at \(y=(nm)^{1/(2r)}\), is
\[
 \omega_{\rm odd}(n)-1\ \le\
 \left\lfloor\frac{\log(nm)}{r\log 2}\right\rfloor .
 \tag{2}
\]
In fact the left side already rules out **all** negative discriminants
divisible by \(n\) as soon as it exceeds \(v_2(B_y)\). The proof does not
use coprimality with \(s\), and applies unchanged when only coprime
multipliers or only fundamental discriminants are counted.

## 3. Many squarefree inputs, with no small prime factors

Put \(S(z)=\sqrt{\log z\,\log\log z}\). Fix \(C>0\) and
\(K>1/\log 2\). For all sufficiently large \(X\), there are at least
\[
 \exp\!\left(\log X-
     (K+o(1))\,S(X)\log\log X\right)
 \tag{3}
\]
odd squarefree \(n\le X\) for which (2) fails simultaneously for every
integer \(3\le m\le \exp(CS(n))\), when
\[
 r=\left\lfloor\sqrt{\log n/\log\log n}\right\rfloor .
\]
The same proof tolerates bounded multiplicative rounding of \(y\), which
changes the valuation bound by \(O(1)\). For every fixed \(A>0\), all prime
factors of the constructed \(n\) exceed \((\log n)^A\) once \(X\) is large
enough.

To prove this, put \(j=\lfloor K S(X)\rfloor\) and \(u=X^{1/j}/2\).
Use the products of any \(j\) distinct primes in \([u,2u]\).
They lie in \([X2^{-j},X]\), uniquely index their prime subsets, and
have exactly \(j\) odd prime factors for large \(X\). Uniformly for
these \(n\), \(\log n=\log X+O(j)\) and \(S(n)=(1+o(1))S(X)\).
Uniformly over the indicated \(m\),
\[
 \frac{\log(nm)}r
 \le \frac{\log n+CS(n)}r=(1+o(1))S(X).
\]
Hence (2) fails since \(j-1=(K+o(1))S(X)\). The range includes the
paper's multiplier scale, since
\(\log(r^r)=(1/2+o(1))S(n)\). The eligible-discriminant list is
not empty: when \(n\equiv3\pmod4\) take \(s=1\); otherwise \(s=3\)
gives an odd fundamental discriminant because \(3\nmid n\).
Both choices are coprime to \(n\). The lower bound (1) nonetheless
holds for both and for every other eligible \(s\).

There are \(P\sim u/\log u\) primes in \([u,2u]\) by the prime number
theorem and \(P/j\to\infty\). The number of products is
\(\binom Pj\ge(P/j)^j\). Now
\[
 \begin{aligned}
 j\log u&=\log X-j\log2,\\
 \log j+\log\log u&=\log\log X+o(1),\\
 j(\log P-\log j)&=
          \log X-j\log\log X+O(j).
 \end{aligned}
\]
This proves (3). Finally \(\log u\sim K^{-1}\sqrt{\log X/\log\log X}\),
which exceeds \(A\log\log X\) for all large \(X\). Thus the obstruction
is not removed merely by excluding inputs with factors of
polylogarithmic size. Equation (3) is a count, not a positive-density
claim.

In the literal full-number interpretation, the (4.3) numerator is zero
on this family while its proposed lower bound is positive. This
refutes that uniform hypothesis at the time-analysis parameters.
It does not refute a premise for integers with bounded
\(\omega_{\rm odd}(n)\), nor imply a runtime lower bound. An elementary
abelian 2-group can have large order and exponent 2: no obstruction to
an element-order event follows from (1). Ordinary \(y\)-smoothness
only restricts the prime support, not the valuation \(v_2\).

## 4. Fixed check and prior-art scope

For the fixed integer \(15015=3\cdot5\cdot7\cdot11\cdot13\), direct
enumeration of reduced primitive forms gives the following class
numbers. Here \(B_3=2^3\cdot3^2\). In the first three rows the class
number is ordinarily 3-smooth, yet does not divide \(B_3\).

| \(D\) | \(h(D)\) | \(v_2(h(D))\) |
| --- | ---: | ---: |
| \(-15015\) | \(96\) | \(5\) |
| \(-60060\) | \(96\) | \(5\) |
| \(-135135\) | \(288\) | \(5\) |
| \(-375375\) | \(480\) | \(5\) |
| \(-255255\) | \(256\) | \(8\) |

These counts can be checked by listing \(1\le a\le\sqrt{|D|/3}\),
\(-a\le b\le a\), with \(c=(b^2-D)/(4a)\) integral,
\(a\le c\), and \(\gcd(a,b,c)=1\). On \(|b|=a\) or \(a=c\)
retain only \(b\ge0\), as in the unique reduced representative
convention. The finite counts are only illustrations of the
class-number distinction.

[Lenstra and Pomerance, Math. Comp. 59 (1992), §11,
Theorem 11.1 and Lemma 11.2][LP] already prove failure of an ordinary
smoothness heuristic on a substantial set of \(n\). Their proof uses
inputs divisible by suitable \(p^2\) and forces a prime above the cutoff
in every \(\#\mathrm{Cl}(D)\). That result is stronger about the prime
support on its constructed inputs. The argument here is different:
it concerns the smaller, capped divisibility event, uses squarefree
inputs with no small primes, and only forces a large exponent of 2
in the **order of the group**. It does not replace or extend their
ordinary-smoothness result to these squarefree inputs. No novelty is
claimed for the genus formula, the smoothness distinction, or the
failure of the general heuristic; the scope here is the quantitative
squarefree obstruction for the literal capped premise in (4.3).

[SL]: https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1984c/artc.pdf
[LP]: https://math.dartmouth.edu/~carlp/PDF/paper85.pdf

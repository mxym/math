# The order interface in Stănică's secondary bit-cost bound

This note checks the scope and the cost of an imported theorem in
[Stănică, arXiv:2611.06580v1][S], Proposition 3.12 and Theorem 3.13.
It is not a new factoring algorithm and it does not alter the proof's
search, local certification, or output. All logarithms are natural.

## 1. The theorem and its scope

Stănică's Theorem 3.13 states a deterministic general-input bit bound
with logarithm
\[
 \tfrac15\log N-\bigl(\log(4/3)/50+o(1)\bigr)
                    \frac{\log N}{\log\log N}.
\]
This remains exponential in the binary input length. Proposition 3.12,
in contrast, assumes a product of two distinct primes and an already
supplied element with a lower bound on its order. Theorem 3.13 pays for
that element and for the separate factor-order certification; it also
uses the preliminary general-input reduction to reach the
distinct-semiprime case. [Harvey–Hittmeir's 2021 preprint][HH21],
§1 following Theorem 1.1, explicitly gives the \(N^{1/6+o(1)}\)
preliminary scale for inputs with at least three prime factors
counted with multiplicity. No claim that a semiprime promise is
given as part of the ordinary input is needed.

Stănică's GRH-dependent Theorem 2.19 is a density statement for a
trace-admissible prime subfamily. Theorem 3.13 invokes instead the
unconditional estimates in §3 and a deterministic order-or-divisor
theorem. The two results have different quantifiers; neither the
GRH density result nor the finite measurements in §4 supply the
general-input running-time assertion.

## 2. How much of the imported order-cost theorem is used?

Let \(a=\log(4/3)\) and \(E=(\log N)/(\log\log N)\). Write \(D\)
for the target order in the proof, before taking the indicated
public power. By Stănică's equations (17), (18), and (21),
\[
 \log D=\tfrac25\log N-\gamma E+o(E),\qquad
 \gamma=2s-\tfrac{2a}{25}>\tfrac{a}{25}.
 \tag{1}
\]
In particular \(D\) is eventually strictly below \(N^{2/5}\) but
strictly above \(N^{1/6}\), and \(\log D=\Theta(\log N)\).
The original \(D\ge N^{2/5}\) order result is therefore outside
its stated domain at the actual \(D\). Its guarantee at the edge
\(D=N^{2/5}\) also does not by itself certify the saving at scale
\(E\). This is a comparison of upper bounds, not a lower bound
on the earlier method.

The stated bound of [Harvey–Hittmeir (2026), Theorem 1.1][HH26]
has a \(\sqrt D\) factor times explicit logarithmic factors.
It is uniform for \(1\le D<N-1\), and on a composite input has
the correct disjunctive output: a divisor or a unit with order
strictly larger than \(D\). Its cost at (1) is strictly
lower on the \(E\) scale than the main cost in (16),
because \(\gamma/2>a/50\). This conclusion also follows for
any cost bound \(\sqrt D\,(\log N)^{O(1)}+N^{b+o(1)}\)
with fixed \(b<1/5\). In contrast, a bound merely stated as
\(D^{1/2+o(1)}\) does not certify it: an admissible loss
\(\exp(\sqrt{\log\log N}\,E)\), for instance, is \(D^{o(1)}\)
but overwhelms a fixed saving \(\exp(-cE)\).

There is a useful distinction here. [Oznovich–Volk,
arXiv:2506.07668v3][OV] headline their Theorem 1.1 as
\(D^{1/2+o(1)}\). However, their own proof ledger in §4.3
splits as
\[
 T_{\rm OV}(N,D)
  \le O\!\bigl(\sqrt D\,(\log N)^{O(1)}\bigr)
       +N^{1/12+o(1)}
 \tag{2}
\]
in the subrange \(N^{1/6}\le D\le N/2\).
Indeed the opening bound, Theorem 2.2 with numerical argument
\(2D\), has an explicit \(\sqrt D\,(\log N)^3\) cost.
In the repeated portion §4.3 gives \(O(\log D)\) iterations,
\(O(\sqrt D)\) polynomial-bit arithmetic checks per iteration,
one \(\widetilde O(\sqrt D)\) order call, and at most
\(\widetilde O(D^{1/4})\) for the smaller-input task.
These are all absorbed in the first term of (2). The single
terminal call has the cost \(N^{1/4-1/6+o(1)}\)
stated in their proof. Main-loop integers and the inputs to the bounded subcalls
have \(O(\log N)\) bits; their tilde bounds contribute fixed
powers of logarithms. Restricting the comparison to this
interior subrange ensures that \(2D\le N\) as required by
their Theorem 2.2.

Consequently the *scale-specific order cost* needed in
Stănică's Theorem 3.13 does not require removing the
\(N^{1/6}\) domain hypothesis: it is already certified by
the finer ledger of the prior proof at (1). For the output
inequality, even reading the Oznovich–Volk theorem statement
as “at least” rather than “greater than”, a unit promised order
at least \(D+1\) meets the strict inequality; the numerical
rounding and the increment do not affect (1) or (2).
This is a dependency clarification using the **written
proof bounds**; the coarser Oznovich–Volk abstract alone
would not suffice.

## 3. Why the order conditions still differ

The previous comparison concerns only the global order.
It does not remove the separate local condition in Stănică's
Proposition 3.12 proof. The distinction can be quantified
without any algorithm.

Let \(C_A\times C_B\) be a product of cyclic groups, where
\(C_k\) denotes a cyclic group of order \(k\), and let \(h,T\ge1\).
Put \(A'=A/\gcd(A,h)\), \(B'=B/\gcd(B,h)\).
Among elements in the image of taking the \(h\)th power with
at least one local order at most \(T\), the largest global
order is exactly
\[
 M_h(T)=
 \max\!\left\{
    \max_{\substack{d\mid A'\\d\le T}}\operatorname{lcm}(d,B'),
    \max_{\substack{d\mid B'\\d\le T}}\operatorname{lcm}(A',d)
 \right\}.
 \tag{3}
\]
In fact each powered cyclic coordinate has precisely the
orders dividing its image group size. The global order is
the least common multiple of the two coordinate orders;
for each fixed first order \(d\), replacing the second by
the full \(B'\) can only increase that least common multiple
under divisibility. The full \(B'\) is attainable independently,
and the other case is symmetric. This proves (3) and shows
that a mere global order \(>T\) can be insufficient even
when **both** local orders can individually attain \(>T\).

At the scales of [S], write \(h\) for the indicated power and
\(T\) for the local order threshold. Equations (18) and (21)
give \(h,T=N^{1/5+o(1)}\). For the arithmetic comparison
\(A=p-1,\ B=q-1\) with the two primes comparable,
\(A,B=N^{1/2+o(1)}\). For every such sufficiently large pair
there exists an abstract element with local orders \(1,B\)
before the power. Its original global order \(B\) exceeds
\(D=N^{2/5+o(1)}\); its powered global order
\(B'\ge B/h=N^{3/10+o(1)}\) exceeds \(T\);
yet its first local order is 1. Thus even these two global
requirements do **not** imply the needed local requirements.

For comparison, if an element is sampled uniformly in the
abstract group, then its powered coordinate orders are
independent. The order distribution in a cyclic group of
order \(K\) has mass \(\varphi(d)/K\) at \(d\mid K\).
Writing \(\tau(K)\) for the number of positive divisors
and using \(\varphi(d)\le d\), the chance of a powered
local order at most \(T\), in at least one coordinate, is
at most
\[
 T\bigl(\tau(A')/A'+\tau(B')/B'\bigr).
\]
The chance that the original global order is at most \(D\)
is at most \(D\,\tau(B)/B\), by its second coordinate
alone. Conditioning the first probability on original
global order \(>D\) therefore gives an upper bound
\(N^{-1/10+o(1)}\) in the comparable-prime scaling, using
\(\tau(k)=k^{o(1)}\). This calculation is for a **uniform
group element**, not the deterministic output of an
order-or-divisor theorem. It gives no licence to replace
the local proof premise with a typical-element statement.

As a finite check, take cyclic sizes \(30,42\), \(h=4\), and
\(T=7\). The image sizes are \(15,21\), and (3) gives 105:
it is attained at local orders \(5,21\); both small local
orders \(5,7\) can also coexist with global order \(35>7\).
Among the \(1260\) original pairs, exactly \(800\) have at
least one powered local order at most 7 and powered global
order greater than 7. One can check the number directly
using \((a,b)\mapsto(4a\bmod30,4b\bmod42)\), or by counting
pairs of cyclic orders with the mass above.

The conclusions here concern the input and bit-cost
interface and the local/global distinction only. They do
not independently verify every step of [S], give a new
running time, or remove local certification.

[S]: https://arxiv.org/html/2611.06580v1
[HH21]: https://arxiv.org/html/2105.11105v1
[HH26]: https://arxiv.org/html/2601.11131v2
[OV]: https://arxiv.org/html/2506.07668v3

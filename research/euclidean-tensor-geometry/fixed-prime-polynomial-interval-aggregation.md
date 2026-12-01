# Exact fixed-prime aggregation of polynomial values on a binary interval

2026-12-01. Research note with author proof and finite arithmetic checks.

## 1. The result and its scope

Fix a prime $p$. The inputs are dense integer polynomials $f,w$ given in binary, with $f\ne0$, binary integers $A\le B$, a positive precision $E$, and a positive exponent $r$ given in binary. Work over the integer interval $I=[A,B]\cap\mathbb Z$, and omit exactly the indices with $f(n)=0$. Write $I_0$ for the remaining indices, $v(n)=v_p(f(n))$, and $u(n)=f(n)/p^{v(n)}$. If $I_0\ne\varnothing$, put $L=\max_{n\in I_0}v(n)$. There is a deterministic computation, in bit time polynomial in the binary input length and the numeric requested precision $E$, of the following quantities:

- The exact zero count, the valuation histogram on $I_0$, and $L$ if defined.
- The normalized weighted reciprocal-power sum
  $
  S=\sum_{n\in I_0}p^{r(L-v(n))}\,w(n)u(n)^{-r}\pmod{p^E}
    =p^{rL}\sum_{n\in I_0}\frac{w(n)}{f(n)^r}\pmod{p^E}.
  $
- The exact integer $V=\sum_{n\in I_0} w(n)v(n)$ and the unit residue
  $
  U=\prod_{n\in I_0} u(n)^{w(n)}\pmod{p^E}.
  $
  Thus the corresponding rational product has the compact $p$-adic description $(V,U)$: $V$ is stored in binary and $U$ is a residue modulo $p^E$, with no expansion of $p^V$. The weights may be negative.

If $I_0$ is empty, report that $L$ is undefined; the sum is 0, $V=0$, and $U=1$. Degrees, coefficient heights, and $r$ may vary under their stated encodings. The number of interval positions is not part of the running time bound. For fixed $p,f,w$ and fixed choices $A=1$, $B=N$, $E=\lceil\log_p(N+1)\rceil$, and $r=N$, these are exact fixed-prime quantities computed from the binary integer $N$ alone. The prime is fixed ahead of time and need not divide $N$.

The theorem does not evaluate rational sums or products as expanded exact rationals, nor does it determine the valuation of the sum when the output precision is insufficient to distinguish it from zero. It is an arbitrary requested finite-precision result at the one stated prime. It gives no polylogarithmic dependence on a growing prime or an algorithm for unknown prime support.

## 2. An exact bounded-size valuation partition

Let $d=\deg f$, $M_0=\max(1,|A|,|B|)$, and $H=(\sum_{j=0}^{d}|[x^j]f|)M_0^d$, so $|f(n)|\le H$ for $n\in I$. Use any integer $B_0$ with $p^{B_0}>H$, of size polynomial in the input bit lengths. All nonzero values have valuation $<B_0$.

A cell consists of integers $n=a+p^h t$ with canonical $0\le a<p^h$, intersected with $I$. It corresponds to an exact consecutive integer interval for $t$ obtained by ordinary floor and ceiling operations. Start at $a=h=0$ and use the integer polynomial $f(a+p^h t)$. At each node take out the coefficientwise minimum $p$-valuation, recording it in a cumulative exponent $c$, so that the remaining polynomial $g(t)=p^{-c}f(a+p^h t)$ is primitive at $p$. If $c\ge B_0$, all integer values still in the cell must be exactly zero, by the height bound; count them and stop. Empty cells can always be omitted. If the reduction of $g$ is a nonzero constant, stop with a **unit leaf**: every value in that cell has valuation $c$, and
$
 g(t)=u+p\,Q(t),\qquad u=g(0),\quad Q\in\mathbb Z[t],\quad p\nmid u .
$
Otherwise split into $p$ child digits, using $t=b+py$ for $0\le b<p$, and repeat. The new representative is $a+p^h b$, with new step $p^{h+1}$. All divisions here are by known powers dividing every relevant coefficient, not divisions in a nonfield residue ring.

For the complexity, at a nonroot digit $b$ of $\bar g$, $g(b+py)\bmod p$ is already a nonzero constant. If $b$ is a root of multiplicity $m_b$ of $\bar g$, take
$
 s=\min_j \bigl(j+v_p(D^{[j]}g(b))\bigr),
$
where the Hasse derivative is just the integral Taylor coefficient. Then $1\le s\le m_b$, because the coefficient at $j=m_b$ in $g(b+y)$ is a unit. The reduction of the normalized child has degree at most $s$, as the coefficient of each $y^j$ in $g(b+py)$ has valuation at least $j$. Thus the sum of the reduced degrees of all nonconstant children is at most $\sum_b m_b\le\deg \bar g$. Inductively the total reduced degree of the nonconstant nodes at any depth is at most $d$, so there are at most $d$ such nodes. An edge to a nonterminal child is always a root edge and increases $c$ by at least 1. There are therefore $O(p(d+1)(B_0+1))$ nodes in all. This accounts for cases when a nonconstant polynomial vanishes *as a function* on a whole residue field: the argument is about reduced polynomial degree, not the number of arbitrary zero paths.

Because the cell representative has at most $h\log_2 p+1$ bits, the expanded coefficients of $f(a+p^h t)$ have bit lengths polynomial in the input and $B_0$ (each term is a binomial coefficient times powers of $a,p^h$ and a coefficient of $f$). Dividing by the extracted power of $p$ cannot increase the size. Thus the valuation partition is effective in the claimed bit complexity, even when some $f(n)$ are exactly zero or the reduced polynomial has highly multiple roots. The unit leaves and zero leaves are disjoint and cover $I$; integer lengths of their parameter intervals give the histogram and flag.

## 3. Exact polynomial sums on each leaf

For an integer polynomial $R(t)$ of degree $D$, write $t=t_0+j$ over $0\le j<C$, where $C$ is the length of the leaf's parameter interval. Newton's finite-difference formula and the binomial sum identity give
$
 \sum_{j=0}^{C-1} R(t_0+j)=
 \sum_{i=0}^{D} (\Delta^iR)(t_0)\binom{C}{i+1}.
$
All coefficients on the right are obtained from $D+1$ values of $R$ and exact integer binomial coefficients. This applies also if $t_0$ is negative, or if $C\le D$, in which case the higher binomial coefficients are zero. Their bit lengths are polynomial in $D$, relevant coefficient and endpoint lengths, and $\log(C+1)$. No divisibility operation is done after reducing modulo $p^E$.

## 4. Weighted reciprocal powers with binary exponent

Set $W(t)=w(a+p^h t)$ on a unit leaf. Its contribution to $S$ has the geometric normalization $p^{r(L-c)}$, which is zero modulo $p^E$ if $r(L-c)\ge E$. The reciprocal kernel itself obeys the identity
$
 (u+pQ(t))^{-r}\equiv
 u^{-r}\sum_{j=0}^{E-1}\binom{-r}{j} (p/u)^j Q(t)^j\pmod{p^E}
$
because the omitted integer binomial terms are divisible by $p^E$. Use §3 on $W(t)Q(t)^j$. Each $\binom{-r}{j}$ has bit length $O(E(\log(r+1)+\log(E+1)))$ and can be formed exactly, while $u^{-r}$ is ordinary modular exponentiation of a known unit. The degrees are bounded by $\deg w+(E-1)\deg f$. Summing the leaf results gives $S$ without evaluating any integer of size proportional to the numeric exponent $r$.

## 5. Weighted unit products by exact Newton identities

On the same leaf write $W_{\rm sum}=\sum_t W(t)$, so the contribution to $V$ is $c W_{\rm sum}$. Consider the formal generating series
$
 F(X)=\prod_t (1+XQ(t))^{W(t)}=\sum_{j\ge0} e_j X^j\in\mathbb Z[[X]] .
$
The product is finite though potentially very long. Integrality of coefficients follows from the usual binomial series even when $W(t)<0$. Formal logarithmic differentiation is an identity over $\mathbb Q[[X]]$ and gives the integer recursion
$
 j e_j=\sum_{i=1}^{j}(-1)^{i-1}e_{j-i}\,s_i,\qquad
 s_i=\sum_t W(t)Q(t)^i,\quad e_0=1.
$
Thus compute all required $s_i$ by §3, then use exact integer division by $j$, not modular inversion of $j$. The same identity works at each fixed prime, including $p=2$, since it never uses a $p$-adic logarithm branch. The unit product on the leaf is
$
 u^{W_{\rm sum}}\sum_{j=0}^{E-1}e_j(p/u)^j\pmod{p^E}.
$
Indeed the formal series can be substituted at $p/u$ in $\mathbb Z_p$ and omitted terms are multiples of $p^E$.

To justify exact-integer bit lengths in the recursion, set $Q_0=\max_t |Q(t)|$ and $W_0=\sum_t|W(t)|$. It is enough to use upper bounds obtained from the polynomial and endpoint bit lengths, and the interval length $C$, not to compute these two maxima/sums individually. The coefficients are majorized by those of $(1-Q_0 X)^{-W_0}$: for any integer $m$, $\left|\binom m j\right|\le \binom{|m|+j-1}{j}$ for $m\ne0$, and $m=0$ contributes just 1. Thus $|e_j|\le Q_0^j\binom{W_0+j-1}{j}$ when $W_0>0$, with the zero-weight case trivial. Its bit length is polynomial in $E$ and in the input lengths. Negative $W_{\rm sum}$ only invokes a modular inverse of the unit $u$. Combining the leaf products and valuation contributions finishes the theorem.

## 6. Sources and checks

The perturb-and-normalize tree is standard: [Kopp–Randall–Rojas–Zhu, Lemma 2.2 and tree bounds](https://arxiv.org/abs/1808.10531) give the direct root counting precursor, including the reduced-degree mass bound. [Dwivedi–Mittal–Saxena](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2019.15) give stronger algorithms for root counting in a regime with variable, binary $p$, which is neither needed nor claimed here. [Boyd](https://doi.org/10.1080/10586458.1994.10504298) develops $p$-adically convergent block formulas for ordinary harmonic sums; [Costa–Kedlaya–Roe, §3](https://arxiv.org/abs/2310.06971) compute $\Gamma_p$ through a different average-over-primes scheme. The combined result here is for interval aggregates of arbitrary dense univariate polynomial values, with signed value-dependent weights, actual integer zeros removed, and with exact-integer symmetric-function truncation for the product. It is not a new Hensel lemma, Newton identity, or improvement of the cited variable-prime bounds.

Direct term-by-term arithmetic was compared with the partition/finite-difference computation on 950 small inputs over $p=2,3,5,7$, including negative endpoints, deliberately inserted exact and multiple roots, and coefficients divisible by $p$. The zero count, histogram, maximum, normalized reciprocal sum, signed total valuation, and unit product all agreed. There were 114 cases with an actual zero, 740 with a negative coefficient in the weight polynomial, and 190 using a binary exponent greater than $2^{85}$. These checks supplement, but do not replace, the bit-length and algebraic proofs.

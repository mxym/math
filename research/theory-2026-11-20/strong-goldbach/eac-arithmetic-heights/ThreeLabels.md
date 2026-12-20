# An effective bound for three-vertex exceptional autonomous components

**Research draft.** The arithmetic input is Theorem A of OpenAI's December 11, 2026 preprint [*The abc conjecture*](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L116-L151). This is an application of a consequence of arithmetic tensor geometry. The proof below and the cited repository lemmas have not been formally verified here.

For an even integer $N$, use [Bożek's graph](https://arxiv.org/abs/1909.09900), with arrows reversed for convenience. An exceptional autonomous component (EAC) is a strongly connected, factor-closed collection of at least two distinct odd primes coprime to $N$. For each label $x$, the integer $N-x$ is composite and all its prime factors belong to the collection. An arrow runs from $x$ to each of these factors. Every label occurs in some row and is at most $N/3$.

**Theorem 1.** Write $T_0(u)=u$, $T_{j+1}(u)=2^{T_j(u)}$ and $H=T_6(1001\cdot10^{15})$. Assuming the cited Theorem A, every center admitting a three-vertex EAC satisfies

$$N\le 2H^2.$$

The number of such centers is therefore finite, with no prior restriction on the primes or the exponents. The bound is far beyond a feasible enumeration. It leaves open whether a single such component exists. It applies even when $N$ has Goldbach representations.

[The earlier argument](../EACThreeSubpower.md) proves finiteness for each fixed exponent list. A union over all lists requires an additional argument. Here the only earlier height bound used is the [pure-cycle bound](../EACPureCycleHeight.md) on the single multiset $\{2,3,5\}$. The first-power reduction is from [the exponent-gap note](../EACThreeExponentGaps.md). We include its short arithmetic argument to specify the hypotheses.

## 1. Normal form and the height input

Suppose $N>2H^2$. Write $\rho=1001/1000$ and $\operatorname{rad}(m)=\prod_{\ell\mid m,\ \ell\ {\rm prime}}\ell$. Theorem A at $\varepsilon=1/1000$ gives, for positive coprime $U+V=W$ with $W>H$,

$$W\le \operatorname{rad}(UVW)^\rho. \tag{1}$$

Call the largest label $r$. It divides exactly one of the two other rows, since it must occur and cannot divide the nonzero difference of the two smaller labels. Call the source of that row $q$ and the remaining label $p$. No label divides its own row. Thus

$$N=p+q^d=q+p^e r^f=r+p^bq^c,\qquad r>\max(p,q), \tag{2}$$

where $d\ge2$, $f\ge1$, $e+f\ge2$, $b+c\ge2$ and all exponents are nonnegative integers. Since $r>p$, we have $c<d$. Put

$$D=d-c,\qquad A=q^D-p^b=(r-p)/q^c\ge2.$$

Here $A$ is even. We have $pr\le p^e r^f=r+p^bq^c-q$ since either $e\ge1$ or $r^f\ge r^2$. In particular $(p-1)A<p^b$, so $b\ge2$. Also $r>2q^c$ and $r^f<N\le(3/2)q^d$, whence $cf<d$.

## 2. A repeated occurrence of the largest label

Assume $f\ge2$. Then $d>f$, since otherwise $r^f-q^d\ge r^d-q^d>p-q$, contradicting (2). In particular $d\ge3$ and $r<\sqrt N$.

First $b\ge3$. If $b=2$ and $e+f\ge3$, then $p^e r^f\ge pr^2>r+p^2q^c$ by $r>p$ and $r>2q^c$. This contradicts (2). Thus $e=0,f=2$. In this case $d$ is odd and $b,c$ cannot both be even. Indeed $r^2-q^d=p-q$ and $r^2-p^bq^c=r-q$ are nonzero differences of magnitude below $r$, impossible between $r^2$ and another positive square. Hence $c$ is odd when $b=2$. Now $D$ is even and $A=(q^{D/2}-p)(q^{D/2}+p)>2p$. Then $r(r-1)>p^2q^c$, whereas (2) gives $r(r-1)=p^2q^c-q$. This proves $b\ge3$.

Apply (1) to $p^b+A=q^D$. It is primitive and $q^D>\sqrt{q^d}\ge\sqrt{2N/3}>H$. Multiplying by $q^c$ and using $A<r/q^c$ gives

$$2N/3\le q^d\le q^c(pqA)^\rho\le(pqr)^\rho. \tag{3}$$

Consequently $pqr>2N^{41/42}$, since $\rho(41/42)<1$ and $N>2H^2$. We compare this with the following bounds.

* If $f\ge3$, then $d\ge4$ and $pqr<N^{1/3+1/4+1/3}$.
* If $f=2$ and $e\ge1$, then $pqr<\sqrt N\,q\sqrt p$. Unless $b=d=3$, the exponent is at most $1/2+1/3+1/8=23/24$ using $p<N^{1/b}$ and $q<N^{1/d}$. When $b=d=3$, we must have $c\ge1$. Otherwise $q>p$ and $r-p=q^3-p^3>q^2>\sqrt N$. Hence $p^3<N/q$ and $q\ge(2N/3)^{1/3}$, giving $pqr<2N^{1/2+1/3+1/9}$.
* If $f=2,e=0,c\ge1$, then $r\equiv p$ and $r^2\equiv p$ modulo $q$, so $p\equiv1\bmod q$. Thus $p>q$ and $q^d>p^bq^c>q^{b+c}$. In particular $d\ge5$. Since $p^3<N/q$, we obtain $pqr<N^{5/6}q^{2/3}\le N^{29/30}$.

All three bounds contradict (3). The remaining case is $f=2,e=c=0$. Both $b,d$ are odd by the same square-gap argument. They are distinct, since $b=d$ would give $r-p=q^d-p^d>q^{d-1}>\sqrt N$. Unless $\{b,d\}=\{3,5\}$, we have $pqr<N^{1/2+1/3+1/7}=N^{41/42}$. For $\{3,5\}$ all rows are pure powers in a cycle. The [integer auxiliary-polynomial bound](../EACPureCycleHeight.md) gives $\log N\le100\cdot30^3\cdot3$ with natural logarithm, impossible here.

## 3. A single occurrence of the largest label

Suppose $f=1$, so $e\ge1$. Set $P=p^e$, $B=P-1$. Eliminating $r$ gives

$$Bq^c A=p^bq^c-pB-q.$$

In particular $b>e$ as $A\ge2$. Write $b=me+s$ with $0\le s<e$, $S=p^s$, and $p^b=BJ+S$ where $J=S(1+P+\cdots+P^{m-1})$. Then

$$B\big(q^c(A-J)+p\big)=q^c S-q. \tag{4}$$

If $c\ge1$, we have $r\equiv p\bmod q$ and $Pr\equiv p\bmod q$, so $q\mid B$. For $q^c<p$, the right side of (4) belongs to $[0,B)$, since $S\le P/p$. It must vanish, forcing $q\mid p$ by the left side. For $q^c>p$, we have $q^c\ge p+2$ and $0<(pB+q)/q^c<B$. Since also $0<S<B$, the integer $A-J=(S-(pB+q)/q^c)/B$ vanishes. Hence $q^c S=pB+q$, forcing $s=0$ on reduction modulo $p$. Now $q^D=p^b+J=1+P+\cdots+P^m$. Since $q$ is odd and $q\mid P-1$, lifting the exponent gives $D=v_q(m+1)$, impossible because the sum exceeds $m+1$. Equality $q^c=p$ is excluded by primality.

We have proved $c=0$. Thus $q\equiv S\bmod B$, $q>P$ since $q$ cannot equal $S,B$ or $P$, and

$$Bq^d+(pB+q)=Pp^b,\qquad p^b<q^d<\frac P B p^b. \tag{5}$$

This implies $b\ge ed+1$. Indeed $b<ed$ would give $q^d<P^d$. Equality would give $q^d-P^d\ge2dP^{d-1}$ but $q^d-P^d<P^d/B$.

### 3.1. All higher powers

For $d\ge3$ the triple (5) is primitive since $p\nmid Bq$. Its right side is $P(N-r)>H$. The radical is at most

$$pBq(pB+q)\le2p^2Pq^2<8p^{2+e+2b/d}<p^{4+e+2b/d}.$$

Thus $b+e\le\rho(4+e+2b/d)$. With $e<b/3$ and $d\ge3$ this implies $b<13$.

### 3.2. The quadratic row

For $d=2$, completing the square replaces (5) by

$$(2Bq+1)^2+(4pB^2-1)=4BPp^b. \tag{6}$$

This too is primitive. The first term is prime to $2B$ and is $1$ modulo $p$ by (6). The right side exceeds $H$. The radical is at most

$$2pB(2Bq+1)(4pB^2-1)<24p^2P^4q<p^{6+4e+b/2}.$$

We used $q<2p^{b/2}$ and $48<3^4$. Since $4B>P$, (1) implies

$$b+2e<\rho(6+4e+b/2),\qquad 999b<4008e+12012. \tag{7}$$

If $b\ge1000$, then $e\ge200$ and $2e<b<4.1e$. We now exclude this entire range by an elementary congruence.

## 4. Lifting the quadratic equation one order further

Keep $m=\lfloor b/e\rfloor$, $s=b-me$, $S=p^s$ and assume the range just obtained. Thus $m\in\{2,3,4\}$, $P\ge3^{200}$, $p\le P^{1/200}$ and $1\le S\le P/3$. By (4), $q=S+Bk$ for a positive integer $k$. Expanding $P^{m+1}S=(1+B)^{m+1}S$ in (5) **modulo $B^2$** gives

$$k\equiv (m+1)S-S^2-p\pmod B. \tag{8}$$

Set $L=P^{m/2-1}\sqrt S$. From $PL<q<PL\sqrt{P/B}$ we get

$$L-S/B<k<(1+4/P)L. \tag{9}$$

Here $(P/B)^{3/2}<1+4/P$. For $m=3,4$ we even have $k>L$, because $L>S$.

**Case $m=2$ or $3$ with $S^2<P$.** We have $S^2\le P/3$ and $(m+1)S-S^2-p\le0$. The latter follows from $S=1$ or $S\ge3$ and $p\ge3$. Its value exceeds $-0.4P$. The least *positive* representative is therefore greater than $0.59P$, including when the residue is zero. But (9) gives $k<0.59P$ even at $m=3,S=P/3$.

**Case $m=2$ with $S^2\ge P$.** Replace $S^2$ modulo $B$ by $S^2/P$, an integer since $2s\ge e$. Then $3S-S^2/P-p$ lies strictly between $2S$ and $B$, since $p/S\le P^{1/200-1/2}$ and $S/P\le1/3$. This contradicts (9).

**Case $m=3$ with $S^2\ge P$.** Write $D_0=P/S$, an odd integer at least $3$. Again replace $S^2$ by $S^2/P$. We have $0<k<0.59P$. If $D_0=3$, the representative $4S-S^2/P-p$ is $11P/9-p$, giving $k=2P/9+1-p<P/\sqrt3$, contrary to (9). If $D_0\ge5$ the representative already lies in $(0,B)$, so

$$\sqrt{D_0}<k/S=4-1/D_0-p/S<(1+4/P)\sqrt{D_0}.$$

The left inequality fails for $D_0\ge17$. For $5\le D_0\le13$ the middle quantity exceeds $3.79$ while the right member is below $3.62$. For $D_0=15$ the corresponding bounds are $3.92$ and $3.88$.

**Case $m=4$.** Now $S<P^{1/10}$. Write $R=5S-S^2-p$. By (8) the number $j=(k-R)/B$ is integral. From $P\sqrt S<k<(P+4)\sqrt S$,

$$|j-\sqrt S|\le\frac{5\sqrt S+5S+S^2+p}{B}<\frac1{3\sqrt S}.$$

The last inequality follows from $P\ge3^{200}$ and $p\le P^{1/200}$. It implies $|j^2-S|<1$, hence $j=\sqrt S$. Thus $S=1$ or $S\ge9$ and $R\le1$. But

$$q=S+B^2\sqrt S+BR<P^2\sqrt S,$$

since $S+B<(2P-1)\sqrt S$. This contradicts $q^2>p^b$. All possibilities in the range $b\ge1000$ have been excluded.

## 5. A single effective bound for the remaining first-power signatures

We give the details to avoid an ineffective appeal to integral points. The argument adapts the expansion at $p=1$ from [the logarithmic-separation note](../EACLogarithmicSeparation.md). We have $b<1000$, $e,d<b$ and $b>ed$. Put $x=p-1$, $U=(1+T)^e-1$, $V=(1+T)^{e+b}$. Starting at $Y_0=1$ iterate in $\mathbb Z[T]$

$$Y_{i+1}=V-U(Y_i^d+1+T).$$

Let $Y$ be the truncation of $Y_{1000}$ to degrees below $1000$. Equation (5) makes $q$ a fixed point at $T=x$, and $x\mid U(x)$. Each iteration gains a power of $x$ by the difference-of-powers identity. Thus $q\equiv Y(x)\bmod x^{1000}$.

Let $\|\,\|_1$ denote the sum of absolute coefficients. Put $C=2^{4096^{1002}}$. Both $Y$ and $F=Y+U(Y^d+1+T)-V$ have norm at most $C$. Indeed $\|U\|_1,\|V\|_1\le2^{2000}$, and the bound $2^{4096^{i+1}}$ on the norm at iteration $i$ follows by induction from $2^{2003}\max(1,\|Y_i\|_1)^{1000}$ for the next norm. Truncation cannot increase it, and the same bound with $i=1001$ covers the final residual including the extra $Y$ term.

If $x>2C$, then $q<2p^{b/2}\le2x^{999}$ and $|Y(x)|\le C x^{999}$. Hence $q=Y(x)$ and $F(x)=0$. An integer polynomial of norm $\le C$ with an integer root $x>C$ must vanish identically, by dominance of its leading term. Write $R(X)=Y(X-1)$. We would have

$$(X^e-1)(R^d+X)+R=X^{e+b}.$$

Comparison of degrees gives $d\deg R=b$, and the leading coefficient $a$ satisfies $a^d=1$. Now

$$(X^e-1)(R^d-X^b)=X^b-(X^e-1)X-R.$$

The right side has degree $b$ and leading coefficient $1$ because $b>ed$. So $R^d-X^b$ is nonzero and monic. But its leading term after cancellation comes from choosing the second highest nonzero term of $R$ once and the highest term $d-1$ times. The coefficient is divisible by $d\ge2$, a contradiction. A monomial $R$ would instead give zero.

Thus $p\le2C+1$, implying $N=p+q^d<3p^b\le3(2C+1)^{999}<H$. This final contradiction proves Theorem 1.

## Reproduction and scope

[Exact checks](check.py) cover the small numerical inequalities, the residue calculation and sample polynomial lifts. The proof of the quantified statements is above. No enumeration up to $2H^2$ is claimed. With only a qualitative rational $abc$ inequality the same argument gives finiteness, with the effective threshold replaced by a sufficiently large constant.

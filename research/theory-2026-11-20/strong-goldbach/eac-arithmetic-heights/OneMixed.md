# Finiteness with at most one mixed row, allowing arbitrary component size

**Research draft.** Use [the definitions and Theorem 1](ThreeLabels.md) for exceptional autonomous components (EACs) of Bożek's graph. A row $N-x$ is pure when it is a power of one prime, and mixed when it has at least two distinct prime divisors.

**Theorem 2.** Assuming Theorems A and B of OpenAI's [*The abc conjecture*](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L116-L207) and the repository results specified below, only finitely many even centers $N$ admit an EAC with at most one mixed row. There is no bound assumed on the number of vertices, the primes, the multiplicities or the prime divisors of $N$.

The conclusion is qualitative. In particular, along every sequence of EACs with $N\to\infty$, the components eventually have at least four vertices and at least two mixed rows. The question of arbitrary components with multiple mixed rows remains open here.

**Corollary for any number of mixed rows.** With $H$ as in Theorem 1, let an EAC at $N>2H^2$ have $k$ vertices and $m$ mixed rows. Then $k\le 2m+3$. Equality forces the three pure rows whose source labels are at most $\sqrt N$ to have exponents $2,3,5$ in some order. This bound uses Theorem A alone, by the count in Section 2.

## 1. Two consequences of the height bounds

On a sequence with $N\to\infty$, write $w(u)=\lim \log |u|/\log N$ for nonzero quantities whenever the limit exists. Upper bounds use limsup throughout. All the quantities below have at most polynomial growth. For a difference of distinct positive integers we may use the larger of their two weights as an upper bound.

We repeatedly use this form of rational $abc$. If $A,C$ are distinct positive integers, $D=|C-A|$, $g=\gcd(A,C)$, the primitive triple has radical at most $\operatorname{rad}(AC)D/g$. Consequently, for every fixed $\varepsilon>0$,

$$\max(A,C)\le K_\varepsilon\big(\operatorname{rad}(AC)D\big)^{1+\varepsilon}.$$

Indeed the bound after multiplying back by $g$ has an additional factor $g^{-\varepsilon}\le1$. Thus, after taking logarithms, limits and then $\varepsilon\downarrow0$,

$$\max(w(A),w(C))\le\limsup \frac{\log\operatorname{rad}(AC)}{\log N}
                   +\limsup\frac{\log D}{\log N}. \tag{1}$$

In particular any common prime factors of the two terms need only be counted once.

We use Theorem B just once, in Section 5. For a squarefree homogeneous binary form $F$ of degree $5$ over $\mathbb Q$ with integral coefficients and a positive integer $x$ such that $F(x,1)\ne0$, it gives

$$(3-\eta)\log x\le\log\operatorname{rad}(|F(x,1)|)+C_\eta(1+h(F)). \tag{2}$$

The projective logarithmic height $h(F)$ is bounded above by the logarithm of the largest absolute coefficient. The truncated prime count is at most the displayed radical term, even if the form has content. Crucially $C_\eta$ is independent of the coefficients.

## 2. Reducing to a short chain

The two-vertex case is [Bożek, Theorem 3.7](https://arxiv.org/pdf/1909.09900), and Theorem 1 handles three. Consider an unbounded sequence with at least four vertices.

In a pure row $N-u=x^a$ one has $a\ge2$, $x\le\sqrt N$. Distinct pure rows have distinct bases because two different powers of the same odd prime cannot both lie in $[2N/3,N]$. If two such shifts $u,v$ are at most $\sqrt N$, their exponents are coprime. A common divisor $g\ge2$ would separate the two distinct $g$-th powers by at least $2(2N/3)^{1-1/g}>\sqrt N$.

For $N>2H^2$, any three pure rows with shifts at most $\sqrt N$ must have exponents $2,3,5$ in some order. Indeed write them in increasing order $a<b<c$. Unless the exponents are as stated, either $b\ge4,c\ge5$ or $a=2,b=3,c\ge7$. Compare the powers of exponents $b,c$. They are coprime, and the radical including their difference is at most $N^{1/b+1/c+1/2}\le N^{41/42}$. Their maximum is at least $2N/3>H$, contradicting Theorem A with $\varepsilon=1/1000$. Four such rows are therefore impossible.

There are $k-m$ distinct pure bases, all at most $\sqrt N$. At most $m$ vertices can exceed $\sqrt N$, so at least $k-2m$ rows are pure with small shifts. This proves the corollary, uniformly in $k,m$, and disposes of the all-pure case for $k\ge4$.

With exactly one mixed row, use the [chain reduction in the fixed-signature note](../EACOneMixedProjector.md). The pure arrows have indegree and outdegree at most one, and a directed cycle among them would be a proper factor-closed subset. Thus the $k-1$ pure arrows form a spanning path, listed below in reverse order. The mixed source cannot be its own factor and must reach the unused pure target $x_k$. We obtain

$$N=x_i^{a_i}+x_{i+1}\quad(1\le i<k),\qquad
  N=x_1+M x_k^{a_k},\qquad M=\prod_{j=2}^{k-1}x_j^{b_j}>1. \tag{3}$$

Here $a_i\ge2$ for $i<k$, $a_k\ge1$, and $b_j\ge0$. Each $x_i$ with $i<k$ is at most $\sqrt N$. The first $k-2$ pure rows have shifts at most $\sqrt N$, so $k\le5$ eventually. Pass to a subsequence with $k=4$ or $5$ fixed, with $J=\{j:b_j>0\}$ fixed and with all limits $u_i=w(x_i)$ and $\sigma=w(M)$ existing.

For $i<k$, $u_i=0$ or $u_i=1/a_i$ with the integer $a_i$ eventually fixed. Among the first $k-2$ the fixed exponents are pairwise coprime. If all $u_i$ are positive then all exponents in (3) are bounded. A fixed subsequence contradicts the [one-mixed-row theorem for fixed exponent lists](../EACOneMixedProjector.md), including its last noncoprime case. We therefore have at least one zero weight.

Two useful rules from (1) and (3) are

$$1\le u_i+u_j+\max(u_{i+1},u_{j+1})\qquad (1\le i<j<k), \tag{4}$$

$$x_j\mid x_1-x_{j+1}\quad(j\in J),\qquad
 \sigma+u_k\le1,\qquad \sigma\ge\sum_{j\in J}u_j. \tag{5}$$

The first compares the two pure powers. For the divisibility compare the mixed product with $x_j^{a_j}$.

## 3. The penultimate label has weight zero

Suppose $u_{k-1}=0$. Set $\mu=\min_{1\le i\le k-2}u_i$. We have $\mu\le1/3$ for $k=4$ and $\mu\le1/5$ for $k=5$ by coprimality. In the latter case three positive reciprocal weights would require at least one exponent divisible by neither $2$ nor $3$. Using an index attaining $\mu$ and $j=k-1$ in (4) gives $u_k\ge1-\mu>1/2$. Thus $a_k=1$ and $\sigma\le\mu$.

Choose $i=2$ for $k=4$ and an index attaining $\mu$ for $k=5$. In both cases $M$ has no prime factors outside $\{x_i,x_{k-1}\}$. For $k=4$ this follows from (3). For $k=5$ an earlier factor must have weight at most $\mu$, and the minimum is unique. Indeed two zero weights among the first $k-2$ violate (4), and positive weights there are distinct.

Eliminating $x_k$ now gives

$$(M-1)x_i^{a_i}+\big((M-1)x_{i+1}+x_1\big)=M x_{k-1}^{a_{k-1}}.$$

The right side has weight $1+\sigma$. The radical of the product of the outside terms is at most $(M-1)x_i x_{k-1}$. By (1),

$$1\le u_i+\max(\sigma+u_{i+1},u_1). \tag{6}$$

For $k=4$ this is at most $u_2+\max(\mu,u_1)=u_1+u_2\le5/6$. For $k=5$ it is at most $2\mu+1/2\le9/10$. Both are impossible.

## 4. A zero weight earlier in the chain

Assume $u_{k-1}>0$ and some $u_i=0$ with $i\le k-2$. Comparison to every other index among the first $k-2$ in (4) forces each other weight to be $1/2$. Coprimality permits only one, so $k=4$.

If $u_1=0$, then $u_2=1/2$ and $a_2=2$. The prime $x_2$ cannot divide $M$, since it would divide the nonzero even difference $x_1-x_3$ whose magnitude is at most $\sqrt N<2x_2$. Thus $M=x_3^{b_3}$. We cannot have $a_3=2$. Otherwise $x_4\le N/x_3\le\sqrt{3N/2}$, whereas $|x_4-x_3|=|x_2^2-x_3^2|\ge2(x_2+x_3)$ exceeds that bound. Hence $0<u_3\le1/3$. Comparing rows $1,3$ gives $u_4\ge1-u_3>1/2$. Thus $a_4=b_3=1$ by (3). Subtracting the last pure row and the mixed row yields

$$(x_3-1)x_4=x_3^{a_3}-x_1.$$

Now $x_3-1$ divides $x_1-1$, impossible because $u_3>u_1$. The other possibility, $u_2=0$, is treated next.

## 5. A prime of weight zero between two squares

With $u_2=0$, (4) for rows $1,2$ forces $a_1=a_3=2$. Write $x=x_1$, $p=x_2$, $y=x_3$, $z=x_4$ and $a=a_2$. Then $x,y\ge\sqrt{2N/3}$, and

$$|z-p|=|x^2-y^2|\ge2(x+y)>3\sqrt N.$$

Hence $z>p$, $x>y$, $a_4=1$ and $y\nmid M$ since $yz>N$. Thus $M=P=p^{b_2}$ with $b_2\ge1$, and

$$N=x^2+p=p^a+y=y^2+z=x+Pz. \tag{7}$$

First $\sigma=w(P)=0$. Indeed $0<x-y=(z-p)/(x+y)<\sqrt N/P$. Completing the square gives

$$(2x-1)^2+4(x-y+p)-1=4p^a.$$

Apply (1) to the square and $4p^a$. Their product has radical at most $2p(2x-1)$. Hence $1\le1/2+\max(1/2-\sigma,0)$, proving the assertion.

Here a direct comparison of the two squares in (7) would give no saving. Eliminate $z$ instead. With $V(T)=T^2+p$ define

$$f(T)=P V(T)^2-(P-1)V(T)-T,\qquad F(T,U)=U^5 f(T/U).$$

By (7), $Py^2=(P-1)N+x$, so

$$F(x,1)=P(N-y)(N+y)=P p^a(N+y). \tag{8}$$

The quartic $f$ is positive on the real line. Indeed $V(t)>|t|$ and $P V(t)(V(t)-1)>0$. If a nonreal root were repeated, its conjugate would also be repeated and $f$ would be a constant times the square of a real monic quadratic. Its zero cubic coefficient would then force its linear coefficient to vanish, but that coefficient is $-1$. Thus $f$ is squarefree, and the additional root $U=0$ of the degree-five form is simple because $f$ has degree four.

All coefficients of $F$ have size $O(Pp^2)$, so $h(F)=o(\log N)$. Equation (8) gives $\operatorname{rad}(|F(x,1)|)\le p(N+y)$ and $w(x)=1/2$. The moving-form estimate (2) with $\eta=1/2$ now gives

$$\left(\frac54+o(1)\right)\log N\le(1+o(1))\log N,$$

a contradiction. The root at infinity increases the degree by one without contributing to the radical at $(x,1)$.

## 6. Only the last label has weight zero

Suppose $u_k=0$ and all $u_i>0$ for $i<k$. Now $x_k<\sqrt N$ eventually, so all $k-1$ pure rows have small shifts. Section 2 gives $k=4$, and $a_1,a_2,a_3$ are pairwise coprime. In particular the first three weights are distinct.

For any $j\in J$, apply (1) to $Mx_4^{a_4}$ and $x_j^{a_j}$. The difference has magnitude $|x_{j+1}-x_1|$ and the radical of the product is at most $x_4\prod_{\ell\in J}x_\ell$. Thus

$$1\le\sum_{\ell\in J}u_\ell+\max(u_1,u_{j+1}).$$

If $J$ is a singleton this is at most $1/2+1/3$. Otherwise $J=\{2,3\}$. The divisibilities $x_3\mid x_1-x_4$ and $x_2\mid x_1-x_3$ give $u_3<u_1$ and then $u_2<u_1$. Thus $u_2,u_3\le1/3$ and they are distinct. But (4) for $2,3$ requires $1\le u_2+2u_3<1$. This exhausts the zero-weight cases and proves Theorem 2.

## What is used

The proof requires the full range of $\varepsilon>0$ in rational $abc$ when taking limits in (1), and the uniformity in the coefficients of the moving binary form in (2). The only use of a fixed-signature result for one mixed row is in Section 2. The individual height constants in that result do not need to be uniform. The proof does not give a numerical cutoff for Theorem 2. [The accompanying checks](check.py) test identities and finite parts of the argument. They do not verify the two external height theorems or the infinite-limit argument.

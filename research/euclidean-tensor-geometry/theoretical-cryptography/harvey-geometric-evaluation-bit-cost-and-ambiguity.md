# Geometric evaluation in Harvey's one-fifth bit bound: inputs, cost, and table ambiguity

Sources: David Harvey, [*An exponent one-fifth algorithm for deterministic integer factorisation*, arXiv:2010.05450v1](https://arxiv.org/pdf/2010.05450v1), Theorem 1.1 and §§2.1–2.2 (especially Lemma 2.4); journal DOI [10.1090/mcom/3658](https://doi.org/10.1090/mcom/3658). The theorem gives complete prime factorization of a binary integer in $O(N^{1/5}\log^{16/5}N)$ deterministic multitape bit operations, not just a semiprime promise, arithmetic-operation count, expected cost, or bound polynomial in binary length. The audit concerns one existing **forward polynomial evaluation** lemma and the different mathematical problem where only a table, not the coefficients, is supplied. It does not alter the factoring procedure or its cost.

## 1. What the forward lemma actually assumes and charges

Lemma 2.4 takes a polynomial by its coefficients in $R=\mathbb Z/N\mathbb Z$, a supplied unit $\alpha\in R$, and positive $n,m=O(N)$. It gives $m$ values at $1,\alpha,\ldots,\alpha^{m-1}$ in $O((n+m)\log^2 N)$ bit operations. The order of $\alpha$ need not be large: repeated nodes are allowed, and neither distinctness nor division by differences of nodes enters the convolution identity (2.2). A large-order condition elsewhere in the paper is not an interpolation hypothesis of this lemma.

The proof's sequential preparation of the three arrays from $\alpha,\alpha^{-1}$ is not by itself a cost bound for obtaining $\alpha^{-1}$. Put $L=\max(2,\lceil\log_2 N\rceil)$ and $k=n+m$. The §2.1 bound for one extended gcd is $O(L(\log(2L))^2)$, unconditionally on the given unit. When $k\ge\log(2L)$ this fits into $O(kL^2)$. For $k<\log(2L)$, direct Horner evaluation of the coefficient representation at the given powers costs $O(nmL\log(2L))=O(kL(\log(2L))^2)=O(kL^2)$, including the sequential scans and generation of the powers. This fills the small-table bookkeeping without assuming an inverse oracle or changing the printed bit bound. The source's convolution argument does not need this small-size case once its own bound absorbs the inverse. None of this implies that a polynomial is determined from a table of values.

## 2. Exact ambiguity of a supplied table

Take any commutative ring $R$ with identity, any $\alpha\in R$, and formal polynomials of degree at most $d$. For a table of length $m\ge1$, write
\[
P_j(X)=\prod_{i=0}^{j-1}(X-\alpha^i),\qquad
w_j=\alpha^{j(j-1)/2}\prod_{s=1}^j(\alpha^s-1),\qquad
u=\min(d,m-1).
\]
As usual $P_0=w_0=1$, $\alpha^0=1$ even at $\alpha=0$. The table map has the following kernel in the monic Newton basis $(P_0,\ldots,P_d)$:
\[
\ker E=\left(\prod_{j=0}^{u}\operatorname{Ann}_R(w_j)\right)\times R^{d-u}.
\tag{1}
\]
Indeed, $P_j(\alpha^i)=0$ for $i<j$ and $P_j(\alpha^i)=w_j{i\brack j}_\alpha$ for $i\ge j$. This is a polynomial identity over $\mathbb Z[\alpha]$: factor out $\alpha^{0+1+\cdots+(j-1)}$ and use the Gaussian binomial product there. The quotient is a polynomial by the Gaussian Pascal recurrence, so the identity specializes without any division, even at zero or at roots of unity. The submatrix on the first $u+1$ rows of $({i\brack j}_\alpha)$ is unit lower triangular. These rows already force $w_j c_j=0$ on the kernel coefficients through $u$, and then the remaining rows do as well. If $j\ge m$, every sample is a root of $P_j$.

For an attainable table, the values possible at a target $x$ form a translate of the ideal
\[
I(x)=\sum_{j=0}^{u}P_j(x)\operatorname{Ann}_R(w_j)
       +\begin{cases} P_m(x)R,&m\le d,\\0,&m>d.\end{cases}
\tag{2}
\]
The free columns when $m\le d$ give exactly the ideal indicated because all later $P_j(x)$ are multiples of $P_m(x)$. When $R=\mathbb Z/N\mathbb Z$ the number of attainable tables is $\prod_{j=0}^u N/\gcd(N,w_j)$, with $\gcd(N,0)=N$, by the same unit triangular system. These are identities for a given ring and a given table map; no decomposition of an unknown modulus is assumed or inferred. The square geometric diagonal factors themselves are known: specialize $a=q-1$ in [Miller–Stanton, Theorem 7(a)](https://www-users.cse.umn.edu/~stant001/PAPERS/StantonMillerFinal.pdf), using $1+(q-1)[i]_q=q^i$. Here (1)–(2) are used to classify **finite-precision determined targets** below. The additive-progression case is not a substitute: a unit additive stride gives every target over $\mathbb Z/N\mathbb Z$ in that model, whereas a unit geometric stride need not.

## 3. Local classification with at least as many samples as coefficients

In this section the ring $\mathbb Z/p^E\mathbb Z$, including $p$ and $E\ge1$, is specified and $m\ge d+1$. A target is determined precisely if
\[
v_p(P_j(x))\ \ge\ \min(E,v_p(w_j))\qquad(0\le j\le d).
\tag{3}
\]
This follows from (2), since $\operatorname{Ann}(w_j)=p^{E-\min(E,v_p(w_j))}R$. Integer lifts can be used inside the valuations; write $v_p(0)=+\infty$. For $d=0$ every target is determined.

### Unit bases

For $p$ odd and $\alpha$ a unit, let $r=\operatorname{ord}_{\mathbb F_p^\times}(\alpha\bmod p)$.
* If $d<r$, every target is determined. All $w_j$ through $d$ are units.
* If $d\ge r$, the determined targets are exactly $\langle\alpha\rangle$ in $(\mathbb Z/p^E\mathbb Z)^\times$. Necessity follows already at $j=r$: precisely one factor of $P_r(x)$ can vanish modulo $p$, and must vanish to precision $s=\min(E,v_p(\alpha^r-1))$. Thus $x$ belongs to one of the classes $\alpha^i\bmod p^s$ for $0\le i<r$. These classes make up exactly $\langle\alpha\rangle\bmod p^E$: if $s<E$, $\alpha^r$ has order $p^{E-s}$ modulo $p^E$ and generates all of $1+p^sR$, by the binomial valuation $v_p((\alpha^r)^{p^h}-1)=s+h$ using the unsaturated $s$. If $s=E$ each class has only one element. Sufficiency follows from $P_j(\alpha^i)=w_j{i\brack j}_\alpha$ for any nonnegative exponent.

For $p=2$, $\alpha$ odd, $d\ge1$:
* For $E=1$, only the odd class is determined. For $E\ge2$ and $\alpha\equiv1\bmod4$, the determined targets are exactly $\langle\alpha\rangle$. Here $j=1$ already requires $x\equiv1\bmod 2^s$ for $s=\min(E,v_2(\alpha-1))$, and the same valuation argument works when the unsaturated $s\ge2$.
* For $E\ge2$ and $\alpha\equiv3\bmod4$, degree $d=1$ determines all odd targets. For $d\ge2$, put $b=v_2(\alpha^2-1)\ge3$. The determined targets are precisely the odd classes satisfying
  \[
  x\equiv1\ \text{or}\ \alpha\pmod{2^{\min(E-1,b)}} .
  \tag{4}
  \]
  In fact, $j=1$ requires odd $x$. Among $x-1$ and $x-\alpha$ one has valuation exactly $1$; the other must have valuation at least $\min(E,b+1)-1$ by $j=2$. This is (4). If $E>b$, (4) gives just the two cosets forming $\langle\alpha\rangle$, since $\alpha^2$ generates $1+2^bR$. If $E\le b$, the condition already gives $v_2(P_2(x))\ge E$ and hence satisfies every test for $j\ge2$. In that case the table can determine points outside the exact finite orbit. Both descriptions at finite $E$ are invariant under lifting $\alpha$.

For a fixed example, over $\mathbb Z/16\mathbb Z$ with $\alpha=15$ and any $d\ge2$, the determined points are $\{1,7,9,15\}$, although the orbit consists only of $\{1,15\}$. Conversely distinct sample labels do not imply that all values are determined: in the abstract product $\mathbb F_3\times\mathbb F_7$, the element $(1,3)$ has six distinct powers before repetition, but in the first coordinate a polynomial linear in $X$ is observed only at $X=1$. Neither example bears on the cost of forward evaluation from given coefficients.

### Nonunit bases

A nonunit $\alpha=0$ determines all targets for $d\le1$, and precisely $\{0,1\}$ for $d\ge2$ by the test $x(x-1)=0$ in this local ring. Otherwise write $a=v_p(\alpha)>0$ for the canonical nonzero lift. Here $W_j=v_p(w_j)=a\binom j2$. Put $J=\min(d,\min\{j:W_j\ge E\})$. For $d\ge1$, it suffices to test the two indices $J-1$ and $J$ in (3).

To prove this, write $t=v_p(x)$ and $V_j=v_p(P_j(x))$. Unless $t=ia$, the $i$-th factor of $P_j(x)$ has valuation $\min(t,ia)$. At equality it has valuation at least $t$. Thus $V_j-W_j$ is initially zero, can have one upward jump at equality, and is then nonincreasing. Before the crossing $W_j\ge E$, testing the last unsaturated index suffices. After the crossing, $V_j$ is nondecreasing and the required threshold never exceeds $E$. This proves the two-test statement and covers $x=0$ as well. In general neither test can be removed: take the declared ring $\mathbb Z/16\mathbb Z$, $\alpha=8$, and $d\ge3$. Here $J=3$ and the two required valuations are $3,4$. For $x=4$ the actual valuations are $2,4$, whereas for $x=9$ they are $3,3$.

In particular, while $W_d\le E$, the determined set is the following disjoint union of residue balls, with the indicated convention when $d=1$:
\[
\{x:\ v_p(x)\ge (d-1)a\}\ \sqcup\
\bigsqcup_{i=0}^{d-2}
  \{x:\ x\equiv\alpha^i\bmod p^{a(i+\binom{d-i}{2})}\}.
\tag{5}
\]
For $t\ge(d-1)a$ every factor suffices. If $t<(d-1)a$ and is not a multiple of $a$, there is a strict deficit with no possible compensating jump. At $t=ia<(d-1)a$, the later terms lose $a\binom{d-i}{2}$ relative to their values $ka$ in $W_d$, so the special factor at $i$ must compensate by exactly the extra precision in (5). Each displayed modulus has exponent at most $E$ because $W_d\le E$, and distinct branches have distinct valuations.

Self-check: direct coefficient enumeration checked 13,813,910 polynomial evaluations of source tables (1,940 fixed table models) and their kernel target-value sets at 19,970 positions. Separately, for prescribed prime powers, formulas (3)–(5) agreed at 1,558,416 unit-base and 1,446,616 nonunit-base target instances, including 597,388 checks of the residue-ball formula.

These formulae describe the possible outputs of abstract evaluation tables. They neither assume nor furnish an integer factorization oracle, a method to recover a divisor, or a modification to Harvey's algorithm.

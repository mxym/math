# A four-label configuration with both larger primes in the same row

**Theorem 12 (conditional).** Assume the rational $abc$ inequality, for example [OpenAI, *The abc conjecture*, Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L127-L138). Only finitely many even centers admit a four-vertex EAC in which the two largest labels occur together in one complementary row. All labels and all exponents may vary.

This is branch 2 of [the six-branch search](FourAll.md). No assumption is made about how many rows are mixed. The argument gives finiteness, with no claim that its exceptional range is covered by the finite computation.

## 1. A short gap

Use $U_x=N-x$, and write the labels as $u,v,r,s$ with $\max(u,v)<r<s$. Name the source of the row containing $r,s$ by $v$. As $|u-v|<r$, neither $r$ nor $s$ occurs in $U_u$. Also $s$ cannot divide $U_r$ since $0<r-v<s$. Thus
$$
 U_u=v^e=K,\quad U_v=u^\ell r^m s^n,\quad
 U_r=u^\alpha v^\beta,\quad U_s=u^A v^B r^C,                    \tag{1}
$$
with nonnegative exponents, $m,n\ge1$. The labels are distinct odd primes, each row has degree at least two, and $2N/3<U_x<N$. We have $K>U_r\ge rs+v-r>r^2$, so $e\ge3$. The bound $U_r>2N/3$ rules out $\alpha=0$. Now
$$
 0<K-U_r=r-u<r<\sqrt K,\qquad v^\beta\mid r-u .
$$
Hence $\beta<e/2$ and $\alpha\ge2$, since for $\alpha=1$ we would have $v^\beta=U_r/u>r$. Moreover
$$
 0<v^{e-\beta}-u^\alpha<\sqrt{v^{e-\beta}},\qquad
 \gcd(e-\beta,\alpha)=1.                                      \tag{2}
$$
Indeed the gap down from $t^d$ to $(t-1)^d$ is at least $t^{d-1}\ge\sqrt{t^d}$ for $d\ge2$.

If $\alpha=2$, then $\beta\ge2$. The choice $\beta=0$ violates $U_r>r^2$. For $\beta=1$ we would have $r\mid U_r-v=v(u-1)(u+1)$, impossible for the prime $r>u+1$.

## 2. Where the height inequality enters

Suppose $N\to\infty$ along such configurations. Pass to a subsequence with limits $w,E,\rho,\sigma$ of $\log x/\log K$ for $x=u,v,r,s$ respectively. An integer exponent may be fixed or tend to infinity after passage to another subsequence. Since $N\sim K$, we have $E=\lim 1/e$, $\rho\le1/2$, $\sigma\ge\rho$.

Apply [the separation estimate (1)](MovingHalf.md) to $K,U_r$, whose product has radical $uv$. Take logarithms, divide by $\log K$, then let the height error tend to zero. This is the only use of $abc$ in this proof. It gives
$$
  1\le E+w+\rho,\qquad
  w=\lim \frac{1-\beta/e}{\alpha},\qquad E+w\ge1/2.             \tag{3}
$$
The equality follows from $U_r/K\to1$.

If $\alpha\ge3$, both $e,\alpha$ are eventually at most 6, since $1/3+1/7<1/2$. Fix $e,\alpha,\beta$ on a subsequence. Testing (2), $2\beta<e$ and (3) gives the entire list below. Put $\rho_0=1-E-w$.

| $e$ | $\alpha$ | $\beta$ | $w$ | $E$ | $\rho_0$ | $1-2\rho_0$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 3 | 1 | $2/9$ | $1/3$ | $4/9$ | $1/9$ |
| 3 | 4 | 0 | $1/4$ | $1/3$ | $5/12$ | $1/6$ |
| 3 | 5 | 0 | $1/5$ | $1/3$ | $7/15$ | $1/15$ |
| 4 | 3 | 0 | $1/3$ | $1/4$ | $5/12$ | $1/6$ |
| 5 | 3 | 0 | $1/3$ | $1/5$ | $7/15$ | $1/15$ |

For $\alpha=2$ and fixed $e$, (3) forces $\beta\le2$ after we fix $\beta$. Thus $\beta=2$ and $e$ is odd, $e\ge5$. Here $w=1/2-E$ and $\rho=1/2$. If $e\to\infty$ then $E=0$, $w=\rho=1/2$ and $\beta/e\to0$. In this last case there is no bound assumed on $\beta$.

In all cases
$$
 \rho\ge\rho_0>1/3,\qquad 2\rho_0+w>1,\qquad
 \alpha w>1-\rho_0,\qquad w>0 .
$$
Since $U_v$ contains $rs$, the first two strict bounds rule out a third factor of any kind. Consequently
$$
  U_v=rs,\qquad \sigma=1-\rho\le E+w<1,\qquad U_s\sim K.        \tag{4}
$$

## 3. The row at the largest label must use $r$ exactly once

First suppose $C=0$. The exponent $A$ is bounded as $w>0$. Since $u^\alpha\sim v^{e-\beta}$ and $U_s\sim K$, we have
$$
 v^{A(e-\beta)+\alpha B-\alpha e}\longrightarrow1 .
$$
Here $\alpha$ is bounded too. The integral exponent must vanish eventually, even if $v$ varies, since $v\ge3$. By (2), $\alpha\mid A$. Since $e-\beta>e/2$, this leaves $A=0$ or $A=\alpha$, giving $U_s=U_u$ or $U_s=U_r$. Both are impossible.

For $C\ge1$ we have $r\mid s-v$. Define the positive even integer $D=(s-v)/r$. Then
$$
  s=v+Dr,\quad U_s=r(s-D),\quad 0<D<s/r<r,                   \tag{5}
$$
where the last inequality holds eventually by $r^3>N$ and (4). If $C\ge2$ then $r\mid s-D$, so $r\mid v-D$. This forces $v=D$, impossible by parity. Thus $C=1$ and
$$
 Z=s-D=u^A v^B,\qquad s/2<Z<s,\qquad Z\sim s.
$$

Both $A,B$ are positive. If $A=0$ then $Z\mid U_u$ since $v^B<K$. Thus $Z\mid s-u$, an even positive number less than $2Z$, impossible as $Z$ is odd. If $B=0$, then $A<\alpha$ eventually by $\alpha w>\sigma$. Now $Z\mid U_r$, giving the same contradiction with $s-r$.

## 4. Parity at the square boundary

Suppose $\alpha=2$. Here $\rho=\sigma=1/2$ and $w\ge3/10$, so $A=1$. In particular $Z=u v^B$. From (1), (4) and (5) one gets the exact identity
$$
 \frac{D}{v^{2B-\beta}}
   =\frac{s(s-v)}{(s-D)^2}\,\frac{U_r}{rs}
   =\frac{1-v/s}{(1-D/s)^2}\left(1-\frac{r-v}{rs}\right).    \tag{6}
$$
Since $E\le1/5$, $D/s<1/r$ and $\rho=\sigma=1/2$, the right side is $1+O(K^{-3/10+o(1)})$. Also $D<s/r=K^{o(1)}$. Hence the **absolute** difference $|D-v^{2B-\beta}|$ tends to zero, even if $e,B,\beta$ are unbounded. A positive even integer stays at distance at least 1 from every nonnegative power of an odd integer and from every reciprocal of a positive power. This is impossible.

## 5. The five remaining exponent triples

Now $\alpha\ge3$. Both weights $w,E$ are positive, so we can fix $A,B$. The restrictions
$$
  w+E\le Aw+BE=\sigma\le w+E
$$
give $A=B=1$, $\rho=\rho_0$ and $s=uv+D$. We have $D\sim s/r$ since $v/s\to0$, so its weight is the last column of the table. As $v\mid U_s,U_u$ and $u\mid U_s,U_r$, we find
$$
 D\equiv u\pmod v,\qquad r\equiv s\equiv D\pmod u,\qquad
 u\mid D^2-D+v,                                                 \tag{7}
$$
the last by $s=v+Dr$.

In the first three rows of the table $D,u<v$ eventually, hence $D=u$ by (7), impossible by parity. In the last row the positive integer $D^2-D+v$ has weight at most $1/5<1/3=w$, again impossible.

The remaining triple is $(4,3,0)$. Now $D\sim s^2/K\sim (uv)^2/v^4$, giving $D^2/u\sim u^3/v^4\to1$. As $v,D=o(u)$, (7) forces $D^2-D+v=u$ eventually. Reducing modulo $v$ gives $v\mid D(D-2)$. But $v$ is prime and $2<D<v$ eventually by the table. This final contradiction proves Theorem 12.

The log-weight test and the symbolic identities can be checked separately in [the companion script](check_four_bounds.py). The argument still allows individual exceptional solutions, and leaves the other configurations in [Theorem 11](FourAll.md) to be addressed at unbounded height.

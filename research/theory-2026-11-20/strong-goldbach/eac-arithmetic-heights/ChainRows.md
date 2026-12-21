# Finiteness for four vertices and the pure row between the smaller labels

**Theorem 90 (conditional).** Assume [OpenAI, Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L127-L138) over the rationals and [Theorem C](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L201-L229) for smooth conics over the rationals with at most six marked geometric points. Only finitely many even centers have a four-vertex exceptional autonomous component of [Bożek's graph](https://arxiv.org/pdf/1909.09900). No bound on the exponents or the number of mixed rows is assumed. The moving conics occur in part 3.3 below and in [part 8.3 of the other case](SeparateRows.md#83-a-moving-conic-for-i2p0).

Consequently, for all sufficiently large centers and four pairwise coprime odd integer labels satisfying the same closed strongly connected equations with at least two factors per row counted with multiplicity, the [score in Theorem 6](PrimeTensor.md) is at least one. Indeed, if all labels were prime these equations would give an exceptional autonomous component. This implication uses the arithmetic argument below in addition to the local test.

Use the rational $abc$ hypothesis of [Theorem 87](FourSqrt.md). After [the distinct large factors case](SeparateRows.md), the outstanding shape for arbitrarily large centers is A. We use $a,b$ in the order determined by the pure row, not necessarily in increasing order. The other two primes are $R,S$ and
$$
 \begin{aligned}
 N&=a+b^e=b+a^g R^h=R+V S^f=S+a^k b^\ell R^m,\\
 V&=a^i b^j,\qquad e\ge3,\quad h,f\ge1,\qquad
     \max(a,b)<\min(R,S),\quad \max(R,S)>\sqrt N .
 \end{aligned}                                                     \tag{1}
$$
All labels are odd primes and each complementary row $U_X=N-X$ is composite. Use $x,y,r,s,v$ for the limiting weights $\log_N$ of $a,b,R,S,V$. Take subsequences as necessary. The first two rows give
$$
             1\le x+y+r+\max(x,y)\le4r                             \tag{2}
$$
by [rational separation](MovingHalf.md#1-a-quantitative-separation-estimate). Thus $h,m$ are bounded.

## 1. No return from $S$ to $R$

Suppose $m>0$. The shared factor $R$ implies $S=b+D R$ with $D\ge2$ even. Hence $S>\sqrt N$, $f=1$, $V>1$. Reduction of $R+V S=b+a^gR^h$ modulo $R$ gives
$$
                V=1+E R,\qquad E>0\ \text{even}.
$$
In particular $R<V<\sqrt N$. We have $v\ge r\ge\max(x,y)$.

The ratio
$$
       \mathcal U=\frac{U_S^h U_a^{m-h}}{U_b^m}
                    =a^{hk-gm}b^{h\ell+e(m-h)}
                    =1+O(1/V)                                      \tag{3}
$$
is not one. For $m\le h$ this follows from $U_S<\min(U_a,U_b)$, and for $m>h$ from the exponent of $b$. Here $S/N\le1/V$ and $a,b<S$. Thus $v\le x+y$. If $x,y$ are both positive, all exponents can be fixed, and both exponents on the right of (3) are nonzero since $\mathcal U\to1$. The exponent matrix is nonsingular. Indeed after solving for $y$ the determinant of the subsystem for $x,r$ is $gm-hk\ne0$, and the remaining equation gives $s$. The [strict separation argument](SeparateRows.md#1-strict-separation-for-a-fixed-nonsingular-matrix) gives $v<x+y$. This excludes a mixed $V$. If $V=T^u$ with $T=a$ or $b$, then $R>T$ divides $T^u-1$, hence divides $1+\cdots+T^{u-1}$. This gives $v\ge r+w(T)\ge x+y$ where $w(T)$ is the weight of $T$. Again a contradiction.

Thus exactly one of $x,y$ is zero, so $v=r=x+y>0$ and $E=N^{o(1)}$. Substituting $R=(V-1)/E$ in $U_b/U_a$ and $U_S/U_a$ gives, for some $\gamma>0$,
$$
 \begin{aligned}
       a^{g+ih} b^{jh-e} &= E^h(1+O(N^{-\gamma})),\\
       a^{k+im} b^{\ell+jm-e} &= E^m(1+O(N^{-\gamma})).
 \end{aligned}                                                      \tag{4}
$$
Eliminate the positive-weight prime using the two exponents on it, which are bounded. On eliminating $a$, the exponent of $E$ is $h(k+im)-m(g+ih)=hk-mg$ up to sign. On eliminating $b$, it is $h(\ell+jm-e)-m(jh-e)=h\ell+e(m-h)$ up to sign. Both are nonzero by (3), since a single prime power different from 1 cannot approach 1. So a nonzero power of the even integer $E$ is within relative error $O(N^{-\gamma})$ of a power of the remaining odd prime. Both rationals have numerator and denominator $N^{o(1)}$ since this holds for the $E$ side, and a power of a single prime is an integer or its reciprocal. Equality follows, contradicting parity. Thus $m=0$ for sufficiently large centers.

## 2. The chain and the case $x=0$

Henceforth $m=0$. Write $Q=a^g$, $K=a^k$, $q=w(Q)$, $u=1-s$. We have $k>0$ and $\ell<e$, since $U_S<U_a$ and the two are both in $(2N/3,N)$. We use
$$
     S-a=b^\ell(b^{e-\ell}-K),\qquad
     K/b^{e-\ell}=1-O(S/N),\qquad u\le x+y                           \tag{5}
$$
by rational separation. Also $y\le1/3$ and $x\le1/2$, since $a>\sqrt N$ would imply $R>\sqrt N$, $h=1$, $g\ge1$ and $a^g R>N$.

When $f=1$ we have $V>1$, $v=u$, and
$$
          VK b^\ell-(V-1)b^e=(V-1)a+R .                            \tag{6}
$$
If also $h=1$, eliminate $R=(N-b)/Q$. This gives, with $H=1+Q(V-1)$,
$$
               QVK b^\ell-H b^e=H a-b .                           \tag{7}
$$
The right side is nonzero since $a,b$ are distinct primes. Comparing the two left products in (6) and (7), with radicals bounded by $ab(V-1)$ and $abH$, gives respectively
$$
 1\le x+y+\max(v+x,r),\qquad
 1\le x+y+\max(q+v+x,y).                                           \tag{8}
$$

Suppose $x=0$. Then $u\le y\le1/3$, so $S>\sqrt N$, $f=1$. The first inequality of (8) gives $r\ge1-y$ since $v\le y$. Thus $h=1$ and $q\le y$. The second gives $1\le y+q+v\le3y\le1$, so
$$
                q=v=y=1/3,\qquad e=3 .
$$
If $j>0$, then $b\mid R-a$ by (1), so $b\mid Q-1$. Put $D=(Q-1)/b$, even of weight zero. For $n=3-\ell\in\{1,2,3\}$, (5) gives $a^k/b^n=1+O(N^{-1/3+o(1)})$. Substitution yields $D^n=a^{gn-k}(1+O(N^{-1/3+o(1)}))$, impossible by subpower separation and parity.

Thus $V=a^i$. Put $A=Q/V$, $F=K/V^n$. These rationals have numerator and denominator $N^{o(1)}$. For $F$ this uses $w(K)=n/3$ and the fact that $F$ is a power of a single prime. Now $H=1+AV(V-1)$. Define $H(T)=1+AT(T-1)$ and let $P_n(T)$ be the polynomial part at infinity of $AT^{n+2}/H(T)$:
$$
    P_1=T+1,\qquad P_2=T^2+T+1-1/A,\qquad
    P_3=T^3+T^2+(1-1/A)T+1-2/A .
$$
This follows by ordinary division. By (7),
$$
          b^n =\frac{AFV^{n+2}}H -\frac{a}{b^\ell}
                  +\frac{b}{H b^\ell}
              =F P_n(V)-1_{\ell=0}a+O(N^{-1/3+o(1)}).
$$
The last error is zero upon dropping it, since the denominator of the approximation is $N^{o(1)}$. We will also use the elementary fact that a polynomial of bounded degree with rational coefficients of subpower height that vanishes at $V=N^{1/3+o(1)}$ must be the zero polynomial for all sufficiently large $N$. Otherwise the leading term dominates the rest.

For $n=1$ the conclusion $b=F(V+1)$ is impossible, since $F$ is a power of $a$ and $V+1$ is even. For $n=2$ substitute $b^2=FP_2(V)$ into (7), giving
$$
      b\big(F(H P_2(V)-AV^4)-1\big)=-H a .
$$
Squaring and eliminating $b^2$ gives a polynomial identity in $T$ by the preceding fact. This would make $FP_2(T)$ a square in $\mathbb Q(T)$, requiring the vanishing of the discriminant $4/A-3$, impossible since $A$ is a power of an odd prime. For $n=3$, (7) gives $b=F(H P_3(V)-AV^5)$. Cubing gives a polynomial identity with $FP_3(T)-a$ the cube of a linear polynomial. Its leading two coefficients are equal, so its linear coefficient divided by its cubic coefficient would be $1/3$. This requires $1-1/A=1/3$, again impossible. This excludes $x=0$.

## 3. Weight zero of $b$

Here $x>0$, $s\ge1-x\ge1/2$. For $R$ the bound $r\le1-x$ follows from $h\ge2$ or $g\ge1$. In particular $R/N\to0$. Write $W=b^\ell$.

### 3.1. Two immediate exclusions

If $f\ge2$ then $s=x=1/2$, $f=2$, $R>\sqrt N$, $h=g=1$ and $V=N^{o(1)}$. Also $S<\sqrt N$ gives
$$
              a^k=\frac{N-S}{W}\ge\frac{N-S}{S-a}>S
$$
by $W\mid S-a$. Thus $k=2$ and $W=N^{o(1)}$. Put $T=(S-b)/a$, an even positive integer of weight zero since $S=N-a^2W$ and $N=b+aR$. Then $R=aW+T$ and
$$
            a^2 W+a(T-W)+b-T=V(aT+b)^2.
$$
Dividing by $a^2$ forces $W=VT^2$ by integrality, impossible by parity.

Now let $f=1$ and $i>0$. Thus $V=aB$, $B=b^j=N^{o(1)}$, as $v\le x$. We have $k\ge2$. Indeed for $k=1$ put $D=b^{e-\ell}-a\ge2$. Then $S=a+W D$ and $b^e=W(a+D)<aWD\le VS=N-R<b^e$, impossible.

Suppose $x<1/2$. From (6) we have
$$
      a^k/b^{e-\ell}=1-\frac1{aB}
               +O(N^{-\min(1-x,2x)+o(1)}).
$$
The error uses $R/N\le N^{-x+o(1)}$. Multiplying by $(1+1/(kaB))^k$ cancels the linear term and yields
$$
     \frac{(kB a+1)^k}{(kB)^k b^{e-\ell}}
          =1+O(N^{-\min(1-x,2x)+o(1)}).
$$
Here $k$ is bounded. The numerator and denominator are at most $N^{O(1)}$, and their combined radical has weight at most $x<\min(1-x,2x)$. Rational separation forces equality, impossible since $kB>1$ divides the denominator and is coprime to the numerator.

If $x=1/2$ then $k=2$, $W=N^{o(1)}$. We have $s=1/2$ and
$$
             \frac{S}{a}=\frac{W}{B}+O(N^{-1/2+o(1)})
$$
by $S=(N-R)/(aB)$ and $N=a^2W+S$. When $g>0$, $(S-b)/a$ is an even integer, so the estimate makes it exactly $W/B$ by subpower separation, impossible. When $g=0$ we have $h=2$ and $R^2=a^2W+S-b$. Since $a\mid R-S$ by (1), we get
$$
        (R-S)/a=\sqrt W-W/B+O(N^{-1/2+o(1)}).
$$
The equality without the error is exact. Indeed any nonzero difference has absolute value at least $N^{-o(1)}$ by clearing the denominator $B$ and taking the quadratic norm if $W$ is nonsquare. Hence $W$ is a square. But now
$$
            R-a\sqrt W=\frac{S-b}{R+a\sqrt W}
                   =\frac{\sqrt W}{2B}+O(N^{-1/2+o(1)})
$$
makes an integer equal to a rational with odd numerator and even denominator, again impossible.

### 3.2. If $x=1/2$ and $V=b^j$

Continue with $f=1$. Put $M=e-\ell$ and $B=b^M$, so $K<B$. Now $k\in\{1,2\}$, $r=1/2$, and either $U_b=aR$ or $U_b=R^2$, since $a,R$ both have weight $1/2$.

First let $k=1$. Here $B,W$ have weight $1/2$. By (6)
$$
       a=B-B/V+A,\qquad A=\frac{(V-1)a+R}{VW}>0 .
$$
The rational $A$ has subpower denominator since $w(B)\ge v$. Write $C=(V-1)/V$ and $F=B/W$. From the equations,
$$
  \frac aB=C+O(N^{-1/2+o(1)}),\qquad
  \frac RW=\begin{cases}
       1/C+O(N^{-1/2+o(1)}) & (U_b=aR),\\
       \sqrt F+O(N^{-1/2+o(1)}) & (U_b=R^2).
  \end{cases}                                                     \tag{9}
$$
If $v=0$ then $A=C^2 F+1/(V-1)$ or $A=C^2 F+\sqrt F/V$, respectively, by equality at subpower height. Here $A$ is an integer since $M>j$. In the first case, $C^2F$ has denominator a power of $b$ so cannot cancel the denominator $V-1$. In the second, $e$ is odd since two distinct squares $b^e,R^2$ could not differ by $a-b<R$. Thus $F=b^{2M-e}$ is not a rational square.

For $v>0$ we instead get $A=F$ exactly. Consequently $R=B+a-VF$, or
$$
        R/B=2-V/W+O(N^{-v+o(1)}).
$$
Here $V/W$ is bounded. In the square case $R/B=1/\sqrt F+O(N^{-1/2+o(1)})$. If $v<1/2$ drop $V/W$ as power-small, and if $v=1/2$ retain it as a rational of subpower height. In either case equality at subpower height would make $F$ a square. In the case $U_b=aR$ use $R/B=1/F+O(N^{-v+o(1)})$ instead. Since $a=B-b^{M-j}+b^{M-\ell}$ is integral and less than $B$, we have $j<\ell$, $M\ge \ell$ and $M=\ell$ by $b\nmid a$. Hence $F=1$ and $V/W\le1/b$, incompatible with $R/B\to1$.

Now $k=2$, so $W=N^{o(1)}$. For $U_b=aR$ let $T=(S-b)/a$, even and positive. We have $R=aW+T$ and
$$
      aW=W+(V-1)T+D,\qquad D=(T+(V-1)b)/a\in\mathbb Z_{>0},
        \qquad w(T)=1/2-v .
$$
If $0<v<1/2$ this gives $D=o(1)$. If $v=0$, $D=N^{o(1)}$ and $T/a=D+O(N^{-1/2+o(1)})$, so $W=(V-1)D$ by integrality, impossible. If $v=1/2$ then $D,T$ have weight zero. Elimination of $a$ gives
$$
       W(T+(V-1)b)=D(W+(V-1)T+D).
$$
The coefficients at $V-1$ must agree, giving $Wb=DT$, impossible by parity.

### 3.3. Two square factors on the chain

It remains in the boundary $x=1/2$ to take $U_b=R^2$ and $K=a^2$. We still have $e$ odd. The equations imply
$$
       R^2=b^e+a-b,\qquad
       VW a^2=(V-1)(R^2+b)+R .                                     \tag{10}
$$
If $v=0$ apply [the marked-curve height bound](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L201-L229) to the second conic exactly as in [the preceding case of distinct large factors](SeparateRows.md#83-a-moving-conic-for-i2p0). Its coefficients have subpower height. Smoothness follows from $1-4(V-1)^2b\ne0$ and $VW\ne0$. Take the two points at infinity and the zeros of the homogenized $R^2+b-a$. These do not meet infinity and substitution of $a=R^2+b$ gives a quartic of subpower height. Thus there are at least three marks, all of logarithmic height $o(\log N)$, and the only possible contact below the integral point is at $b$. This contradicts $\log R\sim(\log N)/2$.

Let $v>0$ and $\alpha=\sqrt{1-1/V}$. Then $R=b^{e/2}+O(1)$ and
$$
       \sqrt W\,a=\alpha R+\frac{1}{2V\alpha}+O(b/R) .              \tag{11}
$$
If $W$ is nonsquare then $M=e-\ell$ is even. Expanding first $R$ in the first equation of (10) and using (11) gives, for some $\gamma>0$,
$$
       a=b^{M/2}\alpha+\frac1{2W}+O(N^{-\gamma}).
$$
Indeed $R=b^{e/2}+(a-b)/(2b^{e/2})+O(N^{-1/2+o(1)})$ and $a/b^{e/2}=\alpha/\sqrt W+O(N^{-1/2+o(1)})$. Truncate $(1-1/V)^{1/2}$ after $J=\lfloor 1/(2v)\rfloor\ge1$ powers of $1/V$. After multiplying by $b^{M/2}$ all retained denominators are subpower, since exponents of limiting weight zero may be slightly negative. The tail has strictly negative weight. Thus
$$
          a=\sum_{r'=0}^J(-1)^{r'}\binom{1/2}{r'}
                           b^{M/2-jr'}+\frac1{2W}
$$
exactly. For $J\ge2$ this is impossible at 2. The coefficient of index $r'\ge1$ has valuation $-r'-v_2(r'!)$ and the final one has unique lowest valuation. If $J=1$ then $W b^{M/2-j}=1+2W(b^{M/2}-a)$ must be an integral power of $b$ congruent to 1 modulo $b$ (as $W$ is nonsquare). Thus it equals 1 and $a=b^{M/2}$, impossible.

Finally $Z=\sqrt W$ is an integer. For $d\ge0$ define the integer polynomials $P_d,Q_d$ by the even and odd parts of
$$
         P_d(V)+\alpha Q_d(V)=V^d(1+\alpha)^{2d+1}.
$$
They have degree $d$, leading coefficients $4^d$, and
$$
         V P_d^2-(V-1)Q_d^2=1,\qquad
         P_d-\alpha Q_d=\frac{V^{-d-1}}{(1+\alpha)^{2d+1}} .
$$
Let $C_d(V)$ be the polynomial part of the Laurent expansion of $Q_d(V)/(2V\alpha)$, of degree at most $d-1$ and with fixed rational coefficients. Suppress subscripts on these polynomials. By (11),
$$
   P R-Q Z a + C
     =\frac{R V^{-d-1}}{(1+\alpha)^{2d+1}}
                +O(1/V+V^d b/R).                                 \tag{12}
$$
Choose the unique integer $d\ge0$ with $dv<1/2\le(d+1)v$. When $(d+1)v=1/2$, the right side equals
$$
              2^{-2d-1}b^{e/2-j(d+1)}+O(N^{-\gamma})
$$
for some $\gamma>0$. The leading term is irrational of subpower height since $e$ is odd. The left side has bounded denominator and subpower size. This is impossible by the quadratic norm argument.

When $(d+1)v>1/2$ we have $d\ge1$. The left side of (12) must vanish by its bounded denominator. Insert $Q Z a=P R+C$ into (10). This yields
$$
 R^2+(2V P C-Q^2)R+VC^2-(V-1)b Q^2=0 .
$$
The coefficient of $R$ is $O(V^d)$ since $C=Q/(2V\alpha)+O(1/V)$ and $P-\alpha Q=O(V^{-d-1})$. Thus the linear term is $o(R^2)$ and $VC^2=o(R^2)$ by $dv<1/2$. It follows that
$$
                     b^{e-1-j(2d+1)}\longrightarrow 16^d .
$$
This cannot hold for integral powers of odd primes. The limit exceeds 1 and is an even integer. This finishes the boundary $x=1/2$.

### 3.4. Reduction below $x=1/2$

We still have $y=0$, $0<x<1/2$, $f=1$, $V=b^j>1$, $v\le x$. With $Q=a^g$, (2) implies
$$
           gx+(h-1)r\le2x .
$$
In particular $h\le3$. If $g=0$, comparing $U_a,U_b$ with radical $bR$ gives $1\le r+x$, impossible for $h\ge2$. Hence $g>0$, $g+h\le3$.

If $g+h=3$, then $1=gx+hr\ge3x$ and $r\le 1-2x$ since either $g=2$ or $h=2$ with $r\ge x$. By (8), $1\le 2x+v\le3x$. Thus $x=v=r=1/3$. Put $M=e-\ell$, $B=b^M$ and $\alpha=b^{M/k-j}$. Here $k\le3$, $\alpha$ has subpower height, and (6) gives
$$
            a=\alpha(V-1/k)+O(N^{-1/3+o(1)}).
$$
Indeed $a^k/B=1-1/V+O(N^{-2/3+o(1)})$. Write $C=b^e/V^3=N^{o(1)}$ and $\rho=(C/\alpha^g)^{1/h}$. From $a^g R^h=b^e+a-b$ we have $R=\rho V+O(N^{o(1)})$. The positive even integer $D=(R-a)/V$ therefore satisfies $D=\rho-\alpha$ exactly by subpower separation. The algebraic numbers here consist of fixed roots of powers of $b$ of weight zero. As in [the previous proof](SeparateRows.md#8-weight-zero-of-b), taking the norm after clearing subpower denominators suffices.

Now $\alpha^g(\alpha+D)^h=C\in\mathbb Q$. On expanding, all terms are positive rational multiples of basis elements $1,b^{1/k},\ldots,b^{(k-1)/k}$, so every exponent of $b$ must be integral by Eisenstein. In particular $\alpha$ is rational since two consecutive powers of it are rational. Then $a=\alpha(kV-1)/k$ exactly, impossible since $\alpha$ is a power of an odd prime and $V$ is odd. For odd $k$ the right side is even at 2, and for even $k$ it is nonintegral there.

This leaves $g=h=1$. By (8), $1\le3x+v$, so $1/4\le x<1/2$ and $k\le4$. For $k=1$, put $B=b^{e-\ell}$ as in part 3.2. The same exact expression
$$
       a=B-B/V+A,\qquad A=\frac{(V-1)a+R}{VW}
$$
gives $A>0$ of subpower denominator since $w(B)=x\ge v$. If $v>0$ then $w(A)\le\max(2x-1,-v)<0$, impossible. If $v=0$ the number $A$ is integral but $A=1/(V-1)+o(1)$ by $R=(b^e+a-b)/a$ and $a/B=1-1/V+o(1)$. This is impossible since $V\ge3$.

For the remaining $2\le k\le4$ use $B=b^e$ from now on. The polynomial equation for $a$ is
$$
           F(X)=V W X^{k+1}-((V-1)X+1)(B+X)+b=0,\qquad
           W=b^\ell,\quad V=b^j,\quad B=b^e .                       \tag{13}
$$
Here $w(W)=1-kx$, $w(B)=1$. All three powers may have moving exponents. We give the reduction to Laurent polynomials explicitly.

## 4. A degree bound with several moving powers of the same prime

This part uses integrality and the distinct size scales. Coefficients called small below have logarithmic height $o(\log N)$ and bounded algebraic degree. In the fixed finite combinations that occur together the degree of their compositum is bounded too. A nonzero small coefficient has absolute value $\ge N^{-o(1)}$ by the norm, and fixed rational operations preserve smallness.

Let $\Gamma\subset\mathbb R$ be the additive group generated by $1,x,v$. This finitely generated torsion-free group has an integral basis $\gamma_1,\ldots,\gamma_s$, with $\gamma_s>0$. For each generator choose an integral exponent of $b$ realizing that weight, namely $e,\lfloor(e-\ell)/k\rfloor,j$, respectively. If the generators satisfy relations, first express each **basis element** as an integral combination of the generators and choose the corresponding combination of exponents. Extend from the basis additively. Write
$$
      z_\lambda=b^{n(\lambda)},\qquad w(z_\lambda)=\lambda,
      \qquad z_{\lambda+\lambda'}=z_\lambda z_{\lambda'} .
$$
All $z_\lambda$ for fixed $\lambda\ge0$ are integers eventually, including $z_0=1$.

Use the rational Laurent polynomial ring on this basis with monomials $T^\lambda$, writing
$$
    \mathbf B=B_0 T^1,\qquad
    \mathbf V=V_0 T^v,\qquad
    \mathbf W=W_0 T^{1-kx}.
$$
The coefficients here are the physical quantities divided by $z_\lambda$ at their respective weights. They are rational powers of $b$ with **integral** exponents and small height. They may change with the solution. Thus specializing $T^\lambda=z_\lambda$ gives the actual data. In the rest of parts 4–5 suppress boldface when working formally. Order monomials by their real weights, which are distinct for distinct exponent vectors.

### 4.1. The series and its specialization

At the largest weight $x$ in the positive branch of (13), the leading coefficient is the positive root $\alpha$ given by
$$
              \alpha^k=\frac{B_0}{W_0}
              \begin{cases}1&v>0,\\1-1/V_0&v=0 .\end{cases}
$$
Substitute $X=T^x Y$ and divide (13) by the monomial of highest weight $1+v+x$. The leading equation has a simple root at $\alpha$, since it is a nonzero constant times $Y(Y^k-\alpha^k)$. There is a unique expansion $\mathcal X=T^x(\alpha+\cdots)$ in decreasing weights. Indeed the other terms are at fixed positive drops in weight. Expanding in ordinary power series in one variable for each such drop and solving by the implicit equation gives coefficients in $\mathbb Q(\alpha)$. Identify monomials with the same total drop. There are only finitely many terms above any fixed weight. The resulting series form a field when one allows arbitrary leading shifts and supports finite above each real threshold. Multiplication is by convolution, and division follows by geometric series after extracting the leading monomial.

Each fixed finite truncation specializes to an asymptotic expansion for the actual integer $a$. To see this, (6) gives $a/(\alpha z_x)\to1$, since $R/N,a/N\to0$ and $V\ge3$. The derivative at $\alpha$ of the leading equation has modulus $N^{o(1)}$ and inverse of modulus $N^{o(1)}$. On a fixed sufficiently small relative neighborhood of $\alpha$ the specialized derivative has the same lower bound $N^{-o(1)}$ by the explicit leading equation and the positive drops of the other terms. The truncation obtained by retaining all drops at most $M$ has residual at most $N^{-M-\epsilon_M+o(1)}$ for some $\epsilon_M>0$ by direct polynomial substitution and the discreteness of the finite list of possible drops through $M+1$. The mean value theorem proves the same bound for the error in $Y$. This justification works at any **fixed** depth. No convergence uniform in unbounded depths is used.

Pass to a subsequence with fixed degree $d=[\mathbb Q(\alpha):\mathbb Q]\le k$. For every sufficiently large member of this sequence the minimal polynomial of $\mathcal X$ over $\mathbb Q(\Gamma)$, the fraction field of the Laurent ring, has degree exactly $d$. Its roots are just the coefficient conjugates of this large branch. Here is the proof.

### 4.2. Counting columns and detecting exact relations

Choose a large fixed $H_0$ and then a large fixed integer $J$. Use the columns
$$
          T^\lambda\mathcal X^i,\qquad
          0\le i\le d,\quad 0\le\lambda\le H_0-dx,\quad
          |n_j|\le J\ (j<s),\qquad \lambda=\sum n_j\gamma_j .
$$
For each choice of the first $s-1$ indices there are at least $(H_0-dx)/\gamma_s-1$ choices for the last. In all expansions retain the coefficients of weights between 0 and $H_0$. The possible weights here have first $s-1$ indices bounded by $J+C_{H_0}$ for a constant independent of $J$, by the finiteness of drops. Each coefficient occupies at most $d$ rational coordinates. Thus the number of columns exceeds the number of rational slots as soon as
$$
  (d+1)(2J+1)^{s-1}((H_0-dx)/\gamma_s-1)
    > d(2J+2C_{H_0}+1)^{s-1}(H_0/\gamma_s+1).
$$
This holds by the stated order of choices, including for $s=1$.

All matrix entries in the basis $1,\alpha,\ldots,\alpha^{d-1}$ are small rationals. For example the minimal polynomial coefficients are small by the conjugate formula, and reduction and inversion use linear algebra of fixed size. A nontrivial rational kernel vector with small entries follows by minors. Denote the corresponding Laurent polynomial in a further variable by $G(T,X)$, of $X$-degree at most $d$. Then $G(T,\mathcal X)$ has no term of nonnegative weight. Specializing to $T^\lambda=z_\lambda$ and $X=a$ gives a rational of modulus $\le N^{-\epsilon+o(1)}$ for fixed $\epsilon>0$, by part 4.1 applied to the finite columns. The specializing monomials of the **unexpanded** $G$ have integral values and its coefficients have common denominator $N^{o(1)}$. Thus $G(z,a)=0$ exactly.

We explain why this gives a formal identity, even though the coefficients can vary. Treat the finite parameters in (13), the leading coefficient $\alpha$, the inverse of the leading derivative and the finitely many coefficients of $G$ as indeterminates. Every coefficient of $G(T,\mathcal X)$ is a polynomial in these indeterminates over $\mathbb Q$, by the simple-root recursion. The possible weights, and the grouping at each weight, are fixed by $\Gamma$ and the choices above. By the ascending chain condition on ideals of a polynomial ring, vanishing of all coefficients is determined by a **fixed finite initial segment** in descending order. Indeed adjoin these coefficient polynomials in that order and stop once the increasing sequence of ideals stabilizes. If there were a first nonzero term on an unbounded subsequence, we could fix its weight in that segment. Its coefficient is nonzero and small, so its specialization dominates every remaining term, by truncating just past it and using part 4.1. This contradicts $G(z,a)=0$.

Hence $\mathcal X$ has degree at most $d$. Applying the $d$ coefficient embeddings to its series gives $d$ distinct leading coefficients, all roots of its minimal polynomial. This proves the degree assertion and the description of the roots.

### 4.3. The constant term

The leading coefficient $VW$ of (13) is a unit in the Laurent ring. By unique factorization the two monic factors, the minimal polynomial and the complementary factor after normalization, have Laurent coefficients. Their constant terms divide $b-B$ up to units. Normalize each constant term by its leading monomial including its coefficient. The result is a polynomial divisor of
$$
                       1-b/B                                       \tag{14}
$$
in one descending variable. More explicitly let $\gamma>0$ be primitive on the line in the exponent lattice through the exponent of $B$, so $1=n\gamma$ for some integer $n>0$. Complete this primitive vector to an integral basis. Since the widths in the other variables add in a product, both divisors have width zero in these variables. With $z=(b/B_0)^{1/n}T^{-\gamma}$, (14) is $1-z^n$. The normalized factors have constant term 1 and all their roots are distinct roots of unity. Their coefficients are algebraic integers. They are real since the scaling is real. Each polynomial is reciprocal up to a sign, by conjugation of its roots.

In particular for any positive drop $\tau$, the coefficient of $T^{-\tau}$ in either normalized polynomial is integral at every prime not over $b$. Indeed the change of variable involves only roots of integral powers of $b$. This conclusion does not require that $b$ tend to infinity.

## 5. The Laurent factor cannot occur

The degree $d$ divides $k$. In fact the $d$ conjugates of $\alpha$ all have complex modulus $\alpha$, so $\alpha^d$ is rational by the norm. Then $\alpha^{(d,k)}$ is rational as well, forcing $d\le(d,k)$.

### 5.1. The case $v=0$

We have $x\ge1/3$ by (8), so $k\le3$. If $d<k$ then $d=1$, and $v_2(\alpha)=v_2(V-1)/k>0$ since $B_0,W_0,V$ are odd at 2. Expand (13) as
$$
  X^k=\frac{(V-1)B}{VW}
       \left(1+\frac{X}{B}+\frac{1}{(V-1)X}
                   +\frac{1}{(V-1)B}-\frac{b}{(V-1)BX}\right).
$$
Since $x<1/2$, the first drop of the normalized large root is $x$ with coefficient $1/(k(V-1)\alpha)$. This violates integrality at 2 from part 4.3.

For $d=k$ the complementary monic factor is linear. Its root is the small branch $-D/(V-1)$, with leading term $D=1$ and equation
$$
       D=1-\frac{b+V W(-D/(V-1))^{k+1}}{B-D/(V-1)} .
$$
Indeed the leading simple root of the small equation is $-1/(V-1)$, and all large branches are already accounted for. Here $D$ is exactly the normalized constant term of the linear factor. Its coefficient at drop $kx$ is
$$
       -\frac{V W_0}{B_0}\frac{(-1)^{k+1}}{(V-1)^{k+1}}
                    -1_{kx=1}\frac{b}{B_0}.
$$
This again has negative valuation at 2.

### 5.2. The case $v>0$

The first drop of each normalized large conjugate is $v$ with coefficient $-1/(k V_0)$, by (13) since $v\le x<1-x$ and $x+v>v$. Thus the product of the $d$ large conjugates after normalization has coefficient $-d/(k V_0)$ there. If $d<k$, part 4.3 requires $k/d$ to be a power of $b$. With $k\le4$ this leaves only $k=b=3$ and $d=1$. But (13) cannot have a real Laurent root for odd $k$. Specialize $T^\lambda=t^\lambda$ with $t>0$ tending to zero, holding the coefficient data fixed. The top term $VWX^{k+1}$ is nonnegative and the remaining quadratic tends coefficientwise to $X^2-X+b$, strictly positive with negative discriminant. This excludes $d<k$.

We may take $d=k$. The small root of (13) has the form $-D/V$ with normalized leading term 1 for $D$. Its equation is
$$
       (1-1/V)D
          =1-\frac{b+V W(-D/V)^{k+1}}{B-D/V}.
$$
The right side first differs from 1 at a drop **at least**
$$
                 \tau_0=\min(1,k(x+v))>1/2+v .
$$
The strict inequality uses $k\ge2,\ x\ge1/4$ and $0<v\le x<1/2$. Thus below drop $\tau_0$ the normalized factor $D$ is the geometric series in $V^{-1}$.

In the variable $z$ of part 4.3, the first nonconstant term shows $l=nv$ is an integer and $1/V=C z^l$ with $C>0$. Put $s_0=\deg_z D\le n$. Its coefficients through indices strictly less than $n\tau_0$ are $C^j$ at $jl$ and zero elsewhere. By reciprocity up to sign the upper coefficients are determined too. If $s_0<n\tau_0$, the nonzero leading coefficient forces $s_0$ to be a multiple of $l$, and $C^{s_0/l}=1$. If $s_0\ge n\tau_0$, the open overlap
$$
                  s_0-n\tau_0<r<n\tau_0
$$
has length greater than $2l$. Two consecutive multiples of $l$ there have nonzero coefficients. Their reflected indices must also be multiples of $l$, so $l\mid s_0$, and their consecutive ratios give $C=1/C$. In both cases $C=1$, the sign is positive, and
$$
                   D=1+V^{-1}+\cdots+V^{-j_*},\qquad j_*\ge1 .
$$
Every zero of this polynomial is a zero of $1-z^n$, so $(j_*+1)l\mid n$ (use a primitive root of that order). The small root is real Laurent, so $k$ is even by the positivity argument above. Insert the geometric sum into its equation, using $B=b z^{-n}$ and $V^{-1}=z^l$. This gives
$$
      W z^{kl} D^{k+1}= b(1-z^{(j_*+1)l-n})+z^{(j_*+2)l}D .
$$
Under positive specialization $T^\lambda=t^\lambda$ with $t\to+\infty$, $z\to0^+$ and the left side is positive. If $(j_*+1)l<n$ the right side tends to $-\infty$. If equality holds, cancellation of $D$ makes $D^k$ a monomial, impossible since $j_*\ge1$. This proves that $y=0$ cannot occur.

## 6. Both smaller weights positive

We finish the proof for $x,y>0$. All exponents can now be fixed. The system for the weights is triangular in the order $y,x,r,s$, with nonzero diagonal $e,k,h,f$. All four weights are strictly between zero and one. Indeed $r\le1-x$, and either $f>1$ or $V>1$. We may apply [strict separation](SeparateRows.md#1-strict-separation-for-a-fixed-nonsingular-matrix). In particular the labels divided by the corresponding powers of $N$ tend to 1.

Write $M=e-\ell$. We have
$$
   kx=My,\qquad u<x+y,\qquad kx>u .                              \tag{17}
$$
The middle inequality follows from (5) and strict separation. The last follows from $2b^\ell\le S-a<S$ and the leading coefficients, which give $\ell y<s$. Likewise in (2) the first inequality is strict. Each applicable inequality of (8) is strict too. Indeed divide (6) by $(V-1)b^e$ or (7) by $H b^e$, and charge the degrees of the polynomials $a,b,V-1$ or $a,b,H$ in the logarithmic derivative. The corresponding right side is nonzero in both cases.

If $x=y$ then $k=M$ and $u\ge x$ by $f\ge2$ or $V>1$. But (5) gives
$$
        2k a^{k-1}\le b^k-a^k <S/b^\ell\sim N^{kx-u},
$$
which is impossible. When $f=1$, (15) implies that $V$ is a pure power of $a$ or $b$.

### 6.1. Lifting a residue to a polynomial

Here is an elementary observation for fixed exponents. Let $P$ be a prime tending to infinity and let a positive integer $Z=O(P^C)$ satisfy $F(Z,P)=0$ for a fixed integral polynomial. Suppose $Z\equiv z_0\bmod P$ for a fixed simple integral root $z_0$ of $F(X,0)$. Then $Z=A(P)$ for all sufficiently large solutions, with $A$ a fixed rational polynomial. In fact, choose an integer $d>C$. Recursively cancel the coefficients through degree $d-1$ in $F(A(T),T)$ starting with $A(0)=z_0$. At each step the new coefficient is multiplied by the nonzero constant $F_X(z_0,0)$. The resulting polynomial has degree $<d$. After excluding finitely many primes dividing denominators or the derivative, $Z-A(P)$ vanishes modulo $P^d$, by factoring $F(Z,P)-F(A(P),P)$. Its absolute value is $o(P^d)$ and its denominator is bounded. This proves the claim.

If $j>0$ and $g+h\le3$, then $R\equiv a\bmod b$ and $a^{g+h-1}\equiv1\bmod b$. Thus along a subsequence $a\equiv1$ or $-1\bmod b$. Apply the observation with $Z=a$, $P=b$ to
$$
 F(X,T)=X^g\big[X+T^e-X^iT^j(X+T^e-X^kT^\ell)^f\big]^h-X-T^e+T .
$$
At $T=0$ this is $X^{g+h}-X$, with the relevant roots simple. We get $a=A(b)$ and $n=x/y=\deg A$ is an integer. The leading coefficient is 1 by normalization. All the equations now hold as polynomial identities in $b$, since $S=N-a^k b^\ell$ and $R=N-VS^f$. If $g>0$ then $A$ divides $T^{e-1}-1$ by the second row and $A(0)=\pm1$. In particular $A\in\mathbb Z[T]$ by Gauss's lemma.

### 6.2. The case $f\ge2$

We have $S<\sqrt N<R$, $h=1$, $g\ge1$, $k\ge2$ by the estimate $a^k>S$ in part 3.1. Suppose first $y\le1/6$. Thus $x>1/3$ by (15), $g=1$, $k=f=2$, $i=0$. If $j>0$, part 6.1 gives $n=x/y$ integral and $M=2n$. Since $x\le s<1/2\le u$, (5) gives $0<b^n-a=O(N^{x-u})$, impossible.

If $j=0$ then $V=1$ and $s=1/2$. Put $W=b^\ell$, $T=(S-b)/a$ as in part 3.1. The same integer identities give
$$
              W-T^2=\frac{2bT+W-T}{a}+\frac{b^2-b+T}{a^2} .
$$
The right side tends to zero, since $w(W)=1-2x<x$ and $w(bT)=y+1/2-x<x$. The left side is odd. This is impossible.

For $y>1/6$ we have $x>1/6$ by (15) and $y\le1/3$. Hence every row has degree at most 5. We handle this finite list in part 8.

## 7. A linear occurrence of $S$

Throughout this part $f=1$, so $u=v$. We use (6) in the form
$$
      \frac{a^k}{b^M}=1-V^{-1}
                 +O(N^{x-1}+N^{r-v-1}).                            \tag{18}
$$

### 7.1. When $x>y$

Here $g+h\le3$. Indeed $gx+(h-1)r<2x+y$ by strict (2), while $r\ge x$.

First let $V=b^j$. Part 6.1 gives the monic polynomial $a=A(b)$ with $n=x/y$ and also expresses $R$ as a monic polynomial in $b$. If $g=0$ then $r/y=e/h$ is integral. Thus $R^h-b^e=a-b$ is a difference of distinct positive $h$th powers with gap smaller than $R$, impossible. Hence $g>0$ and $A$ has integral coefficients. We have $kn=M$ and $j\le n$ by (15). If $s=x$ then $S-a=o(N^x)$ and $v=1-x\ge x$. Thus (5) implies $b^n-a=o(1)$, impossible. If $s>x$ the same equation gives
$$
               a=b^n-\frac1k b^{n-j}(1+o(1)).
$$
Integrality of the indicated coefficient implies $k=1$, $M=n$. Now $\ell\ge n$ since $x\le1/2$. By (6),
$$
          0<a-b^n+b^{n-j}=\frac{(V-1)a+R}{V b^\ell}.
$$
The right side tends to 0 if $\ell>n$, or to 1 if $\ell=n$, since $r\le1-x=\ell y$. Only the latter is possible, with equality to 1 for large centers. But then $R=a+b^n-V\sim2b^n$ since $j<n$ by $s>x$. This contradicts $R\sim N^r$.

Now let $V=a^i$. By (15), $i=1$ and $k\ge2$. Multiply (16) by $(1+1/(ka))^k$ and use $r\le1-x$ to obtain
$$
        \frac{(ka+1)^k}{k^k b^M}=1+O(N^{-\min(2x,1-x)}) .
$$
The ratio is different from 1 by reduction modulo $k$. Its logarithmic derivative charges only $ka+1$ and $b$, so $\min(2x,1-x)<x+y$. Hence $2x+y>1$, forcing $x>1/3$, $k=2$, $\ell=0$, $x=s=1/2$. If $g>0$ the even integer $(S-b)/a$ tends to 1. If $g=0$ then $h=2$ and $R^2-a^2=S-b\sim a$, too small a positive gap. This excludes $x>y$.

### 7.2. When $y>x$ and $V=b^j$

Here $j=1$ by (15), and $g=h=1$ would imply $b\mid a-1$, impossible. Thus $1-r>x$ by $h\ge2$ or $g\ge2$. Apply (16) to get
$$
     \frac{(Mb-1)^M}{M^M a^k}
             =1+O(N^{-\min(2y,1-x,1-r+y)}).
$$
The ratio is different from 1 by reduction modulo $M$ for $M>1$, or by parity for $M=1$. Each of the three drops is greater than $x+y$, contrary to strict separation for $Mb-1$ and $a$.

### 7.3. When $y>x$ and $V=a^i$

We have $1\le i<k$ by (15). We show that $x>1/16$. Suppose otherwise. We have $v<x+y$, thus $x+y<1/2$ and $2x+y+v<3x+2y<1$. Strict (8) implies $r>1-x-y>1/2$, so $h=1$ and $gx<x+y$. The second inequality in strict (8) gives
$$
                1<2x+y+gx+v<4x+3y .
$$
Thus $y>1/4$ and $e=3$.

The second row gives $a\mid b^2-1$. Pass to one of $b\equiv\pm1\bmod a$. With $H(T)=1+T^g(T^i-1)$ the identity (7) reads
$$
             H(a)(b^3+a)-b-a^{g+i+k}b^\ell=0.
$$
At $a=0$ this becomes $b^3-b=0$ with simple roots. Part 6.1, now lifting at the prime $a$, gives $b=B(a)$, monic of degree $n=y/x\ge6$, with $B(0)=\pm1$. The coefficients are integral, since $B$ divides $H$ if $\ell>0$ and divides $H(T)-T^{g+i+k-1}$ otherwise. In the second case $k\ge2$ makes the leading coefficient $-1$.

Since $i\le n$ by (15) and $s\ge y>x$, (5) implies
$$
            b=a^n+\frac1M a^{n-i}(1+o(1)).
$$
Thus $M=1$, $\ell=2$ and $k=n$. We have $g\le n$ from $gx<x+y$ and $i\le n-1$. The strict lower bound $1<2x+y+gx+v$ says $g+i>2n-2$, hence $g=n,\ i=n-1$. It follows that
$$
         B(T)=T^n+T+c,\quad c=\pm1,\qquad B(T)\mid 1-T^n+T^{2n-1}.
$$
But modulo $B(T)$ the product of the last trinomial by $T$ equals $T+T(T+c)+(T+c)^2$, nonzero of degree two. This contradiction proves $x>1/16$. Consequently every row has degree at most 15.

## 8. Closing the two bounded lists

The checker [check_chain_rows.py](check_chain_rows.py) uses the [rational expansion certificate](FourSqrt.md#5-excluding-the-nine-by-rational-taylor-coefficients). For reproducibility, the search uses the following rules.

* In part 6.2 take $2\le f\le5$, $h=1$, $k\ge2$, and total exponent per row from 2 to 5. In part 7.3 take $f=1$, $i\ge1$, $j=0$, $k\ge2$, $x<y$, and total exponent per row from 2 to 15.
* In each list take $e\ge3$, $0\le\ell<e$, $h\ge1$ and compute $y=1/e,\ x=(1-\ell y)/k,\ r=(1-gx)/h,\ s=(1-ix-jy)/f$. Keep $\min(x,y)>1/6$ or $>1/16$ respectively, $x\ne y$, $\min(r,s)\ge\max(x,y)$, $\max(r,s)\ge1/2$, (15) and the applicable strict inequalities from (8).
* For any pair of rows with label weights of maximum $t$, the shared monomial divides the label difference, strictly smaller than the larger label. In fact the difference is at least twice that monomial since the labels are odd. Thus its weight must be strictly less than $t$. The sum of the weights of the variables with different exponents must be $>1-t$ by strict separation. If the row difference has entries of gcd $d>1$ then $t>1-1/d$. Indeed, after removing the shared monomial $G$, the remaining products are $d$th powers, so the original gap is at least $(d-o(1))G^{1/d}N^{1-1/d}$.

The two lists have 8 and 136 matrices respectively. For each, rational elimination in the expansions finds a polynomial of weighted degree at most 87 in the integral labels (weights multiplied by their least common denominator). Its value tends to zero, but the first nonzero term after cancellation is certified. A fixed rational denominator rules this out. Run `python3 -B check_chain_rows.py` to reproduce the two lists and their certificates.

**Conclusion.** Under the two stated height hypotheses, shape A occurs at only finitely many centers. Combining with [the other shape](SeparateRows.md) and [the row containing both larger primes](FourTwoOutside.md) gives finiteness for four vertices. No effective upper bound on the centers follows here. Neither a universal bound on component size nor a proof of the strong Goldbach conjecture follows from this result.

# Four vertices with distinct large factors in the two small rows

Use the rational $abc$ hypothesis and notation of [Theorem 87](FourSqrt.md). We treat shape B, where the rows beginning at the two smaller primes use different larger primes. By parts 1 and 6 there and [Theorem 13](FourMixedBounds.md), along a putative unbounded sequence we may take
$$
 \begin{aligned}
 N&=a+P d=b+Q c^h=c+a^i b^j=d+K b^\ell c^m,\\
 &\max(a,b)<c<\sqrt N<d,\quad P=b^e,\quad Q=a^g,\quad K=a^k,\\
 &e\ge1,\quad h\ge2,\quad i\ge1,\qquad gj=0 .
 \end{aligned}                                                    \tag{1}
$$
All four letters are distinct odd primes and each complementary row has at least two factors counted with multiplicity. The claim of parts 2–4 below is that **$j=0$ cannot persist**. Thus $N-c$ cannot be a pure power in this shape. We allow unbounded exponents.

Write $U_v=N-v$ and use $x,y,z,t,p,q$ for the limiting logarithms to base $N$ of $a,b,c,d,P,Q$. All subsequences below keep the supports fixed. Every $U_v$ lies in $(2N/3,N)$.

## 1. Strict separation for a fixed nonsingular matrix

We record a useful distinction between fixed and moving exponents. Suppose the exponent matrix $A$ of a sequence of integral solutions is fixed, invertible over $\mathbb Q$, and the entries of $w=A^{-1}\mathbf 1$ lie strictly between 0 and 1. Write $X_i$ for its labels. A nonconstant rational monomial $M$ in these labels, involving the set of indices $J$, cannot satisfy
$$
                 M=1+O(N^{-\alpha}),\qquad
                      \alpha\ge\sum_{i\in J}w_i .                   \tag{2}
$$
Here nonconstant means it does not identically equal 1 on the germ at infinity. The conclusion also holds for products of fixed rational powers of the labels, by raising to a common denominator. The strict inequality lost by the ordinary $abc$ estimate is important.

Indeed, $\log X_i=w_i\log N+o(1)$ follows by applying $A^{-1}$ first to the bounded errors in $\log U_i=\log N+O(1)$ and then to the resulting $o(1)$ errors. The [analytic expansion](FourSqrt.md#5-excluding-the-nine-by-rational-taylor-coefficients) at $v=N^{-1/D}$, with $D$ clearing denominators, has rational Laurent coefficients and contains all sufficiently large solutions. Its Zariski closure over $\mathbb Q$ is a geometrically integral curve. For detail, the induced subfield of $\mathbb Q((v))$ has no algebraic constants outside $\mathbb Q$, and the equations have Jacobian of full rank in the label variables near the germ, by scaling to the matrix $A$ at $v=0$. Thus the transcendence degree is one. The valuation at $v=0$ restricts to a rational place at infinity, since $N$ has a pole and the residue field is $\mathbb Q$.

With infinitely many integer points, [Alvanos–Bilu–Poulakis, Theorem 1.1](https://arxiv.org/pdf/0907.2097#page=2), with base field $\mathbb Q$ and just the real place allowed, implies genus zero and a single point at infinity. The alternative with two conjugate points has no rational point at infinity. Use a coordinate $T$ on the smooth projective model taking this point to infinity. Now $N,X_i$ are polynomials, of degrees $D'$ and $D'w_i$ respectively, since all their poles are at that point. If $M\ne1$ tends to 1, its logarithmic derivative is nonzero and is $O(T^{-D'\alpha-1})$ under (2), by the Laurent expansion at infinity. Multiplication by $\prod_{i\in J}X_i$ makes it a polynomial tending to zero, an impossibility. This proves the assertion. The same proof works with other polynomials in the logarithmic derivative, charging their degrees divided by $D'$.

## 2. The pure third row

Suppose $j=0$. Then
$$
           c^h-a^{i-g}=(c-b)/Q,\qquad
             (c-1)^h<a^{i-g}<c^h .
$$
Thus $i-g>h$ and $h\nmid i-g$. Comparing $U_b,U_c$ by [rational separation](MovingHalf.md#1-a-quantitative-separation-estimate), whose radical here uses just $a,c$, gives
$$
        1\le x+2z,\qquad 1=q+hz,\qquad z\ge1/3.
$$
In particular $h$ is bounded. For $g>0$ this forces $h=2$ and $q=x$. For $g=0$ the case $h\ge3$ forces $h=3$, $x=z=1/3$, contrary to $i>h$ and $ix=1$ when $x>0$. Hence in all cases
$$
                h=2,\qquad x<z,\qquad Q<c,\qquad m\le2 .
$$
The strict weight comparison follows from $i-g\ge3$ if $x>0$, and $Q<c$ follows from $Q\mid c-b$. The quotient
$$
          \frac{U_d^2}{U_b^m U_c^{2-m}}
$$
lies strictly between $4/9$ and 1. It uses only $a,b$ and is $1+O(1/P)$. Thus $\ell>0$, since a power of $a$ cannot lie in this interval, and $p\le x+y$ by rational separation.

If $y=0$ and $m>0$, then $c\mid d-b$, so $c\mid a+(P-1)b$, impossible by $p\le x<z$. If $y=0,m=0,k>0$ we have $a\mid P-1$ and
$$
            P U_d-(P-1)U_c=a+(P-1)c .                              \tag{3}
$$
The radical of the left products is at most $b(P-1)$, so $1\le p+z$, impossible by $p\le x<z\le1/2$. For $y=0,m=k=0$ use
$$
            P U_d-(P-1)U_b=a+(P-1)b .
$$
The radical is at most $b(P-1)c$ times $a$ if $g>0$, with no extra factor if $g=0$. This gives $1\le z+x+1_{g>0}x$, impossible since $1=q+2z$ and $q\ge 1_{g>0}x$. Hence $y>0$.

## 3. Positive weight of $a$

If $x>0$ then all exponents are fixed on a subsequence. The matrix is invertible since the $U_c,U_b,U_d,U_a$ rows determine the weights in that order, with pivots $i,2,\ell,1$. The ratio $U_c/U_b$ differs from 1 by $O(N^{z-1})$, so part 1 gives $1<x+2z$. This excludes $g>0$. With $g=0$ we have $z=1/2$, $m\le1$ since $U_d<c^2$, and $i$ is odd. Complete the square:
$$
              \frac{(c-1/2)^2}{a^i}=1+\frac{1/4-b}{a^i}.
$$
Applying part 1 to the two polynomials $c-1/2,a$ gives $1-y<z+x$, or $x+y>1/2$.

For $i\ge5$ this gives $y>3/10$ and $e=1$. If $m=1$, $kx+\ell y=1/2$ forces $k=0,\ell=1,y=1/2$. But then $d-b=c(c-b)\ge2c$, whereas $d/c\to1$ by the leading coefficients in part 1.

For $m=0$ we have $\ell\le3$. With $P=b$ equation (3) implies
$$
                  b-1\mid K-a .
$$
Thus $k=0$ is impossible since $y>x$, and $k=1$ is impossible since
$$
            K(b^{\ell+1}-(b-1)a^{i-k})=a+(b-1)c                    \tag{4}
$$
would give $a\mid c$. If $\ell\ge2$, then $kx\le1-2y<2x$, already excluded. If $\ell=1$, $kx=1-y>1/2$ because $k/i$ cannot be $1/2$. Thus $(a+(b-1)c)/K$ is a positive integer below $b-1$ and is $1\bmod b-1$ by (4). Equality to 1 forces $a^{i-k}=b+1$, impossible by parity.

This leaves $i=3$. Now $y>1/6$, so $1\le\ell\le5$, $k\le2$, $e\le2$. The [rational checker](check_separate_rows.py) takes exactly the triples with $m\in\{0,1\}$, $y=(1-k/3-m/2)/\ell\in(1/6,1/2]$, $ey\le1/2$, with at least two factors in $U_d$. There are 13 matrices. It uses the same [vanishing polynomial test](FourSqrt.md#5-excluding-the-nine-by-rational-taylor-coefficients) with height 72 and six additional terms in place of height 44. Each has a nonzero rational polynomial in the labels tending to zero with nonzero leading coefficient. Clearing denominators excludes an unbounded integral sequence. The case $(e,k,\ell,m)=(1,0,5,0)$ uses height 72 and has leading term $-27v^2$.

## 4. Weight zero of $a$

Now $x=q=0$, $z=1/2$, $e=1$ since $y>0$ and $p\le x+y$. We keep $Q=a^g$ even when $g=0$. In particular $Q,a=N^{o(1)}$. The exponent $i$ need not be bounded. We cannot have $m=2$ since it would give $K b^\ell<Q$ with $\ell>0$.

### 4.1. A factor $c$ in $U_d$

If $m=1$ let $D=(d-b)/c$ and $H=(a+(b-1)b)/c$. These are positive integers, with $H<b$ since $c>\max(a,b)$. Comparing the rows gives
$$
        bD=Qc-H,\qquad K b^{\ell+1}=(b-1)Qc+H .
$$
Thus $2y\ge1/2$ and $\ell y\le1/2$. Multiplying by $H$ gives
$$
          HK b^{\ell+1}
         = Q(b^3-2b^2+(a+1)b-a)+H^2 .                              \tag{5}
$$
For $\ell=2$ the right side is strictly between $(Q-1)b^3$ and $Q b^3$ for large $N$, since $Qa=N^{o(1)}$ and $H<b$. This is impossible. For $\ell=1$ it suffices to check $H\le b/2$. Indeed then the remainder $Q((a+1)b-a)+H^2$ is strictly between 0 and $b^2$. To see the bound, $K b^2=(b-1)Qc+H$ with $c\ge b+2$ gives $K>Q$. As both are powers of $a$, $K\ge3Q$. Therefore $c=(K b^2-H)/((b-1)Q)>2b$ for large $N$, and $H=(a+b^2-b)/c<b/2$.

### 4.2. No factor $c$ in $U_d$

If $m=0$, (3) gives $1\le 2y+z$ by rational separation, allowing a factor $a$ in the radical since $x=0$. Thus $1/4\le y\le1/2$. Equation (4) applies since $K<U_c$, and $b-1\mid K-a$. The case $k=0$ fails since $a<b$, and $k=1$ would imply $a\mid c$. For $k\ge2$ define
$$
  R=\frac{K-a}{b-1},\qquad T=a^{i-k},\qquad
  D=1+b+\cdots+b^\ell-T .
$$
Equation (4) yields the exact relations
$$
       K=(b-1)R+a,\qquad c=KD+R,\qquad
       Q c^2=K(1+b+\cdots+b^\ell)+R-b .                            \tag{6}
$$
Since $R<K$, the integer $D$ is nonnegative. If $D=0$ then $c=R$. In this case $K=(b-1)c+a$ and (4) gives $T=1+b+\cdots+b^\ell$. In particular $K>c$, and $w(K)=1-\ell y\ge1/2+y$ implies $\ell=1$ and $y=1/4$ at most. This is impossible since $T=b+1$ is even. Thus $D\ge1$.

Consequently $\ell=1$ is also impossible for $D>0$. Indeed $K b^2=(b-1)(Qc^2+b)+a$ would imply $K>c$ by $(b-1)c>b^2$, whereas $c=KD+R>K$. We have
$$
       w(K)=1-\ell y,\qquad w(R)=1-(\ell+1)y\ge0,
       \qquad w(D)=\ell y-1/2\ge0 .
$$
Here $R/K<1/(b-1)$, and $K-a\sim K$ since $K>b-1$. Thus $\ell=2$ or $3$.

If $w(R)=0$, then $K/b=R(1+O(N^{-y+o(1)}))$ and
$K b^\ell=U_d=U_c(1+O(1/b))$. Hence
$$
               R^\ell=a^{k(\ell+1)-i}(1+O(N^{-y+o(1)})).
$$
Both sides being compared are rationals with numerator and denominator $N^{o(1)}$, so they agree exactly by cross multiplication. Thus $R$ is a power of $a$. From $K=(b-1)R+a$ and $K=a^k$ with $k\ge2$ we get $R=1$ or $R=a$. The latter forces $b=a^{k-1}$, and the former gives $b=K-a+1$. In the former case $T=K^\ell$, hence
$$
       D=1+b+\cdots+b^\ell-(b+a-1)^\ell<0
$$
for large $b$, because $a\ge3$. This excludes $w(R)=0$, in particular $\ell=3$.

It remains that $\ell=2$, $1/4\le y<1/3$. At $y=1/4$, $D$ has weight zero and $w(R)=1/4$. By $D=(c-R)/K$ and $Qc^2=a^i+c-b$,
$$
       D^2=a^{i-g-2k}(1+O(N^{-1/4+o(1)})).
$$
This is again exact, impossible since $D=1+b+b^2-T$ is even.

Finally $1/4<y<1/3$, so $R$ and $D$ both have positive weight. Substituting (6) into its last equality gives
$$
 (b-1)(Q R D^2-b-2)
          =3-QaD^2-2QDR-\frac{QR^2-R+b}{K}.
$$
The right side is negative and $o(b)$. Indeed $2w(D)=4y-1<y$, $w(D)+w(R)=1/2-y<y$, and $2w(R)-w(K)=1-4y<0$ while $y<w(K)$. This contradicts divisibility by $b-1$. The proof for the pure third row is complete.

## 5. The other pure row

We now exclude $g=0,j>0$. One subcase in part 8 additionally uses the uniform bound for marked curves, [OpenAI, Theorem C](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L201-L229), as a hypothesis. All other uses of $abc$ here are rational.

In this case $N=b+c^h$, $m<h$, $z=1/h$. We have
$$
   b^{\min(e,j)}\mid c-a,\qquad b\mid a^{h-1}-1,\qquad
   1\le x+y+2z .                                                    \tag{7}
$$
The first two assertions follow from $N\equiv a\equiv c\equiv c^h\bmod b$ and the row powers. The inequality compares $U_b,U_c$ by rational separation, in particular $h\le4$. Also
$$
        0<\frac{U_d^h}{U_b^m U_c^{h-m}}
                 =a^{hk-i(h-m)} b^{h\ell-j(h-m)}<1 .               \tag{8}
$$
As (8) is $1+O(1/P)$, $p\le x+y$.

First suppose $y>0$. Then $x>0$ by (7), all exponents are fixed on a subsequence, and $i\ell\ne jk$. Indeed the vector on the right of (8) is nonzero and annihilates $(x,y)$, whereas $(i,j)$ does not. Thus the full matrix is invertible. Part 1 applied to the two ratios just used gives
$$
                    1<x+y+2z,\qquad p<x+y .
$$
Here and below a strict estimate for a ratio tending to 1 uses the asymptotics $a\sim N^x,\dots,d\sim N^t$ from part 1. In particular $h\le3$. Since $b$ divides $a-1$ or $a+1$, $y\le x$. If $x=y$, (8) gives $a/b=1+O(1/P)$, impossible since the nonzero bounded even difference $a-b$ would satisfy $b\mid(a-b)^{h-1}-1$. Hence $x>y$.

If $k>0$, then $a\mid P-1$ by $U_d=a+(P-1)d$ and $(a,d)=1$. Thus $e=1$ is impossible. If $e\ge2$, the factorization of $b^e-1$ into $b-1$ and $1+\cdots+b^{e-1}$ gives $x\le(e-1)y$, contradicting $p<x+y$. Hence $k=0$ for positive $y$.

## 6. Positive weights and $m>0$

As $c\mid d-b$, define positive integers
$$
 H=\frac{a+(P-1)b}{c},\qquad D=\frac{d-b}{c}.
$$
Then
$$
       H\equiv1\bmod b,\qquad c^{h-1}=H+PD,\qquad
       b^\ell c^{m-1}=H+(P-1)D .                                   \tag{9}
$$
If $H=1$ then $c=a+(P-1)b$, so $z=\max(x,p+y)$. In fact $x=z$ is impossible. It would give $i<h$, $jy=(h-i)z$ and $\ell y=(h-m)z$, whereas
$$
        b^j>c^{h-i},\qquad b^\ell<c^{h-m}.
$$
The first follows from $U_c=c^h-c+b>c^{h-1}(c-1)\ge c^{h-i}a^i$ and the second from $U_d<U_b$. These inequalities contradict the equality of the cross exponents. Thus $z=p+y$. The ratio in (8) is now a nonzero power of a fixed weight-zero monomial, with difference from 1 of order $O(1/P)$. Every fixed weight-zero monomial in $a,b$ is therefore $1+O(1/P)$, since their exponent vectors are proportional. In particular $a^i b^{j-h(e+1)}=1+O(1/P)$. As $U_b/U_c=1+O(c/N)=1+O(1/P)$, we get $c/b^{e+1}=1+O(1/P)$. This would give $a-b=O(b)$, impossible by $x>y$.

If $H>1$ then $H\ge b+1$ and consequently $P>c$. Indeed $Hc=a+(P-1)b<c+Pb$. For $h=2$ the relation $Pd=c^2+b-a$ with $d\ge c+2$ gives $P<c$. So $h=3$. For $m=2$, subtracting (9) gives $D=c(c-b^\ell)\ge c$, whereas $D=(c^2-H)/P<c$. For $m=1$ we have $1<H<P-1$, since $a<(P-1)(c-b)$, and $H\equiv b^\ell\bmod P-1$. With $e\ge2$ the representative $b^{\ell\bmod e}$ lies in $[1,P-2]$. Thus $H$ equals this power, incompatible with $H>1$ and $H\equiv1\bmod b$.

## 7. Positive weights and $m=0$

Now $U_d=b^\ell$. Write $r=\ell\bmod e$. By $b^\ell=a+(P-1)d$ we have $a=b^r+F(P-1)$ with $F$ a positive integer, since $1\le b^r<P-1$ and $a\ne b^r$. Thus $p\le x$. The identity
$$
       P b^\ell-(P-1)c^h=a+(P-1)b                                  \tag{10}
$$
and the logarithmic derivative in part 1, with factors $b,b^e-1,c$, give
$$
                   1<y+z+\max(x,p+y) .
$$
For $h=3$, since $p\le x\le1/3$, this requires $p+2y>2/3$. Then $y>1/6$, $e=1$ and $y>2/9$. As $\ell y=1$ and $y<x\le1/3$, this gives $\ell=4$. But $ix+j/4=1$ admits no $x\in(1/4,1/3]$ for positive integers $i,j$.

So $h=2$, $b\mid a-1$. Reducing $a=b^r+F(P-1)$ modulo $b$ gives $F\equiv0$ or $-1$, according as $r=0$ or $r>0$. Thus $F\ge b-1$, giving $x\ge p+y$. The strict inequality now gives $x+y>1/2$, hence $x>1/4$ and $i\le2$ since $3x+y>1$.

Write $C=\ell/2$ and $B=b^j$. Equation (10) gives
$$
         c^2=b^\ell(1-1/P)^{-1}-b-\frac a{P-1}.                    \tag{11}
$$
Here $c=b^C(1-1/P)^{-1/2}+o(1)$ since $a<c$, $b=o(c)$ and $P\to\infty$. We will repeatedly use the coefficients
$$
          u_r=\binom{2r}{r}/4^r,\qquad
          v_2(u_r)=-2r+s_2(r),
$$
where $s_2$ counts binary ones, by the factorial valuation formula. Their 2-adic valuations strictly decrease with $r$, by $u_{r+1}/u_r=(2r+1)/(2r+2)$. Thus if $C$ were integral, taking the binomial series through $r=\lfloor C/e\rfloor\ge1$ gives a rational number with fixed bounded denominator at distance $o(1)$ from the integer $c$. This forces equality, impossible since the last term has unique lowest 2-adic valuation, negative as $b$ is odd. Thus $\ell$ is odd.

For $i=2$ the exponent $j$ is odd as well, since the gap $c-b$ down from $c^2$ is smaller than the gap to $(c-1)^2$. Then $A=(\ell-j)/2=x/y$ is integral and $A\ge e+1$. By $a^2 B=c^2-c+b$,
$$
              a=b^A(1-1/P)^{-1/2}+o(1)
$$
since the change from $c/\sqrt B$ is $O(1/\sqrt B)$ and $B\to\infty$. The same last-term contradiction applies.

For $i=1$, $A=\ell-j=x/y$ is integral and $A<C$ since $C$ is not integral. Thus $j>C$ and
$$
             a=b^A(1-1/P)^{-1}-\frac{c+a/(P-1)}B .
$$
The last term tends to zero. Truncating the geometric series after the last nonnegative exponent gives exact equality of $a$ to $\sum_{0\le r\le A/e}b^{A-re}$ for large $N$. Hence $e\mid A$ since $b\nmid a$. The tail then gives $(P-1)c+a=B$. This forces $C+e=j$, incompatible with half-integral $C$.

## 8. Weight zero of $b$

Retain $j>0,g=0$ and take $y=0$. Thus $p\le x\le z$. We make repeated use of elementary height separation. A nonzero rational with numerator and denominator $N^{o(1)}$ has absolute value at least $N^{-o(1)}$. The same is true of a nonzero difference of boundedly many fixed rational powers of $b$ times possibly varying integral powers of $b$ of weight zero, with coefficients of subpower height. Indeed after clearing subpower denominators in a field generated by a bounded root of $b$, all conjugates are $N^{o(1)}$ and the absolute norm of a nonzero algebraic integer is at least 1.

### 8.1. If $m>0$

Use $H=(a+(P-1)b)/c$ as in (9), still an integer congruent to $1\bmod b$. Its existence forces $x=z$ and $H=N^{o(1)}$. Thus $h\le3$ by (7), $i\le h$, and $k+m\le h$.

Suppose $i<h$. Then $b^j>c^{h-i}\ge c$ as in part 6, so $j\ge e$ by $b^{\min(e,j)}\mid c-a$. Thus $P<c$ and $H=1$. Now $c=a+(P-1)b$ and $P\mid c-a$, giving $P=b$. In particular $c/a\to1$. Also $k=0$ since $a>b$. But then
$$
 1 < b^{j(h-m)-\ell(h-i)}
   = (b^j/c^{h-i})^{h-m}(c^{h-m}/b^\ell)^{h-i}
      \le (1+o(1))(3/2)^{h-i}<3
$$
by $U_d>2N/3$, a contradiction.

Thus $i=h$, $B=b^j=N^{o(1)}$. Now $p=z$. Otherwise $H=1$ with $a/c\to1$, incompatible with $a^h B=c^h-c+b$ and $B\ge3$. We have
$$
        a/c=B^{-1/h}(1+O(c/N)),\qquad
        P/c=(H-B^{-1/h})/b+O(N^{-z+o(1)}) .
$$
Put $s=h-m-k\ge0$. Then
$$
        b^\ell/c^s=B^{k/h}(1+O(N^{-z+o(1)}))
$$
by $U_d/U_b=1+O(1/P)$. If $s=0$ we get $h\ell=jk$ by separation, contradicting (8). Otherwise
$$
      H=B^{-1/h}+b^{1+e-(\ell-jk/h)/s}+O(N^{-z+o(1)}).
$$
Both displayed powers have weight zero, so the equality is exact without the error. For a common denominator $n$ of their exponents, $1,b^{1/n},\ldots,b^{(n-1)/n}$ are linearly independent over $\mathbb Q$ by Eisenstein. The positive coefficients prevent cancellation in any nonconstant basis position. Thus both powers have integral exponents. The first is a proper reciprocal power of $b$, and the second is either integral or at most $1/b$, so the sum is not an integer.

### 8.2. If $m=0$

For $k>0$ we have $a\mid P-1$. Equation (3), valid with the current $U_c=a^i b^j$, gives $1\le p+z$ because the radical on the left is at most $b(P-1)$. Thus $p=x=z=1/2$. Write $F=(P-1)/a$, an even integer of weight zero. The ratio $U_c/U_d$ is $1+O(1/P)$, so
$$
                   b^{e(i-k)+j-\ell}
                       = F^{i-k}(1+O(1/P)).
$$
Here $i,k$ are bounded and $i\ne k$, since otherwise $U_c/U_d$ is a power of $b$ strictly between 1 and $3/2$. The equality is exact after removing the error, impossible at 2.

For $k=0$, (10) and rational separation give $1\le z+\max(x,p)=z+x$. Thus $x=z=1/2$, $h=2$, $i=1$ or $2$. Equations (10)–(11) hold with moving exponents.

If $p>0$ then $\ell$ cannot be even. Indeed (11) gives
$$
        c=\sum_{r=0}^{J} u_r b^{\ell/2-er}+O(N^{-\beta}),
         \qquad J=\lfloor1/(2p)\rfloor\ge1
$$
for some fixed $\beta>0$. The omitted tail has weight at most $1/2-(J+1)p<0$, and the two subtractions in (11) cost $O((b+a/(P-1))/c)$ before taking the integer approximation. Exponents $\ell/2-er$ of limiting weight zero are kept even if slightly negative. When $\ell$ is even this rational approximation has denominator $N^{o(1)}$. Equality is forced, impossible by the unique negative lowest 2-adic valuation in part 7.

If $i=1$ let
$$
    B=b^j,\quad M=b^{\ell-2j},\quad r=(\ell-j)\bmod e,
    \quad D=\frac{(P-1)c+a-B b^r}{(P-1)B},\qquad V=\frac{PM}{P-1}.
$$
Here $\ell>j$ since $U_d>2N/3$ and $B=U_c/a$. Since $(P-1)c+a=P b^\ell-(P-1)aB$, dividing by $B$ and taking the remainder modulo $P-1$ shows that $D$ is integral. Both $M$ and $D$ have subpower height since $B$ has weight $1/2$, $b^r/(P-1)<1$, and $c,a$ have weight $1/2$. The exact formulas and their consequences are
$$
 \frac aB=V-\frac{c+a/(P-1)}{B^2},\qquad
 \frac cB=D+\frac{b^r-a/B}{P-1},\qquad
 \left(D+\frac{b^r-V}{P-1}\right)^2
               =V+O(N^{-1/2+o(1)}),
$$
where the last follows from $c^2=aB+c-b$. For $p=0$ the last equality holds exactly by separation. At any prime dividing $P-1$ to order $v>0$, $V$ has valuation $-v$ but the square has valuation $-4v$. For $p>0$, pass to a limit for the weight of $b^r$. If it is less than $p$, the last equality implies $D^2=M$ by separation. If the weight equals $p$, replace $b^r/(P-1)$ by $b^{r-e}$ with error $O(N^{-p+o(1)})$. The last equality gives $(D+b^{r-e})^2=M$, again by separation. In both cases $M$ being a rational square makes $\ell$ even, already excluded.

If $i=2$ then $B=b^j=N^{o(1)}$ and $j$ is odd by the square gap in part 7. Suppose $p>0$. Then $\ell$ is odd, so the previous binomial expansion, now divided by $\sqrt B$, gives
$$
       a=\sum_{r=0}^J u_r b^{(\ell-j)/2-er}
                            -\frac{1}{2\sqrt B}+O(N^{-\beta'})
$$
for some $\beta'>0$, since $a\sqrt B=c-1/2+O(b/c)$. The sum is rational with denominator $N^{o(1)}$. Its difference from $a+1/(2\sqrt B)$ cannot be this small. After clearing the subpower denominators the difference has a conjugate of subpower size, and it is nonzero by irrationality.

### 8.3. A moving conic for $i=2,p=0$

Here $B,P,b=N^{o(1)}$. On the projective conic in coordinates $[A:C:W]$
$$
       C^2-CW+bW^2-B A^2=0
$$
take the two points at $W=0$ and the distinct geometric zeros on the conic of
$$
                  (P-1)(C^2+bW^2)+AW .
$$
The conic is smooth since $B(4b-1)\ne0$, and the two infinity points are distinct. The second form does not vanish at either. Its affine zeros exist and number at most four, as substituting $A=-(P-1)(C^2+b)$ produces a quartic with nonzero leading coefficient. These marks form a Galois-stable set $\mathcal D$ of size at least three. Their logarithmic heights are $o(\log N)$ by the elementary polynomial root height bound applied to this quartic and then the formula for $A$. The defining conic also has height $o(\log N)$.

At $[a:c:1]$ the second form has value $P b^\ell$ by (10). A contact with an infinity point is impossible since the last coordinate is 1. Any other contact forces the rational prime below it to divide $P b^\ell$, since the second form has integral coefficients. Thus the truncated counting term of [Theorem C](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L201-L229) over $\mathbb Q$ is at most $\log b=o(\log N)$. The curve has genus zero and degree two. With $\eta=1/4$ the coefficient of the point height is at least $1/4$. The theorem would imply $h([a:c:1])=o(\log N)$, whereas $\log c\sim(\log N)/2$. This excludes the last case of (1).

**Conclusion.** Under the stated height hypotheses, only finitely many centers admit a four-vertex exceptional autonomous component in which the two smaller rows involve distinct larger primes. Together with [Theorem 12](FourTwoOutside.md) and [Theorem 87](FourSqrt.md) this leaves, for large centers, only shape A with a pure row from one of the two smaller labels to the other and with at least one label above $\sqrt N$. There is no effective upper bound here for the excluded centers. In particular this proof does not combine with the finite search to give exclusion at every $N$.

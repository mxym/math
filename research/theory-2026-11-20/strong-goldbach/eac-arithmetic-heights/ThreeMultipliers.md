# A uniform bound for three primes closed under the factors of hp+1

**Theorem 18 (conditional).** Let $P$ be a set of three distinct odd primes, $c=\max P$, and let $h$ be a positive even integer. Suppose that
$$
                     \operatorname{supp}(hp+1)\subseteq P
                     \quad(p\in P),                                 \tag{1}
$$
where the support denotes the set of prime divisors. Put $T_0(t)=t$, $T_{i+1}(t)=2^{T_i(t)}$ and $K=T_6(100001\cdot10^{15})$. Assuming [the rational effective abc estimate, Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L127-L138),
$$
                              hc\le K^{100000}.                      \tag{2}
$$
In particular the set of possible $(P,h)$ is finite, even as the alphabet itself varies. No connectivity or exponent bound is required in (1). The tower bound is far beyond practical enumeration.

**Application to six vertices.** Under the same hypothesis, take an EAC as in [Theorem 14](FourRowBalance.md) with six labels and let $F$ be the product of the three smallest. For each fixed $\epsilon>0$, at every sufficiently large center $N$ with $F\le N^{1/4-\epsilon}$ the three smallest labels and the multiplier $h$ must come from this single finite list. In particular, along any such sequence with its third label tending to infinity the assumed product inequality eventually fails. Indeed Theorem 14 gives (1) and its pairing formulas. The same conclusion holds under its more general four-row inequality. This leaves the problem of a possible fixed triple and unbounded exponents in $hN+1$. Equation (2) bounds neither $N$ nor those exponents.

## 1. A forced system of three equations

The largest prime $c$ cannot divide both smaller rows, since $c\nmid h$ if it divides either, and their labels differ by less than $c$. If it divides neither, the smaller primes $a,b$ have $ha+1=b^r$, $hb+1=a^s$ with $r,s\ge1$. Then
$$
                      a+b^{r+1}=b+a^{s+1}.
$$
By [Bożek, Theorem 3.7](https://arxiv.org/abs/1909.09900v1) on two-label components, this forces $\{a,b\}=\{3,13\}$, $h=56$ (see also the [two-label calculation](../EACFourLabels.md)). But $56c+1=3^i13^j\equiv9\bmod16$. Since $13\equiv-3\bmod16$ and the powers of 3 give $1,3,9,11$, this forces $j$ and $i$ even. If $56c+1=z^2$ then $c\mid z-1$ or $c\mid z+1$, implying $z\le57$ and $c\le58$. For primes $17,19,23,29,31,37,41,43,47,53$ the respective remainders after removing **all** factors 3 and 13 from $56c+1$ are
$$
                 953,355,1289,125,193,691,2297,803,2633,2969.
$$
There is no such third prime.

Name the source of the row containing $c$ by $u$ and the remaining prime by $v$. Since a prime never divides its own row, we have
$$
        hu+1=v^e c^f,\qquad hv+1=u^g,\qquad hc+1=u^i v^j,             \tag{3}
$$
where $f,g\ge1$, $e,i,j\ge0$, $i+j\ge1$. There is no assumed ordering of $u,v$.

## 2. Two cancellations and a uniform limit on f

Suppose $T=hc>K^{100000}$. Write $w(t)=\log t/\log T$ for $t>0$ and set
$$
                   H=w(h),\quad X=w(u),\quad Y=w(v),\quad Z=w(c).
$$
Thus $X,Y<Z$, $H+Z=1$. Put $d=10^{-5}$. Constants from 1 to $10^6$ have weight $<d$. In an identity between three coprime nonzero integers summing to zero with largest absolute value $M\le T^{10}$, the cited estimate with parameter $d$ gives
$$
             w(M)\le w(\operatorname{rad}(\text{product}))+12d.    \tag{4}
$$
Here and below the radical is taken on absolute values. If $M\le K$ this follows from $w(K)<d$. Otherwise use $w(M)/(1+d)\le w(\operatorname{rad})$. The extra error in replacing $w(ht+1)$ by $H+w(t)$ for $t=u,v,c$ belongs to $[0,d]$.

The coprime powers $u^{g+1}$ and $v^{e+1}c^f$ differ by $u-v$. Both exceed $huv$. Their combined support is $P$, so (4) gives
$$
                      H\le Z+\max(X,Y)+12d.
$$
It follows that $Z\ge(1-12d)/3$ and $fZ\le1+d$, whence $f\le3$.

The next cancellation removes the height of $c$ from the radical. From (3),
$$
 \frac{v^{e+fj+f+1}}{u^{g(f+1)+1-fi}}
   =\frac{(1+1/(hu))(1+1/(hc))^f}{(1+1/(hv))^{f+1}}.              \tag{5}
$$
We claim
$$
                         H\le\max(X,Y)+.001 .                      \tag{6}
$$
This is automatic if $H\le.001$. Otherwise put $m=\min(u,v)$. The quotient in (5) differs from one by at most $100/(hm)$ by bounding both products between 1 and $(1+1/(hm))^4$. In this case $h>T^{.001}$, so the denominator exponent on the left is positive, since the numerator is at least 3. The two integers on the left are coprime and unequal. Their maximum $M$ is less than $T^{10}$ since $v^e,v^j\le T+1$, $v\le T$ and $f\le3$, and the quotient is between $1/2$ and 2. Their nonzero difference has absolute value $\le100M/(hm)$. Applying (4) shows
$$
             w(M)\le X+Y+w(M)-H-\min(X,Y)+13d,
$$
proving (6). In particular $Z\ge.4995$, so $f\le2$.

## 3. Excluding the square of the largest label

If $f=2$, then $2Z\le H+X+d$ gives $X\ge3Z-1-d>.498$ and $H\ge Z-d$. Thus $gX\le1+d$ gives $g\le2$. We cannot have $g=1$, for then $u=hv+1>h$ and $hu+1<c^2$. So $g=2$ and $Y\ge2X-H-d>.495$, forcing $e=0$ in (3).

Now $hu+1=c^2$ gives $h>c>u$ and $hv+1=u^2$ gives $v<u$. If $i>0$, subtracting the last two rows modulo $u$ gives $c\equiv v\bmod u$. Then $u\mid v^2-1$ is impossible for the distinct odd primes $u>v$. If $i=0$, then $j\le2$ by $jY\le1+d$. But $v^2<c^2=hu+1<hc+1$. This excludes $f=2$.

## 4. First power, g at least two

We now have $f=1$. Assume $g\ge2$ so $2X\le H+Y+d$. With (6) this implies $X\le Y+.001+d$ and $H\le Y+.002+d$.

**Close weights, $X\ge Y-.01$.** Since $Z\le H+X+d$, we have $1\le2H+X+d$ and hence $Y>.33$, $X>.32$. Also $gX\le H+Y+d\le2X+.023$ so $g=2$. From $eY\le H+X-Z+d\le H+d$ and $iX+jY\le1+d$ we get $e\le1$, $i+j\le3$. Here $H\ge2X-Y-d>.30$. Thus (5) gives integers
$$
                       m=e+j+2\le6,\qquad n=5-i\in[2,5]
$$
with $|mY-nX|<d$. Since $|X-Y|\le.01$, we have $|m-n|Y\le d+5\cdot.01<Y$. Hence $m=n$. For $r>0$ and integer $m\ge1$, $|r-1|\le |r^m-1|$. Therefore (5) yields
$$
            |v-u|\le\frac{100u}{h\min(u,v)}\le100T^{.01-.30}<1,
$$
a contradiction.

**Separated weights, $X<Y-.01$.** Here $H\le Y+.001$. We get $e=0$ since $H+X+d<2Y<Y+Z$. In particular
$$
                 u<v<c=hu+1<u^g=hv+1,\qquad
                 u^i v^j=h^2u+h+1.                                 \tag{7}
$$
Since $1+d=H+Z+d\le2H+X+2d<3Y$, we have $j\le2$. Also $i<g$, for otherwise $u^g\mid c-v$, contradicting (7). Thus $j\ne0$ since $hc+1>hv+1$.

For $j=1$, we must have $i>0$ and $u^i>h$ by $c>v$. Write $t=(c-v)/u^i$, a positive integer by subtraction of the last two rows in (3). Then
$$
                  0<t<u,\qquad v=u^{g-i}+ht.
$$
By (7) we have $h\equiv-1\bmod u$ and $v\equiv1\bmod u$. Thus $t\equiv-1\bmod u$ and $t=u-1$. It follows from $hu+1>t u^i$ that $h>(u-1)u^{i-1}$ (as $h$ is integral and $v>1$). Hence $v>h(u-1)>u^i$ since $(u-1)^2>u$. On the other hand $v=hu+1-(u-1)u^i<u^i$ by $h\le u^i-1$. This contradicts the preceding inequality.

For $j=2$ and odd $i$, (7) puts the square $(u^{(i-1)/2}v)^2$ strictly between $h^2$ and $(h+1)^2$. For even $i$, including zero, put $z=u^{i/2}v$. Then $z^2=hc+1$ and $c\mid z-1$ or $c\mid z+1$. But $c=hu+1>h+2$, so $1<z<c-1$. This excludes $j=2$.

## 5. First power, g equal to one

Now $u=hv+1$, $u>v$, $c>u$. The first row gives $v^e<h$, since $c\ge u+2$. In particular $v^{e+1}<u$. If $i>0$ then $c\equiv v\bmod u$ again, whence $u\mid v^{e+1}-1$, impossible. Thus $i=0$, $hc+1=v^j$. It follows that $v-1\mid h$ because $c$ is prime and $c>v$. Consequently
$$
             Y\le H+d,\quad H+Y\le X\le H+Y+d,\quad
             1\le2H+X+d,\quad H>.249.                               \tag{8}
$$

Put $b=j+e+2$. Multiplying out $v^b=v^{e+2}(hc+1)$ gives
$$
                 v^b=u(u-1)^2+(u-1)v+v^{e+2}.                       \tag{9}
$$
This lies strictly between $(u-1)^3$ and $u^3$, since $v^{e+2}\le(u-1)v$ and $2v\le u-1$. To exploit the missing terms of a cube, recenter at $3u-2$:
$$
         (3u-2)^3-27v^b=9u-8-27(u-1)v-27v^{e+2}.                    \tag{10}
$$
The left terms are coprime since $3u-2=3hv+1$. The difference is nonzero and bounded by $100uv$ in absolute value. The two left terms and the difference are below $T^{10}$ in absolute value. By (4),
$$
               3X\le w((3u-2)\cdot3v\cdot100uv)+12d
                    \le 2X+2Y+13d.
$$
Thus $X\le2Y+.001$. By (8) we get $Y>.24$ and $2Y-d\le X\le2Y+.001$. The interval for (9) shows $3X-d\le bY\le3X$ (use $u/(u-1)\le2$). Hence $|b-6|Y\le.004<Y$, forcing $b=6$. This makes $v^b$ a cube strictly between consecutive cubes, impossible.

This proves (2). Only three uses of the rational height estimate were made, on the first difference, the quotient (5) and the recentered cubic (10). A direct arithmetic check of the identities and the numerical margins is available in [check_three_multipliers.py](check_three_multipliers.py).

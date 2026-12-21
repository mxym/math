# Finiteness when the three smaller labels have mixed rows

**Theorem 13 (conditional).** Assuming the rational $abc$ inequality, only finitely many even centers $N$ admit a four-vertex exceptional autonomous component of [Bożek's graph](https://arxiv.org/pdf/1909.09900) in which the three smallest labels all have mixed rows. The row of the largest label may be mixed or a pure power. Both the labels and the exponents may vary. The proof uses Bożek's two-prime classification in one exact equality case.

We use [OpenAI, *The abc conjecture*, Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L127-L138) as a hypothesis. The unconditional searches reach [$10^{27}$ for four mixed rows](FourAllMixed.md) and [$10^{16}$ in general](FourAll.md). There is no assertion that those searches cover the remaining finite set.

## 1. A quotient involving all rows except the first

Suppose $N\to\infty$. By [the elementary reduction, Section 2](FourAllMixed.md), for distinct odd primes $\max(a,b)<c<d$ we have
$$
 U_a=b^e d^f,\qquad U_b=a^g c^h,\qquad
 U_c=a^i b^j,\qquad U_d=a^k b^\ell c^m,\qquad U_t=N-t.         \tag{1}
$$
Here $e,f,g,h,i,j\ge1$ and $k,\ell,m\ge0$ with $k+\ell+m\ge2$. Indeed $d$ divides a unique row, with source $a$. The two remaining smaller labels $b<c$ must each use $a$ and the other one. This gives $a\mid c-b$ and $a<c$, and then $c$ cannot divide $U_a$. The three mixed rows suffice for this reduction and for
$$
 c=a+b+tab\quad(t\ge1),\qquad b\mid a^{g+h-1}-1.              \tag{2}
$$
All four rows belong to $(2N/3,N)$. Take subsequences with the zero pattern fixed and with all the log ratios under consideration converging. Write $w(M)=\lim\log M/\log N$ for a positive quantity. Use
$$
 x=w(a),\quad y=w(b),\quad z=w(c),\quad \delta=w(d),\quad
 p=w(P),\quad q=w(Q),\qquad P=b^e,\quad Q=a^g.
$$
We keep $p,q$ separate because a zero weight can be multiplied by an unbounded exponent.

For distinct positive integers $V,W\le N^{O(1)}$, [rational separation](MovingHalf.md) gives
$$
  0\le\limsup\frac{\log\big(\operatorname{rad}(VW)
                      |V-W|/\max(V,W)\big)}{\log N}.            \tag{3}
$$
This follows by dividing out the gcd and then sending the arbitrary fixed $abc$ error to zero. For a rational quotient we use the reduced numerator and denominator.

Since $z\ge x+y$, applying (3) to $U_b,U_c$ gives $1\le x+y+2z\le3z$. Consequently $f,h,m$ are bounded. Fix them. If $h\ge3$, then $q+(h-2)z\le x+y\le z$. This forces $h=3$, $q=x=0$, $z=y>0$, contrary to $y\le q+(h-1)x$ from (2). Thus $h\le2$.

The useful quotient is
$$
 R=\left(\frac{U_d}{U_c}\right)^h
   \left(\frac{U_c}{U_b}\right)^m
   =a^{h(k-i)+m(i-g)} b^{h(\ell-j)+mj}.                       \tag{4}
$$
Both ratios are strictly below 1, so $0<R<1$. Its reduced numerator and denominator are at most $N^{h+m}$. We have $1-R=O(d/N)$, even for $m=0$. By (3),
$$
  1-\delta=p+(f-1)\delta\le x+y\le z\le\delta.               \tag{5}
$$
If $f\ge2$ then $p=y=0$, $f=2$ and $x=z=\delta=1/2$. This forces $g=h=1$ by $1=w(U_b)\ge(g+h)x$. But then $b\mid a-1$ and $P d^f=ac+b-a<ac<d^2$. Hence $f=1$.

If $k>0$, the identity $U_d=a+(P-1)d$ gives $a\mid P-1$. If $m>0$ then $d\equiv b\bmod c$, so $c\mid a+(P-1)b$ and $P>a$ by (2). Thus **except when $U_d$ is a pure power of $b$** we have
$$
       \max(x,y)\le p\le x+y,\qquad \delta=1-p,\qquad
       1=q+hz,\qquad 1-R=O(1/P).                              \tag{6}
$$

**A consequence when $x,y>0$, valid also for the pure power of $b$.** All exponents in (1) can then be fixed. Every fixed monomial $a^I b^J$ of weight zero is $1+O(1/P)$. Indeed $(I,J)$ and the nonzero exponent vector of $R$ are both orthogonal to $(x,y)$, so the monomial is a fixed real power of $R$, and $1-R=O(d/N)=O(1/P)$. In particular $x=y>0$ is impossible. It gives $|a-b|=O(b/P)=O(1)$, whereas (2) forces the unbounded prime $b$ to divide the bounded nonzero integer $(a-b)^{g+h-1}-1$. The difference is even and nonzero.

## 2. Two rows supported on $a,b$ alone

Suppose $m=0$ and $k>0$, so $a\mid P-1$. We first exclude two boundary cases used below. Their proofs only need $m=0$ and the indicated weights, so we can use them also in Section 4. Put
$$
       1<\frac{U_c}{U_d}=a^{i-k}b^{j-\ell}=1+O(1/P).           \tag{7}
$$
The two exponent differences are nonzero and of opposite signs, since the quotient is in $(1,3/2)$.

* If $z=y>0$, then $x=0$ and $p=y$. Write $c=bL+a$ with $L=1+ta>1$, $\gcd(L,a)=1$ and $L=N^{o(1)}$. From $U_c/U_b=1+O(c/N)$ and $\delta\ge z$,
$$
 a^{i-g}b^{j-h}=L^h(1+O(N^{-y+o(1)})).
$$
Raise this to $j-\ell$ and divide by (7) to the power $j-h$. These exponents are bounded since $y>0$. We obtain a power of $a$ equal to $L^{h(j-\ell)}$ up to a relative error $O(N^{-y+o(1)})$. Both rational numbers have numerator and denominator $N^{o(1)}$, so they agree exactly for large $N$, by cross multiplication. This contradicts coprimality and $L>1$.
* If $z=x>0$, then $y=0$ and $p=x$. Now $c=aL+b$ with $L=1+tb>1$ coprime to $b$ and $L=N^{o(1)}$. We obtain $a^{i-g-h}b^j=L^h(1+O(N^{-x+o(1)}))$. Raise to $i-k$ and divide by (7) to the power $i-g-h$. Both exponents are bounded. The identical height argument gives an impossible equality of a power of $b$ with $L^{h(i-k)}$.

### 2.1. The case $h=1$

Here $b\mid Q-1$. Eliminate the two large labels exactly:
$$
 (Q-1)P U_d-(P-1)Q U_c=(Q-1)a-(P-1)b.                          \tag{8}
$$
The product of the two left terms has radical at most $(P-1)(Q-1)$, since these factors already contain both small primes. For nonzero right side, (3) implies
$$
       1\le\max(q+x,p+y)=\max(1-z+x,1-\delta+y).
$$
Thus $z=x$ or $\delta=y$. The second implies $z=y$ as well. Both have positive $z$, so Section 2 excludes them.

If the right side is zero then $a^{g+1}-a=b^{e+1}-b$. At the even center $a+b^{e+1}=b+a^{g+1}$ the two primes form a closed component. By [Bożek, Theorem 3.7](https://arxiv.org/pdf/1909.09900), they are $3,13$ and that center is 2200. In particular $P=56a+1$, $Q=56b+1$. As in [the coincident case of the earlier four-label proof](../EACFourLabels.md), $W=56N+1$ has prime support in $\{3,13\}$ because $P U_d=aW$. Since $W\equiv1\bmod16$ and $13\equiv-3\bmod16$, its two exponents are even (the subgroup generated by 3 modulo 16 omits $-1$ and has order 4). Then $56d+1=W/P$ is a square as $P$ is 169 or 729. For $56d+1=v^2$, the prime $d$ divides $v-1$ or $v+1$, impossible as $d>v+1$ for large $d$.

### 2.2. The case $h=2$

In the identity
$$
                P U_d-(P-1)U_c=(P-1)c+a
$$
the product of the left terms has radical at most $b(P-1)$. Hence (3) gives $1\le y+p+z$, or $q+z\le y+p$. Since $z\ge x+y$ this implies $x\le q\le p-x\le y$. If $x=y=0$, the inequality $q+z\le y+p$ already fails. The positive equality case was excluded after (6), so $x<y$. Then $p\le x+y<2y$ forces $e=1$. By (2),
$$
       y\le q+x,\qquad q+z\le2y,\qquad z\ge x+y .
$$
All three are equalities. If $x=0$ this is the boundary $z=y$. Otherwise the weight-zero monomial $a^{g+1}/b$ tends to 1 by (6) and its consequence. But $(a^{g+1}-1)/b$ is a positive even integer, a contradiction.

## 3. The last row also contains $c$

Suppose $m\ge1$. Put
$$
 D=(d-b)/c,\quad H=(a+(P-1)b)/c .
$$
Both are positive integers by (1), $D$ is even, and $H\equiv1\bmod b$ by (2). We have
$$
 a^g c^{h-1}=H+P D,\qquad
 a^k b^\ell c^{m-1}=H+(P-1)D.                                 \tag{9}
$$
Since $P>a$, the weight of $a+(P-1)b$ is $p+y$. Hence $z\le p+y$ and $w(H)\le p-x\le y$.

### 3.1. The case $y=0$

Here $p=x=z>0$. Write $c=b+aL$ with $L=1+tb>1$, $\gcd(L,b)=1$. Both $H,L$ have weight zero. The identity defining $H$ gives
$$
  F=(HL-1)/b\in\mathbb Z_{>0},\qquad P=1+H+aF,\qquad
  \gcd(L,F)=1.
$$
Thus $F=N^{o(1)}$ as well. Fix $g,h,i$, set $n=g+h-i\ge0$ using $ix\le1=(g+h)x$. We have
$$
 b^j=a^{g-i} c^h\frac{U_c}{U_b}
     =L^h(P/F)^n(1+O(N^{-x+o(1)})).
$$
Indeed $c/(aL)=1+b/(aL)$, $aF/P=1-(1+H)/P$, and $1-U_c/U_b=O(c/N)$ with $1-z\ge x$. Therefore $b^{j-en}F^n$ and $L^h$ have ratio $1+O(N^{-x+o(1)})$. Both have numerator and denominator $N^{o(1)}$, including when $j-en<0$, so this is exact equality eventually. It contradicts $L>1$ and $\gcd(L,bF)=1$.

### 3.2. The case $y>0$ forces $H=1$

If $H>1$ then $H\ge2b+1$ by its oddness and congruence. We get $w(H)=y$, $p=x+y$ and $z=x+y$. For $x=0$ this gives $P=b$. For $x>0$ it gives $x=(e-1)y$, so $a/b^{e-1}\to1$ by the consequence of (6). In both cases
$$
 H< P/a
$$
by $c>ab$ and $P>a$ together with $c=a+b+tab$ (equivalently $Pc-a(a+(P-1)b)>0$). In the first case $P/a\le b/3$, in the second $P/a\sim b$. Neither permits $H\ge2b+1$.

Thus $H=1$. As $a\mid c-b$, the equation $Hc=a+(P-1)b$ gives $a\mid P-2$. Hence $k=0$. If $\ell>0$ then $b\mid U_d,U_a$, so $d\equiv a\equiv c\bmod b$ and $D\equiv1\bmod b$. By parity $D>b$. In general $D\ge2$ suffices for
$$
 c=b^{e+1}+a-b,\qquad c/N=O(1/P).                              \tag{10}
$$
If $x>y$, all exponents can be fixed and $c/b^{e+1}\to1$ since $p\ge x$ and $y>0$. The expression $a^{g-i}b^{(e+1)h-j}$ has weight zero, hence is $1+O(1/P)$. Since $U_b/U_c=1+O(1/P)$, we obtain $(c/b^{e+1})^h=1+O(1/P)$. This would give $a-b=O(b)$, impossible. The case $x=y>0$ was excluded after (6).

### 3.3. The last case $0\le x<y$

We have $e=1$ by (6). If $\ell=0$ then $m\ge2$, and $D=(c^{m-1}-1)/(b-1)$ by (9). For $m=2$ this is $b+(a-1)/(b-1)$, impossible since $1<a<b$ eventually. For $m>2$ we have $D>b$ eventually. Thus in all remaining cases $D>b$, giving $c/N=o(1/b)$. Put $C=c/b^2=1-1/b+o(1/b)$. Define
$$
 \begin{aligned}
 X&=a^{g-i}b^{2h-j}=(U_b/U_c)C^{-h}, &
 \log X&=h/b+o(1/b),\\
 Y&=a^i b^{j-\ell-2m}=(U_c/U_d)C^m, &
 \log Y&=(1-m)/b+o(1/b).
 \end{aligned}                                                  \tag{11}
$$
The estimates follow from (10) and $d=(N-a)/b$. In particular $X>1$. As $X^i/Y^{g-i}$ is a power of $b$ and its logarithm is $O((\log N)/b)=o(1)$, it equals 1 eventually. Thus $g\ne i$ and
$$
                  \frac{\log Y}{\log X}=\frac{i}{g-i}.          \tag{12}
$$

For $m=1$, the left side tends to 0. But $Y\to1$ and $a^i\ge3$ imply $j-\ell-2m\le-1$. Hence $i\log a\ge\log b+o(1)$, whereas $|g-i|\log a\le\log N$. The absolute value of the right side has positive lower limit.

For $m\ge2$, (9) with $H=1$ implies $h=1$, since otherwise $c$ divides both $1+bD$ and $1+(b-1)D$ and hence 1. Now $a^g=1+bD>b^2>c$. We must have $i<g$, since otherwise $a^g\mid U_b-U_c=c-b$. Thus (12) has positive right side but its left side tends to $(1-m)/h<0$.

## 4. The last row is $b^\ell$

Here $k=m=0$. The inequalities in (7) give $\ell>j$, and
$$
  (P-1)d=b^\ell-a,\qquad b^j\mid(P-1)c+a.                     \tag{13}
$$
The divisibility follows from $P U_d-(P-1)U_c=(P-1)c+a$. We have $a>P$. Indeed $a\equiv b^{\ell\bmod e}\pmod{P-1}$. If $a<P$, the odd prime $a$ would equal the representative on the right, either 1 or a power of a different prime. Equality $a=P$ is impossible too. Thus $y\le p\le x$.

### 4.1. The case $h=2$

By (3) applied to $P U_d-(P-1)U_c=(P-1)c+a$, now with radical at most $ab(P-1)$, we have $q+z\le x+y+p$. Since $q\ge x$, $z\ge x+y$ and $p\le x$, equality holds throughout. In particular $x=p=q>0$, $g=1$ and $z=x+y$. If $y=0$ the second boundary argument in Section 2 applies. If $y>0$, the monomial $a/P$ has weight zero, so $a-P=O(1)$ by Section 1. This contradicts $b\mid a^2-1$, since $(a-P)^2-1$ is bounded and nonzero.

### 4.2. The case $h=1$

In (8) the right side is positive as $Q\ge a>P\ge b$. The radical of the product of the left terms is at most $a(P-1)(Q-1)$ since $b\mid Q-1$. Now (3) gives $1\le 2x+q$, or $z\le2x$. Hence $x>0$ and $y<x$ by Section 1. Fix $g,i$.

If $g\ge2$ and $i<g$, then
$$
 b^j=((a^g-1)c+b)/a^i>(a-1)c>(P-1)c+a,
$$
contrary to (13). For $i\ge g\ge2$ we have $a^g\mid c-b$, so $gx\le z\le2x$, giving $g=2$, $z=2x$. Write $c=b+a^2 F$ with $F>0$ of weight zero. Equations (1) give
$$
                   a^{i-2} b^j=c-F=b+(a^2-1)F.
$$
For $i>2$ we get $a\mid b-F$, impossible as $b,F=o(a)$ and $b\nmid F$ by $c\equiv a\bmod b$. For $i=2$, (13) gives $b^j\mid(P-1)F+a$, impossible since $b^j=c-F$ has weight $2x$ and the positive right side has weight at most $x$.

### 4.3. The additional case $g=h=1$

This case can arise in the initial reduction when the last row is pure. Here
$$
       a^i b^j=(a-1)c+b,\qquad b\mid a-1.
$$
We must have $j>1$, since $j=1$ would give $c=b(a^i-1)/(a-1)$ divisible by $b$. Also $a-1\mid b^j-b$, so $b^j\ge a-1+b>a$. Since $1=x+z\le3x$ we have $i\le2$, using $a^{i+1}<a^i b^j<N$ along the sequence.

Divide (8) by $(a-1)b^j$ and use the geometric sum:
$$
 b^{e+\ell-j}=(P-1)\sum_{r=0}^i a^r+
  \left(\frac{P-1}{a-1}+\frac{a-(P-1)b/(a-1)}{b^j}\right).
$$
Each fraction in parentheses belongs to $(0,1)$, so their sum is the integer 1. Reducing modulo $b$, using $a\equiv1\bmod b$, gives $b\mid i$. This contradicts $1\le i\le2$ for an odd prime $b$. This completes the proof of Theorem 13.

## Scope

The proof combines three rows through the two ratios in (4) and uses the first row to control $d/N$. Its height input is just (3). It gives no lower bound for the tensor score on arbitrary components. The [companion checks](check_four_bounds.py) test the elimination identities and selected exponent inequalities. They do not establish the limiting arguments or verify the assumed $abc$ input.

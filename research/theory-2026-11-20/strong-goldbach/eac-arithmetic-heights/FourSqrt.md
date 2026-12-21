# A four-label component must cross the square-root boundary

**Theorem 87.** Assume the rational $abc$ bound, for instance [OpenAI, Theorem A](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L127-L138). At every sufficiently large even center $N$, any four-vertex exceptional autonomous component of [Bożek's graph](https://arxiv.org/pdf/1909.09900) contains a prime **strictly larger than $\sqrt N$**. This allows any number of pure rows, with no bound on multiplicities. In particular the largest prime can occur only to the first power.

For four pairwise coprime odd integer labels all at most $\sqrt N$ satisfying the same closed, strongly connected equations, this implies a composite label for sufficiently large $N$, hence $S\ge1$ under the local functional rules of [Theorem 6](PrimeTensor.md). The conclusion does not exclude components with larger labels or give a finite cutoff covered by [Theorem 11](FourAll.md).

## 1. Two configurations and a common inequality

Suppose on the contrary there is an unbounded sequence with all labels $\le\sqrt N$. Write $U_v=N-v$. Each $U_v$ is a product of at least two of the four primes counted with multiplicity, never using $v$. Since $N-\sqrt N\le U_v<N$, the four rows have **different squarefree parts**. Indeed two positive multiples of squares with the same squarefree part $q$ would be separated by at least $2\sqrt{q(N-\sqrt N)}>\sqrt N$ for large $N$. This also excludes any common divisor greater than one of the entries of a nonzero difference of two exponent rows. If that divisor is $r\ge2$, strip their common monomial $G$ to get $G u^r,G v^r$ with gap at least $rG^{1/r}(N-\sqrt N)^{1-1/r}>\sqrt N$.

As in [the four-label search](FourAll.md), call the smaller primes $a,b$ in an order chosen below. The possibility that one row uses both larger primes is already finite by [Theorem 12](FourTwoOutside.md). We therefore have one of two shapes.

* **A.** One small row is supported entirely on small labels. Then
$$
 U_a=b^e,\quad U_b=a^g R^h,\quad U_R=a^i b^j S^f,\quad
 U_S=a^k b^\ell R^m,\qquad \max(a,b)<\min(R,S).
$$
Here $e\ge3$, $h,f\ge1$. A square $b^2=N-a$ would make $b$ the largest label, as any larger integer would have square exceeding $N$. Strong connectivity forces the path from $b$ to $R$ and from $R$ to $S$. If $m>0$ then $R\mid S-b$, so $R<S$.
* **B.** The two small rows use different larger labels. Then
$$
 U_a=b^e d^f,\quad U_b=a^g c^h,\quad U_c=a^i b^j,\quad
 U_d=a^k b^\ell c^m,\qquad \max(a,b)<c<d .
$$
Here $h,f\ge1$. Indeed a large label cannot divide $b-a$, and the largest cannot divide $c-a$. Throughout the proof unspecified exponents can be zero, subject to row degree at least two.

Pass to subsequences on which supports are fixed and logarithmic weights $w(P)=\lim\log(P)/\log N$ exist for the finitely many quantities used. Put $x=w(a), y=w(b)$ and $r=w(R),s=w(S)$ in A, $z=w(c),t=w(d)$ in B. Products of a weight zero and a varying exponent are not evaluated by multiplication. By [rational separation](MovingHalf.md#1-a-quantitative-separation-estimate), a nonunit ratio of positive integers $\le N^{O(1)}$ within $N^{-\gamma+o(1)}$ of one has reduced radical of weight at least $\gamma$.

In A, comparing $U_a,U_b$ gives $1\le x+y+r+\max(x,y)\le4r$. Thus $h,m$ are bounded. Form
$$
         (U_S/U_a)^h(U_a/U_b)^m.
$$
This uses only $a,b$. It is not one. If $m\le h$ this follows from $U_S<\min(U_a,U_b)$, and if $m>h$ the exponent of $b$ is $h\ell+e(m-h)>0$. Hence
$$
                 x+y\ge1-s\ge1/2 .                                  \tag{1}
$$
In B comparing $U_b,U_c$ gives $1\le x+y+2z\le4z$, so again $h,m$ are bounded. The ratio
$$
         (U_d/U_c)^h(U_c/U_b)^m
$$
uses only $a,b$ and is strictly below one. Thus
$$
                 x+y\ge1-t\ge1/2 .                                  \tag{2}
$$

## 2. The two small weights in A

If $x<1/6$ then $y>1/3$, impossible by $e\ge3$. If $y<1/6$ then $x>1/3$ and $g+h=2$ for large $N$. The case $g=h=1$ gives $N=aR+b<R^2$ since $b<R$ and $R-a\ge2$. Thus $U_b=R^2$ and $R$ is the largest label. In particular $m=0$. We have $U_S=a^k b^\ell$ with $k>0$ because it differs from $U_a$ but has comparable size. Then $b^\ell\mid S-a$ since $b^\ell\le U_S<U_a$. It follows that
$$
              a^k\ge\frac{N-S}{S-a}>S ,
$$
using $N\ge S^2$ and $a>1$. Consequently $k\ge2$ and $x>1/3$ forces $k=2$. But the squarefree parts of $R^2,b^e,a^2 b^\ell$ all belong to $\{1,b\}$, a contradiction. Hence $x,y\ge1/6$.

## 3. The two small weights in B

If $y<1/6$, then $x>1/3$, so $g+h=2$. Neither $N=ac+b<c^2$ nor $N=c^2+b<d^2$ is possible. Similarly, if $x<1/6$ then $y>1/3$, $e+f=2$, and $N=bd+a<d^2$ is impossible. We must have
$$
        N=d^2+a,\quad y>1/3,\quad z\ge y,\qquad h\in\{1,2\}.
$$
All rows lie in $(d^2-d,d^2]$. The sizes give $j\le2$ and $\ell+m\le2$.

### 3.1. The case $h=1$

Here $a^g=(d^2+a-b)/c>d$. If $i\ge g$, then $a^g\mid c-b$, impossible. Similarly $k<g$. Thus $a^i<d$ and $a^k<d$ by divisibility into $c-b$ and $d-b$ respectively, including the exponent-zero cases. We must have $j=\ell+m=2$, since otherwise at least one of $U_c,U_d$ is $\le(d-1)(d-2)<d^2-d$.

The squarefree parts of $U_a,U_c$ force $i$ odd. Neither $\ell,m$ can be even, since if both were even the squarefree part of $U_d$ would be $1$ or $a$. Therefore $\ell=m=1$. From $a^i b^2>a^k b c$ we have $i>k$, and $k\ge1$ because $bc<d^2-d$. So $i\ge3$. If $x>0$ then $1\ge3x+2y\ge1+x$ by (2), a contradiction.

If $x=0$, then $y=z=1/2$, $a^i,a^k=N^{o(1)}$ and $D=(d-b)/c$ is a positive integer of size $N^{o(1)}$ since $c\mid U_b,U_d$. The ratios of the four rows equal $1+O(1/d)$, so
$$
         a^{i/2}=d/b+O(N^{-1/2+o(1)})
              = 1+D a^{i-k}+O(N^{-1/2+o(1)}).
$$
Here $c/b=a^{i-k}(1+O(1/d))$ follows from $U_c/U_d$. Squaring gives equality of the two squares for large $N$, impossible for odd $i$ and prime $a$.

### 3.2. The case $h=2$

The squarefree parts of $d^2,a^g c^2,a^i b^j$ force $g,j$ odd, so $j=1$. Then $a^i=U_c/b>d$. If $\ell+m\le1$ then $a^k=U_d/(b^\ell c^m)>d$ as well, contradicting $a^{\min(i,k)}\mid d-c$. Thus $\ell+m=2$, and again $\ell=m=1$ by squarefree parts.

If $x>0$, (2) gives $1=gx+2z\ge1+(g-2)x$, so $g=1$. We have $z=(1-x)/2<1/2$. As $U_b/U_d=a^{1-k}c/b>1$, $k\ge2$ would imply $c>ab$, impossible since $x+y\ge1/2$. Also $k=0$ is impossible since $bc<d^2-d$. Hence $k=1$, giving
$$
            1<c/b=U_b/U_d=1+O(1/d).
$$
This says $c-b=O(b/d)=o(1)$, impossible since $y\le z<1/2$.

If $x=0$ then $y=z=1/2$, both $a^g,a^k=N^{o(1)}$, and $D=(d-b)/c$ is again a positive integer of size $N^{o(1)}$. The ratios $U_a/U_b$ and $U_d/U_b$ give
$$
             a^{g/2}=d/c+O(N^{-1/2+o(1)})
                      = D+a^{g-k}+O(N^{-1/2+o(1)}).
$$
The rational on the right has denominator $N^{o(1)}$. After squaring and clearing denominators the difference is an integer of absolute value $o(1)$, contradicting odd $g$. Thus $x,y\ge1/6$ also in B.

## 4. Nine rational signatures

All four weights are now at least $1/6$, so every row degree is at most six eventually. Fix the exponent matrix $A$ on a subsequence. It is invertible in both cases. In A the exponent $hk-gm$ of $a$ in the ratio for (1) cannot vanish. Otherwise the ratio would be a power of $b$ tending to one but different from one. This nonzero coefficient, together with $ey=1$, determines $x,y$, then the two remaining equations determine $r,s$. In B the ratio for (2) has exponent vector
$$
         (hk-mg-(h-m)i,\ h\ell-(h-m)j)
$$
on $a,b$. This vector is nonzero and orthogonal to $(x,y)$. Since $ix+jy=1$, the equations on $x,y$ are independent. Then $z,t$ are determined. These arguments give full rank of the linear systems $A w=\mathbf 1$.

The exact log equations now yield $X_i=N^{w_i}(1+O_A(N^{\max w-1}))$ at each of the four labels. In addition to Sections 1–3 use these filters for each pair of rows $i,j$.

1. With $t=\max(w_i,w_j)$, the weighted degree of the common monomial is **strictly** below $t$. Indeed it divides the difference of the two distinct odd labels, which is a nonzero even multiple of that odd monomial. Its absolute value is at most $(1+o(1))N^t$.
2. The sum of weights on columns in which the two rows differ is at least $1-t$ by rational separation after cancelling the common monomial.
3. The least common positive multiple of $w_i,w_j$, namely $w_i$ times the denominator of $w_i/w_j$ in lowest terms, is at least $1-\max w$. Otherwise corresponding powers of two different primes would differ by $o(1)$.

[The exact enumeration](check_four_sqrt.py) loops through the indicated rows, solves $A w=\mathbf 1$ by substitution, and uses these filters, the pairwise exponent condition of Section 1 and the order restrictions. It allows extra cases by omitting some connectivity tests. The survivors below are given row by row, in column order $(a,b,R,S)$ or $(a,b,c,d)$. The last three columns refer to Section 5.

| Shape | Matrix | $D$ | Height | First order |
|---|---|---:|---:|---:|
| A | `0300 0020 1101 5000` | 30 | 42 | 1 |
| A | `0300 1020 0002 3100` | 18 | 16 | 2 |
| A | `0300 1020 1101 4000` | 24 | 26 | 4 |
| A | `0400 2010 1101 0120` | 16 | 11 | 1 |
| A | `0500 0020 1101 3000` | 30 | 41 | 1 |
| B | `0002 1020 0300 3100` | 18 | 15 | 3 |
| B | `0002 1020 3100 0210` | 26 | 24 | 2 |
| B | `0002 1020 3100 0300` | 18 | 14 | 1 |
| B | `0002 2010 1300 0120` | 26 | 28 | 1 |

## 5. Excluding the nine by rational Taylor coefficients

Use the [positive-branch expansion](../EACPositiveBranchJets.md). Put $D=\operatorname{lcm}_i\operatorname{den}(w_i)$, $d_i=Dw_i$, $v=N^{-1/D}$ and $Y_i=v^{d_i} X_i$. Then
$$
       \prod_j Y_j^{A_{ij}}+v^{D-d_i}Y_i=1 .
$$
At $v=0,Y=\mathbf 1$ the Jacobian is $A$. The analytic implicit-function theorem supplies a unique branch and the log estimate puts every sufficiently large realization on it. The coefficient at each positive degree solves a linear system with matrix $A$ and rational right side determined by the previous degrees.

For every monomial $X^\alpha$ of height $H=\sum d_i\alpha_i\le44$ expand $v^{44-H}Y^\alpha$ through degree 50. Process these columns by rational elimination in increasing height. If a new column after subtracting earlier rational multiples starts in degree $44+j$ with $j>0$, then some rational polynomial $P(X)$ has
$$
                   P(X)=c v^j+O(v^{j+1}),\qquad c\ne0 .
$$
Clearing denominators gives a nonzero integer tending to zero along the putative subsequence. The last table column shows $j$ for each first such certificate. The script independently substitutes the computed series into all equations before the column elimination. It uses only rational arithmetic and the Python standard library.

```sh
python3 -B -O check_four_sqrt.py
```

All nine cases yield the contradiction. Together with Theorem 12 this proves Theorem 87. $\square$

## 6. Further reduction when the larger labels are reached separately

Keep shape B of Section 1, but now allow $d>\sqrt N$ as required by Theorem 87. In this shape we can exclude an additional pure row even when $c$ and $d$ are both above the square-root threshold.

**Claim.** Under the same rational $abc$ assumption, sufficiently large centers of shape B must have $h\ge2$ and $i\ge1$. In particular $c<\sqrt N$, and either $g=0$ or $j=0$ by [Theorem 13](FourMixedBounds.md).

Write $P=b^e$, $Q=a^g$. We have $f=1$, $e\ge1$ and $P<\sqrt N$. For $h=1$, the case $j=0$ is impossible by [the residue argument for branch 4](FourAll.md#branch-4-no_b), and if $i\ge1$ then the three smaller rows are mixed, covered by Theorem 13. Thus it suffices to exclude $i=0$ with arbitrary $h$. In that case $g>0$ since otherwise $b,c$ are closed. We have
$$
       N=a+P d=b+Q c^h=c+b^j=d+a^k b^\ell c^m .
$$
Since $b^j=N-c>2N/3$ we have $j>e$. Thus $P\mid c-a$, $c\ge a+2P$, and $b\mid a^{g+h-1}-1$ by comparing $N$ modulo $b$. Use the same limiting weights, now with $p=w(P),q=w(Q)$. We still have $z\ge1/4$ and $h,m$ bounded from the comparison of $U_b,U_c$. The ratio used for (2) is strictly below one, and within $O(d/N)=O(1/P)$ of one. It follows that $p\le x+y$, also trivially if $p=0$. When $x,y>0$ all exponents are fixed on a subsequence, and every fixed monomial in $a,b$ of weight zero is $1+O(1/P)$, since its exponent vector is proportional to the nonzero vector of this ratio.

### 6.1. If $m>0$

Then $c\mid d-b$, so $c\mid a+(P-1)b$. The quotient is positive, less than $b$ since $c>a+P$, and congruent to $1\bmod b$ since $c\equiv a\bmod b$. Thus
$$
           c=a+(P-1)b,\qquad e=1,\qquad c=a+b^2-b .
$$
The middle equality follows from $P\mid c-a$. If $k>0$ then $a\mid b-1$ by $a\mid U_d=a+(b-1)d$. But this implies $a\mid c$. Hence $k=0$. For the positive even integer $D=(d-b)/c$ we get
$$
        D c=b^{j-1}-1,\qquad Q c^{h-1}=1+bD,\qquad
             b^\ell c^{m-1}=1+(b-1)D .                              \tag{10}
$$
In particular $j\ge4$, because $2c>b^2-1$. If $m=1$ then $D=(b^\ell-1)/(b-1)$ with $\ell\ge2$. The order of $b$ modulo $D$ is exactly $\ell$ since $D>b^{\ell-1}-1$. Thus $\ell\mid j-1$, and $c=(b^{j-1}-1)/D$ is divisible by $b-1$, impossible by parity. If $m,h\ge2$, subtraction in (10) gives $c\mid D$, incompatible with $c\mid1+bD$. We are left with $m\ge2,h=1$.

Here $y>0$. Otherwise $x=z>0$, $g$ is bounded and $c$ divides the nonzero odd integer $1+(b-1)(b-b^2)^g$ by (10) and $a\equiv b-b^2\bmod c$. That integer has weight zero, a contradiction. With $y>0$, fix $j$ and $\ell$. If $x\ge2y$ then $z=x>0$ and
$$
           1=(g+1)z=jy=\ell y+m z .
$$
But $b^j=U_c<U_b=a^g c<c^{g+1}$ and $b^\ell c^m=U_d<U_c=b^j$. They require simultaneously $c>b^{j/(g+1)}$ and $c<b^{(j-\ell)/m}$ with equal exponents. If $x<2y$, then $z=2y$, $j=\ell+2m$, and $U_d<U_c$ gives $c<b^2$, hence $a<b$. The possibility $x=y>0$ forces $a/b=1+O(1/b)$ by the monomial observation, impossible since the unbounded prime $b$ divides $(a-b)^g-1$ and $a-b$ is bounded, even and nonzero. Thus $a=o(b)$. But
$$
   \frac{U_d}{U_c}=(c/b^2)^m=1-m/b+o(1/b),\qquad
   \frac{U_d}{U_c}=1-\frac{d-c}{b^j}=1-1/b+o(1/b)
$$
by $d=(N-a)/b$ and $j\ge4$. This contradicts $m\ge2$.

### 6.2. If $m=0$

Here $k>0$, since two distinct powers of $b$ cannot be the two rows $U_c,U_d$. Hence $a\mid P-1$ and $x\le p\le z$. First suppose $h\ge2$. The identity
$$
               P U_d-(P-1)U_c=(P-1)c+a
$$
has left product radical at most $b(P-1)$. Rational separation gives $1\le y+p+z$, so
$$
                     q+(h-1)z\le p+y .                              \tag{11}
$$
Since $y\le p\le z$, $h\ge3$ forces $q=x=0$ and $p=y=z>0$, contrary to $b\mid a^{g+h-1}-1$. Thus $h=2$ and $x\le q\le y$. In particular $y>0$ by $p\le x+y$ and (11). Now $e\le2$, and $e=2$ forces $x=y$ and $|a-b|=O(b/P)=o(1)$ by the monomial observation. So $P=b$. As $a\mid b-1$ and $b\mid a^{g+1}-1$, the quotient $(a^{g+1}-1)/b$ is $-1\bmod a$, hence at least $a-1$. Thus $b\le(3/2)Q$. It follows that $q=y=z$ by (11), giving $j=3$. But $Q c^2>(2b/3)(2b)^2$ and $U_c=b^3$, impossible since both rows lie in $(2N/3,N)$.

Finally let $h=1$. Now $Q>P$ since $(P-Q)c=P(c-d)+b-a<c$ and $P,Q$ are powers of different primes. Hence $Q>b$, and $(Q-1)c=b^j-b$ implies $j\ge3$. We have $b\mid Q-1$ and
$$
             (Q-1)P U_d-(P-1)Q U_c=(Q-1)a-(P-1)b .                \tag{12}
$$
If the right side is zero, apply the [coincident-intercept argument](../EACFourLabels.md#4-the-unique-coincident-intercept-case). Its hypotheses hold since the outside labels are $d,c$ with cofactors $P,Q$, and both outside rows use only $a,b$. Explicitly the two-prime classification gives $\{a,b\}=\{3,13\}$ and common intercept $56$. Then $56N+1$ is supported on $3,13$, both exponents are even by reduction modulo $16$, and $56d+1=(56N+1)/P$ is a square since $P\in\{169,729\}$. A sufficiently large $d$ cannot then be prime.

Otherwise the radical of the two left terms together is at most $(Q-1)(P-1)$. Rational separation gives
$$
             1\le\max(q+x,p+y).
$$
We have $p\le1/2$, $y\le1/3$, $q=1-z$ and $x\le p\le z$. Thus $x=p=z>0$. For $y>0$ the monomial $a/P$ tends to one, impossible as $a\mid P-1$ and $a$ is odd. If $y=0$ put $F=(P-1)/a$, an even integer of weight zero. The exponent $k$ is bounded, and
$$
             \frac{a^k}{b^{j-\ell}}=\frac{U_d}{U_c}=1+O(1/P)
       \quad\Longrightarrow\quad
             \frac{b^{ek-j+\ell}}{F^k}=1+O(1/P).
$$
Both rationals being compared have numerator and denominator $N^{o(1)}$, so $b^{ek-j+\ell}=F^k$ exactly for large $N$. This contradicts parity and proves the claim.

In the case of two labels above $\sqrt N$ the claim eliminates shape B altogether. For shape A with both $R,S>\sqrt N$ we have $h=f=1$ and $m=0$. Indeed if $m>0$, write $S=b+D R$, $U_R=V S$ with $1<V<\sqrt N$. Reducing $N=b+a^g R=R+V S$ modulo $R$ gives $R\mid V-1$, impossible. This leaves the chain of shape A and does not settle that case.

# Eight-term progressions with sixteen distinct comparable prime factors

Research manuscript. The written proof received an independent internal mathematical review. It has not been externally peer reviewed.

**Theorem.** There are constants $0<c<C$ and $c_1>0$ such that, for every sufficiently large $X$, at least $c_1X/(\log X)^{16}$ distinct increasing eight-term arithmetic progressions $n_0,\ldots,n_7\le X$ have the form $n_i=p_iq_i$, where the sixteen prime values are all distinct and each lies in $[c\sqrt X,C\sqrt X]$. In particular, the eight integers are pairwise coprime squarefree semiprimes, and no prime factor stays bounded.

The construction is a fixed integral binary quadratic pencil whose eight members factor into sixteen nonproportional prime linear forms. In the larger class of nonconstant pencils of homogeneous quadrics with split members on successive indices and all linear factors pairwise nonproportional, every template of length at least four reduces to a binary quadratic pencil. Its discriminant must be a nonsquare polynomial taking nonzero rational square values at the successive indices. Consequently eight is sharp **within the subclass with symmetric discriminant**, by González-Jiménez–Xarles. Neither an upper bound for all such nonsymmetric templates nor any upper bound for actual semiprime progressions is claimed.

## 1. A symmetric octuple with controlled local divisibility

Let $W=\prod_{p\le16}p$, and consider the smooth genus-one curve
$
 \mathcal C:\quad x_2^2=3x_1^2-2x_0^2,\qquad
                   x_3^2=6x_1^2-5x_0^2
 \quad\text{in }\mathbf P^3 .
 \tag{1}
$
This is precisely the eight-value curve in [González-Jiménez–Xarles, On symmetric square values of quadratic polynomials](https://arxiv.org/pdf/1001.4710), proof of Theorem 1 (preprint PDF p. 13, $N=8$). They identify it with $y^2=x(x-12)(x-15)$, Cremona 360E2, with rank one. Only positive rank is used, and it can be checked without reading a rank table: on the displayed model $P=(3,18)$ is rational and the tangent slope is $5/4$. The doubling formula gives $x(2P)=(5/4)^2+27-2\cdot3=361/16$. On putting $x=X+9$, the short integral equation is $y^2=X^3-63X+162$; the corresponding coordinate of $2P$ is $217/16$. By Nagell–Lutz, a nonidentity rational torsion point on this short integral model has integral coordinates. Thus $P$ is nontorsion. This independently checks the required rank inequality on the model identified by González-Jiménez–Xarles, not the exact rank classification. Take the rational point $O=[1:1:1:1]$ on $\mathcal C$ as the origin; changing the rational origin preserves the existence of an infinite-order rational point.

The rational points include infinitely many points simultaneously arbitrarily close to $O$ over the finite set of $p$-adic fields with $p\mid W$. Indeed each $\mathcal C(\mathbb Q_p)$ is a compact topological group (projective points with the elliptic group law). Given any nontorsion $P\in\mathcal C(\mathbb Q)$, extract a convergent subsequence of positive multiples of $P$ in their finite compact product, and pass to a further subsequence whose index gaps strictly increase. Consecutive differences then give infinitely many distinct positive multiples of $P$ tending to $O$ simultaneously. We use no assumption of global weak approximation or good reduction at the primes in $W$.

Choose a sufficiently close rational point and take primitive integral coordinates $(x_0,x_1,x_2,x_3)$, with $R=x_3>0$. Such a choice can ensure that $R$ is coprime to $W$, all four coordinates are nonzero, and
$
 a=(x_1^2-x_0^2)/2\quad\text{is a nonzero integer with }4W^2\mid a.
 \tag{2}
$
For the divisibility, in the chart $x_0\ne0$ impose $x_j/x_0$ sufficiently close to 1 at each $p\mid W$. All these ratios are $p$-adic units, so primitivity of the coordinates forces $x_0$ to be a unit too. Arbitrarily deep congruence of the ratios yields the stated valuations of $a$, including the factor 2 in its definition. The points with $a=0$ form a finite set since all coordinate squares then agree; discard them. The alternative $49a=4R^2$ is impossible by (2) because $R$ is odd (the left-hand valuation at 2 is at least 4 and the right-hand valuation is 2). Finally, $\gcd(R,a)=1$: if an odd prime divides both, each equation $x_j^2=R^2-(12,10,6,0)_j a$ forces it to divide all four coordinates, a contradiction, and $R$ is odd. These are the only required local conditions.

## 2. A primitive and admissible pencil

For $i=0,1,\ldots,7$, take
$
 Q_i(s,t)= iW s^2 + Rst+\frac{a}{4W}(7-i)t^2
         = Q_0(s,t)+iD(s,t),
 \qquad
 D=Ws^2-\frac{a}{4W}t^2 .
 \tag{3}
$
These have integral coefficients by (2), and
$
 \Delta(i)=R^2+a i(i-7)
  \quad\text{runs through}\quad
 (x_3^2,x_2^2,x_1^2,x_0^2,x_0^2,x_1^2,x_2^2,x_3^2).
$
Indeed (1) gives $x_j^2=x_0^2+(0,2,6,12)_j a$. All these discriminants are nonzero rational squares, so each $Q_i$ splits into nonproportional rational homogeneous linear forms, also when an endpoint coefficient vanishes.

Each quadratic is primitive. For primes $\ell\nmid R$ its cross coefficient $R$ is a unit. For $\ell\mid R$ we have $\ell>16$ and $\ell\nmid a$. At $i=0$ the coefficient $7a/(4W)$ is then a unit, and at $i\ge1$ the coefficient $iW$ is a unit. Gauss's lemma therefore yields a factorization $Q_i=L_i M_i$ by primitive integral linear forms, with no separate numerical factor. No two among all sixteen factors are proportional: a shared factor of two different members would divide both $Q_0=t(Rs+7at/(4W))$ and $D$, and neither candidate divides $D$. For the second, substituting $s=-7at/(4WR)$ gives $a(49a-4R^2)t^2/(16WR^2)\ne0$.

The sixteen forms are simultaneously admissible:
* If $\ell\mid W$, their eight products satisfy $Q_i(1,1)\equiv R\not\equiv0\pmod\ell$ by (2)–(3), hence every factor is nonzero there.
* If $\ell\nmid W$, then $\ell\ge17$, and every primitive linear form has one zero direction in $\mathbf P^1(\mathbb F_\ell)$. At most sixteen directions are excluded from $\ell+1$; choose any remaining direction.

This primitivity and admissibility step is not automatic from an arbitrary rational Büchi octuple. It is the reason for imposing the simultaneous $p$-adic conditions before building the pencil.

## 3. Turning the pencil into semiprimes

On a real open cone with $s>0$ and $t/s>0$ sufficiently small, all $Q_i$ and $D$ are positive. For $i\ge1$ this follows from the leading $iW s^2$; for $i=0$ it follows from $Rst$. Each pair of linear factors therefore has equal signs near a point in the cone, and changing both signs if necessary makes both positive. Choose a fixed small compact box with nonempty interior in this region, and avoid the finitely many equality lines between different signed factors. On this box all factor values are bounded above and below by positive constants, and all sixteen values are distinct at every parameter in the box. After dilation by $T$, each factor lies between fixed positive multiples of $T$, and each $Q_i$ lies between fixed positive multiples of $T^2$.

Here the quantitative input is the [Main Theorem, p. 1763, of Green–Tao’s Linear equations in primes](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p08-p.pdf), in the form of (1.7), not just their qualitative Corollary 1.9. Its two hypotheses for the fixed finite complexity are supplied by [Green–Tao, Möbius and nilsequences](https://arxiv.org/abs/0807.1736) and the [Green–Tao–Ziegler inverse theorem](https://arxiv.org/abs/1009.3998). Relabel the sixteen fixed integral forms $F_1,\ldots,F_{16}$, and write $K$ for the fixed compact box above. Their coefficients are fixed, and nonproportional homogeneous parts imply finite complexity (partition the other fifteen forms into singletons). The convex domains $TK$ lie in $[-C_0T,C_0T]^2$ for a fixed $C_0$, and every $F_j$ is positive on $TK$. The theorem therefore gives
$
 \sum_{\mathbf n\in TK\cap\mathbb Z^2}\prod_{j=1}^{16}\Lambda(F_j(\mathbf n))
  =T^2\operatorname{area}(K)\prod_\ell\beta_\ell+o(T^2),
 \qquad
 \beta_\ell=(1-\ell^{-1})^{-16}\ell^{-2}
 \#\{\mathbf x\in\mathbb F_\ell^2 : \ell\nmid \prod_j F_j(\mathbf x)\}.
$
These $\beta_\ell$ are all positive by §2. Outside the finite set of primes dividing any determinant of two coefficient vectors, the sixteen zero lines are distinct and meet only at the origin. Their union has $1+16(\ell-1)$ points, so for these primes
$
 \beta_\ell=(1-\ell^{-1})^{-16}(1-16/\ell+15/\ell^2)
   =1+O(\ell^{-2}).
$
Consequently the Euler product converges to a positive number, not merely a product of positive individual terms. This also follows from Green–Tao Lemma 1.3; the line count gives it directly here.

To remove higher prime powers, for a fixed $F_j$ there are $O(T^{1/2}\log T)$ possible prime-power values $p^a$ with $a\ge2$, and each level line contains $O(T)$ lattice points of $TK$ because at least one coefficient is nonzero. Taking the union over sixteen forms yields $O(T^{3/2}\log T)$ points; their total weight is $o(T^2)$, even using $\ll(\log T)^{16}$ per point. At every remaining nonzero contribution the forms are prime and $F_j(\mathbf n)\asymp T$, hence $\prod_j\log F_j(\mathbf n)=(\log T)^{16}(1+O(1/\log T))$ uniformly. Thus the simultaneous prime points in $TK$ have asymptotic count $\operatorname{area}(K)\prod_\ell\beta_\ell\,T^2/(\log T)^{16}$.

Every such point gives an increasing arithmetic progression by (3), with all sixteen primes distinct. A given progression is realized by at most two points: its first term $Q_0$ has a unique unordered pair of primes, each assignment to $L_0,M_0$ determines the parameter point since those two forms are independent. Choose $T$ to be a sufficiently small fixed multiple of $\sqrt X$ to put all $Q_i\le X$. This proves the quantitative theorem, including the lower bounds for both factors in every term.

## 4. Binary-support reduction and the symmetric ceiling

For clarity, this converse concerns **formal templates** of homogeneous quadrics over $\mathbb Q$, not all progressions of semiprimes. Let $P_i=P_0+iD$ have at least four split members at distinct indices, all factors pairwise nonproportional across and within the members. Their symmetric matrices have rank at most two. Every $3\times3$ minor is a polynomial in the pencil parameter of degree at most three; four roots force it to vanish identically. Thus the generic pencil has rank at most two.

Translate the pencil parameter to put a split member at zero. Choose linear coordinates with $P_0=xy$ and write $z$ for the remaining directions. Its initial $2\times2$ matrix $A$ on $(x,y)$ is invertible and off-diagonal. In block notation the other member $D$ has upper block $B$, cross block $C$, and lower block $E$. The Schur complement identity over $\mathbb Q(\lambda)$ gives
$
 \lambda E-\lambda^2 C^{\mathsf T}(A+\lambda B)^{-1}C=0.
$
Comparing coefficients at $\lambda=0$ shows $E=0$ and $C^{\mathsf T}A^{-1}C=0$. If $C\ne0$, its image is a nonzero totally isotropic subspace of the hyperbolic plane for $A^{-1}$, necessarily one of the two coordinate axes. Suppose it is the $x$ axis. Then the full Schur identity forces the $(1,1)$ entry of $(A+\lambda B)^{-1}$ to vanish identically, hence $B_{22}=0$. Now $D$ has no $y^2$ term, its $z$ cross terms all contain $x$, and $E=0$; it is divisible by $x$. This contradicts the absence of a shared factor. The other axis is identical with the coordinates interchanged. Therefore $C=0$, proving binary support.

The binary discriminant is a polynomial of degree at most two in $\lambda$, with nonzero square values at the split indices. It cannot be a square in $\mathbb Q[\lambda]$: such a square gives factorization over $\mathbb Q(\lambda)$; Gauss's lemma then factors over $\mathbb Q[\lambda,x,y]$, since the pencil is primitive in $\lambda$ (its two coefficient quadrics are nonproportional). The total degree one in $\lambda$ forces one linear factor independent of $\lambda$, again impossible. In the symmetric case the discriminant is therefore a genuine nonsquare quadratic symmetric about the midpoint. Clear all its rational denominators and those of its rational square roots by a common square multiplier. Theorem 1 of González-Jiménez–Xarles then rules out $k\ge9$ for $k$ consecutive split indices with equal endpoint values. Our construction reaches eight in this precise subclass. No conclusion is drawn for nonsymmetric discriminants or genuinely nonlinear parametrizations.

## 5. Source check and scope

- [Allison, On square values of quadratics, MPCPS 99 (1986), 381–383](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/issue/9E006993179E1003F8AF82BB35CC156D) and [González-Jiménez–Xarles, Acta Arith. 149 (2011), 145–159](https://arxiv.org/abs/1001.4710) establish the eight-square input and symmetric ceiling for the quadratic discriminant problem. The rank-one input and the numerical existence of octuples are credited, not new here.
- [De Terán–Dmytryshyn–Dopico, Generic symmetric matrix pencils with bounded rank](https://arxiv.org/abs/1808.03118) provides general neighboring matrix-pencil theory. The low-rank dichotomy needed here is re-proved in §4 over $\mathbb Q$, with the split member explicit.
- Directed searches for progressions of ordinary semiprimes, pairwise coprimality, balance, and Büchi/linear-form links found computations of numerical examples and many theorems placing almost primes in a prescribed residue class. Neither ordinary prime progressions multiplied by a fixed prime nor finite numerical lists give the sixteen-distinct, all-growing conclusion here. No exhaustive priority claim. The novelty asserted only as an increment over checked sources is the locally admissible transfer from the symmetric eight-square curve to the prime-form system and the scope-limited template obstruction.

# Exact real-root counts for two dense blocks in a binary power variable

2026-12-01. Author proof and finite checks.

## 1. Result and encoding

Let $A,B\in\mathbb Z[t]$ be given as dense coefficient lists. Let $u\ge1$ and $v\ge0$ be binary integers. There is a deterministic bit-polynomial computation of the number of distinct real roots and the number counted with multiplicity of
$
 F(x)=A(x^u)+x^v B(x^u),
$
with an explicit flag if $F\equiv0$. The time is polynomial in the dense sizes of $A,B$ and in $\log(u+1)+\log(v+1)$. It does not use a dense expansion of $F$ or assume generic coefficients, coprime $u,v$, separation of distinct real roots, or absence of common factors. Thus, for any fixed choice of these data generated from one binary integer $N$ in bit-polynomial time (in particular for fixed $A,B$ and binary $v=N$), the root counts can be evaluated from that input even when the represented degree is exponential in its bit length.

For positive roots the computation also gives a compact description: the transformed root $t=x^u$ is either an explicit algebraic cut point or the unique residual root in an explicitly given interval with algebraic endpoints. This description is not ordinary isolation by short rational intervals in $x$. The same family contains examples in which any separating rational number requires a number of bits linear in the represented degree (§5).

There is no assertion for arbitrary sparse support or for exact sign evaluation at an arbitrary rational argument in the $x$ variable. No local congruence or integer prime decomposition occurs.

## 2. Positive roots and the finite monotonicity partition

First merge the nonzero monomial lists of the two blocks, of total length at most the total number of written coefficients, by comparing the binary exponent lists $ui$ and $v+uj$. This suffices to detect the zero polynomial, as well as the order at $x=0$ for a nonzero $F$. When a block is zero, the positive root problem reduces to that of one ordinary dense polynomial under the change of variable $t=x^u$; handle this directly. In what follows $F\ne0$ and both blocks are nonzero.

For $x>0$, the change $t=x^u$ is an analytic strictly increasing bijection with nonzero derivative. It preserves finite root multiplicities there. Take $G=\gcd(A,B)$ over $\mathbb Q[t]$ and write $A=G a,\ B=G b$, with $a,b$ nonzero and coprime. The transformed function is
$
 G(t)\big(a(t)+t^{v/u}b(t)\big),\qquad t>0.
$
A residual root cannot be a zero of either $a$ or $b$, because they cannot both vanish there. Else it is equivalent to
$
 -a(t)/b(t)>0,\qquad L(t)=u\log(-a(t)/b(t))-v\log t=0.
$
On the stated sign domain, $L$ is real analytic, and the residual root multiplicity is the order of the zero of $L$. For example, after dividing the residual by the nonvanishing $b(t)t^{v/u}$, the resulting factor is $1-\exp(L(t)/u)$.

Use the logarithmic derivative
$
 L'(t)=\frac{H(t)}{t\,a(t)b(t)},\qquad
 H(t)=u t\big(a'(t)b(t)-a(t)b'(t)\big)-v a(t)b(t).
$
The degrees of $a,b,G,H$ are bounded linearly by the dense input degrees, in particular $\deg H\le\deg a+\deg b$, and the coefficient bit lengths are polynomial by ordinary dense polynomial arithmetic over $\mathbb Q$. Clearing denominators costs only polynomial bits.

If $H\equiv0$, $L$ is constant on each sign-domain interval. A zero there would make the residual identically zero on an interval, hence make the original polynomial $F$ identically zero, contradicting the initial check. So in this case only the roots of $G$ contribute. Otherwise partition $(0,\infty)$ at the positive roots of $a,b,G,H$, isolating and ordering their union as algebraic numbers of polynomial degree and height. Use ordinary polynomial gcd/squarefree and real algebraic root isolation for this dense, small degree. Testing the signs of $a,b$ at a rational point in each open cell identifies whether it is in the sign domain. On each cell in the domain the derivative has a constant nonzero sign, hence $L$ has exactly one simple root if its two endpoint limits have strictly opposite signs, and none otherwise. A limit equal to zero at an excluded cell boundary is not counted by this test.

At a finite positive cut point $\tau$, count $G$'s multiplicity $\operatorname{ord}_\tau G$. If $a(\tau)b(\tau)\ne0$, $-a(\tau)/b(\tau)>0$, and $L(\tau)=0$, add $1+\operatorname{ord}_\tau H$ to the multiplicity. This is valid because $t a(t)b(t)\ne0$, so the order of $L'$ is that of $H$. For the distinct count, contribute one if either source gives a root, never two. If $a$ or $b$ vanishes, the residual contributes nothing. Standard dense polynomial sign and multiplicity tests at an isolated algebraic root suffice to extract the orders used here.

## 3. Endpoint comparisons and effective logarithmic separation

At a finite endpoint of a sign-domain interval where $a$ vanishes, the limit of $L$ is $-\infty$; at one where $b$ vanishes it is $+\infty$. At any other finite positive endpoint (including any cut made only by a root of $G$) the value is $u\log(-a(\tau)/b(\tau))-v\log\tau$. Equivalently, compare the positive algebraic powers of $-a(\tau)/b(\tau)$ and $\tau$ without writing out either power.

At 0 on an eligible interval, write $-a(t)/b(t)=c\,t^h(1+o(1))$, where $h$ is the difference of their orders at 0 and $c>0$ is minus the ratio of their first nonzero coefficients. The limit sign is given by
$
 L(t)=(u h-v)\log t+u\log c+o(1).
$
At $+\infty$ the same formula holds using the degrees and leading coefficients. If $u h-v=0$, compare the rational $c$ with 1; equality is a true zero endpoint limit and is handled as such. Sign-ineligible intervals are skipped entirely.

For the finite positive algebraic endpoint, take $\alpha=-a(\tau)/b(\tau)>0$ and $\beta=\tau>0$. Both are in the single real field $\mathbb Q(\tau)$ of degree at most the degree of its defining cut polynomial. Their logarithmic heights are bounded by a polynomial in the dense data size: for a root of an integer polynomial, the height is bounded by its polynomial height plus a degree term, and the height of $a(\tau)$ is bounded by $\deg a$ times the height of $\tau$ plus the logarithm of the coefficient sum bound (similarly for $b$). The height of a quotient is bounded by the sum. No extraction of prime factors and no construction of a compositum of all the cut fields is needed.

Apply the effective homogeneous linear-forms-in-logarithms bound with the number of logarithms at most two, omitting zero terms. In the real field of degree $D$, nonzero
$\Lambda=u\log\alpha-v\log\beta$ has
$
 |\Lambda|>2^{-P}
$
for a computable $P$ polynomial in $D$, the two logarithmic height bounds, and $\log(u+v+2)$. This standard consequence of the [Baker–Wüstholz estimate](https://doi.org/10.1515/crll.1993.442.19) (or the [fixed-term Matveev estimate](https://doi.org/10.1070/IM2000v064n06ABEH000314)) does not require multiplicative independence of the bases. If only one logarithm is present, the same conclusion follows from algebraic separation from 1, or the one-term bound. If both are absent the result is exactly zero. Accurate algebraic approximations and rational estimates of the real logarithm give an estimate with error less than $2^{-P-2}$, adding the bit lengths of $u,v$ before multiplication. For instance, refine the algebraic root intervals and evaluate the two rational expressions there, after certifying nonzero denominators; range-reduce each positive logarithm to $[1,2]$ and use the geometrically convergent series in $(z-1)/(z+1)$. Positive nonzero algebraic values of the stated degree and height are bounded away from 0 by $2^{-\mathrm{poly}}$, so relative precision is obtainable by polynomial-bit absolute refinements. The lower bound distinguishes an exact zero from a nonzero sign without expanding algebraic powers. This accounts for every operation of the root count in the stated bit complexity.

## 4. Negative roots, zero, and the compact output

Apply the positive-root computation to
$
 F(-x)=A\big((-1)^u x^u\big)+(-1)^v x^v B\big((-1)^u x^u\big)
$
to get the negative counts. The initial exponent merge gives the order at zero, counting it only when that order is positive. In an open positive cell with a residual root, list the algebraic endpoints and the equation giving its unique transformed root; at a cut point, the transformed root is the cut point itself. The graph of the change of variable $x=t^{1/u}$ uses the same binary $u$. This is a finite symbolic description of isolated roots, not a statement about evaluating them to arbitrary accuracy with rational isolators of fixed precision.

## 5. A count-versus-rational-isolation example

In this same family, take $u=1,\ v=N$, $A(x)=-(2x^2-1)^2,\ B=1$. For all $N\ge12$,
$
 F_N(x)=x^N-(2x^2-1)^2
$
is negative at $3/5$ and $4/5$, positive at $x_0=1/\sqrt2$, and zero at 1. Consequently it has a positive root on each side of $x_0$ in $(3/5,4/5)$. Descartes' upper bound of three from the signs of $-1+4x^2-4x^4+x^N$ shows these two roots and 1 are all positive roots and are simple.

For either of the two nearby roots $x$,
$
 |x-x_0|=\frac{x^{N/2}}{2(x+x_0)}\ll(4/5)^{N/2}.
$
Any rational $p/q$ strictly separating them lies within this same radius about $x_0$. But
$
 \big|p/q-x_0\big|=\frac{|2p^2-q^2|}{2q^2(p/q+x_0)}\gg q^{-2}
$
on this interval, since the numerator is a nonzero integer. Thus the separator has $\Omega(N)$ bits, even permitting arbitrary rational rather than dyadic endpoints. In particular no polynomial-in-input-length conventional rational isolator output can cover this family in full generality. This does not contradict the cut-based output of §4, which may use a low-degree algebraic separator instead.

## 6. Relation to prior work and finite checks

The classical derivative/monotonicity and logarithmic-separation machinery is used explicitly by [Rojas, Counting Real Roots in Polynomial-Time via Diophantine Approximation, §4, Algorithm 4.1 and Lemma 4.2](https://doi.org/10.1007/s10208-022-09599-z), for weighted logarithms of affine factors in the analysis of circuit-supported systems. The difference here is the two dense blocks of arbitrary written degrees, keeping only two algebraic logarithm bases after forming the rational quotient at a cut point, instead of treating every linear factor of both dense polynomials as a separate logarithm. The exact gcd overlaps, endpoint limits, and multiplicities are treated directly. [Rojas, Trinomials and Deterministic Complexity Limits for Real Solving, §1.1](https://arxiv.org/abs/2202.06115) describes the Mignotte-type close-root effect for tetranomials; §5 uses that phenomenon around a fixed irrational algebraic centre to bound **any rational separator**. No claim is made to solve general sparse tetranomial root counting, sparse rational-point sign evaluation, or short rational isolation.

For a finite check with small binary exponents, direct dense Sturm counts of both distinct positive roots and weighted-by-multiplicity positive roots were compared with the logarithmic-derivative partition in 555 inputs. In the partition, to make the finite arithmetic check independent of numeric logarithms, the comparisons at algebraic cut points were instead done by evaluating the explicitly written dense difference $(-a)^u-t^v b^u$ of those small test exponents (with the denominator sign restored). All counts agreed. Of the test inputs 408 had a positive root, 111 had a repeated positive root, and the checks included residual critical coincidences and intersections with $G$. The finite dense comparison is not used at large exponents in the theorem.

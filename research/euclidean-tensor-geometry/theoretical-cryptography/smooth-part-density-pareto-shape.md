# Shape and finite-size drift of the smooth-part density curve

This is a probability and analytic number theory note about the
density curve already obtained in
[the smooth-part/cofactor budget note](guarded-smooth-part-cofactor-budget.md#1-statement).
No algorithm or time bound is changed. We prove strict monotonicity,
locate every loss of differentiability and its exact first derivative
jump, and give a uniform finite-size expansion for the existing guard.

## 1. Curve and monotonicity

Let \(0<\beta<1/5\), \(u=1/(2\beta)\), \(c=5/2\), and \(a=u-c\).
Let \(\rho\) be the Dickman function, with \(\rho=0\) on negative
arguments and \(\rho=1\) on \([0,1]\). Let \(\omega\) be the
Buchstab function, with \(\omega=0\) below 1, \(\omega(v)=1/v\)
for \(1\le v\le2\), and \((v\omega(v))'=\omega(v-1)\) for
\(v>2\). Write
\[
 G(v)=\omega(v)-1/v\quad(v\ge c),\qquad g_0=G(c)=\tfrac25\log(3/2).
\]
The old rejection fraction is the causal convolution
\[
 F(a)=\int_0^a \rho(v)G(c+a-v)\,dv,\qquad
 A(\beta)=1-F\big(1/(2\beta)-c\big). \tag{1}
\]
Formula (1) defines a real-parameter curve, even where the
underlying bit-complexity statement is made only for fixed
rational budgets.

Even though \(\omega\) oscillates, the function \(G\) is strictly
increasing on this domain. Quantitatively,
\[
 \frac{1}{2v^2}\le G'(v)\le\frac{2}{v^2}\qquad(v\ge c). \tag{2}
\]
For \(2<v<3\), \(v\omega(v)=1+\log(v-1)\), so
\(v^2\omega'(v)=1/(v-1)-\log(v-1)\), of absolute value at most one.
For \(v\ge3\),
\(v\omega'(v)=\omega(v-1)-\omega(v)=-\int_{v-1}^{v}\omega'(z)\,dz\).
If \(M=\sup_{2\le z\le T}z^2|\omega'(z)|\), then for \(3\le v\le T\)
the last identity gives \(v^2|\omega'(v)|\le M/(v-1)\le M/2\).
Hence \(M\le1\) for arbitrary \(T\), and indeed
\(v^2|\omega'(v)|\le1/(v-1)\) for \(v\ge3\). This proves (2)
on \([3,\infty)\); the explicit formula gives
\(v^2G'(v)\ge 3/2-\log 2>1/2\) on \([c,3]\).

Differentiating (1) and using (2) gives the following bounds at
every interior \(\beta\), including the knots below:
\[
\begin{split}
 2u^2 g_0\rho(a)+ J(a)&\le A'(\beta)
                         \le 2u^2 g_0\rho(a)+4 J(a),\\
 J(a)&=\int_0^a\frac{u^2\,\rho(v)}{(u-v)^2}\,dv. \tag{3}
\end{split}
\]
In particular \(A'\) is strictly positive. The exact density is
strictly below one for \(\beta<1/5\) because \(F(a)>0\).
The identity \(\rho+\rho*\omega=1\) on the positive half-line
follows by summing the scale-invariant Poisson Janossy masses
(as in the prime-mesh note below). Taking its limit at infinity,
using the integrability of \(\rho\) and \(\omega(v)\to e^{-\gamma}\),
shows \(\int_0^\infty\rho(v)dv=e^\gamma\). Dominated convergence
in (1) gives \(A(\beta)\to0\) as \(\beta\downarrow0\).
Also \(A(\beta)\to1\) as \(\beta\uparrow1/5\).

## 2. Exact knots and curvature

A jump is the right limit minus the left limit of the indicated
one-sided derivatives. The curve is real analytic off the
reciprocals of integers \(j\ge6\). At those reciprocals it has
the following exact regularity:

| Budget | First derivative with a jump | Jump of that derivative of \(A\) |
|---|---:|---:|
| \(\beta=1/(2n+5)\), \(n\ge1\) | \(n+1\) | \(- (2u^2)^{n+1}g_0/n!\) |
| \(\beta=1/(2k+6)\), \(k\ge0\) | \(k+3\) | \(- (2u^2)^{k+3}/\bigl(2(k+3)k!\bigr)\) |

Thus \(A\) is \(C^1\) everywhere on the open interval.
At \(1/7\) its slope is continuous, but its second derivative
jumps. At \(1/6\) only the third derivative jumps. In particular
the crossing of the two original exponents at \(1/7\) is not
a corner in the density or its slope.

To prove the table, include the initial jump of each causal
function, beginning at 0. The first jump of \(\rho\) at
\(v=i\ge0\) is of order \(i\) and has size \((-1)^i/i!\).
This follows by induction from \(v\rho'(v)=-\rho(v-1)\).
Similarly, the first jump of \(\omega\) at \(v=m\ge1\) is of
order \(m-1\) and has size \(1/m!\), by
\(v\omega'(v)+\omega(v)=\omega(v-1)\) and the value jump
at \(1\). Subtracting \(1/v\) does not affect these jumps at
\(v\ge3\). Thus the causal function
\(H(s)=\mathbf1_{s\ge0}G(c+s)\) has its initial jump \(g_0\)
at \(s=0\), and at \(s=j+1/2\), \(j\ge0\), its first jump
is of order \(j+2\), of size \(1/(j+3)!\).

Here is the local analytic justification for adding pairs of knots.
The method of steps gives analytic branches of \(\rho\) and
\(\omega\) on each unit interval. Each right branch at a positive
integer analytically extends on the real half-line from that
integer onward by using the preceding extended branch in the
delay equation. It also extends a little to its left. Decompose
each causal function into its starting analytic branch and a
locally finite sum of Heaviside terms at its knots, whose
analytic coefficients are the differences of adjacent extended
branches. The coefficient at a knot with first jump \(J\) at
order \(r\) is \(J s^r/r!+O(s^{r+1})\) in local coordinate \(s\).
For a pair of knots, the corresponding convolution is an
analytic function of distance \(T\) from the sum of the knots
on the right, and zero on the left. Its analytic expression on the
right is \(T\int_0^1 f(Tv)h(T(1-v))\,dv\). Thus the first jump of
the pair, if its two orders are \(r,s\), has order \(r+s+1\)
and size \(JJ'\), by the beta integral. Earlier pairs contribute
analytic terms near the current knot. This proves both the
order rule and the absence of other knots.

At \(a=n\ge1\) the only contributing pair is \((n,0)\),
so the jump of \(F^{(n+1)}\) is \((-1)^n g_0/n!\).
At \(a=k+1/2\), all pairs \((i,k-i+1/2)\), \(0\le i\le k\),
contribute at the same order \(k+3\). Their jumps sum to
\[
 \sum_{i=0}^k\frac{(-1)^i}{i!(k+3-i)!}
   =\frac{(-1)^k}{2(k+3)k!}.
\]
The alternating binomial sum is obtained directly from Pascal's
identity; in particular the terms do not cancel. Finally, \(a\)
decreases with \(\beta\). Reversing sides and subtracting \(F\)
cancel the two sign changes, so the jump in order \(r\) of
\(A\) is \((da/d\beta)^r\) times the corresponding jump of
\(F\), with \(da/d\beta=-2u^2\). This gives the table.

There is strict concavity throughout \(1/7<\beta<1/5\).
Indeed \(a<1\), so \(\rho=1\) on the interval of integration,
\(F'(a)=G(u)>0\), \(F''(a)=G'(u)>0\), and
\(A''(\beta)=-8u^3F'(a)-4u^4F''(a)<0\).
The curve is not globally concave. It is strictly convex for all
sufficiently small positive \(\beta\), with
\[
 \lim_{\beta\downarrow0} A''(\beta)=8e^\gamma. \tag{4}
\]
For completeness, using \(\int\rho=e^\gamma\), write
\[
 A(\beta)=e^{-\gamma}\int_a^\infty\rho(v)\,dv+
 \int_0^a\rho(v)
    \left(\frac1{u-v}+e^{-\gamma}-\omega(u-v)\right)\,dv.
\]
The Dickman equation gives faster-than-polynomial decay of \(\rho\)
and its first two derivatives as their arguments grow, by
\(\rho(v)\le1/\lfloor v\rfloor!\).
For \(\omega'\), the integral identity used for (2) gives
\(D_m\le D_{m-1}/m\) for \(m\ge3\), where
\(D_m=\sup_{v\ge m}|\omega'(v)|\). The formula
\(v\omega''(v)=\omega'(v-1)-2\omega'(v)\) and the limit of
\(\omega\) give the same fast decay for \(\omega''\) and
\(\omega-e^{-\gamma}\). In the last integral split at \(v=a/2\).
For \(v\le a/2\) the Buchstab term and its first two \(u\)
derivatives decay faster than any power of \(u\), and on the other
half \(\rho\) does. Boundary terms at \(v=a\) have the same
decay, so they do not change the expansion through two derivatives.
The Dickman integral equation gives
\(\int_0^\infty v\rho(v)dv=\int_0^\infty \rho(v)dv=e^\gamma\)
by integrating \(v\rho(v)=\int_{v-1}^v \rho(w)dw\).
For \(j=0,1,2\), expanding the remaining inverse power on
\(v\le a/2\) gives
\[
 \frac{d^j}{du^j}A(1/(2u))
  =(-1)^j j! e^\gamma
    \big(u^{-1-j}+(j+1)u^{-2-j}+O(u^{-3-j})\big).
\]
The second-order chain rule gives (4). No claim is made about
the exact number of inflection points between these two regimes.

## 3. Interior quantiles, with rational error certificates

Since \(A\) is continuous and strictly increasing from 0 to 1,
there is a unique budget exponent for any specified density.
Here are two enclosures, away from the endpoints:
\[
 \begin{array}{c|c}
 \text{accepted density} & \text{budget exponent}\\ \hline
 0.90 & 0.16681363<\beta<0.16681365\\
 0.95 & 0.18055584<\beta<0.18055586
 \end{array}
\]
Also \(0.89938961<A(1/6)<0.89938963\). These are statements
about the old certificate's natural density, not about any
particular set of finite samples.

All of these inputs have \(5/2\le u\le3\), so the sole integral
to evaluate is \(\int_{5/2}^{u}\log(v-1)dv/v\).
Here the absolute second derivative of the integrand is at most
one: use
\[
 -\frac{1}{v(v-1)^2}-\frac{2}{v^2(v-1)}
        +\frac{2\log(v-1)}{v^3}
\]
and \(v\ge5/2,\ v-1\ge3/2,\ 0\le\log(v-1)\le1\).
The following standalone Python arithmetic checks the displayed
inequalities. All logarithms are bounded by rational terms
of the positive \(\tanh^{-1}\) series and rigorously bounded tails;
no integer factorization is computed.

```python
from fractions import Fraction as Q

def reject_interval(b):
    lo, hi = Q(5, 2), 1 / (2 * b)
    K, E, H = 4096, 24, 10**23
    assert lo <= hi <= 3
    step = (hi - lo) / K
    acc_lo = acc_hi = 0
    for i in range(K):
        u = lo + (i + Q(1, 2)) * step
        z = (u - 2) / u
        assert 0 <= z <= Q(1, 3)
        z2 = z*z
        w = z
        val = Q(0)
        for j in range(E):
            val += 2*w/(2*j+1)
            w *= z2
        remainder = 2*w/((2*E+1)*(1-z2))
        acc_lo += (H*val/u).__floor__()
        acc_hi += (H*(val+remainder)/u).__ceil__()
    integration_error = (hi-lo)*step*step/24
    return (step*Q(acc_lo, H)-integration_error,
            step*Q(acc_hi, H)+integration_error)

for target, b0, b1 in [
    (Q("0.90"), Q("0.16681363"), Q("0.16681365")),
    (Q("0.95"), Q("0.18055584"), Q("0.18055586")),
]:
    assert reject_interval(b0)[0] > 1-target
    assert reject_interval(b1)[1] < 1-target
l, r = reject_interval(Q(1, 6))
assert Q("0.89938961") < 1-r <= 1-l < Q("0.89938963")
print("PASS: both interior quantile brackets and the value at 1/6")
```

## 4. Finite-size drift of the specified guard

Let \(x\to\infty\), \(L=\log x\), \(t=2\beta L\),
\(\ell(n)=\lfloor\log_2 n\rfloor+1\), and let \(D_z(n)\) denote
the product of the full prime-power parts of \(n\) with prime
base larger than \(z\). Write \(\nu(d)\) for the number of
distinct primes dividing \(d\). The old guard rejects exactly when
\[
 \nu(D_{n^{2\beta}}(n))\ge 2,\qquad
 \log D_{n^{2\beta}}(n)>5\beta\log n+\log(\ell(n)+2). \tag{5}
\]
Indeed, the accepted size-guard inequality for its smooth part is
\((\ell(n)+2)n/D_{n^{2\beta}}(n)\ge n^{1-5\beta}\).
The unit and prime-power cases account for the first test in (5).

Let \(A_x(\beta)\) be the acceptance proportion on the positive
integers up to \(x\) under this same predicate. For every fixed
\(0<\beta_0<1/5\), uniformly over \(\beta_0\le\beta\le1/5\),
\[
 1-A_x(\beta)
  =\int_0^{(a-\log L/t)_+}\rho(v)\,G(u-v)\,dv
      +O_{\beta_0}(1/L),\qquad u=L/t,\quad a=u-c. \tag{6}
\]
The integral is zero if its upper endpoint is zero. The expression
is an approximation to an arithmetic proportion; it is not a new
guard. On any closed subinterval of \((0,1/5)\), it gives
\[
 \boxed{\displaystyle
 A_x(\beta)=A(\beta)+ u\,g_0\,\rho(a)\,\frac{\log\log x}{\log x}
                     +O(1/\log x).} \tag{7}
\]
The implicit constant can depend on the subinterval. The positive
first correction is due to the precise logarithmic slack in the
size guard, not to an improvement of the algorithm. Away from the
upper endpoint it is larger than the ordinary \(O(1/\log x)\)
arithmetic comparison error.

To prove (6), freeze the cutoff to \(y=x^{2\beta}\) and the
logarithmic bound to \(V=5\beta L+\log L\). These are two distinct
comparisons. For \(r\le\log(x/n)<r+1\), \(r\) a nonnegative
integer and \(r+1\le L/2\), the cutoff change requires a prime
divisor in
\((\exp(t(1-(r+1)/L)),\exp(t)]\).
Strong Mertens bounds the reciprocal sum of such primes by
\(O_{\beta_0}((r+1)/L)\). Multiples of each \(p\) among
integers at most \(xe^{-r}\) number at most \(xe^{-r}/p\).
Sum over \(r\); the excluded integers \(n\le e\sqrt{x}\) cost
\(O(x^{-1/2})\) in probability.

For the log-bound comparison inside the same logarithmic block,
the two bounds differ by \(O(r+1)\):
\(5\beta|\log n-L|\le r+1\), and \(\log(\ell(n)+2)-\log L\)
stays bounded for \(n\ge\sqrt{x}\).
Thus a difference entails a \(y\)-rough divisor \(d>1\) with
\(|\log d-V|\ll r+1\). In any unit logarithmic interval the
reciprocal mass of \(y\)-rough \(d>1\) is \(O(1/t)\), from the
classical bound \(\Phi(W,y)\ll W/t\) for \(W\ge y\) (and no
nontrivial \(y\)-rough integer lies below \(y\)).
Count multiples as before and sum
\(O(e^{-r}(r+1)/t)\) over \(r\).
Both changes thus cost \(O_{\beta_0}(1/L)\).

After freezing, apply
[the prime-mesh TV law](moving-prime-cutoff-prime-mesh-tv.md#1-statement)
to the event \(\nu(d)\ge2,\ \log d>V\).
This costs \(O(1/t)\). Prime-power cells and repeated prime cells
cost \(O(y^{-1/2})\); off that event, the discrete rank \(\nu(d)\)
is the number of occupied cells.

The discretized total log of the occupied PD cells may
be replaced by the raw sum at this deterministic threshold.
Here is the threshold error estimate, since weak convergence alone
would not give the needed rate. For \(s=\sum_i s_i\), use the
unweighted Janossy measure from the
[prime-mesh proof, Section 2](moving-prime-cutoff-prime-mesh-tv.md#2-exact-masses-and-a-rounding-estimate).
Its sum density off the empty configuration is at most \(1/\tau\).
With \(\Delta=\sum_i|h(s_i)-s_i|\), its image weighted by
\(e^\Delta-1\) has density \(O_B(t^{-B-1})\).
A crossing requires \(|s-V|\le\Delta\). Split at
\(|s-V|\le t^{-B}\), which costs \(O_B(t^{-B-1})\).
Outside that strip integrate the weighted density divided
by \(e^{|s-V|}-1\), costing \(O_B(t^{-B-1}(1+\log t))\).
The PD weighting is at most one, and the empty configuration
cannot contribute. This is \(O_{\beta_0}(1/L)\) with, for example,
\(B=2\). The estimate uses the same
occupied cells throughout. Now changing the raw PD cutoff from
\(\tau\) to \(t\) costs \(O_B(t^{-B})\) by the first intensity
and \(|\tau-t|=O_B(t^{-B})\).

For the raw PD points above \(t\), the unweighted density of their
sum \(s\) over configurations with at least two points is
\(\omega(s/t)/t-1/s\) for \(s>V\), since the one-point
density is \(1/s\) there. Multiply by the Janossy factor
\(\rho((L-s)/t)\), and use \(s>V\) and \(s\le L\).
Changing variables \(v=(L-s)/t\) gives (6).
For (7), on a compact subinterval away from \(1/5\) one has
\(a>\log L/t\) for large \(x\), and the integrand in (6)
is uniformly Lipschitz near \(v=a\). The omitted interval
length is \(\log L/t\), its endpoint value is \(\rho(a)g_0\),
and the quadratic error is \(O((\log L)^2/L^2)=O(1/L)\).

For a fixed \(p\in(0,1)\), write \(\beta_p=A^{-1}(p)\) and
\(\beta_{p,x}=\inf\{\beta:A_x(\beta)\ge p\}\).
The exact predicate is nondecreasing in \(\beta\): increasing it
can only enlarge the smooth part and relax its required size, and
a rough part with at most one prime stays that way. Since \(A'\)
is positive and locally Lipschitz, and \(u g_0\rho(a)\) is locally
Lipschitz, (7) yields the interior quantile drift
\[
 \beta_{p,x}
 =\beta_p-
  \frac{u_p g_0\rho(u_p-c)}{A'(\beta_p)}
          \frac{\log\log x}{\log x}
  +O_p(1/\log x),\qquad u_p=1/(2\beta_p).
\]
To justify this inversion for a step function, take the proposed
center plus and minus \(C_p/L\). By (7) and the stated Lipschitz
bounds they give proportions on opposite sides of \(p\) for
sufficiently large \(C_p\); this brackets the infimum. For either
quantile in Section 3 the coefficient simplifies to
\(g_0/[2\log(u_p-1)]\).

## 5. Prior results and limits of the comparison

The density integral is not new; it is equation (2) in the
[prior fixed manuscript](https://github.com/mxym/math/blob/52a52c5d/research/euclidean-tensor-geometry/theoretical-cryptography/guarded-smooth-part-cofactor-budget.md).
Partial convolutions of Dickman and Buchstab for the **unconditioned**
large smooth-part statistic already occur in
[Banks–Shparlinski, Theorem 1](https://arxiv.org/abs/math/0601460)
and [Tenenbaum, Integers with a large friable component](https://www.impan.pl/shop/en/publication/transaction/download/product/83889).
For the rough count and Buchstab equation see
[de Bruijn (1950)](https://people.clas.ufl.edu/alladik/files/de-bruijn-on-the-number-of-uncancelled-elements-in-the-sieve-of-eratosthenes-1950.pdf)
and [Fan, (1.6)](https://arxiv.org/abs/2306.03347).
The scale-invariant Poisson conditioning is from
[Arratia–Barbour–Tavaré, Theorem 3.1](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT99a.pdf).
The previous
[fixed prime-mesh note](https://github.com/mxym/math/blob/a80215c2bf66a4823eccf1ca281eee2c8c4c2bbd/research/euclidean-tensor-geometry/theoretical-cryptography/moving-prime-cutoff-prime-mesh-tv.md)
supplies the quantitative TV comparison, not a density-curve
or curvature theorem.

The additions here are the exact jump orders and magnitudes
for this one diagonal convolution, the derivative bounds and
certified interior quantiles, and the finite-size correction for
the specified size guard **with at least two distinct large
primes**. This is not a claim of a new general smooth-number
estimate, a new complexity budget, coverage of all integers
at an interior exponent, or a classification of globally
possible curvature beyond the proved intervals.

# A height threshold for nonlinear weighted product values

Let \(b,\tau\) be fixed integers, \(b\ge2,\ \tau\ge2\), and
let \(A\) be a normalized rational label given as a finite
written signed product
\[
                 A(z)=\prod_{m\ge1}(1-z^m)^{E_m},
                 \qquad E_m\in\mathbb Z .
\]
Put
\[
 F(z)=\prod_{j\ge0}A(z^{b^j})^{\tau^j},\qquad
 F(z)=A(z)F(z^b)^\tau,\qquad F(0)=1.
\]
These products are analytic and nonzero for \(|z|<1\):
the logarithmic series converges normally on compact
subdisks by the superexponential decay of \(|z|^{b^j}\).
Keep only algebraic \(\alpha\) with \(0<|\alpha|<1\).

**Theorem.** Suppose
\[
                                b>\tau^{\sqrt2}.                    \tag{1}
\]
Then precisely one of the following alternatives holds.
- The folded signature
  \[
             \left(\sum_{h\ge0}\tau^{-h}E_{s b^h}\right)_
                               {s\ge1,\ b\nmid s}
  \]
  is zero. The function is a normalized rational gauge,
  and \(F(\alpha)\) is algebraic at every such point.
- The signature is nonzero. Then \(F(\alpha)\) is
  transcendental at every such point.

In particular, for a finite family of labels with the same
\(b,\tau\) satisfying (1), every Laurent **binomial** relation over \(\overline{\mathbb Q}\)
among the product values has the same character vector as a
functional binomial. Its coefficient is exactly the
corresponding rational gauge evaluated at the point.
This does not claim that nonlinear polynomial relations
among several independent products have been classified.

For instance \(A=1-z,\ b=3,\ \tau=2\) gives a nonzero
signature and is covered at every allowed \(\alpha\).
It lies outside the \(b>\tau^2\) sufficient condition in
Kumiko Nishioka's original weighted-product example
cited in UPSTREAM.md. This is a comparison with that
precise published threshold, not a claim of exhaustive
priority for each individual value.

The new proof combines a quadratic **functional**
multiplicity bound with the subexponential weighted-product
coefficient bound at a moving circle. The former rules
out accidental auxiliary zeros on short algebraic
orbits; the latter weakens the growth condition for
the arithmetic lifting. Neither establishes the
general multivalued analogue of the linear
Mahler-specialization theorem.

## 1. A quadratic multiplicity bound

We first prove the local bound for any transcendental
formal \(F\in 1+z\mathbb C[[z]]\) solving the displayed
equation with fixed \(A=a_0/a_1\), where \(a_0,a_1\)
are polynomials nonzero at zero. For a nonzero
\(P(z,Y)\in\mathbb C[z,Y]\), with \(m=\deg_z P\) and
\(d=\deg_Y P\), it gives
\[
       \operatorname{ord}_0 P(z,F(z))
                       \le C\{d(m+d)+m\},                           \tag{2}
\]
where \(C\) depends on \(b,\tau,A\), not on the
coefficients of \(P\).

It is enough to treat each irreducible factor, counting
multiplicity. A factor depending just on \(z\) has order
at most its degree; \(Y\) has order zero. For any other
irreducible with \(d>0\), primitivity and Gauss's lemma
give an irreducible separable polynomial over
\(\mathbb C(z)\). Define
\[
 Q(z,Y)=\operatorname{Res}_U\bigl(P(z^b,U),
                                a_0(z)U^\tau-a_1(z)Y\bigr).
\]
Its \(Y\)-degree is \(d\) and
\(\deg_z Q\le \tau bm+d\max(\deg a_0,\deg a_1)\),
by the homogeneity of the Sylvester resultant in the
two coefficient lists. Equivalently its roots in \(Y\)
over a Puiseux field are the values
\(A(z)y_j(z^b)^\tau\), where \(y_j\) are the \(d\) distinct
roots of \(P(z,Y)\). The leading coefficient that
comes from \(P\) does not vanish as a polynomial in
\(z\), so \(Q\) is not zero. On the actual \(Y=F(z)\),
the same resultant, now expanded in the roots of its
second polynomial, is up to its sign
\[
        a_0(z)^d \prod_{\zeta^\tau=1}
                                P(z^b,\zeta F(z^b)).
\]
All factors are formal series with nonnegative order
and the factor for \(\zeta=1\) has order
\(b\,\operatorname{ord}_0 P(z,F(z))\).
The specialization is nonzero: a zero factor would
give an algebraic equation for the transcendental
\(F(z^b)\) over \(\mathbb C(z)\), which in turn would
make \(F\) algebraic by finite radical base change.
One could also use the transcendence of \(F\) and
\(Q\ne0\) directly.

We claim \(P\) and \(Q\) are relatively prime over
\(\mathbb C(z)\). Otherwise irreducibility implies
\(P\mid Q\), so the \(d\) candidates
\(A(z)y_j(z^b)^\tau\) include all \(d\) distinct
\(y_j(z)\), and consequently permute them.
All roots are nonzero since \(P\) is not \(Y\).
Choose any root and a cycle length \(t\). Work in
the characteristic-zero Puiseux field, where
substitution multiplies the exponent by \(b\),
and the roots of \(P(z^b,U)\) are exactly the
substituted roots. The cycle gives
\[
 y(z)=\left(\prod_{j=0}^{t-1}A(z^{b^j})^{\tau^j}\right)
                             y(z^{b^t})^{\tau^t}.
\]
Its order is zero, since it equals its order
multiplied by \((b\tau)^t\). Its constant \(c\ne0\)
satisfies \(c^{\tau^t-1}=1\).
Dividing by \(cF\) gives a normalized Puiseux unit
\(R\) satisfying \(R(z)=R(z^{b^t})^{\tau^t}\).
If \(R-1\ne0\), its first positive exponent on
the right is \(b^t\) times that on the left, impossible.
Thus \(y=cF\), contradicting transcendence. This
proves coprimality.

Now \(S(z)=\operatorname{Res}_Y(P,Q)\) is a nonzero
polynomial in \(z\) of degree at most
\[
        d\deg_z Q+d\deg_z P=O(d(m+d)).
\]
The adjugate Sylvester identity writes it as
\(U_1(z,Y)P+U_2(z,Y)Q\) with polynomial \(U_1,U_2\).
Upon substituting \(F\), both terms have order at
least \(\nu=\operatorname{ord}_0 P(z,F(z))\),
so \(\nu\le\operatorname{ord}_0 S\le\deg S\).
For products of irreducibles use additivity of the
order and the separate degree sums
\(\sum m_i=m,\ \sum d_i=d\);
\(\sum d_i(m_i+d_i)\le d(m+d)\).
This proves (2), including \(d=0\) and constant
polynomials.

## 2. Written-label growth and auxiliary polynomials

Put
\[
        a=\frac{\log\tau}{\log b}>0,\qquad
        \gamma=\frac{1+2a}{1+a}.
\]
There is a constant \(C_A\) such that for \(0<s\le1\)
\[
                   \sup_{|z|=\exp(-s)}|F(z)|
                             \le \exp(C_A s^{-a}).                  \tag{3}
\]
For a positive or negative label exponent we can
majorize the corresponding absolute value by the
inverse of \(1-|z|^m\) raised to its absolute exponent;
for positive exponents use \(1+r\le(1-r)^{-1}\).
Because \(m\ge1\), the logarithm of this majorant
is at most a fixed multiple of
\(\sum_{j\ge0}\tau^j[-\log(1-e^{-sb^j})]\).
Take \(n=\lfloor\log_b(1/s)\rfloor\), so
\(1/b<s b^n\le1\).
For \(j=n-u\), \(0\le u\le n\), the log term
is \(O(1+u)\), because \(1-e^{-t}\) is bounded
below by a positive multiple of \(t\) for \(0<t\le1\).
Those terms total \(O(\tau^n\sum_{u\ge0}(1+u)\tau^{-u})\).
For \(j=n+u\), \(u\ge1\), the log term is
\(O(\exp(-b^{u-1}))\); these terms total
\(O(\tau^n\sum_{u\ge1}\tau^u\exp(-b^{u-1}))\).
Both series converge, and \(\tau^n\le s^{-a}\).
This proves (3) for all signed labels.

The Taylor coefficients of \(F\) are integers:
each factor's binomial expansion has integer
coefficients, and only finitely many factors
affect each prescribed degree. So do all \(F^j\).
For an integer \(N\ge2\) take
\(s_N=N^{-1/(a+1)}\), \(r_N=\exp(-s_N)\).
By Cauchy's coefficient bound and (3), for
\(0\le j\le N,\ 0\le u=O(N^2)\),
\[
        \log\max(1,|[z^u]F(z)^j|)
          \le C_A N s_N^{-a}+u s_N=O(N^\gamma).                    \tag{4}
\]
The constants are uniform in this range for any
fixed numerical upper bound on \(u/N^2\).

Choose a polynomial \(P_N(z,Y)\) of separate degrees
at most \(N\) using its \((N+1)^2\) integer coefficients
as unknowns. Impose cancellation of the first
\(\lfloor(N+1)^2/2\rfloor\) coefficients of
\(G_N(z)=P_N(z,F(z))\). By (4) the integer entries
of this matrix have absolute values at most
\(H=\lceil\exp(CN^\gamma)\rceil\).
A direct pigeonhole form of Siegel's lemma supplies
a nonzero kernel vector of maximum size at most
\(4(N+1)^2H\): map integer vectors in the box
\([0,B]^{(N+1)^2}\), \(B=4(N+1)^2H\), through
the constraint matrix. Each output coordinate has
at most \(2(N+1)^2BH+1\) possibilities and the number
of rows is at most half the number of columns.
Since \((B+1)^2>2(N+1)^2BH+1\), two inputs have
the same output. Taking their difference proves the
claim. In particular \(\log H(P_N)=O(N^\gamma)\),
where \(H(P_N)\) is its max absolute coefficient.

From now on assume \(F\) transcendental.
Then \(G_N\ne0\), with first nonzero coefficient
\(g_\nu\) a nonzero integer, and (2) gives
\(cN^2\le\nu\le C N^2\).
The Cauchy majorant on \(|z|=r_N\) is
\(M_N=\exp(O(N^\gamma))\), by (3) and the
coefficient bound just proved for \(P_N\).
For \(|z|<r_N\) the normalized tail is bounded by
\[
  \left|\frac{G_N(z)}{z^\nu}-g_\nu\right|
        \le M_N r_N^{-\nu}\frac{|z|/r_N}{1-|z|/r_N},
                           \qquad z\ne0.                          \tag{5}
\]
Here \(\nu s_N=O(N^\gamma)\) by the upper
multiplicity estimate. This is the ingredient
that makes arithmetic nonvanishing uniform even
as the degree of the auxiliary polynomial grows.

For \(z_k=\alpha^{b^k}\) we have
\(|z_k|=\exp(-b^k|\log|\alpha||)\).
If \(N=N(k)\to\infty\) and \(b^k/N^\gamma\to\infty\),
(5) tends to zero and \(G_N(z_k)\ne0\), since
\(|g_\nu|\ge1\).
The upper Cauchy sum also gives
\[
                       \log |G_N(z_k)| \le -c' N^2 b^k            \tag{6}
\]
for large \(k\): sum the geometric series starting
at order \(\nu\), and absorb \(\log M_N\),
\(\nu s_N\), and the bounded geometric factor
into the strictly negative term
\(-\nu b^k|\log|\alpha||\).

## 3. A scalar arithmetic lift below the stated threshold

Suppose to the contrary that \(F(\alpha)\) is
algebraic. Write \(\theta=F(\alpha)\), \(F_k=F(z_k)\).
The product equation yields
\[
                   F_k^{\tau^k}
                   =\theta\prod_{j=0}^{k-1}
                                     A(\alpha^{b^j})^{-\tau^j}.   \tag{7}
\]
Every label value here is defined and nonzero
because \(\alpha^{b^j}\) lies in the disk.
Consequently \(F_k\) is algebraic of degree at
most \(\tau^k\) over the fixed number field
\(K_0=\mathbb Q(\alpha,\theta)\).
With the absolute logarithmic Weil height \(h\),
the rational-function estimate
\(h(A(\alpha^{b^j}))=O_A(1+b^j h(\alpha))\) and
\(h(x^t)=|t|h(x)\) applied to (7) give
\(h(F_k)=O_{A,b,\tau,\alpha,\theta}(b^k)\).
Also \(h(z_k)=b^k h(\alpha)\).
Thus the elementary height bound for evaluating
a polynomial of separate degrees \(N,N\) gives
\[
                h(G_N(z_k))=O(N b^k+N^\gamma).
\]
Since a nonzero algebraic number at a fixed
embedding satisfies
\(\log |x|\ge-[\mathbb Q(x):\mathbb Q]h(x)\)
by the product formula, we obtain when
\(b^k/N^\gamma\to\infty\)
\[
                   \log |G_N(z_k)|\ge -C'\tau^k N b^k.             \tag{8}
\]
All constants are independent of \(k\) and \(N\);
dependence on the hypothesized algebraic \(\theta\)
is harmless.

The identity \(a\gamma<1\) is equivalent to \(2a^2<1\),
and hence to (1). Choose a fixed \(\delta>0\)
with \((1+\delta)\gamma\log\tau<\log b\), and
take \(N(k)=\lceil\tau^{(1+\delta)k}\rceil\).
Then \(b^k/N^\gamma\to\infty\) and
\(N/\tau^k\to\infty\).
The first inequality supplies nonvanishing, (6),
and (8); the second contradicts their conjunction.
Thus every such \(F(\alpha)\) is transcendental
whenever \(F\) is transcendental.

The [pinned weighted folding theorem](https://github.com/mxym/math/commit/e468c3d1375e20c2487a76124128a361e2870803)
says exactly which written labels have rational normalized
solutions, and gives functional transcendence of every
nonzero-fold label. Its normalized rational gauges are
signed binomial products and have no poles in the disk.
This proves both alternatives. For a same-weight family
and an integer character vector, the monomial product
of its \(F_i\) is itself the weighted product of the
signed label \(\prod_i A_i^{u_i}\).
Applying the scalar theorem to it proves the statement
about every binomial relation over \(\overline{\mathbb Q}\), including Laurent
characters with negative exponents. There is still
no conclusion about a relation with three or more terms,
different weights in an undecomposed raw product, or
the remaining strict parameter range.

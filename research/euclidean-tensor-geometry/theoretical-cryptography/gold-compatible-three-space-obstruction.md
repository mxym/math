# No exceptional three-dimensional Gold-compatible spaces

The three-dimensional part of Chase–Lisoněk's compatibility question has a negative answer for **every** odd degree and every Gold exponent. A three-dimensional compatible space cannot hide a nonlinear restriction by mapping to a subspace only as a set: every line is actually preserved. The obstruction is an explicit Artin–Schreier identity, not a finite-dimensional search.

## 1. Result

Let \(K=\mathbb F_{2^n}\) with \(n\ge3\) odd, \(1\le k<n\), and \(\gcd(k,n)=1\). Put \(q=2^k\), \(F(x)=x^{q+1}\), and \(\pi(x)=x^{-(q+1)}\), with \(\pi(0)=0\). Then \(\pi\) is a permutation of \(K\). A three-dimensional \(\mathbb F_2\)-subspace \(U\) has \(\pi(U)\) a subspace if and only if \(3\mid n\) and
\[
                          U=a\mathbb F_8\quad(a\in K^\times).
\]
There are \((2^n-1)/7\) such spaces when \(3\mid n\), and none otherwise. In the convention of [Chase–Lisoněk, Definition 3.2 and Problem 3.7](https://arxiv.org/abs/2110.15582), the compatible space is \(W=\pi(U)\), since their power is the inverse of \(\pi\); the same classification holds for \(W\).

The number of \(n\)-dimensional Walsh-zero spaces of \(F\) with second projection of dimension three is exactly
\[
                  t_{n,k}(3)=
                   \begin{cases}
                       8(2^n-1)/7,&3\mid n,\\
                       0,&3\nmid n .
                   \end{cases}                                  \tag{1}
\]
No statement is made about unclassified higher ranks, even-dimensional powers, or the general APN permutation question. The method here is independent of bounded exponent offsets and does not construct a cryptographic procedure.

## 2. A reciprocal-sum obstruction to a line acquiring span three

We first prove a local statement: no three-dimensional space \(W\) with
\[
                          \sum_{w\in W\setminus0} w^{-1}=0         \tag{2}
\]
can be spanned by the three nonzero images of a two-dimensional input space whose image is not a line.

Assume the contrary. Multiplying the input line by a scalar and using homogeneity of \(\pi\), scale its points to \(1,t,1+t\) with \(t\notin\{0,1\}\). The corresponding scaling of \(W\) retains (2). Write \(c=\pi(t)\), \(d=\pi(1+t)\). By the assumption that these images do not form a line, \(1,c,d\) are a basis of \(W\). Let
\[
    s=c+1,\quad a=cs,\quad b=a+1,\quad S=c+s d.
\]
All \(c,d,s,a\) are nonzero. The numerator identity for the subspace \(\langle1,c\rangle\) is
\[
             P_2(X)=X^4+bX^2+aX.
\]
Indeed adjoining \(c\) to \(\{0,1\}\) gives \((X^2+X)^2+(c^2+c)(X^2+X)\). Adjoining \(d\) then gives
\[
             P_W(X)=P_2(X)^2+P_2(d)P_2(X).
\]
For any linear subspace with monic subspace polynomial \(P_W\), its coefficient of \(X^2\) divided by its nonzero coefficient of \(X\) is the sum of reciprocals of the nonzero roots. This follows by expanding \(P_W(X)/([X]P_W(X)\,X)=\prod_{w\ne0}(1+X/w)\). Consequently (2) says
\[
                    G:=b d^4+b^2 d^2+ab d+a^2=0.                \tag{3}
\]

On the input line, expanding the power gives
\[
    t^q+t=1+t^{q+1}+(1+t)^{q+1}
         =1+c^{-1}+d^{-1}=\frac{S}{cd}=:\alpha ,
    \qquad
    t^q t=c^{-1}.                                               \tag{4}
\]
The fixed field of \(q\)-Frobenius in \(K\) is \(\mathbb F_2\), so \(\alpha\ne0\) and \(S\ne0\). Thus the two elements \(t,t^q\) are roots of \(Y^2+\alpha Y+c^{-1}\). In particular
\[
                            (t/\alpha)^2+t/\alpha
                                           = \frac{c d^2}{S^2}. \tag{5}
\]

There is a second Artin–Schreier expression for the same right hand side, differing by 1. Explicitly let
\[
                           N=ac+c^2d+bs d^2+b d^3 .
\]
In the polynomial ring \(\mathbb F_2[c,d]\) with the displayed definitions of \(s,a,b,S\), one has the identity
\[
          N^2+aSN+a^2S^2+a^2 c d^2
                 =(b d^2+c^2)\,(b d^4+b^2d^2+ab d+a^2).         \tag{6}
\]
Both sides can be checked by expansion in \(d\): the \(d^6,d^5,d^4,d^3,d^2,d,d^0\) coefficients, in that order, are
\[
       b^2,\quad 0,\quad b^3+c^2b,\quad ab^2,\quad
       ba^2+c^2b^2,\quad c^2ab,\quad c^2a^2.
\]
Using (3) and dividing (6) by \(a^2 S^2\) gives
\[
                        (N/(aS))^2+N/(aS)
                                      =1+\frac{c d^2}{S^2}.      \tag{7}
\]
Adding (5) and (7) would make \(Y^2+Y=1\) solvable in \(K\). Such a solution would lie in \(\mathbb F_4\setminus\mathbb F_2\), which cannot be contained in an odd-degree extension. This proves the local statement.

## 3. Classification and count

A Gold exponent is a permutation exponent in odd degree: a common divisor of \(q+1\) and \(2^n-1\) would divide \(2^{\gcd(2k,n)}-1=1\). For compatible \(U\) of dimension three, \(W=\pi(U)\) therefore meets (2), because
\[
                \sum_{w\in W\setminus0} w^{-1}
                                    =\sum_{u\in U} u^{q+1}=0.
\]
The last expression is the sum of a product of two binary-linear forms in three binary coordinates on \(U\). Upon expanding, each monomial uses at most two distinct coordinates, and so sums to zero. Every line of \(U\) now maps to a line by Section 2. As \(\pi(0)=0\), this means \(\pi|_U\) is linear.

For clarity, the [earlier rank-two rule](gold-ortho-rank-two-walsh-spaces.md) can be recovered in one calculation. For an input line normalized to \(1,t,1+t\), the condition \(1+\pi(t)+\pi(1+t)=0\) gives
\[
            (t t^q+t+1)(t t^q+t^q+1)=0
\]
after multiplication by the nonzero denominator \(t t^q(1+t)(1+t^q)\). It implies \(t^q=g(t)\) or \(g^2(t)\), where \(g(t)=1+1/t\) has order three on \(K\setminus\{0,1\}\) and commutes with Frobenius. Hence \(t^{q^3}=t\). Coprimality of \(k,n\) forces \(t\in\mathbb F_{2^{\gcd(3,n)}}\). Fixing a nonzero vector of \(U\) and taking all the corresponding ratios shows that \(3\mid n\) and \(U\) is contained in a scalar \(\mathbb F_8\), hence equals it by dimension. Conversely on \(\mathbb F_8\), \(\pi\) is Frobenius: modulo 7 the exponent is 4 or 2 as \(k\) is 1 or 2 modulo 3. Scaling preserves this linearity. The scalar copies number \((2^n-1)/7\) because their scalar stabilizer is precisely \(\mathbb F_8^\times\).

To count the Walsh-zero lifts, use the trace dot product in \(K\). For \(b\ne0\), the polar form of \(x\mapsto\operatorname{Tr}(bF(x))\) has unique nonzero radical vector \(u=\pi^{-1}(b)\) and the quadratic takes value \(\operatorname{Tr}(1)=1\) there. Thus \((h,b)\) is a Walsh zero if and only if \(\operatorname{Tr}(h u)=0\), by squaring the Walsh sum and summing over the two radical elements. The zero rule also follows from [Chase–Lisoněk, Proposition 3.1](https://arxiv.org/abs/2110.15582). For a Walsh-zero space with second projection \(W\) of dimension three, let \(U^\perp\) be its horizontal kernel. The rule on every point of each horizontal affine fiber forces \(\pi^{-1}(W)=U\). Each fiber is specified by a bilinear form \(\Psi(w,u)\) between \(W\) and \(U\), and all fibers are Walsh-zero fibers precisely when \(\Psi(\pi(u),u)=0\) on \(U\). This is the corresponding case of the general [projected Walsh-space criterion, Theorem 8](https://arxiv.org/html/2611.10269v1). Since \(\pi:U\to W\) is linear and invertible in the classified case, it identifies the allowed forms with alternating forms on a three-dimensional binary space. Such forms have three free entries above the diagonal, giving eight lifts per compatible copy and (1).

The scalar examples already appear in Chase–Lisoněk's Proposition 3.4 and Corollary 3.6; their Problem 3.7 asks for possible additional examples, and their discussion following Corollary 3.6 concerns computer checking of **two**-dimensional compatibility. The prior [Newton-band result](gold-compatible-newton-bands.md) settles all ranks at offsets at most three and parts of the higher-offset range. The additional conclusion of this note is the complete rank-three converse for arbitrary offsets, via (6). The verifier checks (6) symbolically and tests the finite-field statements, but is not a hypothesis of the proof.

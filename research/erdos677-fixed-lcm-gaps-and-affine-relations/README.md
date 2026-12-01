# Bounded gaps between least common multiples of consecutive blocks

Research note; no external refereeing. The polynomial finiteness theorem used below is due to Beukers, Shorey, and Tijdeman and to Rakaczki. The results here concern its specialization to actual least common multiples, including the arithmetic tests for the exceptional two-versus-four case.

For integers \(k\ge2\) and \(x\ge k\), let
\[
 F_k(x)=\prod_{i=0}^{k-1}(x-i),\qquad
 L_k(x)=\operatorname{lcm}(x-k+1,\ldots,x),\qquad
 D_k(x)=F_k(x)/L_k(x).
\]
The argument uses right endpoints, not starting points.

**Theorem 1 (fixed additive gaps).** Fix any \(k,l\ge2\) and integer \(h\). There are only finitely many pairs of **distinct** blocks such that
\[
 L_k(x)-L_l(y)=h .
 \tag{1}
\]
Overlap is allowed. Consequently, for every fixed \(K\ge2\), each sufficiently large value among all blocks of lengths \(2,\ldots,K\) is attained by at most one block. The gaps between consecutive distinct values in their union tend to infinity.

**Theorem 2 (affine relations between different lengths).** Fix \(2\le k<l\) and \(u,v\in\mathbb Q\) with \(u>0\). The equation \(L_k(x)=uL_l(y)+v\) has finitely many solutions unless \((k,l)=(2,4)\). In that case its solution count with \(y\le Y\) is either bounded, or asymptotic to a positive constant times \(Y\), or asymptotic to a positive constant times \(\log Y\). The tests below distinguish these alternatives and give the constants. In the two infinite cases the blocks are eventually disjoint.

## 1. The product correction and the Diophantine input

For a prime \(p\), let \(N_j\) be the number of terms of a \(k\)-block divisible by \(p^j\). The exponent of \(p\) in \(D_k(x)\) is \(\sum_{j\ge1}\max(N_j-1,0)\): the product counts every multiple at level \(j\), and the LCM counts one if the level occurs. In a block of length \(k\), \(N_j-1\le\lfloor (k-1)/p^j\rfloor\) whenever \(N_j>0\). In particular
\[
 D_k(x)\mid(k-1)!.
 \tag{2}
\]
For \(k=2\) this gives \(D_2=1\). In every four-block there are two even terms, exactly one of which is divisible by four. This contributes a factor 2 to \(D_4\). There are two multiples of 3 exactly when they are the two endpoints, and there cannot be two multiples of 9. All other primes contribute nothing. Hence, exactly,
\[
 D_4(y)=
 \begin{cases}
  6& (y\equiv0\bmod3),\\
  2& (y\not\equiv0\bmod3).
 \end{cases}
 \tag{3}
\]

We use the integer-solutions part of [Rakaczki, *Acta Arithmetica* 110 (2003), Theorem 2, pp. 341–342](https://doi.org/10.4064/aa110-4-3). In the notation here, take \(2\le k\le l\), \(\lambda>0\) rational and \(c\) rational. The equation
\[
 F_k(x)=\lambda F_l(y)+c
 \tag{4}
\]
has only finitely many integer solutions outside this list of possible exceptions:
- \(k=l,\ \lambda=1,\ c=0\);
- \((k,l)=(2,2)\);
- \((k,l)=(2,4)\) and \(4\lambda-4c=1\) or \(9\lambda+16c=-4\);
- \((k,l)=(4,4)\) and \(\lambda-c=1\).

The negative-\(\lambda\) exception in Rakaczki's statement does not occur here. The theorem lists possible exceptions, not a promise of infinitely many integer solutions for every parameter on the list. In the unshifted case \(c=0\), the corresponding finiteness theorem was given earlier by Beukers, Shorey, and Tijdeman, as recorded under Theorem B on p. 340 of Rakaczki's paper.

## 2. Proof of Theorem 1

By swapping blocks and replacing \(h\) by \(-h\) if necessary, assume \(k\le l\). Split (1) by the finitely many values \(a=D_k(x)\), \(b=D_l(y)\) from (2). Each branch satisfies (4) with \(\lambda=a/b\) and \(c=ah\).

If \(k=l,\lambda=1,c=0\), then \(x=y\), because \(F_k\) is strictly increasing on integers \(x\ge k\). These are identical blocks. If \(k=l=2\), use \(L_2(x)-L_2(y)=(x-y)(x+y-1)\), which has only finitely many solutions when \(h\ne0\) and only identical blocks when \(h=0\).

If \((k,l)=(2,4)\), then \(\lambda\in\{1/2,1/6\}\) and \(c=h\in\mathbb Z\). The first exception would require \(h=\lambda-1/4\), and the other \(h=-1/4-9\lambda/16\). Neither is an integer at either value of \(\lambda\).

Finally, for \((k,l)=(4,4)\) put \(Q(t)=t^2-3t+1\). The identity \(F_4(t)=Q(t)^2-1\) gives, in the exception \(\lambda-c=1\),
\[
 Q(x)^2=\lambda Q(y)^2.
\]
As \(Q(x),Q(y)>0\) for \(x,y\ge4\), \(\lambda\) must be a rational square. But by (3), the ratio \(a/b\) is one of \(1,3,1/3\). Its only square is 1, reducing to \(c=0\) and \(x=y\). Thus (4) is either in its finite range or has no additional distinct-block solutions in every branch.

For fixed \(K\) and \(H\ge0\), now take a finite union over \(k,l\in\{2,\ldots,K\}\) and integers \(|h|\le H\). There are only finitely many distinct-block pairs with LCMs at distance at most \(H\). Taking \(H=0\) proves eventual uniqueness, and arbitrarily large \(H\) gives the gap limit.

## 3. Proof of Theorem 2 and the exact tests

A finite splitting by (2) changes \(L_k(x)=uL_l(y)+v\) to (4) with \(\lambda=ua/b\), \(c=va\). Since \(k<l\), only the two \((2,4)\) exceptions in (4) remain. For this pair, \(a=1\). For a given \(b\in\{2,6\}\) put \(\lambda=u/b\) and restrict to \(D_4(y)=b\). Write
\[
 t_b=\#\{r\bmod 3: D_4(y)=b\text{ for }y\equiv r\bmod3\},
 \quad t_2=2,\quad t_6=1.
\]
All nonexceptional branches contribute a bounded number of solutions. At most one choice of \(b\) can meet either exceptional equation: \(v+1/4\) is positive in the first exception and negative in the second, and in either case fixes \(\lambda\) uniquely.

### 3.1. The quadratic branch: \(v=\lambda-1/4\)

Here
\[
 (2x-1)^2=4\lambda Q(y)^2 .
\]
Thus positive solutions require \(\rho=2\sqrt{\lambda}\) rational. Write \(\rho=A/B\) in positive lowest terms. The exact integer condition is that \(A,B\) be odd and \(B\mid Q(y)\). In fact \(Q(y)\) is always odd, so the right side after taking the positive square root is an odd integer exactly under those conditions. Given such a sufficiently large \(y\), the unique \(x\) is \((1+\rho Q(y))/2\).

Let \(R_B=\#\{r\bmod B:Q(r)\equiv0\bmod B\}\), with \(R_1=1\). Since \(Q(y)\equiv y^2+1\bmod3\) has no zero, \(R_B>0\) implies \(3\nmid B\). The Chinese remainder theorem now combines \(B\mid Q(y)\) with the prescribed \(D_4(y)\). This branch is infinite exactly when \(\rho\) is rational, \(A,B\) are odd, and \(R_B>0\). In that case the count is
\[
 \frac{t_b R_B}{3B}Y+O(1).
 \tag{5}
\]
Equivalently, for odd \(B\), its allowed prime factors other than 5 are primes at which 5 is a quadratic residue, and the exponent of 5 is at most one. This follows from \(4Q(y)=(2y-3)^2-5\), lifting simple roots at odd primes other than 5, and the failure of \(z^2\equiv5\bmod25\).

Example: on the class \(3\nmid y\), this gives \(L_2(x)=L_4(y)/2\) with \(x=(1+Q(y))/2\) for every \(y\ge4\).

### 3.2. The Pell branch: \(v=-1/4-9\lambda/16\)

Write \(\lambda=A/B\) in positive lowest terms, let \(\Delta=AB\), and put \(w=2y-3\). The identities
\[
 F_4(y)-9/16=\frac{w^2(w^2-10)}{16},\qquad
 4(2x-1)^2=\lambda w^2(w^2-10)
\]
give \(z=2B(2x-1)/w\) with \(z^2=\Delta(w^2-10)\). Thus \(z\) is an integer, since a rational with integer square is an integer. Conversely, positive integers \(z,w\) solving
\[
 z^2-\Delta w^2=-10\Delta
 \tag{6}
\]
recover \(y=(w+3)/2\) and \(x=(1+wz/(2B))/2\), provided
\[
 w\ \text{is odd},\qquad wz\equiv 2B\bmod4B,\qquad
 \begin{cases}
   3\mid w,& b=6,\\
   3\nmid w,& b=2,
 \end{cases}
 \tag{7}
\]
and the endpoints are large enough. The last condition is precisely (3).

If \(\Delta\) is square, the left side of (6) factors into two integer linear forms with fixed nonzero product, so its solutions are finite. Suppose \(\Delta\) is nonsquare. Fix an integer Pell unit \(\epsilon=e+f\sqrt{\Delta}>1\) of norm 1 which is \(1\bmod M\) in \(\mathbb Z[\sqrt{\Delta}]\), where \(M=\operatorname{lcm}(4B,6)\). Such a unit exists by taking a positive power of any integer positive norm-one Pell unit: its class modulo \(M\) is invertible in a finite ring. Multiplication by \(\epsilon\) and by its inverse preserves (6), both coefficients modulo \(M\), and therefore all of (7).

Let \(R\) be the number of integer pairs \(z,w\) satisfying (6), (7), and
\[
 1\le z+w\sqrt{\Delta}<\epsilon .
 \tag{8}
\]
No sign constraint on the individual coefficients is imposed in this test. This is a finite set: for \(\alpha=z+w\sqrt{\Delta}\) in (8) its conjugate is \(-10\Delta/\alpha\), which bounds both \(z,w\). Every positive-\(\alpha\) solution belongs to a unique orbit with its representative in (8), by multiplication by an integer power of \(\epsilon\). From every such representative the positive powers eventually have \(z,w>0\) and give valid positive endpoints. Hence this branch is infinite exactly when \(R>0\).

Along an orbit,
\[
 w_j=\frac{\alpha\epsilon^j+10\Delta/(\alpha\epsilon^j)}{2\sqrt{\Delta}}.
\]
Positivity of \(z,w\) and the lower bounds on the endpoints exclude all sufficiently negative \(j\). For large positive \(j\), \(w_j\sim \alpha\epsilon^j/(2\sqrt\Delta)\), so each orbit contributes \((\log Y)/\log\epsilon+O(1)\) solutions with \(y\le Y\). The branch count is therefore
\[
 \frac{R}{\log\epsilon}\log Y+O(1).
 \tag{9}
\]
Formula (9) does not require a description of a full unit group; any fixed unit satisfying the congruence works.

Example: take \(b=2,\lambda=4/15\). Then \(u=8/15,\ v=-2/5,\ (z,w)=(30,5)\), and \(\Delta=60\). This pair satisfies (6) and (7), so there are infinitely many solutions to \(15L_2(x)=8L_4(y)-6\) in these endpoint classes. The unit \(31+4\sqrt{60}\) has norm 1; a positive power is \(1\bmod 60\).

In either infinite branch \(x\) grows as a positive constant times \(y^2\). This follows directly from \(x=(1+\rho Q(y))/2\) in the quadratic branch and \(z\sim\sqrt\Delta\, w\) in the Pell branch. Thus the two blocks are eventually disjoint.

## 4. Relation to prior work and scope

[Erdős's original Acta paper (1979), p. 78](https://combinatorica.hu/~p_erdos/1979-23.pdf#page=8) asks the equal-length zero-gap question now listed as [#677](https://www.erdosproblems.com/677). Erdős and Graham's 1980 monograph, p. 76, already records fixed *equal*-length finiteness. [Danesh and Bianchetti (2026)](https://doi.org/10.14445/22315373/IJMTT-V72I9P101) study equal-length zero-gap exclusions; [Farhi and Kane (2009)](https://doi.org/10.1090/S0002-9939-08-09730-X) determine periods of the product-to-LCM correction. Neither a new general polynomial result nor a new claim about equal-length zero-gap finiteness is made here. The conclusions above are for actual LCM values: fixed additive gaps for any two bounded lengths and definite tests and growth rates for the exceptional cross-length affine families. The argument does not give a uniform cutoff as lengths grow, does not decide whether any two *disjoint equal-length* blocks can have equal LCMs, and does not claim effective finiteness outside the explicitly treated branches.

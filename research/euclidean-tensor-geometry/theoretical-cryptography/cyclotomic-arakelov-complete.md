# The Arakelov size conjecture for every cyclotomic field

For the standard van der Geer–Schoof size function on the degree-zero Arakelov class group, the unique maximum on **every cyclotomic number field** is the trivial class.

More precisely, let \(K=\mathbb Q(\zeta_M)\), \(d=\varphi(M)\), and \(O=O_K\). For a fractional ideal \(I\ne0\) and positive weights \(w_j=w_{\bar j}\) on the embeddings, normalized by \(\prod_j w_j=N(I)^{-2}\), define
\[
 E_{I,w}(x)=\frac1d\sum_j w_j|\sigma_j(x)|^2,\qquad
 \Theta(t;I,w)=\sum_{x\in I} e^{-t E_{I,w}(x)} .
\]
We prove
\[
 \Theta(t;I,w)\le\Theta(t;O,\mathbf1)\quad(t\ge3d)
 \tag{1}
\]
for all \(d\ge8\), and also for \(K=\mathbb Q(\zeta_5)\) at \(t\ge12\). In these ranges equality holds precisely when \(I=\alpha O\) and \(w_j=|\sigma_j(\alpha)|^{-2}\) for some \(\alpha\in K^\times\). The standard size function is \(h^0=\log\Theta(\pi d;\cdot)\); the remaining small cases at this standard time follow from the prior results in Section 5.

The new proof extends the earlier [dyadic theorem](https://github.com/mxym/math/blob/bd5aec8147681af3aa0f63d4ecd1af3caa6c674e/research/euclidean-tensor-geometry/theoretical-cryptography/dyadic-arakelov-global.md) and [degree-at-least-64 theorem](https://github.com/mxym/math/blob/a5c2e2e55d92861ed0a8ebb36d35f78db54d3a0b/research/euclidean-tensor-geometry/theoretical-cryptography/cyclotomic-arakelov-global.md). The main additional steps are to improve global localization by repeatedly separating a short element from the other elements in its ideal, and to use the arithmetic description of the first nonroot shell in the resulting local comparison. Only five explicit untwisted lattices need a finite shell count. There is no ideal-class restriction or preassigned weight band. This proves the cyclotomic family case, not the general conjecture.

## 1. Ideal-wise separation and a uniform Euler budget

In this section assume \(d\ge8\) and \(M\) is not a power of two. The root-of-unity group has order \(W=\operatorname{lcm}(2,M)\ge2d\): adjoining an additional root of unity replaces \(M\) by a multiple with Euler totient \(d\), which can only add one factor of 2 to an odd conductor without increasing its totient. The roots act freely on the nonzero elements and preserve every weighted energy.

For \(x\ne0\) in \(I\) write \(J=(x)I^{-1}\) and \(j=N(J)\). The arithmetic–geometric mean gives \(E_{I,w}(x)\ge j^{2/d}\). For several root-of-unity orbits in the same \(J\), Section 1 of the [dyadic theorem](https://github.com/mxym/math/blob/bd5aec8147681af3aa0f63d4ecd1af3caa6c674e/research/euclidean-tensor-geometry/theoretical-cryptography/dyadic-arakelov-global.md) gives two results valid in every CM field. Indeed the arrays \(X_{\sigma,i}=w_\sigma|\sigma(x_i)|^2/j^{2/d}\) have product one in a column, and \(\prod_\sigma|X_{\sigma,i}-X_{\sigma,k}|\ge1\) for distinct orbits: it is the absolute norm of a nonzero difference of totally positive unit norms. Then
\[
 \frac{E_{I,w}(x_i)+E_{I,w}(x_k)}{j^{2/d}}\ge\sqrt5
 \tag{2}
\]
by applying superadditivity of the geometric mean to \((X_i+X_k)^2=(X_i-X_k)^2+4X_iX_k\). Also the largest normalized energy among \(N\) such orbits is at least \(\eta_N=D_N^{-1/[N(N-1)]}\), where the real Vandermonde maximum and its Schur–Laguerre formula are as in the cited proof:
\[
 D_N=(N-1)^{-N(N-1)}(N!)^2
       \prod_{j=1}^{N-1}j^j(j+1)^{j-1}.
 \tag{3}
\]
Below we use the following rational lower bounds, verified from (3) by the accompanying checker. An index \(N\) gives a bound for the \(N\)-th orbit even if earlier orbits were omitted from the list.
\[
\begin{array}{c|rrrrrrrrrrrr}
N&10&12&14&16&20&24&28&32&40&48&56&64\\
1000\,\eta_N>&1202&1253&1292&1323&1369&1403&1429&1449&1480&1501&1518&1530\\
\end{array}\qquad
\begin{array}{c|rrrrrrrrrrr}
N&80&96&128&192&256&384&512&768&1024&1536&2048\\
1000\,\eta_N>&1549&1563&1580&1599&1610&1621&1627&1633&1636&1640&1640
\end{array}
\tag{4}
\]

The Euler budget is uniform here even for small non-dyadic conductors. For rational prime \(p\), write \(M=p^a k\) with \(p\nmid k\), and let \(f=\operatorname{ord}_k(p)\) (set \(f=1\) if \(k=1\)). The common norm above \(p\) is \(U=p^f\), and the number of primes is \(g=\varphi(k)/f\). This follows by reducing the cyclotomic polynomial and taking Frobenius orbits of the primitive \(k\)-th roots, as in Section 2 of the [large-degree proof](https://github.com/mxym/math/blob/a5c2e2e55d92861ed0a8ebb36d35f78db54d3a0b/research/euclidean-tensor-geometry/theoretical-cryptography/cyclotomic-arakelov-global.md). Thus \(U\ge p\), \(g\le k\le U\). The case \(U=2\) forces a power-of-two conductor and is excluded. For \(U=3,4,5,7\), respectively, upper bounds for \(g\) are \(1,1,2,2\): use \(k\mid U-1\), and for \(U=4\) also \(f=2\). Each such norm corresponds to at most one rational prime. For \(U\ge8\) sum \(2\max(p,8)^{-5}\) over all integers \(p\ge2\); the integral test from 8 onward gives \(5/(2\cdot8^4)\). It follows that, for \(s\ge6\),
\[
 \log \zeta_K(s)\le
 \frac1{3^6-1}+\frac1{4^6-1}+\frac2{5^6-1}+\frac2{7^6-1}
       +\frac5{2\cdot 8^4},
 \qquad \zeta_K(s)<Z=\frac{1003}{1000}.
 \tag{5}
\]
Here \(-\log(1-x)\le x/(1-x)\) applies to the four small factors, \(g[-\log(1-U^{-6})]\le2U^{-5}\) to the rest, and \(e^y\le(1-y)^{-1}\) to the total.

## 2. Bootstrap the short orbit

Put \(p_0=559/500<\sqrt5/2\) and split at energy \(b_0=41/25\). Within \(E\le b_0\) call an orbit short if \(E/j^{2/d}\le p_0\). There is at most one short orbit per ideal by (2). There are at most 2047 orbits with \(E\le b_0\) in an ideal by (4). For the nonshort orbits, order after omitting the short one, if present. Form the staircase with starting index 1 and lower bound \(p_0\), the subsequent indices and rational bounds in (4), and terminal index 2048. If \(n_i\) is the length between consecutive indices and \(r_i\) the lower bound at the start, put
\[
 B_t(L)=\sum_i n_i \exp\{-t(\max(L,r_i)-1)\}.
\]
For \(j\ne1\) the normalized contribution from energies \(\le b_0\), using \(W e^{-t}\) as unit, is at most
\[
                    (Z-1)(1+B_t(p_0)).
\]
Indeed each \(E/j^{2/d}\ge r\ge1\) gives \(E-1\ge r-1+(2/d)\log j\), so the sum of the norm weights is controlled by (5) at \(s=2t/d\).

For energies above \(b_0\), the global packing count of vectors at energy \(\le u\) is at most \((1+2\sqrt u)^d\), because minimum distance is at least one. Its logarithmic derivative for \(u\ge1\) is at most \(d/3\). The bound is used for the whole high tail, with no class information. Stieltjes integration of the Boltzmann weights, omitting its nonpositive boundary term, bounds this tail divided by \(W e^{-t}\) by
\[
                       H_t\le\frac9{16d}
                        \exp\{(51/40)d-(16/25)t\}.
 \tag{6}
\]
Here \(W\ge2d\), \(\log(1+2\sqrt{b_0})<51/40\), and \(t/(t-d/3)\le9/8\).

Suppose \(\Theta(t;I,w)\ge\Theta(t;O,\mathbf 1)\ge1+We^{-t}\). Without a short \(j=1\) orbit, the previous bounds and \(B_t(p_0)\) for \(j=1\) give a total less than \(We^{-t}\), by the first step below. Therefore \(I=\alpha O\) for a representative \(\alpha\) of that short orbit, with energy \(\mu=E_{I,w}(\alpha)\). If \(u=t(\mu-1)\) is bounded above by \(u_*\), every other orbit in \(j=1\) has energy at least \(2p_0-1-u_*/t\) by (2). Its normalized contribution, together with the \(j\ne1\) and high bounds, is at most
\[
 H_t+(Z-1)(1+B_t(p_0))
       +B_t\!\left(\max\{p_0,2p_0-1-u_*/t\}\right).
 \tag{7}
\]
On the first step use \(p_0\) in the last term. Whenever this error bound is \(<1-e^{-u_{\rm new}}\), the necessary inequality \(e^{-u}+\text{error}\ge1\) yields \(u<u_{\rm new}\). The following exact choices suffice, with successive \(u_{\rm new}\) from left to right:
\[
\begin{array}{c|l|c|c|c}
d &u_{\rm new}&r&a&\ell\\ \hline
8 &5/6,\ 11/100,\ 31/500,\ 29/500&3/20&6/7&97/100\\
10&8/25,\ 19/1000,\ 2/125 &3/40&12/13&99/100\\
\ge12&29/200,\ 13/2000,\ 61/10000&1/20&19/20&99/100
\end{array}
\tag{8}
\]
The checker tests these inequalities at \(d_0=8,10,12\), \(t_0=3d_0\). They hold for \(d\ge d_0,\ t\ge3d\) in each row's scope: (6) decreases even at \(t=3d\), and \(B_t\) decreases in both \(t\) and its lower energy cutoff, which increases with \(t\) when \(u_*\) is fixed.

Move the twist to \(O\) by multiplying by \(\alpha\), and put \(h_j=\log(w_j|\sigma_j(\alpha)|^2)\). Then \(\sum_j h_j=0\) and
\[
 \sum_j(e^{h_j}-1-h_j)=d(\mu-1)\le u_*/3.
\]
Each coordinate occurs twice by conjugation. The final \(u_*\) in each row of (8) satisfies \(e^{-r}-1+r>u_*/6\), so \(|h_j|<r\). (The same function is larger at positive \(r\).) The checker also verifies \(e^{-r}>a\) and \(1-u_*/2>\ell\).

## 3. Local estimates for every degree at least eight

Write \(E(x)=E_{O,\mathbf 1}(x)\) and \(E_v(x)=d^{-1}\sum_j e^{v h_j}|\sigma_j(x)|^2\) for \(0\le v\le1\). The roots of unity lose at least
\[
                    W e^{-t}\frac{a\ell}{2d}\,t\|h\|_2^2
 \tag{9}
\]
from \(v=0\) to 1. In fact \(\mu-1\ge (a/2d)\|h\|_2^2\), and \(1-e^{-u}\ge u(1-u/2)>\ell u\) when \(u>0\). The derivative at \(v=0\) of the nonroot tail is zero: Galois permutation makes the embedding sums of \(|\sigma_j(x)|^2 e^{-tE(x)}\) equal and \(\sum_j h_j=0\). Derivatives can be taken termwise since \(E_v(x)\ge aE(x)\). Let \(c=1/a\). The conjugate pairing gives \(\max_j |h_j|\le \|h\|_2/\sqrt2\); consequently
\[
 |E'_v(x)|\le c\,E(x)\|h\|_2/\sqrt2,\qquad
 E''_v(x)\le c\,E(x)\|h\|_2^2/2 .
\]
All nonroots here have \(E(x)\ge3/2\), by [Ojala, Lemma 2.4](https://www.mscand.dk/article/download/11590/9606), which records the Cassels height separation. Taylor's bound for the tail and (9) give the following sufficient condition for strict decrease at nonzero \(h\):
\[
 \frac{dt}{a\ell W}
 \left(\frac{c^2}{2}+\frac{c}{3t}\right)
 \sum_{x\notin \mu_K\cup\{0\}} E(x)^2 e^{-t(aE(x)-1)} < 1 .
 \tag{10}
\]

For a cutoff \(B\ge1\), put \(D=at-d/3>0\), and suppose \(atB>2\). The packing bound used in Section 2, this time applied with weight \(u^2 e^{-at u}\), gives
\[
 \sum_{E(x)\ge B} E(x)^2 e^{-t(aE(x)-1)}
 \le at\left(\frac{B^2}{D}+\frac{2B}{D^2}+\frac2{D^3}\right)
       \exp\{d\log(1+2\sqrt B)-(aB-1)t\}.
 \tag{11}
\]
This follows by integrating \(at u^2 e^{-at u}\) against the count bound after integrating by parts, again dropping the nonpositive boundary term. The same bound holds for a strict cutoff.

For \(d\ge12\), use \(B=5/3\). The only nonroot energy below that cutoff is \(3/2\), by [Ojala's Lemma 2.4](https://www.mscand.dk/article/download/11590/9606). For this energy, \(x\overline x\) is one of \((3\pm\sqrt5)/2\), since \(x\) is equivalent to \(1+\zeta_5\) under conjugacy and multiplication by a root of unity. These two algebraic numbers are units. Hence such \(x\) is a unit, and for each value of \(x\bar x\), the ratio between any two representatives is a unit with all conjugates of absolute value one, hence a root of unity. This shell therefore contributes at most \(2W\) elements. For (11) its prefactor before the exponential is at most 4, and \(\log(1+2\sqrt B)<129/100\). Substituting these bounds in (10) gives a strict upper bound of \(1/4\) at \(d=12,t=36\). It decreases for all \(d\ge12,t\ge3d\) after using \(W\ge2d\) on the high tail: for fixed \(d\) use that \(t e^{-\alpha t}\) decreases when \(\alpha t\ge1\). At \(t=3d\) the two upper bounds have the forms constant times \(d^2 e^{-3d(3a/2-1)}\) and \(d e^{-d(3(aB-1)-129/100)}\), with the decreasing factors certified at the endpoint. No finite-degree enumeration is required in this entire range.

For \(d=8,10\), the non-dyadic conductors, after removing redundant \(M\equiv2\bmod 4\), are \(15,20,24\) and \(11\), respectively. Indeed \(\varphi(M)\ge\sqrt{M/2}\) by multiplying the prime-power ratios \(\varphi(p^a)^2/p^a\ge1\), the only exception being \(p^a=2\), with ratio \(1/2\). Checking \(M\le200\) suffices. With \(B=3\), the exact trace counts in Section 4, plus (11) on \(E>B\) with prefactor at most 12 and log packing constant \(3/2\), give (10) \(<4/5\) for each of the four conductors at \(t=3d\). The same monotonicity in \(t\) proves (10) throughout. All these local spectral bounds use the \(a,\ell\) from (8). The dyadic fields already satisfy (1) by the cited dyadic theorem. Thus (1) holds for all \(d\ge8\).

## 4. Exact trace counts and the remaining quartic field

The trace count needs no enumeration of units, class groups, or Archimedean twists. In the integral basis \(1,\zeta_M,\ldots,\zeta_M^{d-1}\), the untwisted energy is \(E=x^TGx/d\), with
\[
 G_{ij}=c_M(i-j)=\mu_{\mathrm{Moeb}}\!\left(\frac M{\gcd(M,i-j)}\right)
                      \frac{\varphi(M)}{\varphi(M/\gcd(M,i-j))}.
\]
This is the integer trace of \(\zeta_M^{i-j}\), by the roots-of-unity sum (or inclusion–exclusion). Exact rational elimination completes squares from the first coordinate forward, giving \(x^TGx=\sum_i D_i(x_i+y_i(x_{>i}))^2\) with positive pivots \(D_i\). Starting at the last coordinate, for each fixed suffix take the consecutive integers on the two sides of \(-y_i\) until the accumulated energy first exceeds \(dB\). Each side has nondecreasing squared displacement; this enumerates every vector of energy at most \(B\) once, including the boundary. The checker calculates the resulting histogram and independently re-evaluates the integer form at every visited leaf. It performs four counts with \(B=3\) for the end of Section 3, and the \(M=5,B=6\) count described next.

For \(K=\mathbb Q(\zeta_5)\), the discriminant is 125 and the Minkowski bound is \( (4/\pi)^2(4!/4^4)\sqrt{125}<2\), using \(\pi>3\), \(\sqrt{125}<12\). Hence \(I\) is principal. Move to \(O\), where the two complex-place weights are \(e^h,e^{-h}\). The unit \(\phi=(1+\sqrt5)/2\in O\) has conjugates \(\phi,-1/\phi\) on these two places and shifts \(h\) by \(2\log\phi\); a Galois swap changes its sign. We can reduce to \(0\le h\le\log\phi<1/2\). In the trace spectrum up to 6,
\[
\begin{array}{c|rrrrrrrr}
E&0&1&3/2&5/2&7/2&4&5&6\\
\#&1&10&20&20&60&50&30&60 .
\end{array}
\tag{12}
\]
The two orbits at \(3/2\) have weighted energies \(F_\pm(h)=\tfrac32\cosh h\pm\tfrac{\sqrt5}{2}\sinh h\), by their two values of \(x\bar x\) just identified, which swap under Galois. The roots have weighted energy \(\cosh h\). Other positive-energy terms with \(E\ge5/2\) have weighted energy at least \(e^{-h}E\).

First take \(1/10\le h\le1/2\); cover this interval with \([l,u]=[i/20,(i+1)/20]\), \(i=2,\ldots,9\). The smaller \(F_-(h)\) is decreasing here since \(\tanh(1/2)<1/2<\sqrt5/3\); \(F_+(h)\ge 3/2\). At each interval the normalized nonzero theta sum \((\Theta-1)/(10 e^{-t})\) is bounded by
\[
 e^{-t l^2/2}+e^{-t(F_-(u)-1)}+e^{-t/2}
 +\frac1{10}\sum_{5/2\le E\le6} n_E e^{-t(e^{-u}E-1)}
 +\frac2{10}e^{(9/5)4-t(6e^{-u}-1)} .
 \tag{13}
\]
Here \(n_E\) comes from (12), the first term uses \(\cosh h-1\ge h^2/2\), and the last term uses the ordinary packing tail at \(B=6\), weight parameter \(t e^{-u}\), prefactor \(t e^{-u}/(t e^{-u}-4/3)<2\), and \(\log(1+2\sqrt6)<9/5\). Every exponential gap is positive even with the rational lower replacements in the checker. This sum is strictly \(<1\) at \(t=12\) for the eight intervals, and hence for all \(t\ge12\).

For \(0<h\le1/10\), use the evenness of the nonroot tail to make its first derivative zero at \(0\). Set \(T=12,\ \ell=24/25,\ C=\cosh(1/10),\ S=\sinh(1/10)\). The root shell loses at least \(10e^{-t}T\ell h^2/2\), since \(1-e^{-t(\cosh h-1)}\ge 1-e^{-T(\cosh h-1)}\ge T\ell h^2/2\). Along this short interval the \(3/2\) terms have energy at least \(E_*=\tfrac32-\tfrac98 S\), derivative of absolute value at most \(A=\tfrac98 C+\tfrac32 S\), and second derivative at most \(B'=\tfrac32 C+\tfrac98 S\). Take \(a=9/10\), \(c=10/9\) on the other terms: \(E_h(x)\ge aE\), and both derivatives have absolute value at most \(cE\). Thus the Taylor bound on the tail change, divided by the stated root loss, is at most its bound evaluated at \(t=T\): all \(t^j e^{-tg}\), \(j=1,2\), decrease on \(t\ge T\) for the respective gaps \(g=E_*-1\), \(aE-1\). For the rest beyond 6 use (11) at \(t=T\) (after applying that pointwise monotonicity) with prefactor 50 and \(\log(1+2\sqrt6)<9/5\). The ratio bound at \(T\), before dividing by \(\ell\), is
\[
 2(T A^2+B') e^{-T(E_*-1)}
 +\frac1{10}\sum_{5/2\le E\le6} n_E(Tc^2 E^2+cE)e^{-T(aE-1)}
 +\frac{50}{10}(Tc^2+c/6)e^{(9/5)4-T(6a-1)} .
 \tag{14}
\]
The checker verifies that (14) divided by \(\ell\) is \(<1/2\). This closes the inner interval and proves (1) for \(\mathbb Q(\zeta_5)\). Equality is exactly the degree-zero trivial class, including after the unit and Galois changes of coordinates.

## 5. Coverage, prior results, and checker

With the conductor convention above, the independent check through degree 10 gives the following subcases below eight. The rational case and the imaginary quadratic fields \(\mathbb Q(\zeta_3),\mathbb Q(i)\) are principal with only one archimedean place. At degree four, the fields with conductors 8 and 12 are quadratic over \(\mathbb Q(i)\) and are covered at the standard time by [Tran, Theorem 1.1](https://www.numdam.org/item/JTNB_2017__29_1_243_0.pdf); conductor 5 is handled in Section 4 above and is not in that quadratic-over-imaginary-quadratic family. At degree six, the conductors 7 and 9 have cyclic Galois groups of order six and are totally imaginary, so [Tran–Tian–Feaver, Theorem 1.1](https://www.numdam.org/item/10.5802/jtnb.1266.pdf) applies at the standard time. The cited published results prove unique maxima in the stated cases. Thus the coverage is every cyclotomic field at \(t=\pi d\); no assertion for general Galois fields is made.

The [original conjecture](https://reneschoof.github.io/arakelov.pdf), Section 5, is in the larger Galois-over-\(\mathbb Q\) or imaginary-quadratic setting. Formula (3), as adapted to ideal-wise lists, is the only shell-method dependency on the dyadic proof for the non-dyadic part; that proof also gives the dyadic cases themselves. The residue degree formula can be checked directly as explained in Section 1. The stronger Cassels gap used at \(d\ge12\) is prior theory, not an asserted new trace classification. Earlier large-degree results do not cover the missing lower-degree cases.

The companion Node checker uses exact rational arithmetic in all decisions. Exponential comparisons use finite Taylor sums and geometric remainder bounds, rounding each positive term outward in units of \(2^{-160}\). The logs for (4) use range reduction to \(1\le y\le2\), the artanh expansion with 32 terms bounded in units \(2^{-64}\), and a one-unit bound on the remainder. Reported decimal ratios are displays of rational upper bounds, not comparison inputs. The five finite untwisted trace counts include all roots and use only rational Gram matrices. They are also checked independently in product integral bases. For \(p=3,5,11\), on the prime field the integer Gram matrix is \(pI_{p-1}-\mathbf1\mathbf1^\top\) before division by \(p-1\), with inverse diagonal \(2/p\). Fields of conductors 20 and 24 repeat the prime-5 and prime-3 forms respectively by the orthogonal dyadic factor; conductor 15 uses the tensor of the prime-3 and prime-5 forms. These product bases are integral because the coprime-conductor cyclotomic integers generate the full cyclotomic ring, and the ranks multiply. In a Gram matrix \(G\), \(x_i^2\le (G^{-1})_{ii}x^TGx\); the inverse diagonal in the two-prime tensor is \(4/15\). These bounds give finite integer boxes whose independent counting agrees with all five rational Schur enumerations. No cryptographic inference or implementation claim is involved.

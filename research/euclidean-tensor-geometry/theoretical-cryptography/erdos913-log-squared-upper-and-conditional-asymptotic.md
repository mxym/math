# A log-squared upper bound for distinct prime exponents in consecutive products

Research note, 1 December 2026. Author-checked proof. The upper bound is unconditional; the asymptotic is conditional, and the infinitude question is not settled.

For \(n\ge1\), let \(n\) be counted if the positive valuations \(v_p(n(n+1))\), over distinct primes \(p\mid n(n+1)\), are pairwise distinct. Write \(S(X)\) for their number up to \(X\). Then
\[
 S(X)\ll \frac{\sqrt X}{(\log X)^2}.
 \tag{1}
\]
The constant may be ineffective. Assuming the Bateman–Horn conjecture for each fixed polynomial pair specified in §5, one has
\[
 S(X)\sim K\,\frac{\sqrt X}{(\log X)^2},\qquad 0<K<\infty,
 \tag{2}
\]
where \(K\) has the convergent series in (10). No uniform version of Bateman–Horn is assumed.

This is [Erdős Problem 913](https://www.erdosproblems.com/913). The [Erdős Problem a Day working report, §2](https://erdosproblemaday.com/report/913) gives \(O(\sqrt X)\) by observing that one of the two neighbours is powerful. Its §6 describes the already known conditional subfamily \(n=8p^2-1\) with both \(p\) and \(8p^2-1\) prime. That subfamily supplies positivity in (2), not the upper bound or the complete conditional main term. I make no claim to an exhaustive priority search.

## 1. The two exponents 1 and 2

Call an integer 3-full when every prime dividing it has exponent at least \(3\), including \(1\) by convention. Each 3-full integer can be written \(a^3b^4c^5\), by putting the prime in \(b\) or \(c\) according to whether its exponent is \(1\) or \(2\) modulo \(3\), and putting the residual exponent in \(a^3\). In particular there are at most
\[
 U^{1/3}\sum_{b,c\ge1} b^{-4/3}c^{-5/3}\ll U^{1/3}
\]
3-full integers up to \(U\). Dyadic summation gives, for \(s>1/3\) and \(L\ge1\),
\[
 \sum_{\substack{m>L\\m\ {\rm 3\text{-}full}}} m^{-s}\ll_s L^{1/3-s}.
 \tag{3}
\]

At most one prime has exponent \(1\), and at most one has exponent \(2\) in the original product. If either is absent or both occur in the same neighbour, the other side (or at least one side when both are absent) is 3-full. All such \(n\) contribute \(O(X^{1/3})\).

Otherwise the two neighbours are uniquely assigned to
\[
 U=M p^2,\qquad V=Cq=M p^2+\delta,\qquad \delta\in\{-1,1\},
 \tag{4}
\]
with \(p,q\) prime, \(n=\min(U,V)\), and \(M,C\) both 3-full. They are coprime, their multiset of exponents taken together has no repetition, and \(p\nmid M,\ q\nmid C\). Conversely these conditions and (4) with positive neighbours imply the required property (the other cross-base coprimalities follow from adjacency). Write \(Y=((X+1)/M)^{1/2}\), so \(p\le Y\). For each \(M,p,\delta\) there is at most one \(n\), regardless of \(C\). Thus \(M>(\log X)^{24}\) costs
\[
 O\!\left(\sqrt X\sum_{\substack{M>(\log X)^{24}\\M\ {\rm 3\text{-}full}}}M^{-1/2}\right)
 =O(\sqrt X/(\log X)^4)
 \tag{5}
\]
by (3). For all remaining \(M\), \(\log Y\asymp\log X\) uniformly. The range \(p\le Y^{1/2}\) contributes \(O(\sum_{M\le(\log X)^{24}}Y^{1/2})\), also negligible.

## 2. A power saving for large \(C\)

Fix \(\eta=1/100\). If \(C>Y^\eta\) is 3-full, then \(d=\prod_{\ell^e\parallel C}\ell^{\lfloor e/3\rfloor}\) satisfies \(d^3\mid C\) and \(d\ge C^{1/5}>Y^{\eta/5}\), since \(\lfloor e/3\rfloor\ge e/5\) for every \(e\ge3\). Also \(d\le (MY^2+1)^{1/3}\). For every modulus \(m\) the congruence \(Mp^2\equiv-\delta\pmod m\) has no roots when \((M,m)>1\); otherwise it has at most \(2^{\omega(m)+1}\) roots. Indeed, a unit square modulo an odd prime power has exactly two roots when solvable, while a unit square modulo a power of \(2\) has at most four; the Chinese remainder theorem finishes the bound. The convention for modulus \(1\) is one root. For the local count, compare any root with a fixed root by division. Solutions of \(x^2=1\) are \(\pm1\) modulo an odd prime power, as only one of \(x-1,x+1\) can be divisible by the odd prime; for \(2^j\), \(j\ge3\), one is divisible by precisely \(2\) and the other by \(2^{j-1}\), giving at most four possibilities.

For each \(M,\delta\) the number of relevant \(p\) in the large-\(C\) range is bounded above, even ignoring primality, by
\[
 \sum_{Y^{\eta/5}<d\le(MY^2+1)^{1/3}}
  2^{\omega(d)+1}(Y/d^3+1)
 \ll Y^{1-2\eta/5}\log(2Y)+ (MY^2+1)^{1/3}\log(2MY).
 \tag{6}
\]
Here \(2^{\omega(d)}\le\tau(d)\) and \(\sum_{d\le T}\tau(d)\ll T\log(2T)\) by the elementary divisor sum, applied also dyadically with \(d^{-3}\). Summed over \(M\le(\log X)^{24}\) and both signs this is \(o(\sqrt X/(\log X)^2)\), since each of the two powers of \(Y\) has an exponent strictly less than one.

## 3. Uniform upper-bound sieve for the small \(C\) range

Fix one \(M\le(\log X)^{24}\), \(C\le Y^\eta\), \(\delta\), and a root \(r\bmod C\) with \(0\le r<C\) of \(Mr^2\equiv-\delta\pmod C\). The polynomials in the integer variable \(t\) are
\[
 f_1(t)=Ct+r,\qquad
 f_2(t)=MCt^2+2Mrt+(Mr^2+\delta)/C.
 \tag{7}
\]
For a prime \(\ell\nmid 6MC\) the coefficient \(C\) is invertible. With \(u=Ct+r\), the zeros modulo \(\ell\) of their product are \(u=0\) and the roots of \(Mu^2+\delta=0\), which are disjoint. The number of zeros is
\[
 \rho(\ell)=2+\left(\frac{-\delta M}{\ell}\right)\in\{1,2,3\}.
\]
Call these primes good, use the cut-off \(z=Y^\eta\), and set \(V(z)=\prod_{{\rm good}\ \ell\le z}(1-\rho(\ell)/\ell)\). In the retained range \(p= f_1(t)>Y^{1/2}\), one also has \(f_2(t)\ge (Y-1)/Y^\eta>z\) for large \(Y\). Hence simultaneous prime values in this range avoid every good prime at most \(z\).

Here is the sieve estimate, including the dependence on the residue class. Use all \(t\) with \(1\le Ct+r\le Y\), an integer interval of length \(L\ll Y/C\). For each squarefree \(d\) built out of good primes \(\ell\le z\), the count at modulus \(d\) is \(L g(d)+O(\rho(d))\) by CRT, with multiplicative \(g(d)=\rho(d)/d\). Consider real weights \(\lambda_d\) supported on these integers \(d\le z\), with \(\lambda_1=1\). At a surviving \(t\), the sum of weights on \(d\mid f_1(t)f_2(t)\) is \(1\), so summing its square gives the upper bound. Put
\[
 H(d)=\prod_{\ell\mid d}(1/g(\ell)-1),\qquad
 Z=\sum_{\substack{d\le z\\d\ {\rm supported}}} \frac{\mu(d)^2}{H(d)} .
\]
All products on \(1\) are \(1\). With \(y_l=\sum_{l\mid d} g(d)\lambda_d\), the identity
\(g([d,e])=g(d)g(e)\sum_{l\mid(d,e)}H(l)\) diagonalizes the main quadratic form as \(\sum_l H(l)y_l^2\). Set \(y_l=\mu(l)/(H(l)Z)\) and invert on the finite downward-closed support. This gives \(\lambda_1=\sum_l\mu(l)y_l=1\) and diagonal value \(1/Z\). Moreover
\[
 |\lambda_d|
 \le \frac{1}{g(d)H(d)Z}\sum_{\substack{e\le z/d\\(e,d)=1\\e\ {\rm supported}}} H(e)^{-1}
 \le \frac1{g(d)H(d)}
 =\prod_{\ell\mid d}(1-g(\ell))^{-1}\le d.
\]
The last inequality follows from \(g(\ell)\le3/\ell\), \(\ell\ge5\). Since \(\rho([d,e])\le[d,e]\le de\), the CRT remainder in the sum of squares is \(O(z^6)\).

To bound \(1/Z\), take independent inclusion of the good primes at most \(z^c\) with probabilities \(g(\ell)\). For the product \(D\) of included primes, the probability of each outcome is \(V(z^c)/H(D)\). The expected \(\log D\) is at most \(3\sum_{\ell\le z^c}\log\ell/\ell=O(c\log z)\). This bound follows, for example, by partial summation of the Chebyshev upper bound. For an absolute \(c>0\) small enough and large \(z\), Markov's inequality gives \(\mathbb P(D\le z)\ge 1/2\). Consequently \(Z\ge 1/(2V(z^c))\). Mertens' theorem and \(g(\ell)\le 3/\ell\) give \(V(z^c)/V(z)\ll_c1\). The desired estimate for this residue class is therefore
\[
 \#\{\text{relevant prime pairs in the class}\}
 \ll (Y/C)V(z)+z^6.
 \tag{8}
\]

## 4. Uniform Euler product bound and a summable tail

Let \(\chi\) be the primitive quadratic character with the same values as \((\frac{-\delta M}{\ell})\) at good primes, or \(\chi=1\) if \(-\delta M\) is a positive square. In the first case its conductor is the absolute fundamental discriminant of the square-free part, at most \(4M\). Uniformly at good primes,
\[
 1-\rho(\ell)/\ell=(1-1/\ell)^2(1-\chi(\ell)/\ell)(1+O(\ell^{-2})).
\]
Inserting the omitted primes \(\ell\mid6MC\) in the first two products costs at most \(\prod_{\ell\mid 6MC}(1-1/\ell)^{-3}\ll_\epsilon(MC)^\epsilon\). The last estimate follows by absorbing each sufficiently large prime's factor into \(\ell^\epsilon\), and treating the finitely many smaller primes by a constant. Mertens gives \(O(1/(\log z)^2)\) for the squared first product; the product involving \(\chi\) is at most \(1\) in the square case.

In the other case, the Siegel–Walfisz theorem, for any fixed exponent in the conductor bound, gives
\[
 \sum_{\ell\le u}\chi(\ell)\log\ell
   \ll u\exp(-c_0\sqrt{\log u})\qquad(u\ge z).
\]
Indeed, the conductor \(4M\) is at most a fixed power of \(\log z\); sum the progression estimates against \(\chi\), using zero sum of its values on units and absorbing the polylogarithmic number of reduced classes into the exponential error. Partial summation at \(z\) now gives a uniformly bounded tail of \(\sum_{\ell>z}\chi(\ell)/\ell\); the quadratic tails are absolutely uniformly bounded. The Euler product at \(1\) for a fixed nonprincipal character follows from this prime-sum convergence and continuity from \(s>1\). Thus the product up to \(z\) is \(O(1/L(1,\chi))\), and Siegel's lower bound is \(L(1,\chi)\gg_\epsilon M^{-\epsilon}\). In total,
\[
 V(z)\ll_\epsilon M^{2\epsilon} C^\epsilon/(\log Y)^2.
\]
The analytic inputs here are standard: Mertens, [Siegel's lower bound](https://doi.org/10.4064/aa-1-1-83-86), and [Siegel–Walfisz in logarithmic conductor range](https://doi.org/10.1007/BF01218882) (see also [Koukoulopoulos, *The Distribution of Prime Numbers*, Theorem 12.1 and its discussion following Theorem 12.10](https://dms.umontreal.ca/~koukoulo/documents/publications/primes.pdf#page=129)). No uniform conjecture on primes in progressions is used.

The number of roots \(r\bmod C\) is \(O_\epsilon(C^\epsilon)\) by the root bound of §2 and the same large-/small-prime argument. Combining with (8), the contribution for fixed \(M,C,\delta\) is bounded by the sum of a term
\[
 \ll_\epsilon \frac{\sqrt X}{(\log X)^2}
             M^{-1/2+2\epsilon} C^{-1+2\epsilon}
 \tag{9}
\]
and the sieve errors. Uniformly over \(C\le Y^\eta\) the errors are \(O(z^6\sum_{C\le Y^\eta}C)=O(Y^{8\eta})\) per \(M,\delta\), since there are at most \(C\) classes; these are negligible after summing over \(M\le(\log X)^{24}\). Take, for example, \(\epsilon=1/100\). Both weights in (9) are summable over 3-full integers by (3), so (1) follows.

A useful stronger form of this argument is that, after normalization by \(\sqrt X/(\log X)^2\), all contributions with \(M>M_0\) or \(C>C_0\) have limsup at most a fixed constant times the tail of that absolutely convergent double series. The deleted ranges of §§1–2 and the sieve errors are little-oh of the normalizing factor independently of \(M_0,C_0\). This is the uniform tail needed below.

## 5. The conditional main term

Take each fixed coprime pair \(M,C\) of 3-full integers with the jointly distinct exponent pattern of §1, both signs \(\delta\), and each root \(r\bmod C\) of \(Mr^2\equiv-\delta\). For (7), define \(\mathfrak S_{M,C,\delta,r}=0\) if \(f_2\) is reducible over \(\mathbb Q\) or if the polynomial product vanishes on every residue class modulo some prime. In either case there are only finitely many simultaneous positive prime values: for reducibility, either a nontrivial content or the integer linear factors given by Gauss' lemma obstruct primality for large \(t\); for a local obstruction a polynomial must equal the fixed prime in question. A nonprimitive linear \(f_1\) likewise gives a local obstruction. Otherwise take
\[
 \mathfrak S_{M,C,\delta,r}=\prod_{\ell}
    \frac{1-\#\{t\bmod\ell:f_1(t)f_2(t)=0\bmod\ell\}/\ell}{(1-1/\ell)^2}.
\]
This is a positive convergent product in the ordinary prime order: outside \(6MC\) the normalized factors equal \(1-\chi(\ell)/\ell\) times an absolutely convergent factor; irreducibility makes \(-\delta M\) nonsquare and the character nonprincipal.

The [Bateman–Horn conjecture](https://doi.org/10.1090/S0025-5718-1962-0148632-7) for this one fixed pair gives \(\mathfrak S_{M,C,\delta,r}(Y/C)/(2\log^2 Y)\) asymptotically for the admissible case. The 2 in the denominator is the degree product of the linear and quadratic polynomials. Replacing the bound \(Mp^2\le X+1\) by the exact bound \(n=\min(Mp^2,Mp^2+\delta)\le X\) changes at most one \(p\) per fixed tuple. Removing \(p\mid M\) or \(q\mid C\) removes finitely many for this fixed tuple. Distinct tuples do not double-count any qualifying \(n\) by uniqueness of (4). Because \(\log Y\sim(\log X)/2\) for fixed \(M,C\), the conditional constant is therefore
\[
 K=2\sum_{\substack{M,C\ {\rm compatible}\\\delta\in\{-1,1\}\\
                    0\le r<C,\ Mr^2\equiv-\delta\ ({\rm mod}\ C)}}
             \frac{\mathfrak S_{M,C,\delta,r}}{C\sqrt M}.
 \tag{10}
\]
The summable tail after (9) justifies passing from every fixed finite subcollection to the full asymptotic, and shows that this series is finite. Positivity follows already from \(M=8,C=1,\delta=-1,r=0\): \(t\) and \(8t^2-1\) are irreducible, the product is nonvanishing at \(t=1\) modulo \(2\) and \(3\), and it has at most three roots modulo any larger prime. The underlying family was already known, as noted above. Nothing here supplies an unconditional lower bound of this order or proves infinitude.

## Finite checks (not used by the proof)

At \(X=500000\), direct prime valuations give 244 solutions. Independently generating the \(Mp^2\) side of (4), trying both signs, and recovering \(C\) by removing the unique exponent-1 prime from the other side gives exactly the same set of 156 solutions in the opposite-side class, with no duplicate. The remaining 88 solutions have a 3-full neighbour. The cube-divisor exponent inequality was checked for all \(3\le e\le100000\), and prime-power square-root bucket bounds were checked on 7,572 residue slots for \(\ell\in\{2,3,5,7,11,13\}\), \(1\le j\le4\), \(\ell^j\le5000\). Exact rational checks of the Selberg diagonalization gave \(\lambda_1=1\), \(|\lambda_d|\le d\), and main quadratic \(1/Z\) for \((M,C,r,\delta,z)=(8,1,0,-1,80),(1,1,0,1,75),(1,8,3,-1,48)\).

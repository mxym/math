# A sharper subpower factor for squarefree sumsets (Erdős #1109)

**Research note, 1 December 2026. Author-checked.**

Let \(f(N)\) be the greatest size of \(A\subseteq\{1,\dots,N\}\) with every element of \(A+A\) squarefree, including the sums \(2a\). The power \(11/15\) in Konyagin's upper bound is unchanged here. We prove the sharper estimate
\[
 f(N)\ll N^{11/15}\exp\!\left(C\frac{\log N}{\log\log N}\right),\qquad N\ge 3.
\]
The same improvement holds for Konyagin's stronger Fourier norm inequality and his unweighted prime-square variance estimate. His original explicit factor in these bounds uses \(\sqrt{\log\log N}\) in the denominator. The new input is Naccarato's uniform 2-torsion point count, applied in an explicit model with uniform control of both heights. A separate elementary count shows that the box of positive Plücker coefficient vectors, without the prime-square requirement, has exactly order \(Y^4\) elements. In particular, replacing only the elliptic point estimate does not justify a proposed change of the power to \(8/11\). This is not a lower bound on the number of actual close prime-square quadruples.

## 1. Closest prior work and notation

* S. V. Konyagin, [Problems on the set of squarefree numbers](https://www.mathnet.ru/eng/im486), *Izvestiya: Mathematics* **68** (2004), 493–520, [DOI](https://doi.org/10.1070/IM2004v068n03ABEH000486). Theorem 1 and (1.3)–(1.4) contain the old Fourier and sumset bounds; Theorem 2 is the variance bound. Lemma 2 in §2 counts close octuples; §3 uses this count to thin the primes and form a reproducing kernel. In the relevant spacing statements the scale is \(Y/X^4\): the displayed \(Y/X^2\) in the definition of \(K'\) (p. 497) and in the statement of Lemma 3 (p. 499) does not agree with (2.6)–(2.7) and the last inequality of the proof of Lemma 3. We use the latter scale throughout.
* E. Bombieri and U. Zannier, [On the number of rational points on certain elliptic curves](https://geodesic.mathdoc.fr/item/IM2_2004_68_3_a1/), *Izvestiya: Mathematics* **68** (2004), 437–445. They supplied the original uniformly bounded multiplicity of prime quadruples for fixed coefficients. Neither the elliptic reduction in principle nor the thinning argument is new here.
* F. Naccarato, [Counting rational points on elliptic curves with a rational 2-torsion point](https://arxiv.org/abs/2105.04032), Theorem 1.1, [published version](https://ems.press/journals/rlm/articles/4475322). This is the new height bound used relative to Konyagin, not a new elliptic-curve theorem.
* W. van Doorn and T. Tao, [Growth rates of sequences governed by the squarefree properties of its translates](https://arxiv.org/abs/2512.01087), §1.3, record the older factor and use its inversion for the infinite-sequence question (#1103). The new bound gives the corresponding sharper lower growth estimate below.
* The July 24 analytic section of [Erdős Problem a Day, #1109](https://www.erdosproblemaday.com/day/1109-squarefree-sumset) already identified Naccarato as relevant and discussed the \(8/11\) consequence **if** the close-quadruple exponent could be reduced from 4 to 3. It explicitly left verification of that substitution in the original proof open. The verified substitution below changes the subpower factor, not the power. We make no priority claim about informal observations of this transfer.

Write \(e(t)=e^{2\pi it}\), \(\|t\|\) for distance to the nearest integer, and
\[
 L(t)=\frac{\log(e^e+t)}{\log\log(e^e+t)}.
\]
All logarithms are natural. \(L\) is increasing, \(L(t)\sim \log t/\log\log t\), and \(L(t^c)\ll_c L(t)\) for fixed \(c>0\).

## 2. A sharp coefficient count

For \(Y\ge1\), let
\[
 \mathcal D(Y)=\{(a,b,c,d,e,f)\in[1,Y]^6\cap\mathbb Z^6: ae+cf=bd\}.
\]
Then \(\#\mathcal D(Y)\asymp Y^4\) as \(Y\to\infty\). The lower bound already holds for vectors of overall coordinate gcd 1. These are ordinary positive integer Plücker vectors in the coordinate order used below. The height scale is consistent with the classical Grassmannian count of Schmidt (see [Kim, Theorem 1.1](https://arxiv.org/abs/1908.01245)); the elementary proof here treats the precise positive box and gives an exact congruence count for the upper bound.

**Upper bound.** Specify a coordinate attaining the maximum \(h\). Its partner in the same product is determined once the other four variables are fixed. Discarding the requirement that this partner be positive and at most \(h\) gives the congruence \(uv\equiv\pm rs\pmod h\) in four variables \(1\le u,v,r,s\le h\), with sign fixed by the position of the maximum. If \(g=(h,u)\), there are exactly \(g\) choices for \(v\) when \(g\mid rs\), and none otherwise. For each \(j\mid g\) there are \(\varphi(j)\) classes of \(r\bmod g\) with \((r,g)=g/j\) and \(g/j\) allowed classes for \(s\). Hence the number of pairs \((r,s)\) is
\[
 \frac{h^2}{g}\sum_{j\mid g}\frac{\varphi(j)}j.
\]
The four-variable congruence count for either sign is therefore
\[
 h^2\sum_{g\mid h}\varphi(h/g)\sum_{j\mid g}\frac{\varphi(j)}j
 =h^3\sum_{j\mid h}\frac{\varphi(j)}{j^2},
\]
using \(\sum_{k\mid n}\varphi(k)=n\). Summing over the six possible positions and all \(h\le Y\) gives \(O(Y^4)\), since
\[
 \sum_{h\le Y}h^3\sum_{j\mid h}\frac{\varphi(j)}{j^2}
 =\sum_{j\le Y}j\varphi(j)\sum_{m\le Y/j}m^3
 \ll Y^4\sum_{j\ge1}\frac{\varphi(j)}{j^3}.
\]

**Lower bound.** Choose coprime \(a,b\in[Y/2,5Y/8]\) and arbitrary \(c,f\in[Y/16,Y/8]\). If \(I\) is the first interval's set of integers, there are \(|I|^2/\zeta(2)+O(Y\log Y)\) coprime ordered pairs, by Möbius inversion with the number of multiples of \(j\) equal to \(|I|/j+O(1)\) for \(j\le Y\). Let \(d\) be the unique integer in the half-open interval \([Y/8,Y/8+a)\) with \(bd\equiv cf\pmod a\). Set \(e=(bd-cf)/a\). We have \(bd\ge Y^2/16>cf\) and \(bd/a<(5/4)(3Y/4)<Y\). All six coordinates are in \([1,Y]\) for sufficiently large \(Y\), with gcd 1. Distinct choices of \((a,b,c,f)\) yield distinct vectors. This gives \(\gg Y^4\).

## 3. The prime-square multiplicity and cluster bound

For \(X\ge3\), \(Y>0\), let \(\mathcal Q_Y(X)\) be the ordered octuples \((p_1,\ldots,p_4,n_1,\ldots,n_4)\) with distinct primes \(p_i\le X\), \(1\le n_i<p_i^2\), and
\[
 0<\Delta_{ij}:=n_jp_i^2-n_ip_j^2\le Y\qquad (i<j).
\]
The \(\Delta_{ij}\) are the minors of the matrix with rows \((p_i^2)\) and \((n_i)\), and satisfy
\[
 \Delta_{12}\Delta_{34}+\Delta_{14}\Delta_{23}
   =\Delta_{13}\Delta_{24},\qquad
 p_i^2\Delta_{jk}-p_j^2\Delta_{ik}+p_k^2\Delta_{ij}=0.
\]
In the last identity \(i<j<k\). Use coordinate names
\[
 (a,b,c,d,e,f)=(\Delta_{12},\Delta_{13},\Delta_{14},
               \Delta_{24},\Delta_{34},\Delta_{23}).
\]
The notation \(e\) for this integer coefficient is confined to these coefficient calculations. The relation is \(ae+cf=bd\). Fix all six coefficients. With \(u_i=p_i/p_1\), the equations for \((1,2,3)\) and \((1,2,4)\) read
\[
 a u_3^2=b u_2^2-f,\qquad a u_4^2=c u_2^2-d.
\]
Define
\[
 E:\quad y^2=x(x-cf)(x-bd),\qquad
 x=bc u_2^2,\quad y=abc u_2u_3u_4.
\]
The two displayed equations give \((x-cf)=ca u_3^2\), \((x-bd)=ba u_4^2\), so this is a rational point. The three roots \(0,cf,bd\) are distinct, since \(bd-cf=ae>0\). Thus \(E\) is nonsingular with full rational 2-torsion. The point determines the prime tuple: positive \(u_2\) is determined by \(x\), its reduced numerator and denominator are \(p_2,p_1\), and the other two positive \(u_i\) are determined by the displayed equations. Also \(n_1\) is the unique possible representative in \([1,p_1^2-1]\) of \(-\Delta_{12}(p_2^2)^{-1}\bmod p_1^2\), if this representative exists, and each \(n_j\) is then fixed by \(\Delta_{1j}\).

For \(Y\ge1\), Naccarato's model height \(H(E)\), the projective height of the vector of monic cubic coefficients, is at most \(2Y^4\). The rational point height is the height of its \(x\)-coordinate and is at most \(Y^2X^2\). Choose \(B=(C_0XY)^{C_1}\) with absolute constants large enough that \(B\ge\max(e^e,(eH(E))^{c_0},Y^2X^2)\), with \(c_0\) the absolute constant of his theorem. Theorem 1.1 bounds the multiplicity of any fixed coefficient vector by \(\exp(O(L(XY)))\). Together with §2, this proves
\[
 \#\mathcal Q_Y(X)\ll Y^4 \exp(C L(XY)) \qquad (X\ge3,\ Y\ge1).
 \tag{1}
\]
The set is empty for \(Y<1\). In particular there is a function \(H_X=\exp(C_2L(X))\), increasing the absolute constant if necessary, such that
\[
 \#\mathcal Q_Y(X)\le Y^4 H_X\qquad (0<Y\le X^2).
 \tag{2}
\]

This proof genuinely distinguishes the two counts. The \(Y^4\) lower bound is for abstract coefficient vectors even after primitivity is imposed. It says nothing about the fraction of vectors supporting a prime-square point. A saving in that fraction or another use of arithmetic structure is not ruled out by (1).

## 4. Fourier norm and squarefree sumsets

Take \(X\) sufficiently large and \(Y=(\pi(X)/(8H_X))^{1/4}\). This tends to infinity, is below \(X^2\), and (2) gives \(\#\mathcal Q_Y(X)\le\pi(X)/8\). Remove every prime appearing in one of these octuples. The retained set \(\mathcal P\) has \(|\mathcal P|\ge\pi(X)/2\).

Let \(\delta=Y/X^4\). The fractions \(n/p^2\), \(p\in\mathcal P,\ 1\le n<p^2\), are all distinct: denominators from different primes cannot give the same noninteger fraction. Any four fractions in an interval of length \(\delta\) would have distinct primes because the gap within one denominator is at least \(1/X^2>\delta\). In increasing order all six \(\Delta_{ij}\) would be positive and at most \(\delta X^4=Y\), which contradicts the removal. This also holds for intervals on \(\mathbb R/\mathbb Z\) crossing 0, since all the fractions are in \([1/X^2,1-1/X^2]\).

For an integer \(N\ge1\) use the classical de la Vallée Poussin kernel \(V_N=2F_{2N}-F_N\) with
\[
 F_m(t)=\frac1m\left|\sum_{j=0}^{m-1}e(jt)\right|^2.
\]
We have \(\widehat V_N(n)=1\) for \(|n|\le N\) and \(|V_N(t)|\ll N(1+N\|t\|)^{-2}\). Form
\[
 T(t)=V_N(t)-\frac1{|\mathcal P|}
   \sum_{p\in\mathcal P}\sum_{n=0}^{p^2-1}V_N(t-n/p^2).
\]
For each positive squarefree \(k\le N\), the second term has coefficient zero at \(k\), since a sum of all \(p^2\)-th roots with exponent \(k\) vanishes. Hence \(\widehat T(k)=1\) there. If \(1/N\le\delta\), each successive distance shell \(j/N\le\|t-n/p^2\|<(j+1)/N\) contains at most six shifted points (two arcs each containing at most three). Cancelling the zero shifts in \(T\) and summing \((1+j)^{-2}\) gives
\[
 \|T\|_\infty\ll N/|\mathcal P|.
\]
For a trigonometric polynomial \(M\) supported on positive squarefree frequencies at most \(N\) one has \(T*M=M\), so \(\|M\|_\infty\le\|T\|_\infty\|M\|_1\) with normalized Haar measure.

From \(\pi(X)\gg X/\log X\) and the definition of \(Y\),
\[
 \delta\gg X^{-15/4}(\log X)^{-1/4}\exp(-C_3 L(X)).
\]
Choose \(X=\lfloor N^{4/15}\exp(-D L(N))\rfloor\) with sufficiently large absolute \(D\). Then \(X\to\infty\) and \(N\delta\ge1\) for all sufficiently large \(N\), as \(L(X)\le L(N)\) and \(\log\log N=o(L(N))\). This proves, adjusting constants at bounded \(N\),
\[
 \|M\|_\infty\ll N^{11/15}\exp(C_4 L(N))\|M\|_1.
\]
For \(A\) as in the introduction, \(M(t)=(\sum_{a\in A}e(at))^2\) has the required support at most \(2N\), \(M(0)=|A|^2\), and \(\|M\|_1=|A|\) by orthogonality. This gives the stated bound for \(f(N)\). As a direct inversion, any infinite increasing sequence \(a_1<a_2<\cdots\) with squarefree sums satisfies
\[
 a_j\gg j^{15/11}\exp(-C_6 L(j)).
\]
Indeed \(j\le f(a_j)\); if \(a_j>j^2\) the claim is immediate, and otherwise \(L(a_j)\le L(j^2)\ll L(j)\). This does not determine the growth rate in #1103.

## 5. Prime-square variance

For \(Z\) distinct integers \(m_i\in[1,N]\), let \(S(t)=\sum_ie(m_it)\), and let \(Z(q,h)\) count the \(m_i\) congruent to \(h\bmod q\). Orthogonality gives
\[
 \sum_{p\le X}p^2\sum_{h\bmod p^2}|Z(p^2,h)-Z/p^2|^2
 =\sum_{p\le X}\sum_{n=1}^{p^2-1}|S(n/p^2)|^2.
\]
Order these distinct fractions as \(q_1<q_2<\cdots\). For \(0<Y<X^2\), declare \(q_k\) bad when \(k\ge4\) and \(q_k-q_{k-3}\le\delta=Y/X^4\). There are at most \(\#\mathcal Q_Y(X)\) bad points, by the same denominator and minor test. The good points in each index class modulo 3 are \(\delta\)-separated, also across 0 because of the same endpoints. Apply the [classical additive large sieve](https://doi.org/10.1112/S0025579300004708) on each good class and use \(|S|\le Z\) on the bad points. The right side is
\[
 \ll (N+X^4/Y)Z+Y^4 H_X Z^2.
\]
For \(Z>0\) take \(Y=(X^4/(H_XZ))^{1/5}\), which is less than \(X^2\), and the empty bad set is harmless if \(Y<1\). The resulting bound is
\[
 \ll NZ+X^{16/5}Z^{6/5}\exp(C_5 L(X)).
\]
This is the stated refinement of Konyagin's Theorem 2. If \(Z=0\) both sides are zero.

## 6. Scope and checksum checks

If one separately proved a true cluster bound of size \(Y^\kappa X^{o(1)}\) at the scale relevant to the thinning, the spacing balance would produce the power \(1-(4-1/\kappa)^{-1}\) in the Fourier argument. In particular \(8/11\) requires an additional input, such as the \(\kappa=3\) count, and is not a consequence of Naccarato here. The leading upper-bound power remains \(11/15\); neither the conjectured \(N^{o(1)}\) bound nor a polylogarithmic bound is proved here.

Checks using exact arithmetic, supplementary to the proofs: for \(1\le h\le25\), the congruence count in §2 was independently accumulated by counting products by residue and summing squares of these frequencies; it equals the totient formula for each \(h\). For \(Y=16,32,64,97,120\), all 13,938 choices in the §2 lower construction gave distinct vectors in their respective boxes with the stated sign, equality and bounds. For the 35 four-element subsets of \(\{2,3,5,7,11,13,17\}\), with respective numerator choices \(1,p,\lfloor p^2/3\rfloor,p^2-1\) (including a repeated test value at \(p=2\)), all 8,960 test tuples checked the Plücker relation, the numerator congruence and the rational cubic identity.

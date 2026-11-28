# Noisy real observations of bounded-coefficient polynomials

A finite coefficient box can have two different kinds of ambiguity: distinct exact algebraic values in the observed interval, and distinct polynomials with the same exact value. The first is controlled by separation in a number field. The second is a finite convolution problem. Treating these separately yields an exact algorithm without a hypothesis separating roots from the unit circle.

## 1. Model and theorem

The input consists of a monic irreducible \(Q\in\mathbb Z[X]\) of degree \(d\ge1\), a designated real root \(\alpha\) (given by a rational isolating interval), an explicit list of integer intervals \([a_j,b_j]\) for \(0\le j\le D\), and a closed rational interval \(I=[l,u]\). The unknown polynomial \(F=\sum_{j=0}^D f_jX^j\) has \(a_j\le f_j\le b_j\). Only the assertion \(F(\alpha)\in I\) is used, not an exact field element or a feasible digit string. The algorithm must return zero if the observation has no realization. Write \(H=\max_j(b_j-a_j)\), \(H(Q)=\max_j|[X^j]Q|\), and \(\ell=u-l\). Empty intervals can be rejected at entry.

Number the conjugates \(\alpha_1=\alpha,\alpha_2,\ldots,\alpha_d\), counting complex conjugates separately. For \(i\ge2\) choose a rational number \(\rho_i\) with
\[
 |\alpha_i|\le \rho_i\le|\alpha_i|+(D+1)^{-1}.
\]
Compute
\[
 U_i=1+H\sum_{j=0}^D \rho_i^j,\qquad
 \Delta=\left(\prod_{i=2}^{d}4U_i\right)^{-1};
 \tag{1}
\]
the empty product is one. These are computable rational quantities. In particular
\[
 1+H\sum_{j=0}^D|\alpha_i|^j
 \ \le U_i\ \le e\left(1+H\sum_{j=0}^D|\alpha_i|^j\right).
 \tag{2}
\]
Indeed, for \(r\ge0,\ 0\le h\le(D+1)^{-1}\), expanding \((r+h)^j\) and using \(\binom{k+t}{t}\le D^t/t!\) for \(k+t\le D\) shows that \(\sum_{j=0}^D(r+h)^j\le e^{Dh}\sum_{k=0}^D r^k\). This also works at \(r=0\) with the convention \(r^0=1\).

**Theorem.** At fixed \(d\), there is a deterministic algorithm that lists all exact residues \(F\bmod Q\) represented in the observation fiber, with each exact multiplicity and one witness when it is nonempty. Its bit complexity is polynomial in the explicit binary input length and the two numerical parameters
\[
 1+\lceil H/H(Q)\rceil,\qquad 1+\lceil\ell/\Delta\rceil .
 \tag{3}
\]
The exponents in this bound depend on \(d\); \(Q\) may vary in the input at fixed degree. For \(\ell\le\Delta/4\) there is at most one exact residue, although its polynomial fiber can have many elements. An exact supplied residue can instead be counted without any interval constraint or use of the second parameter, even for reducible or repeated monic \(Q\) of fixed degree.

For a fixed Pisot root \(\alpha>1\) and fixed \(H\), (1) permits a noise width independent of \(D\), since each other modulus is less than one. For a general \(Q\) the bound reflects the other embeddings rather than the width of the full power-basis coefficient box. Neither (3) nor the running time treats unrestricted \(d\) or arbitrarily large numerical ratios as fixed.

## 2. Recovering the possible exact residues

Translate the given box by \(F_{\min}=\sum a_jX^j\); put \(G=F-F_{\min}\), with \(0\le [X^j]G\le b_j-a_j\). If \(H=0\) there is only one polynomial, checked by exact sign determination. Otherwise \(G\) has a unique integral representative \(R=G\bmod Q\) of degree \(<d\). Monicity suffices for integral reduction. The coordinate matrix of multiplication by \(X\) modulo \(Q\) has row-sum norm at most \(1+H(Q)\). Hence the coefficients of every such \(R\) have magnitude at most the explicit integer
\[
 B=H(D+1)(1+H(Q))^D.
 \tag{4}
\]
At every other embedding the actual residue satisfies \(|R(\alpha_i)|=|G(\alpha_i)|\le U_i\). The coordinate bound (4) need not be a useful separation bound; its function is to control rounding errors.

First suppose \(\ell\le\Delta/4\). Put \(\eta=\Delta/16\). Approximate each linear form
\[
 (r_0,\ldots,r_{d-1})\longmapsto \sum_{j<d}r_j\alpha_i^j
\]
by linear forms with rational real and imaginary coefficients, making each real-part and imaginary-part evaluation error at most \(\eta\) throughout the box \([-B,B]^d\). For example each form coefficient can have error at most \(\eta/(dB)\). Also approximate \(F_{\min}(\alpha)\) by a rational number \(s_0\) within \(\eta\). One can reduce \(F_{\min}\) modulo \(Q\) first, then evaluate its residue using the same procedure with the larger coordinate bound if necessary. For \(\alpha_1\) only a real form is needed. All approximations are certified; no decision at a boundary is based on rounding.

Impose a rational integer linear program in \(d\) variables \(r_j\):
- require \(|r_j|\le B\);
- at each \(i\ge2\), require the approximated real and imaginary coordinates to lie in \([-U_i-\eta,U_i+\eta]\);
- require the approximated designated real coordinate to lie in \([l-s_0-2\eta,u-s_0+2\eta]\).

Any actual solution passes, by the error bounds. Conversely, for any point of this program, its exact non-designated conjugate values have modulus at most
\[
 \sqrt2(U_i+2\eta)<2U_i .
\]
This uses \(U_i\ge1\) and \(\eta\le1/16\). A pair of distinct integer points would yield a nonzero integer polynomial \(W\) of degree \(<d\) by taking the difference. Irreducibility and the integer norm identity give
\[
 1\le\left|\prod_{i=1}^{d}W(\alpha_i)\right|,
 \qquad
 |W(\alpha_1)|\ \ge\left(\prod_{i\ge2}4U_i\right)^{-1}=\Delta.
 \tag{5}
\]
Here the product is the nonzero integer resultant with monic \(Q\). Counting both members of a complex pair is correct for this norm. But every exact value \(F_{\min}(\alpha_1)+R(\alpha_1)\) from an integer point of the program lies between \(l-4\eta\) and \(u+4\eta\). Two values there differ by at most \(\ell+8\eta\le3\Delta/4\). This contradicts (5), so the integer program has at most one point, including possibly one with no representation in the coefficient box. Use the fixed-dimensional integer programming theorem to find that point or prove the program empty. For any point found, check \(F_{\min}(\alpha)+R(\alpha)\in I\) exactly by signs of two polynomials at the designated real root. Equality is allowed.

For larger \(\ell\), partition \(I\) into \(O(1+\lceil \ell/\Delta\rceil)\) closed rational subintervals of width at most \(\Delta/4\). Repeat and merge identical residue vectors exactly (adjacent subintervals can share an endpoint). Any discovered vector not realized by the box will subsequently receive count zero. This gives the second parameter in (3), not a polynomial bound in the *bit length* of that parameter alone.

For all arithmetic above the bit complexity is polynomial in the original input at fixed \(d\), per subinterval. Root moduli are bounded by \(1+H(Q)\). Certified complex isolation and refinement to an explicitly requested number of bits supplies \(\rho_i\) and the form coefficients. The logarithms of \(B,\prod U_i\) and the analogous bound for \(F_{\min}\) are \(O_d((D+1)\log(2+H(Q))+\log(2+H+\max|a_j|)+\log(D+2))\). This bounds the precision requirement by a polynomial in the input length. Approximating powers of isolated roots costs polynomial time at that precision, by fixed degree and the same root bound. Rational subinterval endpoints, as well as the scaled constraints in the integer program, have polynomial bit length. For exact endpoint comparisons, one may first reduce modulo \(Q\), clearing rational denominators. If the result is zero the comparison is equality; otherwise the norm bound or standard real-root sign determination provides a finite polynomial-precision test.

## 3. Counting an exact residue without a spectral gap

For any nonzero complex polynomial \(P\) of degree \(d\) and any nonzero finite polynomial \(V\) of degree \(\le D-d\),
\[
 H(V)\ \le\ \frac{(D+1)^d}{M(P)}\,H(PV),
 \tag{6}
\]
where \(M\) is multiplicative Mahler measure. This is a finite-support estimate, not an infinite \(\ell^\infty\) inverse. To prove it for \(X-\beta\), write \(b_j=[X^j]V\) and \(c_j=[X^j](X-\beta)V\), with zeros beyond the coefficient range. For \(|\beta|\le1\), solve \(b_j=c_{j+1}+\beta b_{j+1}\) backwards from the last coefficient. For \(|\beta|\ge1\), solve \(b_j=(b_{j-1}-c_j)/\beta\) forwards from zero. In both cases there are at most \(D+1\) terms, and
\[
 H(V)\le(D+1)H((X-\beta)V)/\max(1,|\beta|).
\]
In particular either direction works at \(|\beta|=1\); the backward direction also works at \(\beta=0\). Divide successively by all linear factors, using the same bound on the length, and by the leading coefficient. This proves (6), with multiplicities included. By the elementary-symmetric coefficient formula \(H(P)\le2^d M(P)\). Thus one can use \(2^d/H(P)\) in place of \(1/M(P)\) without calculating roots in the residue stage.

For a candidate \(R\), assume first \(D\ge d\). Equality \(G\bmod Q=R\) is precisely \(G=R+QA\) with integral \(A\) of degree \(\le D-d\). Use a rational linear program to find a real feasible polynomial \(A_0\) in these same degree and coefficient-box constraints, or to show none exists. The linear constraints have rational coefficients and polynomial bit length; a rational feasible point of polynomial bit length can be selected. For every integral solution,
\[
 H(Q(A-A_0))\le H,\qquad
 H(A-A_0)\le W:=2^d(D+1)^d\,H/H(Q)
\]
by (6). Consequently the \(j\)-th coefficient of \(A\) has at most \(2\lceil W\rceil+1\) integral choices in \([\, [X^j]A_0-W,\ [X^j]A_0+W\,]\), no matter how large the center is. Enumerate these short lists exactly.

Scan the coefficients in order, with the previous \(d\) quotient coefficients as the state. Each next coefficient completes one linear coefficient test in \(R+QA\), which only involves that coefficient and the previous \(d\). The first \(d\) past coefficients are initialized to zero, and after the last quotient coefficient, append \(d\) forced zeros and test the tail constraints. Each integral quotient corresponds to one path, so ordinary integer path counting gives the exact multiplicity; storing a predecessor yields a witness when positive. There are \(O((D+1)(2\lceil W\rceil+1)^{d+1})\) transitions; partial counts have at most \(O((D+1)\log(2\lceil W\rceil+2))\) bits. For \(D<d\), \(G=R\) is the only possible candidate, so directly check degree and the box. This proves the DP part and, together with §2, the theorem. Note that \(A_0\) need not be integral or itself an observation preimage with integer coefficients.

For a uniform digit width \(H\), global injectivity of the exact map \(F\mapsto F\bmod Q\) is also decidable in this bit model without any promise on \(H\). If \(D<d\) the map is injective; if \(D\ge d\) and \(H\ge H(Q)\), the positive and negative parts of \(Q\) make a collision in the difference box. In the remaining case count the exact-zero residue over the symmetric difference intervals \([-H,H]\) using the procedure above, where the width-to-\(H(Q)\) ratio is \(<2\). A nonzero solution exists exactly when there is a collision. This argument is for a full uniform box, not an arbitrary extra nonlocal constraint.

## 4. Distinct boundary phenomena

**Finite convolution loss.** The exponent of \(D\) in a gap-free estimate such as (6) cannot be improved uniformly at a fixed order \(d\), even for integer polynomials. Put \(P=(1-X)^d\) and \(V=(1+X+\cdots+X^{m-1})^{d+1}\), \(m\ge2\). Now
\[
 PV=(1-X^m)^d(1+X+\cdots+X^{m-1})
\]
has height at most \(2^d\) by nonoverlap, whereas \(H(V)\ge m^{d+1}/((d+1)(m-1)+1)\) by its nonnegative coefficient sum. The degree of \(PV\) is \((d+1)m-1\), giving growth of order \(D^d\) in the inverse estimate. This is not a time lower bound for all algorithms.

**Noise scale.** Even for \(Q=X^2-2\) and width-one digits the order of (1) is sharp up to an absolute constant for separating distinct residues. Let \(D=2m-1\) and take \(k\) maximal with \((1+\sqrt2)^k\le2^{m-1}\). For \(m\ge2\),
\[
 (1-\sqrt2)^k=a+b\sqrt2,\quad a,b\in\mathbb Z,\quad |a|,|b|\le 2^{m-1}.
\]
The coefficient bounds follow by taking both conjugates and using the half-sum and scaled half-difference. Using signed binary digits for \(a\) on the even places and for \(b\) on the odd places realizes this number as the difference of evaluations of two polynomials in \(\{0,1\}^{D+1}\). This uses \((\sqrt2)^{2j}=2^j\) and \((\sqrt2)^{2j+1}=2^j\sqrt2\). It is nonzero with magnitude \((1+\sqrt2)^{-k}\le 2(1+\sqrt2)2^{-m}\). The conjugate envelope in (1) is \(\asymp 2^m\), so the scale of the smallest separation is \(\asymp 2^{-m}\). This identifies an order, not the best constant for every field.

**Exact aliasing at zero noise.** Take \(Q=X^4-X^3-X^2-X+1\). It is irreducible: it has no linear factor at \(\pm1\); if two monic integral quadratics factor it then both constant terms are \(+1\) or both \(-1\). In the positive case the linear coefficients have sum \(-1\) and product \(-3\), impossible over the integers, and the negative case would give opposite coefficients of \(X\) and \(X^3\), a contradiction. Putting \(t=X+X^{-1}\) gives \(Q/X^2=t^2-t-3\). One real \(t\) is \(>2\) and the other lies between \(-2\) and \(2\), so there is a real root \(>1\) and a pair of unit-circle conjugates. In the degree-four binary coefficient box, \(F_+=1+X^4\) and \(F_-=X+X^2+X^3\) evaluate to the same value at any root of \(Q\). Its exact fiber consists precisely of these two: subtract \(F_+\); the difference must be an integer constant times \(Q\), and the box admits only the constants \(0,-1\). Noise separation does not remove this kind of collision.

The algorithm and examples concern polynomial representations and finite fibers. They do not assert polynomial inversion for variable degree, nonmonic observation fields, infinite words, arbitrary noisy measurements, or arbitrary integer linear observations.

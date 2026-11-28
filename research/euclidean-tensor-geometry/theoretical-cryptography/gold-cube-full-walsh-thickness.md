# All compatible subspaces and Walsh-zero thicknesses of the Gold cube

This note answers the Chase–Lisoněk subspace question for the Gold exponents \(k=1\) and \(k=n-1\), including all subspace dimensions. It also determines the complete Walsh-zero thickness spectrum of the Gold cube over every finite binary field. The key distinction is between the existence of a compatible pair of subspaces and the existence of a Walsh-zero lift: in even ambient dimension, the compatible scalar subfields of dimension at least three do **not** admit such lifts.

## 1. Full classification for the inverse cube

Let \(K=\mathbb F_{2^n}\), \(n\ge2\). Define \(f(0)=0\) and \(f(x)=x^{-3}\) for \(x\ne0\). Let \(U\) be an \(r\)-dimensional \(\mathbb F_2\)-subspace of \(K\). Say \(U\) is compatible on the input side if the restriction of \(f\) is bijective onto an \(r\)-dimensional linear subspace. Then:

* \(r=0,1\): every \(U\) is compatible.
* \(r=2\): the compatible \(U\) are exactly the two-planes in a scalar copy of \(\mathbb F_8\). They exist exactly when \(3\mid n\).
* odd \(r\ge3\): the compatible \(U\) are exactly \(a\mathbb F_{2^r}\) for \(a\in K^*\), so they exist exactly when \(r\mid n\).
* even \(r\ge4\): none.

The result holds in even \(n\) with the bijective-on-\(U\) condition as stated; \(f\) need not be globally one-to-one. For odd \(n\), \(f\) is a permutation, and the compatible output-side subspaces in Chase–Lisoněk's formulation are precisely the same listed families (the input lists are permuted as sets of subspaces). For \(k=n-1\), the ortho-derivative squares to \(f\), so the result is unchanged by this output Frobenius. The case \(r=2\) for **all** Gold exponents was proved separately in the [two-plane note](gold-ortho-rank-two-walsh-spaces.md); here the new higher-dimensional classification is for \(k=1\) or its equivalent exponent only.

### Proof by a cubic norm and its derivative

For \(r\ge2\) put \(D=2^r-1\). The monic subspace polynomial of \(U\) is linearized:
\[
        P_U(u)=\prod_{x\in U}(u+x)
              =u^{2^r}+\sum_{j=0}^{r-1}a_j u^{2^j},
              \qquad a_0\ne0.
\]
One can see its linearized form inductively: adding one new \(\mathbb F_2\) generator takes \(P(u)\) to \(P(u)P(u+v)=P(u)^2+P(v)P(u)\). Divide by \(a_0u\) to obtain
\[
 Q(u)=\prod_{x\in U\setminus0}(1+u/x)
     =1+\sum_{j=1}^{r}c_j u^{2^j-1},\qquad c_r\ne0.             \tag{2}
\]
The exponents \(2^j-1\) have residue zero modulo 3 for even \(j\) and residue one for odd \(j\). Thus \(Q(u)=A(z)+u B(z)\), \(z=u^3\), where
\[
 A(z)=1+\sum_{\substack{2\le j\le r\\j\ {\rm even}}} c_j z^{(2^j-1)/3},
 \qquad
 B(z)=\sum_{\substack{1\le j\le r\\j\ {\rm odd}}} c_j z^{(2^j-2)/3}.
\]
Take the product of \(Q(u),Q(\omega u),Q(\omega^2u)\) over the three cube roots of unity, in an extension containing them when necessary. Regroup the factors by \(x\) to get the exact norm identity
\[
 \prod_{x\in U\setminus0}(1+x^{-3}z)=A(z)^3+zB(z)^3.            \tag{3}
\]
This identity uses no assumption about subspaces for the image. If the compatible image \(Y=f(U)\) is an \(r\)-dimensional subspace, the left side is the reciprocal of \(P_Y(z)/z\) with degree \(D\). Its powers, aside from the constant term, have exponents \(2^r-2^j\) for \(0\le j<r\). The top exponent \(D\) is the **only odd exponent** and its coefficient is nonzero.

All positive exponents of \(A\) are odd, and all exponents of \(B\) are even. Write \(A=1+z\alpha^2\) and \(B=\beta^2\), using square roots of coefficients in the perfect field \(K\). The derivative of (3) is then
\[
 (A\alpha+\beta^3)^2.
\]
Since this must be a single nonzero term at degree \(D-1\), we obtain
\[
                  A\alpha+\beta^3
                        =\lambda z^{(D-1)/2},\qquad \lambda\ne0. \tag{4}
\]

**Odd \(r\ge3\).** The leading degree of \(\beta\) is \(b=(2^{r-1}-1)/3\) and \(3b=(D-1)/2\). In contrast \(\deg(A\alpha)\le 2^{r-2}-1<2b\), with the zero polynomial allowed. If \(\beta\) had a second term of largest lower degree \(b'<b\), its cube would have its second highest term at \(2b+b'\), with nonzero coefficient. Indeed in \(\beta^3=\beta^2\beta\) that degree comes uniquely from the highest term in \(\beta^2\) and second highest in \(\beta\). It cannot cancel against \(A\alpha\). Thus \(\beta\) is a monomial, and comparing the one surviving leading coefficient in (4) then gives \(A\alpha=0\), hence \(\alpha=0\) and \(A=1\). Equation (2) reduces to \(Q=1+c_r u^D\). Fix a nonzero root \(a\): the root ratios are all \(D\)-th roots of unity, so \(D\mid 2^n-1\), or equivalently \(r\mid n\). The original subspace is exactly \(a\mathbb F_{2^r}\). Conversely any such subspace works, because the inverse cube permutes the nonzero elements of an odd-degree binary field.

**Even \(r\ge2\).** The leading degree of \(A\) is \(e=(2^r-1)/3\) and \(\deg\alpha=(e-1)/2\), so \(e+(e-1)/2=(D-1)/2\). Also \(\deg\beta^3\le 2^{r-2}-1< e\). If \(A\) has a nonconstant term below its top, let \(e'<e\) be the largest such degree. The second highest term in \(A\alpha\) is at \(e+(e'-1)/2\): this is strictly larger than \(e'+(e-1)/2\) and larger than the leading contribution from the constant term of \(A\). It is nonzero and cannot cancel against \(\beta^3\). Thus \(A=1+c_r z^e\). After cancelling the leading term of (4), it follows that \(\beta^3=c_r^{1/2}z^{(e-1)/2}\). Thus \(\beta\) has to be a nonzero monomial, because the lowest and highest degrees in a nonzero cube are the triples of the respective degrees in its base. The only allowable degrees of \(\beta\) are \((2^{j-1}-1)/3\) with odd \(j\), \(1\le j<r\). Equality of the exponents requires
\[
                  2^r+2=3\cdot 2^j .
\]
The 2-adic valuations give \(j=1\), and then \(r=2\). The two-plane classification at \(r=2\) is the result of the factorization in the [two-plane note](gold-ortho-rank-two-walsh-spaces.md). This completes the proof.

## 2. The lift equations for any thickness

We use the notation of the earlier two-plane note. A Walsh-zero space \(U_0\) for a quadratic APN \(F:V\to W\), \(\dim V=\dim W=n\), is an \(n\)-dimensional linear subspace of \(V^*\oplus W^*\) supported away from nonzero Walsh coefficients, except for its zero vector. Put \(H=\operatorname{pr}_{W^*}U_0\), \(U=(U_0\cap V^*)^\perp\). The two dimensions equal the thickness \(r\). For fixed \(U,H\), all \(U_0\) correspond to bilinear forms \(\Psi:H\times U\to\mathbb F_2\) via fixing the restriction of the first coordinate \(a\) by \(a|_U=\Psi(b,\cdot)\) for each second coordinate \(b\).

Recall that for \(b\ne0\) the Walsh support intersects the fiber if and only if the assigned functional on \(U\) agrees with \(u\mapsto b(F(u)+F(0))\) on the intersection with the alternating radical \(L_b\). The nonzero points of the \(L_b\)'s are pairwise disjoint because each nonzero \(u\) lies in exactly the radical \(L_{\pi(u)}\) of the ortho-derivative. Every one of the \(2^r-1\) values \(b\in H\setminus0\) must have a nonzero vector in \(U\cap L_b\) to avoid agreement. The \(2^r-1\) available nonzero vectors of \(U\) are therefore exhausted one by one. Thus, for **every thickness**, necessarily \(H=\pi(U)\) and \(\pi|_U\) is bijective. Conversely, under that condition, the whole Walsh-zero property is equivalent to the affine system
\[
            \Psi(\pi(u),u)=1+\pi(u)(F(u)+F(0))
                                     \quad(u\in U\setminus0). \tag{5}
\]
This reformulates the general projected Walsh-space criterion specifically for quadratic APN maps, whose radicals are disjoint away from zero. No quadratic APN map outside the given cube family is classified here.

For \(F(x)=x^3\) and the absolute trace identification \(W^*=K\), \(\pi(u)=u^{-3}\), so the right side is \(1+\operatorname{Tr}_{K/\mathbb F_2}1=1+(n\bmod2)\), independent of \(u\). The cases \(r=0,1\) yield respectively one space and one for each nonzero input direction. At \(r=2\) there are exactly two lifts per compatible input plane, as counted in the earlier note. It remains to compute (5) for a scalar subfield \(U=a\mathbb F_{2^r}\) with odd \(r\ge3\).

### Even ambient dimension: no lifts in dimension at least three

Write \(L=\mathbb F_{2^r}\) and transport the two scalar-subfield coordinates to \(L\), so the input \(at\) and \(\pi(at)=a^{-3}t^{-3}\) correspond to \(t,t^{-3}\). Every bilinear form on the two copies can be written uniquely as \(\operatorname{Tr}_{L/\mathbb F_2}(bM(t))\) with a linearized map \(M(t)=\sum_{j=0}^{r-1}m_j t^{2^j}\) over \(L\). Nondegeneracy of the subfield trace gives the map representation. The coefficient representation is unique because a nonzero polynomial of degree at most \(2^{r-1}\) cannot vanish on all \(2^r\) field elements; dimension then gives existence for each linear map.

The sum of \(\operatorname{Tr}(t^{-3}M(t))\) over \(t\in L^*\) is zero. Indeed each exponent \(2^j-3\) is nonzero modulo \(2^r-1\), and the sum of that power over \(L^*\) vanishes (multiply the sum by a generator to that power). If \(n\) is even, (5) demands that all these values be one, whose sum is one since \(|L^*|\) is odd. This is impossible.

### Odd ambient dimension: exactly \(2^r\) lifts per scalar subfield

Here (5) demands that the function \(\operatorname{Tr}(t^{-3}M(t))\) vanish identically on \(L^*\). Modulo \(m=2^r-1\), the exponents \(2^j-3\), \(0\le j<r\), have \(r-1\) distinct doubling orbits, all of size \(r\). In detail, \(j=0,1\) give \(-2,-1\), in the same orbit with \(r-1\) binary ones. The exponents for \(j\ge2\) have successively distinct weights \(1,2,\ldots,r-2\). The first of these has one one, hence a full cycle; the others have at most two runs of ones in their length-\(r\) circular binary strings. Any proper period repeats each run at least twice, and the number of repetitions divides odd \(r\), hence is at least three. This is impossible. Here a doubling of exponents modulo \(2^r-1\) is exactly cyclic rotation of the binary digits.

Upon expanding the subfield trace, each orbit of exponents yields an independent coefficient constraint: distinct monomials with exponents in \(\{0,\ldots,m-1\}\) are linearly independent as \(L\)-valued functions on the \(m\) nonzero field elements. The full-size distinct orbits force \(m_j=0\) for \(j\ge2\). The two remaining trace contributions at exponents \(-2,-1\) cancel exactly when \(m_1=\sqrt{m_0}\), since \(\operatorname{Tr}(m_0 t^{-2})=\operatorname{Tr}(\sqrt{m_0}\,t^{-1})\). Hence precisely the \(2^r\) maps
\[
                     M(t)=u^2t+ut^2,\qquad u\in L
\]
give the lifts, each such map unambiguously specifying \(\Psi\) in the transported coordinates.

## 3. Counts and interpretation

Writing \(t_n(r)\) for the number of thickness-\(r\) Walsh-zero spaces of the cube, the whole spectrum is
\[
\begin{aligned}
 t_n(0)&=1, &t_n(1)&=2^n-1,\\
 t_n(2)&=2(2^n-1)\,\mathbf1_{3\mid n},\\
 t_n(r)&=
 \begin{cases}
  2^r(2^n-1)/(2^r-1),& n\text{ odd},\ r\text{ odd},\ r\mid n,\\
  0,&\text{otherwise},
 \end{cases}
 && r\ge3.
\end{aligned}
\]
The scalar subfields of size \(2^r\) contribute \((2^n-1)/(2^r-1)\) copies. Each compatible input subspace fixes its output subspace and every lift has already been counted, so there is no overcount. In particular at \(n=9\) the nonzero spectrum is \((t_9(0),t_9(1),t_9(2),t_9(3),t_9(9))=(1,511,1022,584,512)\).

As a consequence of the even-dimensional spectrum, a known exclusion for the cube has an elementary proof: two complementary \(n\)-dimensional Walsh-zero spaces would have output projections together spanning the \(n\)-dimensional dual. Their individual thicknesses are at most two, so this is impossible for even \(n\ge6\). At \(n=4\) the maximum thickness is one; at \(n=2\) all nonzero ortho-derivative values are the same, so all thickness-one output lines are identical. Therefore the cube in even dimension is not CCZ-equivalent to a permutation, including these edge cases. The result is about this specified Gold class and **not** nonexistence of even-dimensional APN permutations in general or classification of other Gold exponents' higher thicknesses.

## Sources and scope

* [Chase–Lisoněk, *Construction of APN permutations via Walsh zero spaces*](https://doi.org/10.1007/s12095-022-00580-9), [arXiv version](https://arxiv.org/abs/2110.15582), Problem 3.7: their question ranges over all coprime Gold exponents and odd \(n\). Their scalar-subfield constructions and Walsh-zero examples exist already; the norm/degree argument here gives necessity for all subspace dimensions for \(k=1,n-1\). It does not resolve the other exponents in dimensions three or higher.
* [Canteaut et al., thickness invariant](https://doi.org/10.1007/s12095-021-00541-8) and [the general projected Walsh-space criterion](https://arxiv.org/html/2611.10269v1), Theorem 8: the ambient setup for the specialized system (5). [Beierle, Carlet, Leander and Perrin, *A further study of quadratic APN permutations in dimension nine*](https://www.sciencedirect.com/science/article/abs/pii/S1071579722000582), Table 4 first row, gives the same fixed \(n=9\) computed spectrum. The present formula applies to every \(n\), rather than claiming that the dimension-nine values are new. Prior even-dimensional nonpermutation results are not claimed as novel.
* The companion program independently enumerates compatible spaces and counts lift equations for small fields, checks the norm derivative on generated finite coefficient arrays, and verifies the distinct-doubling-orbit mechanism. The dimension-independent proof does not rely on this finite testing.

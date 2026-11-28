# Inverse-cube subspaces and the full Walsh-zero spectrum of the cubic Gold map

Let \(K=\mathbb F_{2^n}\), and define \(\iota(0)=0\), \(\iota(x)=x^{-3}\) for \(x\ne0\). This note first classifies all additive \(P\le K\) such that \(\iota:P\to\iota(P)\) is injective and \(\iota(P)\) is additive. The explicit classification gives every Walsh zero space of the function \(x\mapsto x^3\) in both parities of \(n\).

## 1. Complete inverse-cube classification

Put \(m=\dim_{\mathbb F_2}P\). The possibilities, and only those, are:

| Dimension | Spaces \(P\) |
|---|---|
| \(m=0\) | \(\{0\}\) |
| \(m=1\) | All \(\mathbb F_2\)-lines |
| \(m=2\) | Exactly the nonzero scalar multiples of \(\ker(\operatorname{Tr}_{\mathbb F_8/\mathbb F_2})\) inside \(K\); these exist iff \(3\mid n\) |
| \(m\ge3\) odd | Exactly the nonzero scalar multiples of \(\mathbb F_{2^m}\); these exist iff \(m\mid n\) |
| \(m\ge4\) even | None |

### Proof: a norm with a forced gap in its lowest powers

The subspace polynomial \(L_P(T)=\prod_{x\in P}(T-x)\) has form \(\sum_{i=0}^m a_i T^{2^i}\), with \(a_m=1\) and \(a_0\ne0\) (all its roots are simple). This follows also by enlarging a subspace \(P_0\) by one independent vector \(v\), which replaces \(L_{P_0}\) by \(L_{P_0}^2+L_{P_0}(v)L_{P_0}\). Write
\[
 H(T)=L_P(T)/(a_0T)=1+\sum_{i=1}^m u_i T^{2^i-1},\qquad u_m\ne0.
\]
Work in a splitting field with a primitive third root \(\omega\), adjoining it if necessary. The exponents \(2^i-1\) are zero modulo 3 for even \(i\), and one modulo 3 for odd \(i\). Hence for \(Z=T^3\),
\[
 \begin{split}
 A(Z)&=1+\sum_{\substack{2\le i\le m\\i\ {\rm even}}}
                        u_i Z^{(2^i-1)/3},\\
 D(Z)&=\sum_{\substack{1\le i\le m\\i\ {\rm odd}}}
                        u_i Z^{(2^i-2)/3},\\
 H(T)H(\omega T)H(\omega^2 T)&=A(Z)^3+Z D(Z)^3.                            \tag{1}
 \end{split}
\]
For the last identity, multiply the three linear expressions \(A+\omega^jT D\) and use \(1+\omega+\omega^2=0\); the mixed terms cancel.

On the other hand \(H(T)=\prod_{x\in P^\times}(1-T/x)\), since its constant term is 1. Assuming injectivity, the product on the left of (1) is exactly \(\prod_{b\in\iota(P)^\times}(1-bZ)\). If \(Q=\iota(P)\) is additive, of dimension \(m\), reversal of \(L_Q(T)/T\) yields the necessary gap
\[
 A(Z)^3+Z D(Z)^3 = Z^{2^m} L_Q(Z^{-1})
                 \equiv 1\pmod{Z^{2^{m-1}}}.                              \tag{2}
\]
In fact the only possible nonconstant degrees on the right are \(2^m-2^i\) for \(0\le i<m\). It is important to reverse the polynomial: the direct subspace-polynomial support would give different constraints.

For \(m\ge3\), the coefficients at \(Z\) and \(Z^2\) on the left are \(u_2+u_1^3\) and \(u_2^2\). Indeed the next possible exponent in \(D\) after \(0\) is 2, and the next one in \(A\) after 1 is 5. Both coefficients must vanish by (2), so \(u_1=u_2=0\).

For the remaining coefficients, consider the lowest nonconstant order in \(A^3\) and in \(ZD^3\), omitting a term when the corresponding polynomial is constant 1 or zero. If their first contributing indices are \(i\) even and \(j\) odd respectively, the orders are \((2^i-1)/3\) and \(2^j-1\); the former leading coefficient is \(u_i\) and the latter \(u_j^3\). They cannot be equal once \(u_1=u_2=0\). Equality would imply \(2^i=3\cdot2^j-2\), which for \(j\ge3\) has 2-adic valuation 1 on the right and at least 2 on the left. Every contributing even \(i\le m\) has order \(<2^{m-1}\), and every contributing odd \(j<m\) has order \(<2^{m-1}\). The least of these uncancellable orders therefore violates (2). Thus all even coefficients vanish and all odd coefficients below \(m\) vanish. In particular \(m\) is odd and \(H(T)=1+u_m T^{2^m-1}\).

Choose any nonzero \(c\in P\). For every \(x\in P^\times\), \((x/c)^{2^m-1}=1\). The fixed field of the \(2^m\)-power map on \(K\) must have at least \(2^m\) points, so \(m\mid n\) and \(P=c\mathbb F_{2^m}\). Conversely for odd \(m\) the cube map permutes \(\mathbb F_{2^m}^\times\), and the inverse-cube image is \(c^{-3}\mathbb F_{2^m}\).

For \(m=2\), (2) requires just \(u_2=u_1^3\). Since \(u_2\ne0\), replacing \(T\) by \(Y/u_1\) gives \(H(Y/u_1)=1+Y+Y^3\). Multiplying by \(Y\) gives \(Y+Y^2+Y^4\), the absolute trace polynomial on \(\mathbb F_8\); its cubic factor \(1+Y+Y^3\) is irreducible over \(\mathbb F_2\). Thus \(3\mid n\) and \(P\) is a scalar multiple of that trace kernel. Conversely the exponent \(-3\) is congruent to \(4\) modulo 7, so on \(\mathbb F_8\) this map is a Frobenius linear permutation, including on any trace-zero plane. The cases \(m=0,1\) are immediate. This completes the classification.

### Extension to every even base field

The same argument in fact handles \(P\) linear over \(k=\mathbb F_q\) in \(K=\mathbb F_{q^n}\) for any even \(q\), with the map \(x\mapsto x^{-(q+1)}\) (and \(0\mapsto0\)). The classification in §1 is unchanged on replacing the base 2 by \(q\), \(\mathbb F_8\) by \(\mathbb F_{q^3}\), and the trace accordingly. In particular the relevant dimension is over \(k\), not over \(\mathbb F_2\).

Indeed \(H(T)=1+\sum_{i=1}^m u_iT^{q^i-1}\) by the same subspace-polynomial induction, replacing squaring by the \(q\)-power and \(L_{P_0}(v)\) by \(L_{P_0}(v)^{q-1}\) (the sign is immaterial). For \(Z=T^{q+1}\) write \(H=A(Z)+T^{q-1}D(Z)\). The even \(i\) contribute exponent \((q^i-1)/(q+1)\) in \(A\), the odd \(i\) exponent \((q^i-q)/(q+1)\) in \(D\). The shifts of \(T^{q-1}\) run through all \(q+1\) roots of unity since \(\gcd(q-1,q+1)=1\). Their product gives
\[
 A^{q+1}+Z^{q-1}D^{q+1}
       = Z^{q^m}L_Q(Z^{-1})\equiv1\pmod{Z^{q^{m-1}(q-1)}}.
\]
The first two decisive coefficients, at \(Z^{q-1}\) and \(Z^{q(q-1)}\), are \(u_2+u_1^{q+1}\) and \(u_2^q\). To see the latter, the next exponents in \(A,D\) after the leading nonconstant or constant term are respectively \((q-1)(q^2+1)\) and \(q(q-1)\), and \(A^{q+1}=A^q A\). For \(m\ge3\) this forces \(u_1=u_2=0\). The remaining least possible orders from the two summands are \((q^i-1)/(q+1)\) and \(q^j-1\), with even \(i\ge4\) and odd \(j\ge3\), and cannot cancel: \(q^i=(q+1)q^j-q\) would have 2-adic valuation \(v_2(q)\) on the right. The gap eliminates every index below \(m\) and every even index, giving the same subfield case. In odd dimension over \(k\), \(\gcd(q+1,q^m-1)=1\), as needed for the converse.

If \(m=2\), the coefficient \(u_2=u_1^{q+1}\ne0\) allows a dilation \(T=cY\), \(u_1c^{q-1}=1\) in the algebraic closure; this gives the trace polynomial \(Y+Y^q+Y^{q^2}\) after multiplication by \(Y\). Ratios of two \(k\)-independent trace-zero vectors generate \(\mathbb F_{q^3}\) over \(k\), since this extension has prime degree. If the dilated space lies in \(K\), the same ratios lie in \(K\), so \(3\mid n\) and \(c\in K\). On \(\mathbb F_{q^3}^\times\), \(x^{-(q+1)}=x^{q^2}/N_{\mathbb F_{q^3}/k}(x)\), and this permutes the nonzero vectors of the trace-zero plane because both the Frobenius and nonzero \(k\)-scalings preserve the plane and the exponent is coprime to \(q^3-1\). The one-dimensional image is again a line because \(a\mapsto a^{-2}\) permutes \(k^\times\).

**Published problem.** For odd \(n\), the compatible-subspace map for \(i=1\) in Chase–Lisoněk, arXiv:2110.15582v1, Definition 3.2 and Problem 3.7, is \(b\mapsto b^{-1/3}\), the inverse permutation of \(\iota\). Thus the same classification holds, with exactly the previously exhibited types and no others, for every odd \(n\) in that exponent branch. The plane \(\ker\operatorname{Tr}_{8/2}\) gives all two-dimensional subspaces of \(\mathbb F_8\) up to multiplication by \(\mathbb F_8^\times\). This resolves the \(i=1\) branch, not Problem 3.7 for arbitrary \(i\). The proof does not rely on \(x^{-3}\) being a permutation on the ambient field, so its even-dimensional statement is not merely a reformulation of that branch.

## 2. Turning a Walsh zero space into an inverse-cube subspace

Let \(f(x)=x^3\); let \(\operatorname{Tr}:K\to\mathbb F_2\) be the absolute trace. Write
\[
 W(a,b)=\sum_{x\in K}(-1)^{\operatorname{Tr}(a x+b x^3)}.
\]
A Walsh zero space here is an \(n\)-dimensional \(\mathbb F_2\)-subspace \(U\le K^2\) all of whose nonzero points are zeros of \(W\). Its thickness \(m\) is the dimension of its projection \(B\) to the \(b\)-coordinate. Put \(P=\{a:(a,0)\in U\}^{\perp}\) for the trace pairing. Then \(\dim P=m\); each fiber above \(b\in B\) is an affine coset of \(P^\perp\). The choices of fibers are in one-to-one correspondence with bilinear forms \(\Psi:B\times P\to\mathbb F_2\), where
\[
 (a,b)\in U\quad\Longleftrightarrow\quad
 b\in B,\quad \operatorname{Tr}(ax)=\Psi(b,x)\quad(x\in P).                 \tag{3}
\]
Indeed each fiber defines a linear functional on \(P\), and varying \(b\) linearly describes a linear map into \(P^*\). This is the fiber parametrization used more generally by Bellini, Theorem 8.

For \(b\ne0\), the radical \(L_b\) of the polar form of \(x\mapsto\operatorname{Tr}(b x^3)\) is \(\{0\}\cup\{x:b x^3=1\}\). To see this, the polar form at \(x\) paired with \(y\) is \(\operatorname{Tr}((b x^2+(b x)^{1/2})y)\); for \(x\ne0\), multiplying the vanishing coefficient by \(x\) yields \(b x^3+(b x^3)^{1/2}=0\), equivalent to \(b x^3=1\). On the radical, \(x\mapsto\operatorname{Tr}(b x^3)\) is linear, with value \(n\bmod2\) at each nonzero radical vector. Squaring \(W\), changing the difference variable, and summing the inner character gives
\[
 W(a,b)^2=2^n\sum_{x\in L_b}(-1)^{\operatorname{Tr}(ax+b x^3)}.
\]
It follows that the entire fiber above \(b\) in (3) consists of zeros iff the restriction of \(\Psi(b,\cdot)+\operatorname{Tr}(b(\cdot)^3)\) to \(P\cap L_b\) is nonzero. For necessity, when the restriction vanishes, the functional on \(L_b\) given by \(\operatorname{Tr}(b(\cdot)^3)\) and the functional \(\Psi(b,\cdot)\) on \(P\) agree on the intersection. They extend together to a functional on \(K\) and hence produce a nonzero Walsh coefficient in the fiber. For sufficiency, every \(a\) in the fiber agrees with \(\Psi\) on \(P\), so the nonvanishing restriction supplies a common witness.

Each nonzero \(x\in K\) belongs to just one \(L_b\) with \(b\ne0\), namely \(b=x^{-3}\). The condition that \(P\) meet all \(2^m-1\) radicals indexed by \(B^\times\) in a nonzero point, when \(P\) has itself just \(2^m-1\) nonzero points, forces these meetings to be exactly singletons. Equivalently, \(\iota:P\to B\) is bijective. Conversely for such \(P,B\) the complete requirement on the lifts is
\[
 \Psi(x^{-3},x)=\epsilon_n\quad(x\in P^\times),\qquad
 \epsilon_n=1+(n\bmod2)\in\mathbb F_2.                                    \tag{4}
\]
The \(b=0\) fiber needs no extra condition. In particular the argument does not assume the radical is one-dimensional when \(n\) is even; it proves the intersection with \(P\) is. Conversely a pair from §1 and any \(\Psi\) solving (4) give a Walsh zero space by (3).

## 3. Exact lift counts, hence all spaces in both parities

In thickness zero there is only \(K\times\{0\}\). In thickness one, for each line (4) determines one bilinear form; there are \(2^n-1\) lines. In thickness two, the identification between \(P\) and \(B\) by \(\iota\) for the admissible planes in §1 is linear. On a basis of the plane, (4) fixes both diagonal entries of the resulting \(2\)-by-\(2\) bilinear form to \(\epsilon_n\) and the sum of the off-diagonal entries to \(\epsilon_n\); there are exactly two lifts in either parity. The stabilizer of the trace-zero plane under scaling is trivial: a scalar preserving it is the ratio of two nonzero plane elements and lies in \(\mathbb F_8^\times\), which has prime order 7 and cannot act nontrivially on a three-element set by free multiplication. Thus precisely \(2^n-1\) distinct planes occur if \(3\mid n\), and no planes otherwise.

For \(m\ge3\) the only potential \(P\) is \(cE\) where \(E=\mathbb F_{2^m}\) with \(m\) odd and \(m\mid n\); then \(B=c^{-3}E\). Using \(t=x/c\) and \(z=c^3b\) as coordinates, every bilinear form is
\(\Psi(c^{-3}z,c t)=\operatorname{Tr}_{E/\mathbb F_2}(z\,A(t))\)
with \(A(t)=\sum_{j=0}^{m-1} a_j t^{2^j}\). This representation is unique by the trace pairing and uniqueness of linearized polynomials on \(E\) of degree below \(|E|\). In these coordinates (4) asks that
\[
                  \operatorname{Tr}_{E/\mathbb F_2}
                    \left(\sum_{j=0}^{m-1} a_j t^{2^j-3}\right)
                 =\epsilon_n\qquad(t\in E^\times).                        \tag{5}
\]

For every \(j\), \(2^j-3\not\equiv0\pmod{2^m-1}\). Thus the sum of the left side of (5) over \(E^\times\) is zero, while the sum of the right side is \(\epsilon_n\). If \(n\) is even this eliminates every such \(P\).

If \(n\) is odd, expand the trace in (5) and reduce exponents modulo \(2^m-1\). Functions \(t\mapsto t^e\) for \(0\le e<2^m-1\) are linearly independent over \(E\) on \(E^\times\), by the polynomial root bound. The exponents \(-2,-1\) for \(j=0,1\) belong to the same binary cyclotomic orbit of length \(m\). For \(2\le j<m\), \(2^j-3\) has binary weight \(j-1\), so its orbit is disjoint from the others and from the common orbit of weight \(m-1\). Each orbit also has full length: multiplication by 2 is cyclic rotation in an \(m\)-bit word. For \(j=2\) there is a single 1; for \(j=3\) the two 1s cannot have a nontrivial cyclic stabilizer when \(m\) is odd. For \(j\ge4\), there is one run of \(j-2\ge2\) consecutive 1s and one isolated 1, so a stabilizing rotation must fix the start of the longer run. The two negative exponents have a single 0 and also have full orbit.

It follows that every \(a_j\) at \(j\ge2\) is zero. For the first two terms, use trace invariance to replace \(\operatorname{Tr}(a_0 t^{-2})\) by \(\operatorname{Tr}(a_0^{1/2}t^{-1})\). Since this orbit too has full length, (5) holds precisely when \(a_1=a_0^{1/2}\), with \(a_0\in E\) arbitrary. Thus for every \(cE\) there are exactly \(2^m\) lifts in odd ambient dimension. Scaling \(c\) modulo \(E^\times\) gives \((2^n-1)/(2^m-1)\) distinct \(P\)'s.

Combining these facts yields the complete labeled thickness spectrum:
\[
 \begin{array}{c|l}
 m & \#\{\text{Walsh zero spaces of thickness }m\}\\ \hline
 0&1\\
 1&2^n-1\\
 2&2(2^n-1)\,\mathbf1_{3\mid n}\\
 m\ge3&
 \displaystyle
 \frac{2^m(2^n-1)}{2^m-1}\,\mathbf1_{\{n\ {\rm odd},\,m\ {\rm odd},\,m\mid n\}} .
 \end{array}
\]
The last line is read as zero outside its indicated cases. Equations (3)–(5), with the scalar spaces from §1 and the explicit lift solutions, give the spaces themselves rather than merely the counts.

For example the total counts at \(n=3,5,6,8,9,10,12\) are respectively \(30,64,190,256,2630,1024,12286\).
In even dimension the thickness is at most 2, and thickness 2 occurs only when \(6\mid n\). Two disjoint Walsh zero spaces would have to span the full ambient product and their output projections would have to span \(K\). This is impossible for even \(n\ge4\), using the thickness bound (and the absence of thickness 2 at \(n=4\)). For \(n=2\) the nonzero image of \(\iota\) is just \(1\), so again the projections cannot span \(K\). This recovers the known non-equivalence of this even-dimensional Gold map to a permutation. It does not settle whether a different APN function is equivalent to a permutation in those dimensions.

## 4. Relation to primary sources and verification

* Chase–Lisoněk, [Construction of APN permutations via Walsh zero spaces](https://arxiv.org/abs/2110.15582), Definition 3.2, Proposition 3.4, Corollary 3.6 and Problem 3.7 supply the original compatibility problem and the exhibited examples; their odd-dimensional constructions are in §4. The result here is completeness for \(i=1\), including every lift. It agrees with the previously reported small-dimension constructions and counts. Their \(i>1\) problem is not claimed solved.
* Lisoněk, [Walsh zero spaces of APN functions](https://boolean.w.uib.no/files/2020/09/lisonek.pdf), Proposition 2.1 and 2.3 and §3, gives the even-dimensional Gold zero criterion, thickness-one construction and classification outlook. The thickness-two families at multiples of six and the absence of all higher thicknesses follow from the classification above. The even-dimensional non-equivalence statement precedes this note; the claim is the full spectrum for the specific cubic map.
* Bellini, [Testing CCZ-equivalence to permutations via projections of Walsh zero spaces](https://arxiv.org/abs/2611.10269), Theorem 8 and §6.3 treat the general affine-support parametrization. In the cubic Gold case the partition of radicals and the inverse-cube norm identify all projections and eliminate any need to search over bilinear forms. This note makes no claim about the separate switched-cube family or the general Big APN problem.
* The subspace-polynomial method concerns **negative cubing with equal image dimension**; it is not the theorem about the multiplicative inverse, or about the sum of reciprocals on a subspace. Compare [On the image of an affine subspace under the inverse function within a finite field](https://arxiv.org/abs/2206.14980) for the distinctly normalized exponent \(-1\).
* The standard-library sibling checker independently enumerates all additive subspaces in fields through \(n=8\), comparing exactly against the inverse-cube classification and lift ranks. It also checks the even-base extension on all linear subspaces over base 4 (extension degrees through 4) and base 8 (through 3), computes raw Walsh transforms and directly enumerates all ambient \(n\)-planes through \(n=4\), without the lift reduction, and checks the orbit separation through odd \(m=99\). No computational assumption is needed for higher dimensions.

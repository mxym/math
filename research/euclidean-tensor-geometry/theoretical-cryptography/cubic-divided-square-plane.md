# A divided-square plane for balanced cubic functions in eight variables

**Scope.** All functions below are abstract maps over the binary field. This is a necessary-condition theorem for the **cubic** part of the eight-variable APN-permutation problem, together with a classification-free proof of the first scalar spectral gap. It does not settle even the cubic existence question, still less the general eight-variable one. The random calculation concerns an explicitly uniform distribution on highest-degree tensors, not any conditioned distribution on permutations. No concrete construction is assessed.

## 1. The parity form and its plane

Let \(V=\mathbb F_2^8\); for \(f:V\to\mathbb F_2\), put
\[
W_f(u)=\sum_{x\in V}(-1)^{f(x)+u(x)},\quad
C_f(a)=\sum_{x\in V}(-1)^{f(x)+f(x+a)},\quad
M(f)=2^{-8}\sum_{a\ne0}C_f(a)^2 .
\]
The cubic part of the square-free ANF is the alternating three-form \(\omega\in\Lambda^3 V^*\) given by the third difference. Write \(\gamma_2(\omega)\) for the sum of products of the coefficients of unordered disjoint pairs of cubic monomials, with the product placed on their union in \(\Lambda^6 V^*\). Identify the latter with \(\Lambda^2 V\) by the (unique nonzero) volume form over \(\mathbb F_2\), and put \(G(\omega)=*\gamma_2(\omega)\). Equivalently \(G_{ij}\) is the parity of the complementary pairs on the six coordinates other than \(i,j\). We call the rank of the alternating form \(G\) on \(V^*\) its rank; when it is two, \(G=a\wedge b\) specifies the unique plane \(L=\langle a,b\rangle\).

**Theorem 1.** For every degree-at-most-three \(f\), all \(W_f(u)\) have the same residue modulo 16, either zero or eight. If it is zero, then \(P_f(u)=(W_f(u)/16)\bmod 2\) is quadratic and its polar form is \(G(\omega)\). If that form has rank two, then
\[
D_aD_b f(x)=0\quad(x\in V,\ a,b\in L).
\tag{1}
\]
In particular \(f\) is affine on every coset of its canonical plane \(L\). Balanced \(f\) automatically satisfies the divisibility assumption. For a fixed cubic part of rank two, the divisibility is in fact equivalent to (1): toggling the unique adapted-basis \(vw\) coefficient toggles the common residue in (2), and (3) makes the second difference constant.

There is also an exact fixed-top linear test for the divisibility, independent of any balance or APN search. In a fixed coordinate basis write \(Q_{ij}\) for the quadratic ANF coefficients and \(J(\omega)\) for the parity of the unordered triples of distinct cubic monomials whose union covers all eight coordinates. Then the common residue is
\[
8\left[J(\omega)+\sum_{i<j}Q_{ij}G_{ij}(\omega)\right]\pmod {16}.
\tag{2}
\]
For a vector of cubics this tests every component simultaneously: if the output character is \(\lambda\), the expression in brackets is a Boolean polynomial of degree at most three in \(\lambda\), affine in all the quadratic coefficients of the vector map. Thus its vanishing is one affine system of scalar coefficient conditions. It is not a sufficiency test for balance.

**Proof of the parity formulas.** For the numerical expansion of \((-1)^f\), each nonconstant ANF monomial contributes a factor \(1-2x_S\), with its coefficient either zero (factor 1) or one. After summation over \(n\) bits a chosen set of \(k\) distinct supports contributes \((-2)^k 2^{n-|\cup S|}\), up to the overall constant sign. For \(n=8\) modulo 16 only \(k=3,|\cup S|=8\) contributes; this cannot involve a linear monomial. Such triples have either three cubics, or a quadratic and two disjoint cubics on its complement. This is (2).

Let \(S_I=\sum_x x_I(-1)^{f(x)}\), a numerical sign sum of a degree-at-most-three function in \(8-|I|\) bits. The same expansion shows that \(\sum(-1)^g\) in \(n'\) bits is always divisible by \(2^{\lceil n'/3\rceil}\): for each selected set, \(k+n'-|\cup S|\ge\max(k,n'-2k)\ge\lceil n'/3\rceil\). In \(W_f(u)=\sum_I(-2)^{|I|}u_I S_I\) all terms with \(|I|\ge3\) are therefore zero modulo 32. The quadratic coefficient of \(P_f\) for \(i,j\) is \(S_{\{i,j\}}/4\bmod 2\). For the remaining six variables, modulo eight the only contributions are two disjoint cubics covering them. This gives the asserted coefficients. In particular the linear coefficients \(S_{\{i\}}/8\bmod 2\) can be read from the same restriction expansion. They are polynomials of degree at most three in output characters, so in the vector case the parity table apart from its constant-in-\(u\) term has bidegree at most \((2,3)\). The constant-in-\(u\) term vanishes for a permutation.

**Proof of (1).** The divided square obeys \(\gamma_2(\omega+\eta)=\gamma_2(\omega)+\gamma_2(\eta)+\omega\wedge\eta\). It is natural over \(\mathbb F_2\): check the generators of changes of basis, coordinate permutations and \(e_i\mapsto e_i+e_j\). Each transformed elementary exterior monomial splits into at most two monomials sharing factors, so it has zero divided square; the displayed polarization then proves the claim. The same argument works for two-forms.

For any three-form in dimension eight,
\[
\iota_{G(\omega)}\omega=0.
\tag{3}
\]
In the coefficient belonging to a coordinate \(s\), a monomial is a triple of three-subsets covering the eight positions, with \(s\) repeated exactly once. Either of the two triples containing \(s\) can be the one contracted with \(G\); the other two are disjoint. Each contribution therefore occurs twice. In a basis adapted to the rank-two plane write the variables as \(v,w,y\) with six \(y\)'s. By (3),
\[
f=c(y)+v q_1(y)+w q_2(y)+\delta vw,\qquad
\omega=C+v\wedge A+w\wedge B .
\]
Here \(A,B\) are the quadratic parts of the \(q_i\), \(C\) is the cubic part of \(c\), and \(\delta\) is constant. Comparing the four types of coefficients of \(\gamma_2(\omega)\) with \(G=v^\vee\wedge w^\vee\) gives
\[
\gamma_2(C)=\mathrm{vol}_y,\qquad
C\wedge A=C\wedge B=A\wedge B=0 .
\tag{4}
\]

We use the following elementary product fact in dimension six. If \(A\wedge B=0\), the product of two quadratic Boolean polynomials with homogeneous parts \(A,B\) has no quartic term, and its cubic part belongs to \(A\wedge Y^*+B\wedge Y^*\), where \(Y\) is the six-dimensional space. To see this, lower terms in the product already have that form. If one form has rank six, normalize it to \(12+34+56\), where \(ij\) denotes \(e_i^*\wedge e_j^*\). Its wedge kernel on two-forms is its own span: a cross-pair term multiplies by the unused pair uniquely, and coefficients on the three pairs must agree. If a form has rank four, normalize it to \(12+34\) on a four-space \(U^*\). Its wedge kernel consists of two-forms on \(U^*\) perpendicular to \(A\) under the volume pairing: the two cross columns vanish since \(A\wedge:\Lambda^1 U^*\to\Lambda^3 U^*\) is an isomorphism, and the term on the two complementary coordinates also vanishes. Any cubic in the four-space is \(A\wedge\ell\). If the largest rank is two and the forms are independent, their two supports meet in a line and can be written \(12,13\); the cubic in the product is then \(123\). The zero and equal cases are immediate from Boolean squaring. This proves the fact. Moreover \(A\wedge Y^*+B\wedge Y^*\) has identically zero divided square: each \(A\wedge\ell\) has a common factor, and the cross products vanish by \(A\wedge B=0\).

If \(\delta=1\), summing first over \(v,w\) at frequency zero in those two slots gives \(W_f(0,0,u)=2W_{c+q_1q_2}(u)\). The six-variable polynomial on the right has degree at most three. By the product fact and (4), the divided square of its cubic part is still \(\mathrm{vol}_y\). The numerical expansion in six variables then gives \(W_{c+q_1q_2}(u)=4\bmod8\), a contradiction to \(16\mid W_f(0,0,u)\). Thus \(\delta=0\), as required.

## 2. The first two scalar costs

**Theorem 2.** Every balanced degree-at-most-three \(f:V\to\mathbb F_2\) has \(M=192\) or \(M\ge288\). If \(M=192\), then \(P_f\) is the indicator of the complement of \(K=L^\perp\), and on its support all \(|W_f|=16\). In \(K\), the exceptional set \(B=\{|W_f|=32\}\) has size 16 and every affine hyperplane in \(K\) meets \(B\) in a multiple of four. According as \(\dim\operatorname{aff}B=4,5,6\), the counts of nonzero derivatives with absolute autocorrelation \(64,32\), respectively, are \((12,0),(4,32),(0,48)\).

Among such minimum-cost \(f\), the three contraction ranks \(\operatorname{rank}(\iota_a\omega)\), \(a\in L\setminus0\), have only these possible patterns:
\[
(0,0,0),\qquad(0,2,2),\qquad(2,2,2),\qquad(0,4,4).
\tag{5}
\]
In particular the pair \(A,B\) from (4) either is dependent with ranks at most four, or consists of two independent rank-two forms.

At \(M=288\), either \(P_f\) has rank four, weight 160, and the nonzero Walsh magnitudes are 16 and 32; or \(P_f=1_{K^c}\) as above and the magnitude counts for \(0,16,32,48\) are \(52,190,12,2\). In the latter case the two 48 frequencies are in one nonzero coset of \(K\), and their difference \(d\in K\setminus0\) is the linear part of one nonconstant affine directional derivative in \(L\). The other two contractions in \(L\) have rank six. The 12 frequencies of magnitude 32 are the full lift of a six-point \((16,6,2)\) difference set under \(H\to H/\langle d\rangle\), where \(H\) is an affine hyperplane of \(K\). In particular \(C_f(a)=0\) when \(d(a)=1\).

**First gap and exceptional sets.** Write \(w=W_f/16\), and let \(t=\operatorname{wt}(P_f)\). Fourier inversion of autocorrelation and Parseval give \(C_f(a)=\sum_u w(u)^2(-1)^{u(a)}\), \(\sum w^2=256\), and \(M=\sum w^4-256\). For an even \(w\) use \(w^4\ge4w^2\); for an odd \(w\) use \(w^4\ge4w^2-3\). Thus \(M\ge768-3t\). A quadratic on eight bits that vanishes at zero has weight at most 192, and the only weight above 160 is 192, at rank two. Indeed a nonzero quadratic rank \(r\) gives a balanced function or weights \(128\pm 2^{7-r/2}\) by splitting off the radical and summing independent two-variable pairs. The rank-zero cases have weights zero or 128. At weight 192 the zero set is an affine codimension-two plane by the two-bit description, and is linear since it contains zero. It is precisely \(K\).

The excess in the inequality is at least 48 for an odd magnitude above one (with equality exactly at three), and at least 192 for an even magnitude above two. Thus \(M<288\) can only be 192 or 240 with \(t=192\); in the second case one odd frequency \(z\notin K\) has magnitude 3, adding \(8\,1_{\{z\}}\) to \(w^2\) relative to \(1_{K^c}+4\,1_B\), where \(B\subset K\). All autocorrelations are multiples of 32: at a nonzero \(a\) the derivative is a quadratic on a seven-dimensional quotient, whose signed sum is zero or has magnitude \(2^{7-r/2}\) for even rank \(r\le6\), and lifting doubles that. Compare \(C_f(a+\ell)\) and \(C_f(a)\) for \(\ell\in L\) with \(z(\ell)=1\). The contribution of \(1_{K^c}\) is zero modulo 32, that of \(B\) is unchanged, and the remaining difference is \(\pm16\), impossible. At \(M=192\), equality gives exactly the stated spectra. The same congruence gives \(\widehat{1_B}\in8\mathbb Z\) on \(K^*\), hence the hyperplane condition. If \(b=2^{6-\dim\operatorname{aff} B}\), exactly \(b\) Fourier coefficients on \(K^*\) have magnitude 16. Parseval gives \(16-4b\) of magnitude 8; each nonzero character on \(K\) has four lifts in \(V\), and on \(L\setminus0\) the two terms in \(C_f\) cancel. This proves the derivative counts.

When \(t=160,M=288\), equality gives the first alternative at rank four. When \(t=192,M=288\), the excess of 96 is exactly two odd spikes, say \(Z=\{z,z'\}\subset K^c\). The same shift modulo 32 now forces the two restrictions on \(L\) to agree. Put \(d=z+z'\in K\setminus0\). Parseval in the original variables gives \(|B|=12\). For \(\beta\in K^*\), the autocorrelation congruence gives \(\widehat{1_B}(\beta)=0,\pm8\) if \(\beta(d)=1\), or \(\pm4,\pm12\) if \(\beta(d)=0\). Write \(b=\#\{|\widehat{1_B}|=12\}\), \(c=\#\{|\widehat{1_B}|=8\}\). Then \(2b+c=4\) from \(64\cdot12=32\cdot16+128b+64c\). If \(b=1,c=2\), the difference of the two indicators on the halves of the \(d\)-pairs of \(K\) would have Fourier transform on 32 points with exactly two nonzero coefficients of modulus 8; its inverse would take only values \(0,\pm1/2\), impossible for a nonzero integer function. Hence \(b=2,c=0\), so \(B\) is \(d\)-invariant and lies in an affine five-space \(H\subset K\). Its image of size six in \(H/\langle d\rangle\) has nontrivial Fourier magnitudes 2. Inversion of their squares gives two occurrences of each nonzero difference. All three terms in \(w^2=1_{K^c}+4\,1_B+8\,1_Z\) are \(d\)-invariant, giving the asserted autocorrelation vanishing.

**The contraction restriction.** By Theorem 1 write \(f=c(y)+v q_1(y)+w q_2(y)\) on the canonical L, with the coefficient label \(\chi(y)=(q_1(y),q_2(y))\in L^*\). For the signed mask \(H_\chi(y)=(-1)^{c(y)}1_{\chi(y)=\chi}\), the full Walsh spectrum on that coset of \(K\) is \(4\widehat H_\chi\). At \(M=192\), the three nonzero labels have \(|\widehat H_\chi|=4\) at all 64 frequencies. The zero label has \(16\) coefficients of magnitude 8 and the rest zero. Thus each mask has support size 16 by Parseval, and all three nonzero combinations of \(q_1,q_2\) are balanced. In particular no contraction in \(L\) has rank six.

At \(M=288\) in the two-spike case the corresponding support sizes are 12 at zero, 20 at the exceptional label, and 16 at the other two labels. Of the three nonzero \(L\)-directions the two evaluating to one at the exceptional label have six-variable derivative signed sum \(-8\), hence rank six, and the remaining direction has signed sum zero. The rank-six wedge-kernel fact from Theorem 1 forces \(A,B\) dependent. The remaining directional derivative is therefore affine nonconstant. Its linear part shifts the frequency variable of each \(\widehat H_\chi\) by a sign, since each support lies in one level of that derivative; it must translate the two 48 frequencies into each other. Thus it is \(d\).

It remains to show the stronger assertion (5) in the minimum case. Suppose \(A,B\) are independent and one has rank four. By the wedge-kernel calculation, both forms live on a common four-dimensional \(U^*\), with two remaining variables \(z=(z_1,z_2)\). Let \(Z\)-rank mean the rank of the linear parts of \((q_1,q_2)\) restricted to the complementary two-space. Rank zero is impossible because the rank-four direction would be an unbalanced quadratic on four variables. We rule out both other ranks.

*Z-rank two.* Choose the coordinates so that \(q_1=q(u)+z_1,\ q_2=p(u)+z_2\). For label \(\chi\), restrict \(c\) to \(z=(q(u),p(u))+\chi\), obtaining \(g_\chi(u)\). The four choices of frequency in \(z\) give the Walsh transforms of \(g_\chi+r q+s p\), up to a constant sign. For the three nonzero \(\chi\), all four functions are bent on four bits, so of degree at most two: Walsh magnitudes four make every three-dimensional hyperplane restriction have signed sum in \(\{0,\pm4\}\), hence even weight; the full weight is even as well. These parities annihilate the cubic and quartic ANF coefficients. The sum of the four \(g_\chi\) is the coefficient of \(z_1z_2\) in \(c\), of degree at most one. Thus \(g_0\) also has degree at most two, and the quadratic parts \(G_\chi\) form an affine family in \(\chi\). None of the four zero-label functions are bent, since the frequencies there are zero or magnitude eight.

Let \(S=\langle A,B\rangle\) in the six-dimensional space of alternating forms on the four variables, with quadratic Pfaffian \(Q\) and polar form \(\langle\cdot,\cdot\rangle\). The alternating form is nonsingular exactly when \(Q=1\), i.e. exactly for the bent members. Since each coset \(G_\chi+S\) has constant Pfaffian, all lie in the affine four-space
\[
\mathcal A=\{G:\langle G,s\rangle=Q(s)\ (s\in S)\}.
\]
The two increments of \(G_\chi\) have pairing one, since the pattern of \(Q(G_\chi)\) is \(0,1,1,1\). They lie in \(S^\perp\) and are independent modulo \(S\), so the four cosets partition \(\mathcal A\). But the Pfaffian is hyperbolic in dimension six, with complete sign sum 8. Character averaging over \(S\) gives
\[
\sum_{G\in\mathcal A}(-1)^{Q(G)}
=\tfrac14\sum_{s\in S}(-1)^{Q(s)}
      \sum_G(-1)^{Q(G)+\langle G,s\rangle}=8 .
\]
Consequently exactly four of the 16 elements have \(Q=1\), not 12.

*Z-rank one.* Choose label coordinates so the kernel of the complementary linear parts gives \(q_2=p(u)\), and \(q_1=q(u)+z_1\) has rank-four quadratic part \(A\). Since \(p\) is balanced on four variables and nonzero in the two-form pencil, its quadratic rank is two. Choose affine coordinates so \(p=x_1x_2+x_3\). Then \(A\wedge B=0\) says \(A(e_3,e_4)=0\). Write
\[
c(u,z)=c_0(u)+z_1 r_1(u)+z_2 r_2(u)+z_1z_2 h(u),\qquad \deg h\le1,\quad\deg r_i\le2.
\]
For a label \((\chi_1,\chi_2)\) the support in \(u\) is first restricted to \(p(u)=\chi_2\), and \(z_1=q(u)+\chi_1\). Summing in \(z_2\) divides it into two masks, indexed by the value of \(r_2(u)+(q(u)+\chi_1)h(u)\). After factoring out 2, for each nonzero label each signed mask has all four-variable Walsh magnitudes 2. By Parseval its support has size four. It is an affine plane: its signed autocorrelations at nonzero shifts vanish, so every unordered pair difference must occur at least twice, forcing total sum zero of the four points. On a plane, flat magnitudes 2 are equivalent to odd parity of the four signs; otherwise the values are 0 or magnitude 4. Adding the \(z_1\) frequency multiplies the mask signs by \((-1)^{q(u)+\chi_1}\), so the support plane must have \(A\)-isotropic direction.

Each affine plane in \(p(u)=\chi_2\) projects to a line in \((x_1,x_2)\): the projection cannot be constant (then only \(x_4\) is free), and rank two contradicts the quadratic term. Its kernel is \(\langle e_4\rangle\). A partition of this level into two planes therefore projects to parallel, complementary lines, with a nonzero direction \(b\) satisfying \(A(e_4,b)=0\), since \(A(e_4,e_3)=0\). There is exactly one such direction in the two-coordinate plane: otherwise \(e_4\) would be in the radical of \(A\). Thus there is exactly one admissible split on each level, up to swapping the two parts; and the corresponding directions on the two levels are identical (translation by \(e_3\)).

On \(p=1\), both values of \(\chi_1\) give nonzero labels, so their splitting functions differ by a constant. The difference is the affine function \(h\); since \(p=1\) affinely spans the four-space, \(h\) is constant globally. It follows that the missing label \((0,0)\) uses the same split as \((1,0)\), up to a swap. Its signed masks now have magnitudes 0 or 4 on the two support planes, so both have even sign parity. For \(\chi_1=1\) both have odd parity. Changing \(\chi_1\) multiplies the signs on each corresponding plane by \((-1)^{r_1(u)}\) when the \(z_1\) frequency is zero (the constant \(h\) only swaps the \(z_2\) choice). On \(p=1\) this change preserves odd parity in both masks; on \(p=0\) it changes both parities. The parity of a quadratic \(r_1\) on a plane depends only on the plane direction. The corresponding directions are identical, a contradiction.

Thus the independent rank-four case is impossible. For two independent rank-two forms of wedge product zero both share a factor, so their sum has rank two; the dependent cases give precisely the remaining patterns in (5).

## 3. Fixed-top obstruction and exact counting

Consider a degree-at-most-three map from \(V\) to \(W=\mathbb F_2^8\), with top forms \(T:W^*\to\Lambda^3V^*\). It is APN if every nontrivial first difference has fibres of size at most two, equivalently if its second difference in two independent directions never vanishes. For each plane \(L=\langle a,b\rangle\), set
\[
I_L=\{(T^\vee)(a,b,x):x\in V\}\subset W,\qquad
S_L=\{\lambda\in W^*:G(T\lambda)=a\wedge b\}.
\]
Here \(\lambda((T^\vee)(a,b,x))=(T\lambda)(a,b,x)\). The operator \(D_aD_b F\) is affine with linear image \(I_L\) and constant \(q_L=D_aD_bF(0)\). If \(F\) is a permutation, each component is balanced, and (1) gives \(\lambda(q_L)=0\) for every \(\lambda\in S_L\). Equation (3) also gives \(S_L\subset I_L^\perp\). Therefore an APN permutation must satisfy the purely highest-degree obstruction
\[
\dim\operatorname{span} S_L \ \le\ 7-\dim I_L
\qquad \text{for every }L.
\tag{6}
\]
When this fails, every balanced completion has \(q_L\in I_L\), so some second difference vanishes. Conversely (6) only says there is room for a vector separating that plane from \(I_L\) while obeying these scalar zeros; it does not guarantee any completion. As an elementary example of failure, take all cubic forms supported on a fixed six-space \(Y\) of variables and let four output coordinates have cubic parts \(123,124,456,356\), with four others zero. The quadratic \(\gamma_2(T\lambda)\) on labels is the sum of two hyperbolic products. Its level one spans the label space: otherwise it would be contained in a hyperplane and the quadratic polynomial would factor by that hyperplane's linear functional, forcing polar rank at most two. Thus (6) fails on the complementary plane. This top can have balanced completions: use the triangular polynomial permutation adding \(123,124\) to coordinate 5,6 respectively and \(456,356\) to coordinates 7,8; the three-index monomials are on the six input coordinates of \(Y\). More generally (6) applies without assuming any component has smaller degree.

**An exact uniform reference law.** For uniform \(\omega\in\Lambda^3V^*\), the probability of rank two is \(374467755/2^{40}\). The probability of rank two **and** the necessary minimum-cost rank condition (5) is
\[
p=\frac{3655327335}{2^{45}} .
\tag{7}
\]
Neither number counts scalar functions. They count cubic homogeneous parts only, with no assertion that satisfying the condition gives a balanced minimum-cost lift.

Here is a count needing no dimension-eight orbit list. Fix a plane \(L\). For \(G=a\wedge b\), (3) and (4) say that all choices are exactly \(A,B,C\) as in (4); conversely such choices give this \(G\). Given \(A,B\) with \(A\wedge B=0\) on the six-space, let \(r=\dim(A\wedge Y^*+B\wedge Y^*)\). This is a totally singular subspace of the hyperbolic quadratic space of dimension 20 with quadratic form \(C\mapsto\gamma_2(C)\) (coefficients pair complementary triples). Thus the count of \(C\)'s orthogonal to it with \(\gamma_2(C)=1\) is \(2^{19-r}-2^9\): quotient the orthogonal complement by the totally singular subspace to obtain a hyperbolic space of dimension \(20-2r\) and count its ones. Equivalently their sign sum on the orthogonal complement is \(2^{10}\), by averaging the ambient quadratic sign sum against the characters indexed by the totally singular subspace. The numbers of ordered pairs \((A,B)\) by \(r\) are
\[
\begin{array}{c|rrrrr}
r&0&4&6&7&8\\\hline
\text{all}&1&1953&96348&58590&820260\\
\text{allowed by (5)}&1&1953&54684&58590&0 .
\end{array}
\tag{8}
\]
Indeed, the numbers of alternating two-forms of ranks 2,4,6 in six dimensions are \(651,18228,13888\): pick the support and a nondegenerate alternating form on it (there are 28 on a four-space), or subtract lower ranks from \(2^{15}\). For a nonzero dependent pair there are three orderings, with \(r=4\) at rank two and \(r=6\) at higher ranks. For two independent rank-two forms the supports share a line; each fixed support has \(3(31-1)=90\) choices for the other, and in coordinates \(12,13\) their wedge-space intersection has dimension one, giving \(r=7\). No independent pair can have rank six. For a fixed rank-four form, the other independent form belongs to its five-dimensional wedge kernel on the four-space. Of the 30 independent choices, 15 have rank two (the Lagrangian two-spaces for the four-dimensional symplectic pairing), and 15 have rank four. Reverse the rank-\((4,2)\) choices, giving \(18228\cdot45\) pairs. Their \(r=8\) because the rank-four form alone spans all third forms on the four-space after wedging with a linear form there, while the two independent forms wedged with either complementary coordinate add four independent dimensions. This proves (8). Multiplying by \(2^{19-r}-2^9\) and summing gives \(2273378304\) or \(693479424\) possibilities, respectively, for the fixed \(L\). There are \(10795\) distinct planes, in any of which \(G\) is a unique nonzero bivector, so dividing by \(2^{56}\) gives the two probabilities.

**Probability obstruction.** For a uniform linear top \(T:W^*\to\Lambda^3V^*\), the proportion that can have any cubic APN-permutation completion is less than \(2^{-79}\). In fact at least 85 labels must have \(M=192\). To verify this without relying on the scalar classification, for each nonzero \(a\) an APN difference has 128 outputs each of multiplicity 2. Parseval on \(W\) gives \(\sum_{\lambda\ne0} C_{\lambda F}(a)^2=256^2\). Thus \(\sum_{\lambda\ne0}M(\lambda F)=255\cdot256\). The first gap then gives at least \((288-256)255/(288-192)=85\) at cost 192, as in the previously known bound. Every such label passes (5) on its rank-two plane. On any seven independent labels, the top forms are independent uniform forms. The expected number of ordered independent seven-tuples passing this filter is \(\prod_{j=0}^6(256-2^j)p^7\). On a set of at least 85 passing labels there are at least \(\prod_{j=0}^6(86-2^j)\) such tuples, since at a partial span of dimension \(j\) at most \(2^j-1\) selected nonzero labels are forbidden. Hence the claimed proportion is bounded by
\[
p^7\prod_{j=0}^6\frac{256-2^j}{86-2^j}<2^{-79}.
\]
This does not imply zero proportion. It also does not compare to a uniform law conditioned on balance, permutation or APN.

## 4. Checks and prior scope

The companion verifier computes the counts in (8) independently by wedge enumeration on canonical ranks, checks the conditional 20-dimensional divided-square counts by full finite enumeration, and checks the formulas for the Walsh parity and autocorrelation on synthetic cubics. It includes a generated scalar example in the conditional two-spike alternative: with variables \(x_1,x_2,x_3,x_4,z,t,v,w\), put \(q=x_1x_2+x_3x_4\), \(P=(1+x_1)(1+x_3)\), \(h=x_2x_4+x_1x_2\), \(g=x_1x_2+x_1x_4+x_2x_3\). The polynomial \(h+zP+t(h+g)+v(q+tz)+wt+v+z\) is balanced and has counts \(52,190,12,2\), with spike difference the \(t\)-frequency. These checks are not the general proofs.

* [Musukwa, Sala, Villa, Zaninelli (2024), §§3–5, especially Theorems 46 and 56, Tables 4 and 5](https://link.springer.com/content/pdf/10.1007/s00009-024-02660-x.pdf) provide the cost definition, APN total, and the dimension-eight gap and low-cost count via scalar classification. These numerical facts are not claimed new. The added mechanism here is the parity form, forced plane affineness, analytic contraction restriction, fixed-top exclusion and exact independent-tuple probability bound. The scalar proof above does not use their class representatives.
* [Carlet, Boolean Functions, §2.2.4 and §4](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf) and [Göloğlu–Yücel (2006), numerical normal form and divisibility](https://yunes.informatique.univ-paris-diderot.fr/raw/bfca/books/BFCA06.pdf) supply the general setting for numerical expansions, Walsh divisibility and bent-degree bounds. Formulas (1) and (6) require the additional exterior-geometry step.
* [Noui–Revoy (1994), alternating three-forms](https://www.numdam.org/item/AMBP_1994__1_2_43_0.pdf) and [Hora–Pudlák (2015), eight-dimensional orbit classification](https://doi.org/10.1080/00927872.2014.927475) are precedents for the ambient trilinear geometry. The count above uses wedge kernels and a quadratic quotient instead of those orbits. [Bellini's permutation-equivalence criterion](https://arxiv.org/html/2611.10269v1) addresses the availability of Walsh-zero projections for CCZ equivalence; the statements here concern degree-three coordinates before choosing any such equivalence and do not replace that criterion.

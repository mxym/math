# Same-size jet duality and commuting families in dimension seven

Let \(R\twoheadrightarrow k\) be a surjection from a commutative ring onto a field, with kernel \(I\) and \(I^2=0\). The ideal \(I\) is a \(k\)-vector space, with scalar multiplication via arbitrary lifts. We consider existence of lifts, not fixed Jordan type for all three matrices.

**Theorem A (pointwise jet–triple duality).** Fix commuting \(A,B\in M_n(k)\), and put \(E=M_n(k)\), \(L(U,V)=[U,B]+[A,V]\), \(S=\ker L\subset E^2\), and \(\mathcal C=\{C:[A,C]=[B,C]=0\}\). There is an \(I\)-valued bilinear function \(\delta_C(T)\), defined after choosing commuting base lifts of \(A,B\), and there is an intrinsic symmetric bilinear form \(K_C\) on \(S\), such that:
* For \(T=(U,V)\in S\), the commuting pair \(A+tU,B+tV\) over \(k[t]/t^2\) lifts to a commuting pair over \(R[t]/t^2\) if and only if \(\delta_C(T)=0\) for every \(C\in\mathcal C\) with \(T\in\operatorname{rad}K_C\).
* For \(C\in\mathcal C\), the commuting triple \(A,B,C\) lifts over \(R\) if and only if \(\delta_C\) vanishes on \(\operatorname{rad}K_C\).

Thus, at each fixed \((A,B)\), all first jets lift if and only if all third commuting matrices lift, in the same matrix dimension. Either failure yields a witness for the other on interchanging the two quantifiers. For finite \(k\) of size \(q\) and \(\dim_k I=l<\infty\), a nonempty jet fibre has size \(q^{l(2\dim S-\operatorname{rank}K_T)}\), where \(K_T:S\to\mathcal C^*\) is defined below; a nonempty triple fibre has size \(q^{l(\dim\mathcal C+\dim\operatorname{rad}K_C)}\).

**Theorem B (small dimensions).** For every commutative residue surjection \(R\twoheadrightarrow k\) onto any field, with no nilpotence assumption, every finite pairwise commuting family in \(M_n(k)\) lifts when \(n\le7\). Consequently all commuting pairs of size at most seven over \(k[t]/t^2\) lift over \(R[t]/t^2\) in the square-zero setting of Theorem A. This includes \(k=\mathbb F_2,R=\mathbb Z/4\mathbb Z\). We make no claim about dimension eight.

We give a self-contained proof of the dimension-seven increment, using the fixed dimension-six theorem for smaller direct summands. The conclusion here extends the same two unrestricted quantifiers (family size and residue surjection) by one dimension.

## 1. The trace-side obstruction

Write \([P,Q]=PQ-QP\). Choose commuting lifts \(\widehat A,\widehat B\), which exist for any such residue surjection by the two-matrix lift theorem (De Clercq, Theorem 3.2 and Corollary 3.3, citing Jambor–Plesken and Prasad–Singla–Spallone). Reduction of the trace adjoint of \(L\) is
\[
L^*(C)=([B,C],[C,A]).
\]
The trace form on \(M_n(k)\) is perfect in all characteristics, since the elementary matrices pair with their transposes. In particular \((E/\operatorname{im}L)^*=\mathcal C\).

For arbitrary lifts \(\widehat U,\widehat V\) of \(T=(U,V)\in S\), the matrix
\[
[\widehat U,\widehat B]+[\widehat A,\widehat V]\in E\otimes_k I
\]
has a well-defined class in \((E/\operatorname{im}L)\otimes_k I\). Evaluating at \(C\) gives \(\delta_C(T)\); any lift of \(C\) can be used for that trace. Corrections to \(\widehat U,\widehat V\) contribute \(\operatorname{im}L\otimes I\), so the function is well-defined. Additivity and \(k\)-homogeneity follow by taking sums of lifts and multiplying lifts by a lift of a scalar. Set, for \(T=(U,V),T'=(X,Y)\in S\),
\[
 K_C(T,T')=\operatorname{tr}\big(C([U,Y]+[X,V])\big),\qquad
 K_T(T')(C)=K_C(T,T').
\]
This is symmetric in \(T,T'\), even in characteristic two. Changing the commuting base lifts of \(A,B\) adds some \(T'\in S\otimes I\), and changes \(\delta_C(T)\) by \(K_C(T,T')\) using multiplication through \(I\). Therefore \(\delta_C\) restricted to \(\operatorname{rad}K_C\) is independent of the commuting base lifts.

For the first jet, the degree-zero corrections must be \(T'\in S\otimes I\). The remaining degree-one commutator can be killed by varying \(\widehat U,\widehat V\) exactly when its class in \((E/\operatorname{im}L)\otimes I\) vanishes. Thus the condition is \(\delta(T)\in\operatorname{im}K_T\otimes I\), equivalent to annihilation of the annihilator of \(K_T\), exactly the set of \(C\) in the statement.

For the triple, before allowing corrections to \(C\), represent its two defect matrices using \(([\widehat B,\widehat C],[\widehat C,\widehat A])\in E^2\otimes I\). Their trace pairing with \(S\) equals \(\delta_C\) by cyclicity. Corrections to \(\widehat C\) contribute exactly \(\operatorname{im}L^*\otimes I\), so after them the remaining class is in \(S^*\otimes I\). Changing the degree-zero \(A,B\) lifts contributes \(K_C(T',\cdot)\). Its image is the annihilator of \(\operatorname{rad}K_C\), proving the second equivalence. Tensoring finite-dimensional linear maps by \(I\) preserves exactness, even if \(I\) is infinite-dimensional. For the counts, each allowed degree-zero correction is a coset of \(\ker K_T\otimes I\), or of \(\operatorname{rad}K_C\otimes I\), respectively. For each one the remaining corrections are cosets of \(S\otimes I\), or \(\mathcal C\otimes I\), respectively. This proves every part of Theorem A without assuming the assertion in dimension seven or adjoining a Jordan clock.

## 2. Reductions for the dimension bound

We can first localize a general residue surjection at the maximal ideal mapping to zero in \(k\). If a commuting lift exists there, take a common denominator \(d\) of all its entries, multiply it through, and choose a further common scalar \(s\) outside the maximal ideal that annihilates every entry of every numerator commutator. Multiplying those numerators by \(s\) gives commuting matrices over \(R\); a scalar lifting \((\overline{sd})^{-1}\) restores the original reduction. Thus it suffices to work over local \(R\). Conjugations over \(k\) lift because determinants that reduce nonzero are units. Invertible linear changes among the commuting generators, and subtracting a polynomial in one generator from another, are also reversible after lifting. A linear change need only lift its entries: its determinant remains a unit. A block direct sum can be lifted component by component. The finite algebra generated by the commuting matrices is a product of local Artin algebras; its idempotents split \(k^n\). The dimension of a module over one local factor is a multiple of the residue field degree, by any composition series. In dimension seven, a nonsplit field residue therefore forces residue degree seven and a simple module, so the generated algebra, acting faithfully, is a field of degree seven. Any element outside \(k\) generates this field; its single cyclic companion lift permits lifting the original polynomials in it. Smaller dimensions are covered by the fixed earlier dimension-six result. In the remaining local case, subtract the residue scalars and assume that the family is jointly nilpotent.

We will also use the following elementary two-chain fact (the field determinantal mechanism is due to Neubauer and Sethuraman). For a nilpotent anchor with at most two Jordan blocks, all commuting family members lift while keeping the anchor in canonical form. For one block, every commuting matrix is a polynomial in the anchor. For two blocks of sizes \(s\ge r\), write \(S_j=R[x]/x^j\); the centralizer in the canonical module \(S_s\oplus S_r\) consists of
\[
  \begin{pmatrix}a_i&x^{s-r}b_i\\c_i&d_i\end{pmatrix}
\]
where \(a_i\in S_s\) and \(b_i,c_i,d_i\in S_r\); maps into the short block reduce their inputs modulo \(x^r\). Computing commutators shows that all \(2\times2\) minors of the rows \((b_i,c_i,a_i\bmod x^r-d_i)\) must vanish. The two long/short diagonal equations give the same \(b,c\) minor, the long one using the injection \(S_r\to S_s\) by \(x^{s-r}\); the two off-diagonal equations give the other minors. Over \(k[x]/x^r\), diagonalize the rectangular row matrix via invertible row/column operations: select a nonzero entry of minimal \(x\)-valuation, make it \(x^\alpha\) by a unit, clear its row and column, and repeat. Diagonal entries are powers \(x^{\alpha_i}\) or zero. All nonzero pairs must have exponent sum at least \(r\). Lift the same powers to \(S_r\), and lift the invertible operations (units remain units in \(S_r\)); the minors vanish exactly by Cauchy–Binet. Lift \(a_i,d_i\) realizing the specified third column by choosing one freely and choosing the required reduction of the other. This proves the two-chain fact, including different block sizes.

## 3. Loewy length at most three

Let \(J\) be the ideal generated by the nilpotent operators, and use a vector-space splitting of \(J^iV\). If \(J^2V=0\), use the same two-step strict block form, in which products of any two vanish. If \(J^3V=0\ne J^2V\), write \(P=V/JV,Q=JV/J^2V,H=J^2V\). Let \(U_i:P\to Q\), \(W_i:Q\to H\) be the adjacent maps; those directly from \(P\) into \(H\) are unconstrained. Only \(W_i U_j=W_j U_i\) must be lifted. The images of the \(U_i\) generate \(Q\) and the images of the \(W_i\) generate \(H\).

A dimension-one first grade is easy: change generators and basis to make the nonzero \(U_i\) distinct standard vectors. For those indices, the columns \(W_iU_j\) are symmetric; for a zero \(U_i\) the corresponding columns of \(W_i\) on the nonzero \(U_j\) vanish. Copy those identities exactly. Transposition and reversing the grade order gives the bottom-dimension-one case. If the middle dimension is one, the relation is between outer products. Either one whole family is zero, or pick \(i\) with both \(U_i,W_i\) nonzero. Every pair \((U_j,W_j)\) is then proportional to \((U_i,W_i)\) with a common scalar, by equality of outer products; such proportions lift exactly.

For middle dimension two, if both families each admit a rank-two combination, take any rank-two \(U_A\) combination and any rank-two \(W_B\) combination. By \(W_B U_A=W_A U_B\), the common product has rank two, so already \(W_A\) and \(U_B\) have rank two. Take the first combination as \(U_1,W_1\). Then \(W_1U_i=W_iU_1\) tells us both that \(U_i\) vanishes on \(\ker U_1\) and that \(W_i\) has image in \(\operatorname{im}W_1\). Keep the unused source directions zero for the adjacent maps; \(H=\operatorname{im}W_1\). Using \(U_1=W_1=I\) on the effective two-dimensional spaces, the remaining effective \(2\times2\) matrices commute, and the two-chain fact (a scalar anchor) lifts the entire family. If some family's span has rank at most one, such a linear span has a common image line or a common kernel hyperplane: compare with one fixed nonzero outer product; if images and covectors both vary, two of the maps have rank-two sum. For \(U\) a fixed image line contradicts generation of \(Q\), and a common kernel reduces the top to one dimension. For \(W\) a fixed image line reduces the bottom to one dimension. If \(W_i=w_i f\) has a common kernel and two independent \(w_i,w_j\), the relation implies \(fU_i=fU_j=0\) and then \(fU_l=0\) for every \(l\), contradicting middle generation. If no independent \(w_i,w_j\) exist, the image line reduction applies.

The only remaining shape in dimension at most seven is \((\dim P,\dim Q,\dim H)=(2,3,2)\). The rank-one span alternatives again either contradict generation or reduce to a dimension-one endpoint, so we may assume that both families each admit a rank-two combination. We show how to obtain a common rank-two combination, or directly lift in the small-field exceptional case. This step uses no field extension.

Suppose the two ranks occur at separate combinations \(A,B\), with \(U_A,W_B\) of rank two and \(W_A,U_B\) each of rank at most one. The product \(W_B U_A\) has rank at least one (the kernel of \(W_B\) is a line); by the equal cross-product, \(W_A=\alpha w,U_B=u\beta\) both have rank one and \(w(u)\ne0\). Here \(u\in Q,\alpha\in H,w\in Q^*,\beta\in P^*\). Choose a basis of \(P\) beginning with a vector of \(\ker\beta\), ending with one of \(\beta\)-value 1. Its images under \(U_A\) are \(l,v\). Then \(kl=\ker W_B\) and \(W_B v=w(u)\alpha\).

On the pencil \(A+tB\) with \(t\ne0\), \(U_{A+tB}\) has columns \(l,v+t u\). It drops rank at most once: this needs \(u=a v+b l\) with \(a\ne0\), and the bad root is \(t=-1/a\). If \(w(l)\ne0\), \(W_{A+tB}\) has \(\alpha\) in its image and is surjective onto the quotient by \(\alpha\), so never drops rank for \(t\ne0\). If \(w(l)=0\), write \(w=\bar w W_B\). Then \(W_{A+tB}=(tI+\alpha\bar w)W_B\), so its only possible bad nonzero root is \(-\bar w(\alpha)\). If both drops occur, \(w(u)=a w(v)=a\,\bar w(\alpha)w(u)\), proving that the two bad roots coincide. There is therefore a common rank-two combination whenever \(k\) contains two distinct nonzero elements.

In the remaining case \(k=\mathbb F_2\), a common rank-two combination may also exist. If not, \(t=1\) is bad for at least one map. Transposing all maps, reversing grades and swapping \(A,B\) if necessary, arrange that \(U_{A+B}\) drops rank. Then \(u=v+b l\); change the second vector of \(P\) by adding \(b\) times the first, so that \(v=u\). We have \(w(v)=1\). Choose the third basis vector of \(Q\) outside \(\langle l,v\rangle\) with \(w\)-value zero, by subtracting a multiple of \(v\), and complete \(\alpha\) to a basis of \(H\) using its image by \(W_B\). The anchors are now
\[
 U_A=(e_1,e_2),\quad W_A=\begin{pmatrix}a&1&0\\0&0&0\end{pmatrix},\quad
 U_B=(0,e_2),\quad W_B=\begin{pmatrix}0&1&0\\0&0&1\end{pmatrix}
\]
in the three graded bases, where \(a=w(l)\) is 0 or 1. Solving \(W_A U_i=W_i U_A\) and \(W_B U_i=W_i U_B\) gives
\[
 U_i=\begin{pmatrix}p_i&r_i\\0&s_i\\0&0\end{pmatrix},\qquad
 W_i=\begin{pmatrix}ap_i&s_i&x_i\\0&0&h_i\end{pmatrix},\qquad ar_i=0 .
\]
For any two of these maps \(W_i U_j=W_j U_i\): the only possibly nonsymmetric term is \(a(p_i r_j-p_j r_i)\), which is zero. Keep \(a\) equal to the integer 0 or 1 in \(R\), make each \(r_i=0\) exactly when \(a=1\), and lift all other coefficients freely. This gives a simultaneous exact lift in the exceptional branch, including the anchors.

Otherwise use a common rank-two combination \(U_1,W_1\). The rank of \(W_1 U_1\) is at least one since \(\ker W_1\) is a line.

If the rank is two, there is a splitting \(Q=k^2\oplus k\) with \(U_1\) the inclusion and \(W_1\) the projection. For every remaining index, \(U_i=\binom{A_i}{a_i}\) and \(W_i=(A_i,b_i)\). The equations are
\[
[A_i,A_j]+b_i a_j-b_j a_i=0\quad(i,j\ge 2).                       \tag{1}
\]
Write \(A_i=d_i I+\left(\begin{smallmatrix}x_i&y_i\\z_i&0\end{smallmatrix}\right)\), \(a_i=(u_i,v_i)\), \(b_i=(s_i,t_i)^{\mathsf T}\). Each lowercase symbol now denotes its vector of values on the index set \(i\ge2\). For vectors \(g,h\), write \(g\wedge h\) for the array \(g_i h_j-g_j h_i\) on unordered pairs of indices; it is the exterior product with its usual signs. The free \(d_i\) drop out. Equation (1) becomes
\[
y\wedge z+s\wedge u=0,\quad x\wedge y+s\wedge v=0,\quad
z\wedge x+t\wedge u=0,\quad -y\wedge z+t\wedge v=0.                \tag{2}
\]
The following solutions work over any local ring with the indicated residue field.

* If \(y\wedge z\ne 0\), each of the pairs \(s,u\) and \(t,v\) spans the same plane as \(y,z\), since its nonzero wedge is a scalar multiple of \(y\wedge z\). The second equation also puts \(x\) in that plane. In its basis \(y=(1,0),z=(0,1)\), choose lifts of \(s,u\) with \(s\wedge u=-1\), and of \(t,v\) with \(t\wedge v=1\), using one unit pivot in each pair. The two remaining coordinates are then \(x=(t\wedge u,s\wedge v)\) in that basis. Restore the ambient coordinates by lifting the two basis vectors of the plane.
* If \(y\wedge z=0\) but \(y\ne0\), write \(z=\lambda y\). If \(x,y\) are independent, use \(x=(1,0),y=(0,1)\) in their plane. Now \(s\wedge v=-1\), so both lie in that plane; \(u=\gamma s,t=\eta v\) from the first and last equations. The third equation gives \(\lambda=\gamma\eta\). Lift the scalars and the unit determinant by pivots, retaining precisely these identities. If \(x,y\) are dependent, take \(x,z\) proportional to \(y\). All four mixed wedges between \(s,t\) and \(u,v\) are then zero. If one pair \(s,t\) or \(u,v\) is entirely zero, keep it zero; otherwise all four vectors are proportional to one nonzero vector, which also lifts exactly.
* If \(y=0\), \(z\ne0\), transpose the pair of adjacent maps and reverse the endpoints. In (1) this sends \(A_i\mapsto A_i^{\mathsf T}\) and exchanges \(a_i,b_i^{\mathsf T}\); the equation is the negative transpose, so this is the preceding case. If \(y=z=0\), \(x\) is free and again only the four mixed wedges remain.

In the first two subcases the plane is a plane of coefficient vectors across the generator indices, not a subspace of a matrix grade. These arguments lift the parameters at their original indices; they require no division by the characteristic, deformation smoothness or Hensel lifting.

If \(W_1U_1\) has rank one, choose \(U_1(e_1)=e_1,U_1(e_2)=e_2\) and \(W_1(e_1)=e_1,W_1(e_2)=0,W_1(e_3)=e_2\) in grade bases. For \(i\ge2\) use
\[
 U_i=\begin{pmatrix}a_i&b_i\\c_i&d_i\\e_i&f_i\end{pmatrix},
 \qquad W_i=\begin{pmatrix}a_i&b_i&g_i\\e_i&f_i&h_i\end{pmatrix}.
\]
With \(x=a-d,y=d-h\) the equations on the coefficient vectors are
\[
 b\wedge c+g\wedge e=0,\quad x\wedge b+g\wedge f=0,\quad
 e\wedge(x+y)+f\wedge c=0,\quad e\wedge b+f\wedge y=0.              \tag{3}
\]
If \(e,f\) are independent, let \(P_0=\langle e,f\rangle\). In the component \(P_0\otimes(k^{m-1}/P_0)\) of the exterior square, the last equation forces \(b,y\in P_0\). The third gives \(x,c\in P_0\), and the first then gives \(g\in P_0\). In the two coordinates of this plane, lift freely \(b,e,f,x\), solve for one coordinate each of \(y,c\) by the last two equations, then both coordinates of \(g\) by the first two. The pivots are units.
If \(f\ne0\) and \(e,f\) are dependent, use a basis of the index-coordinate space with \(f=(1,0,\ldots,0)\), \(e=\lambda f\). Write the first coordinate without prime and the passive coordinates as primed vectors. The last, second and third equations give
\[
 y'=-\lambda b',\qquad x'\wedge b'=0,\qquad
 g'=x_1 b'-b_1 x',\qquad c'=-\lambda(x'+y').
\]
The first equation on passive pairs follows from \(x'\wedge b'=0\), and on the remaining pairs is \((\lambda^2 b_1-c_1-\lambda x_1)b'=0\). If \(b'\ne0\), lift \(x'\) as a multiple of \(b'\) and set \(c_1=\lambda^2 b_1-\lambda x_1\); if \(b'=0\), take it exactly zero and choose \(x',c_1\) freely. If \(f=0,e\ne0\), take \(b=\mu e,x+y=\nu e\); choose \(\mu=0\) exactly when zero in \(k\), otherwise take \(x\) proportional to \(e\). The last unfulfilled condition is \(e\wedge(\mu c-g)=0\), so lift that proportionality. If \(e=f=0\), only \(b\wedge c=x\wedge b=0\) remain and carry no constraint if \(b=0\); otherwise lift both proportions. Changing the index-coordinate basis here is reversible by an invertible lift of the change of basis, and in all branches one remaining degree of freedom among \(a,d,h\) is free. This completes the Loewy-three case.

## 4. A long Jordan block

Suppose some linear combination has a Jordan block of size at least four. Use it as the first generator and call its action \(x\). At most two Jordan blocks are covered in §2. With dimension at most seven, the remaining types are \((s,1^r)\) with \(2\le r\le3\), or \((4,2,1)\). Keep the canonical anchor, and subtract the long diagonal polynomial in \(x\) from every other matrix to make its long diagonal zero. Short diagonal blocks remain nilpotent since those polynomials have zero constant term. Restore the polynomials after lifting.

We use one elementary fact about a standard split symplectic form: a list of pairwise orthogonal vectors in \(k^{2r}\) lifts to a pairwise orthogonal list in \(R^{2r}\). The span of the list is isotropic and extends to the first half of a symplectic basis over \(k\). To lift that basis, choose arbitrary lifts of its vectors, normalize the first symplectic pair by its unit pairing, subtract projections to the pair from all other vectors, and repeat on the orthogonal summand. All resulting reductions are the initially chosen basis. Lift the coefficients in the first half to recover the list. This works also in characteristic two for the alternating form \(\omega((b,c),(b',c'))=bc'-b'c\).

### 4.1. One long block and singletons

For type \((s,1^r)\), write the off-diagonal blocks of the \(i\)-th remaining matrix as \(x^{s-1}b_i,c_i\), and its short diagonal action as \(D_i\) on \(k^r\). The equations for every pair are
\[
 [D_i,D_j]=0,\quad b_iD_j=b_jD_i,\quad D_i c_j=D_j c_i,\quad b_i c_j=b_j c_i.    \tag{4}
\]
The composition through the long block on the short space vanishes since \(s\ge2\). If the \(D_i\) all vanish, lift the last equations by the symplectic fact. We consider the nonzero cases.

If some \(D_i^2\ne0\), then \(r=3\) and a change of basis makes \(D_1=J_3\), mapping \(e_0\mapsto e_1\mapsto e_2\mapsto0\). Others are nilpotent polynomials in \(D_1\). Subtract multiples of the first remaining matrix and change their basis so the only other possibly nonzero short action is \(D_2=D_1^2\), omitting this active index if it is absent. Any passive index has \(b_j=(\beta_j,0,0),c_j=(0,0,\gamma_j)^{\mathsf T}\) by the equations against \(D_1\); the passive pairs and those against \(D_2\) are automatic. If \(D_2\) is present, write \(b_1=(b_{10},b_{11},b_{12})\) and \(c_1=(c_{10},c_{11},c_{12})^{\mathsf T}\). Then \(b_2=(u,b_{12},0)\), \(c_2=(0,c_{10},v)^{\mathsf T}\), and the single scalar equation between indices 1 and 2 is
\[
 (b_{11}-u)c_{10}+b_{12}(v-c_{11})=0.
\]
Against each passive index it is \(b_{12}\gamma_j=c_{10}\beta_j\). If both \(b_{12},c_{10}\) vanish set them exactly zero. Otherwise lift the same unit coefficient in each equation as a pivot. This also works without \(D_2\).

If all \(D_i^2=0\), all \(D_iD_j\) vanish: otherwise \(v,D_i v,D_j v,D_iD_j v\) would be four independent vectors for some \(v\), by applying \(D_iD_j,D_j,D_i\) successively to a relation. Thus \(M=\sum_i\operatorname{im}D_i\subseteq K=\bigcap_i\ker D_i\), with \(\dim M+\dim(k^r/K)\le3\). The nonzero span of the \(D_i\) has dimension one or two. For span one use \(D_1\) mapping \(e_0\) to \(e_1\), and take all others zero. Write \(f\) for the possible third basis vector. At passive indices \(b_j(e_1)=0\), \(c_j(e_0)=0\). The scalar equations between passive indices concern only the pairs \(b_j(f),c_j(f)\) and assert they are all proportional, or there is no such coordinate. The equations against index 1 are
\[
 b_1(e_1)c_j(e_1)-b_j(e_0)c_1(e_0)+b_1(f)c_j(f)-b_j(f)c_1(f)=0.
\]
If \(b_1(e_1)\) or \(c_1(e_0)\) is nonzero, use the unit lift of that pivot for each remaining equation, after lifting the \(f\) proportions. If both are zero, take them exactly zero, and now all pairs on the \(f\) coordinate, including that from index 1, are proportional. If there is no \(f\), omit its terms. This lifts (4).

For span two in the square-zero case, the dimension inequality forces \(r=3\). After transposition if needed, the family has a common image line \(ke_0\), and one can take \(D_1=e_0e_1^*,D_2=e_0e_2^*\) with all others zero. The left equations force every row \(b_j\) to vanish on \(e_0\). The right equations force \(c_2(e_1)=c_1(e_2)\), and \(c_j\in ke_0\) at passive indices. The two projections of \(c_1,c_2\) to \(ke_1\oplus ke_2\) are the columns of a symmetric \(2\times 2\) matrix. Each passive row must annihilate this symmetric matrix, whereas two passive rows impose no scalar equation with each other. Lift the symmetric matrix preserving its rank as a split map: in ranks zero and two take zero or any invertible symmetric lift; in rank one there is a nonzero diagonal entry (an off-diagonal-only nonzero symmetric \(2\times2\) matrix has rank two), and lifting that pivot and the off-diagonal entry \(b\), take the other diagonal to be \(b^2\) divided by the unit pivot. The passive left kernels can therefore be lifted. The scalar equation between indices 1 and 2 is
\[
 (b_1(e_1)-b_2(e_2))c_1(e_2)+b_1(e_2)c_2(e_2)-b_2(e_1)c_1(e_1)=0 .
\]
It is one zero dot product with independently adjustable coefficients. Lift with a unit pivot if the vector of indicated \(c\)'s is nonzero; otherwise set those coordinates zero exactly. This completes (4) for arbitrary family size.

### 4.2. The mixed pattern \((4,2,1)\)

The short module is \(W=k[x]/x^2\oplus k\), with basis \(e_0,e_1=xe_0,f\). All of its nilpotent endomorphisms \(D_i\) commuting with the short anchor have the form
\[
 D_i(e_0)=\alpha_i e_1+c_i f,\quad D_i(e_1)=0,\quad D_i(f)=b_i e_1.
\]
This follows by writing their commuting entries: the free constant on the size-two chain and the free scalar on the singleton are the diagonal entries of a triangular matrix, so both vanish by nilpotence. After factoring \(x^2\) from the upper-right block, its map to the size-two ring is \(\beta_i(e_0)=u_i+v_i x,\beta_i(e_1)=u_i x,\beta_i(f)=w_i x\). The lower-left block is determined by \(\gamma_i(1)=X_i e_0+Y_i e_1+Z_i f\). The product \(\gamma_j\beta_i\) through the long summand is zero because of the suppressed \(x^2\). In the coefficient-vector convention of §3, the full system is
\[
 b\wedge c=0,\quad u\wedge\alpha+w\wedge c=0,\quad u\wedge b=0,\quad
 \alpha\wedge X+b\wedge Z=0,\quad c\wedge X=0,\quad u\wedge X=0,\quad
 u\wedge Y+v\wedge X+w\wedge Z=0 .                                \tag{5}
\]
These equalities are direct evaluations of the two off-diagonal block equations on \(e_0,f\) or on 1, the commutator of the two short actions, and the constant and linear terms of the long diagonal entry after factoring \(x^2\).

If either \(b\) or \(c\) is nonzero, change generator coordinates so both are supported on the first index, by \(b\wedge c=0\). Again use primes for passive coordinates.
* If \(b_1,c_1\ne0\), then \(u'=X'=0,w'=u_1\alpha'/c_1,Z'=\alpha' X_1/b_1\). The passive scalar wedges vanish, and the remaining last equation is the list of dot products
\[
  u_1(Y'-\alpha' Z_1/c_1)+X_1(\alpha' w_1/b_1-v')=0 .
\]
Use a unit pivot for the free \(Y'\) or \(v'\) as indicated, or set \(u_1=X_1=0\).
* If \(b_1\ne0,c_1=0\), then \(u'=0\), \(u_1\alpha'=u_1 X'=0\), \(\alpha'\wedge X'=0\), and \(Z'=(\alpha' X_1-\alpha_1 X')/b_1\). For \(u_1\ne0\), the three vectors \(\alpha',X',Z'\) vanish; solve the active equations using \(u_1\) for \(Y'\), and the passive ones vanish. Otherwise set \(u=0\) exactly and reduce the last equality to \(v\wedge X+w\wedge Z=0\). If \(X'\ne0\), then \(\alpha'=\lambda X', Z'=\mu X'\) with \(\mu=(\lambda X_1-\alpha_1)/b_1\). The passive equations give \(v'+\mu w'=\nu X'\). The active ones are now
\[
 (v_1+w_1\mu-\nu X_1)X'+(\mu X_1-Z_1)w'=0 .
\]
If \(\mu X_1-Z_1\ne0\), solve for \(w'\) using the lifted unit; otherwise choose \(Z_1=\mu X_1\) exactly and solve \(v_1=\nu X_1-w_1\mu\), which the residue already satisfies. If \(X'=0\), keep it zero. For \(X_1\ne0\), the passive equality says \(w'\wedge\alpha'=0\), so lift their proportionality and solve \(v'=(w_1/b_1)\alpha'-w' Z_1/X_1\). For \(X_1=0\), keep it zero, so \(Z'=0\); only \(w' Z_1=0\) remains, handled by taking the vanishing scalar or vector exactly zero.
* The case \(c_1\ne0,b_1=0\) is the transpose of the previous case, reversing the cyclic bases to restore the anchor.

If \(b=c=0\), the three vectors \(\alpha,u,X\) lie on one line by their pairwise vanishing wedges. If \(u=X=0\), use the exact zeros and lift the proportionality \(w\wedge Z=0\). Otherwise write \(\alpha=\lambda q,u=\eta q,X=\xi q\) with \(\eta\) or \(\xi\) nonzero. The last equality reads \(q\wedge L+w\wedge Z=0\) with \(L=\eta Y-\xi v\). Lift the rows of \((q,L,w,Z)\) by the symplectic fact in four coordinates, then lift \(\lambda,\eta,\xi\) and recover \(Y,v\) via a unit pivot in the definition of \(L\). This gives all of (5) and closes the long-block case.

## 5. The case without a long Jordan block

It remains to treat \(J^3V\ne0\) if every linear combination of the generators has cube zero. In characteristic other than two and three, scalar interpolation on the cubic combination uses coefficients \(1,3,6\), which are nonzero. The field has more than three elements in these characteristics. It follows that all degree-three products vanish, a contradiction.

For the two remaining characteristics we avoid that polarization. Each \(x_i^3\) is zero. If all repeated mixed products \(x_i^2x_j\) are also zero, a nonzero degree-three product must use three distinct generators. Rename these \(x_1,x_2,x_3\), and choose \(v\) with \(x_1x_2x_3v\ne0\). The eight squarefree monomials applied to \(v\) are independent. In a relation, take a nonzero coefficient of smallest degree and multiply by the complement of its monomial within \(\{x_1,x_2,x_3\}\). Every other term of that degree or larger dies by a repeated index, and the selected coefficient times \(x_1x_2x_3v\) survives. Thus dimension is at least eight. This argument works even over \(\mathbb F_2\).

Otherwise, in characteristic two or three choose distinct generators \(x,y\) and \(v\) with \(x^2yv\ne0\). In characteristic two, the equation \((x+y)^3=0\) gives \(x^2y=xy^2\), an exact identity over the residue field, without interpolation. In characteristic three no such identity is needed. Let \(W=k[x,y]v\). The quotient map \(k[X,Y]/(X^3,Y^3)\to W\) has kernel an ideal. Any nonzero ideal of that ring contains \(X^2Y^2\): choose a componentwise-minimal nonzero monomial in a nonzero vector of the ideal and multiply by its complementary monomial. Other terms not componentwise smaller die, and there are no smaller ones in the chosen support. So \(x^2y^2v\ne0\) would make \(\dim W=9\), which is excluded. Now degree four vanishes on \(W\). The first two nonconstant graded pieces for the ideal \((x,y)\) have dimensions at least two. Independence of \(x,y\) there follows by multiplying a possible relation by \(x^2\) and \(xy\) and using \(x^2y\ne0,x^3=0\); independence of \(x^2,xy\) follows by multiplying by \(x,y\). Thus \(\dim W\ge6\). If \(W=V\), every centralizing operator is a polynomial in \(x,y\) because \(v\) is cyclic for that pair; apply the two-matrix lift theorem. Otherwise \(\dim W=6,\dim V=7\), with Hilbert function \((1,2,2,1)\) on \(W\).

Over \(W\), set \(s=x^2y\) (identify \(W\) with its cyclic acting algebra and \(v\) with \(1\)). In characteristic three replace \(y\) by \(y+\lambda x\) so that \(xy^2=0\): the cubic layer has basis \(s\), \(x^3=0\), and the coefficient \(2\) in \(x(y+\lambda x)^2\) is a unit. This replacement has cube zero. In characteristic two leave \(y\) unchanged, so \(xy^2=s\). The degree-two basis is \(x^2,xy\). Write \(y^2=a x^2+b xy+\kappa s\); multiplying by \(x\) and \(y\) gives \(b=0,a=0\) in characteristic three, and \(b=1,a=1\) in characteristic two. Thus, putting \(\eta=0\) or 1 in the respective cases, the algebra is precisely
\[
 k[x,y]/(x^3,\ y^2-\eta(x^2+xy)-\kappa x^2 y).
\]
The monic presentation in \(y\) over \(k[x]/x^3\) has rank six and maps onto the algebra. Over \(R\) use the same presentation with \(\eta\) exactly 0 or 1 and any lift of \(\kappa\). Its free monomial basis has the split augmentation ideal \((x,y)\) and the split line \(Rs\). The identities \(xs=ys=0\) hold exactly: \(xs=x^3y=0\) and multiplying the monic \(y^2\) relation by \(x^2\) kills every term. We do not require \(y^3=0\) in the lifted ring. In the residue ring the common annihilator of \(x,y\) is exactly \(ks\): the constant term is detected by \(x\) in degree one, the degree-one and degree-two pieces pair nondegenerately into \(ks\), and the degree-three line is annihilated.

If \(V\) is not cyclic for the whole family, every other generator \(z_i\) has \(z_i v\in W\); otherwise the single vector \(v\) generates \(V\). Thus each \(z_i\) acts on \(W\) by a polynomial in \(x,y\), which can be subtracted, and afterwards all \(z_i|_W=0\). For a complement vector \(w\), the quotient of dimension one is nilpotent, so all generator images are in \(W\). The equations are \(x(yw)=y(xw)\) and \(z_i w\in ks\) for each \(i\), because the annihilator of both \(x,y\) on \(W\) is exactly the line \(ks\). Every pair of modified \(z_i\) has zero product. The map \((-y,x):W^2\to W\) in the lift has the free split image given by the augmentation ideal, as \(x,y\) generate it in the monic presentation. Therefore its kernel lifts every residue kernel vector. Choose that lift for \((xw,yw)\) and lift each \(z_i w\) as a multiple of \(s\).

If \(V\) is cyclic, regard \(V\) as the acting local algebra. The quadratic piece \(J^2/J^3\) must have dimension at least two. Here is a proof of that claim in the present no-cubes case. Write \(H_i=J^i/J^{i+1}\). We know \(H_3\ne0\) by nilpotence and \(J^3\ne0\). If \(H_2\) were a line \(kh\), write multiplication as \(ab=q(a,b)h\) for \(a,b\in H_1\), and \(ha=\ell(a)\in H_3\). Neither \(q\) nor \(\ell\) is zero, since the graded algebra is generated by \(H_1\). Associativity gives
\[
 q(a,b)\ell(c)=q(b,c)\ell(a).
\]
Taking \(c\) with \(\ell(c)\ne0\), this identity first shows some \(q(b,c)\ne0\), then shows \(\ell(a)=\mu(a)\ell(c)\) for a scalar linear \(\mu\), with \(\mu(c)=1\). The same identity and symmetry give \(q(a,b)=q(c,c)\mu(a)\mu(b)\), with \(q(c,c)\ne0\). This implies \(c^3\ne0\) in \(H_3\), contrary to the hypothesis: \(c\) has a representative in the linear span of the given generators. The zero-dimensional \(H_2\) case is impossible by nilpotence.

It follows that the embedding dimension \(\dim H_1\) is at most three, since dimensions sum to seven and include \(1,\dim H_2\ge2,\dim H_3\ge1\). If it is at most two, take two generators of that vector space and thus of the algebra; all original elements are polynomials in two commuting matrices and lift by the two-matrix theorem. If it is three, then \(\dim J^2=3,\dim H_2=2,\dim H_3=1,J^4=0\). The classes of \(x,y\) in \(H_1\) are independent: any linear combination in \(J^2\) multiplies to zero against \(x^2\) and \(xy\), while \(x^2y\ne0,x^3=0\). Complete \(x,y\) to a basis of \(H_1\) with one linear combination \(z\) of the generators. Then the whole algebra is generated by \(x,y,z\), so only their lift remains to be proved. The subalgebra of \(x,y\) has dimension six or seven, since its cyclic image on \(W\) has dimension six. In dimension seven the two-matrix theorem already applies; in dimension six its action on \(W\) identifies it with the above monic algebra. In this case \(J^3=ks\), where \(s=x^2y\). Now \(J^2/J^3\) has dimension two and its multiplication pairing with the classes of \(x,y\) is nondegenerate by \(x^2y=s\). Subtract a linear combination of \(x,y\) from \(z\) to kill its multiplication on \(J^2\) (the two pairing values can be matched). Then \(zJ\subseteq J^3\), because every \(zw\) for \(w\in J\) is killed by multiplication by \(J\), and the annihilator within \(J^2\) is \(J^3\). Subtract an element of \(J^2\) from \(z\) to kill \(zx,zy\). The modified \(z\) still kills \(J^2\) and satisfies \(z^2=\kappa' s\). Lift the six-dimensional monic algebra and add one free basis vector \(z\), with \(z\) annihilating its augmentation ideal, \(1z=z\), and \(z^2=\widetilde\kappa' s\). Associativity holds: the extra nontrivial products land in the socle, which kills the augmentation ideal and \(z\). Multiplication by the lifted generators gives commuting matrices. Reversing the replacements and evaluating the remaining original polynomials gives the desired lift of the whole family. These cases finish Theorem B.

## 6. A same-size negative-jet example

Theorem A also converts any actual nonliftable triple into a nonliftable first jet. In particular De Clercq's Theorem 7.1 gives a triple of size \(190\) over \(\mathbb F_3\) for reduction \(\mathbb Z/9\to\mathbb F_3\). A direct finite replay in this dossier constructs the three matrices from his placed matrix, computes a homogeneous left-null obstruction for their commutator corrections, and interprets its three transposed tester blocks as \(U,V,W\) in the trace proof. It verifies \(T=(U,V)\in S,\ C\in\mathcal C,\ T\in\operatorname{rad}K_C\) and directly evaluates \(\delta_C(T)\ne0\) using commuting lifts of \(A,B\). Thus the two order-one jets have an obstruction of the same matrix size, not the usual doubled size of their companion block representations. The underlying nonliftable triple is not new. No characteristic-two nonlifting triple is asserted.

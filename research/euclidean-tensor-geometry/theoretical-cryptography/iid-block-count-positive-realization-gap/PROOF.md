# Positive realization order inside an exact iid block-count fibre

For a stationary binary process, write \(s(w)\) for the probability of a finite word \(w\), with \(s(\varnothing)=1\). The word Hankel matrix is \(\mathcal H=(s(uv))_{u,v}\), where both indices range over finite binary words. Its rank measures the dimension of a signed linear representation, not the number of states in a nonnegative representation.

Fix an integer \(b\ge1\) and a rational \(0<p<1\), and set \(p_0=1-p,\ p_1=p\). Call a stationary process **\(b\)-block binomial** if, for each \(r\le b\) and each partition of a consecutive word into \(r\) given positive lengths, the joint counts in those blocks are exactly independent binomials with parameter \(p\). In particular all the single-window counts coincide with the iid law.

**Theorem.** For every integer \(m\ge3\) there is a \(b\)-block binomial law with the following simultaneous properties.

1. Its word Hankel rank is exactly \(3b+3\). It is not an iid law.
2. It has a stationary rational edge-emitting realization on \(m+3b\) hidden states, with both emission matrices strictly positive. Its hidden stochastic transition \(P\) satisfies the entrywise bound \(P\ge(p/2)\mathbf1\pi\), where \(\pi\) is its positive stationary row. In particular the hidden mixing bound is uniform in \(m\).
3. Every nonnegative finite-state edge-emitting realization of the same word law needs at least \(m\) states, even if its hidden initial law is allowed to be nonstationary.
4. The given matrices and initial law can be constructed in deterministic time polynomial in the numerical \(m+b\) and the bit length of \(p\).

Thus even in this exact count fibre, uniformly mixing finite-state processes of one fixed Hankel rank can require arbitrarily many hidden states. There is only a fixed additive gap \(3b\) between the explicit upper bound and the lower bound indexed by \(m\). The rank bound and the dimension growth also hold for deterministic state labels, with an explicit positive realization using at most \(2(m+3b)\) states. The theorem does not assert the minimum exact dimension of each example, a lower bound for approximate realization, or a count-law result for arbitrary disconnected observations.

## 1. A near-peripheral eigenvalue counts states

Let \(m\ge3\), let \(\zeta=\exp(2\pi i/m)\), and suppose a nonnegative matrix \(M\) of spectral radius one has a nonreal eigenvalue \(w'\) satisfying
\[
            |w'|\ge1-\frac1{10m^3},\qquad
            \left|\frac{w'}{|w'|}-\zeta\right|\le\frac1{m^2}.
\tag{1}
\]
Then \(M\) has at least \(m\) rows. To prove this, put \(M\) in Frobenius block form and choose an irreducible diagonal block containing \(w'\). Its spectral radius \(r\) is in \([|w'|,1]\). Divide the block by \(r\) and rescale its coordinates by the positive Perron vector to obtain a row-stochastic matrix \(A\) with eigenvalue \(\mu=w'/r\). There is a complex eigenvector with maximum coordinate modulus one; scale it so that at some index \(i\) its value is \(u_i=1\). Write \(\vartheta=w'/|w'|\).

For each \(k=0,\ldots,m-1\), let \(J_k\) have distribution given by row \(i\) of \(A^k\). Since \(\mathbb E u_{J_k}=\mu^k\),
\[
       \mathbb E|u_{J_k}-\vartheta^k|^2
          \le 2(1-|\mu|^k)\le 2k(1-|w'|)\le \frac1{5m^2}.
\tag{2}
\]
Hence some coordinate is within radius \(1/(\sqrt5\,m)\) of each of the \(m\) points \(\vartheta^k\). Distinct \(\zeta^k\) have separation at least \(2\sin(\pi/m)\ge4/m\). The telescoping bound \(|\vartheta^k-\zeta^k|\le k|\vartheta-\zeta|\) shows that the \(\vartheta^k\) have separation at least \(2/m\). The \(m\) disks are disjoint, so the single block, and hence \(M\), has at least \(m\) rows. This elementary bound suffices for our examples; we do not need a description of the full stochastic spectral region.

For later use, let \(A_0,A_1\) be any finite nonnegative realization of a stationary word law \(s\), with stochastic \(A=A_0+A_1\) and some starting row \(\nu\). One can replace \(\nu\) by a stationary law without changing \(s\): from stationarity of \(s\), each \(\nu A^j\) gives the same word probabilities, and any convergent subsequence of Cesàro averages gives a stationary row with this same property. Its support is closed under \(A\), so one may delete the other states and assume that it is positive. If \(s(0^n)=p_0^n\) for every \(n\), then \(\rho(A_0)=p_0\). Indeed the positive-row scalar \(\nu A_0^n\mathbf1\) is between two fixed positive multiples of the sum of the matrix entries of \(A_0^n\); taking \(n\)-th roots of this norm-equivalent sum gives the spectral radius. A pair of eigenvalues near \(p_0\zeta,p_0\bar\zeta\), if forced by the word law rather than chosen in one representation, therefore gives a dimension obstruction by (1).

## 2. A rational positive carrier for a plane rotation

Choose rational
\[
                    \theta=\frac1{100m^3},\qquad
                    \eta=\theta/32 .
\]
In the complex plane choose rational-coordinate points \(z_j\) with \(|z_j-\zeta^j|\le\eta\), for \(j=0,\ldots,m-1\), and a rational-coordinate \(w\) with \(|w-(1-\theta)\zeta|\le\eta\). These can be chosen on a common dyadic grid of \(O(\log m)\) bits. In particular \(w\) is nonreal and \(|w|<1\). Put \(w'=(1-\theta)w\). It satisfies (1): \(1-|w'|\le2\theta+\eta<1/(10m^3)\), and
\[
 \bigl|w/|w|-\zeta\bigr|\le 2\eta/(1-\theta)
                     <1/m^2 .
\]
The latter follows by comparing \(w/(1-\theta)\) with the unit vector and then normalizing.

Write \(K\) for the regular unit \(m\)-gon, \(K'\) for the convex hull of the \(z_j\). Their support functions differ by at most \(\eta\) in every unit direction, and that of \(K\) is at least \(1/2\). Also \(w z_i\) lies within \(2\eta\) of \((1-\theta)\zeta^{i+1}\). Thus for every unit vector \(u\), with the usual real inner product,
\[
         \langle u,w z_i\rangle
            \le (1-\theta)h_K(u)+2\eta
            \le h_{K'}(u)-\theta/2+3\eta
            <h_{K'}(u)-\theta/4 .
\]
In particular \(w z_i\) is strictly inside the full-dimensional polygon \(K'\).

There is a rational strictly positive row-stochastic \(m\times m\) matrix \(S_R\) with
\[
                         \sum_j (S_R)_{ij}z_j=w z_i .
\tag{3}
\]
For an explicit construction let \(\bar z\) be the uniform barycenter of the \(z_j\) and set \(a_0=\theta/64\). The points \((w z_i-a_0\bar z)/(1-a_0)\) move from \(w z_i\) by less than \(4a_0\), and still lie in \(K'\). Enumerate triangles of the rational points to find a convex expression of each using at most three vertices; a point on an edge can use a third coefficient zero. Mix each expression with the uniform row with weight \(a_0\). This yields (3) with all entries positive. The entries have bit length polynomial in \(\log m\), by the two-dimensional rational linear systems. The stationary row \(\sigma\) of \(S_R\) is positive and rational, computed by rational linear equations. The trigonometric grid approximations require only \(O(\log m)\) bits of absolute precision at arguments in a fixed compact interval, which can be obtained by rational power series in time polynomial in that precision (for example use an arctangent formula for \(\pi\) and Taylor expansions for sine and cosine).

## 3. A positive stationary model with a finite ordered interface

Take \(d=m+3b\) states: the \(m\) states of the carrier, and \(3b\) extra fixed states. Set \(S=\operatorname{diag}(S_R,I_{3b})\), choose \(\pi\) to give total weight \(1/2\) to the carrier with conditional law \(\sigma\), and give equal shares of the other \(1/2\) to the fixed states. Thus \(\pi\) is positive and rational. Put \(J=\mathbf1\pi\) and \(H=\ker\pi\).

The subspace \(G\subset H\) of columns constant on the carrier and arbitrary on the fixed states has dimension \(3b\), and \(S\) acts there by the identity. The two real coordinate columns of the \(z_j\), extended by zero on the fixed states, span a plane \(E\subset H\). Equation (3) implies that \(S\) acts on \(E\) by a real \(2\times2\) multiplication matrix \(R\) with conjugate eigenvalues \(w,\bar w\). The coordinate columns have zero \(\pi\)-mean: their mean is invariant under \(R\), which does not have eigenvalue one. They are independent and their span is disjoint from \(G\), because a real linear form on the polygon points cannot be constant unless the form is zero. In these plane coordinates choose the column \(v=(1,0)^{\mathsf T}\) and row \(a=(1,0)\). In particular \(a v=1,\ aRv=\Re w\), and \(a,aR\) and \(v,Rv\) are pairs of independent vectors. Extend the row \(a\) by zero on \(G,\mathbf1\) and on a rational complement to \(G\oplus E\) in \(H\).

Give \(G\) a rational basis made up of \(v_0\), \(x_j,y_j\) for \(1\le j\le b\), and \(v_j\) for \(1\le j<b\). Within formulas concerning actions put \(v_b=v\in E\). On \(G\oplus E\) specify two nilpotent maps \(N_0,N_1\) by the only nonzero basis actions
\[
        N_0v_{j-1}=x_j,\qquad N_1v_{j-1}=y_j,\qquad
        N_1x_j=v_j,\qquad N_0y_j=-v_j
        \quad(1\le j\le b).
\tag{4}
\]
They act by zero on \(\mathbf1\) and on the chosen complement. In particular the plane \(E\) has no outgoing \(N_i\)-actions.

Put \(t=p_0(1-\theta)\) and take a small rational \(\varepsilon>0\). Define, in ordinary state coordinates,
\[
 \begin{split}
 B_0 &= tS+p_0\theta J+\varepsilon(N_0-\mathbf1 a-v_0\pi),\\
 B_1 &= p_1J+\varepsilon(N_1+\mathbf1 a+v_0\pi).
 \end{split}
\tag{5}
\]
The sum is stochastic and \(\pi\)-stationary, since \(S\) has these properties, the two off-diagonal corrections cancel, and each \(N_i\) kills \(\mathbf1\) and has \(\pi N_i=0\). The two baseline matrices are strictly positive; choose \(\varepsilon\) so the absolute correction in each entry of \(B_i\) is at most half the corresponding baseline lower bound \(p_0\theta\pi_j\) or \(p_1\pi_j\), respectively. This gives positive emission matrices and \(P\ge B_1\ge(p_1/2)J\). For example use a common maximum of one and the absolute entries of the two correction matrices, and take a quarter of the smaller baseline coefficient times \(\min_j\pi_j\), divided by that maximum. The Doeblin decomposition against \(J\) implies \(\|\nu P^n-\pi\|_{\rm TV}\le(1-p/2)^n\) for every initial row \(\nu\).

All bases and matrices above can be computed by rational linear algebra. Auxiliary rational bases can be completed from coordinate vectors; numerator and denominator lengths for the inverses and stationary law are bounded by polynomial determinant estimates. Combined with (3), the total construction has rational arithmetic and bit complexity polynomial in \(m+b\) and the bit length of \(p\), with \(m,b\) measured numerically.

The subspace \(V=\mathbb R\mathbf1\oplus G\oplus E\) is invariant under both \(B_i\). Starting at the right-hand column \(\mathbf1\), all products stay there; the compressed matrices therefore describe the complete word law. In the splitting of \(V\) into the top scalar and the internal space \(G\oplus E\), the top entries are \(p_i\), the off-diagonal row and column are respectively \(\eta_i\varepsilon a,\ \eta_i\varepsilon v_0\), with \(\eta_i=2i-1\). The internal matrices are
\[
               T_0=t(I_G\oplus R)+\varepsilon N_0,\qquad
               T_1=\varepsilon N_1 .
\tag{6}
\]

## 4. All the required joint block counts are exactly iid

For a word of any length expand the compressed matrix product using the top scalar and internal space at each successive boundary. A part that leaves the scalar space and comes back contributes its two endpoint factors and a scalar internal amplitude \(aT_{c_1}\cdots T_{c_k}v_0\). That amplitude is a sum of paths read from right to left, where (6) supplies the choices of a stay at label zero on \(G\), a plane action at label zero on \(E\), or an arrow of (4). A nonzero path from \(v_0\) to the terminal plane must traverse all \(b\) pairs in (4). Each pair consumes two arrow positions, with bits \(01\) or \(10\) in the order of traversal, and signs \(+1\) or \(-1\). Between those positions the path can stay for any number of zeros at \(x_j\) or \(y_j\); both have the same stay weight \(t\). All other stays and the terminal plane part are identical when the branch of a pair is toggled.

Now sum word probabilities with the consecutive-block monomials, using a variable per block for every occurrence of bit one. A fixed visit pattern between the top scalar and internal space splits the sum into products over disjoint position intervals. In the internal interval of any excursion, refine its expansion by fixing the positions of the arrow transitions, the stays, and the plane part. There are \(b\) disjoint ordered intervals, each running from the first arrow of a pair to its second arrow. At most \(b-1\) block boundaries are available, so at least one pair has both arrows and all intervening stays in the same block. Toggling its branch gives the same monomial and opposite sign. It is an involution on this group of paths (one can always choose the first such pair as a function of the fixed positions and partition), so its contribution cancels. The absence of an accessible plane path at smaller lengths is also covered by this expansion. The only remaining top/internal visit pattern is staying in the scalar space: it gives exactly the independent-binomial generating polynomial, with no assumption of independence when making the intermediate summations. This proves the \(b\)-block condition for every length and every admissible partition.

## 5. The buried plane poles are uniquely forced by the word law

Let
\[
         Q=\bigl[B_1(B_0-tI)\bigr]^b (B_1-p_1 I)\mathbf1 .
\tag{7}
\]
This is a fixed rational linear combination of right-hand columns indexed by words of length at most \(2b+1\). The rightmost parenthesis sends \(\mathbf1\) to \(\varepsilon v_0\). From \(v_{j-1}\), the factor \(B_0-tI\) selects exactly \(\varepsilon x_j\) and \(B_1\) then sends it to \(\varepsilon v_j\); the off-diagonal top row is zero at these input columns. Inductively \(Q=\varepsilon^{2b+1}v\). In a power of \(B_0\) applied to \(v\), the plane part evolves as \((tR)^n v\). The scalar part can send a column to \(v_0\), but from there the \(B_0\) actions only reach \(x_1\) and stay there; they never return to \(E\). The scalar recurrence from the top row of \(B_0\) now yields
\[
        \frac{p_0\pi B_0^nQ-\pi B_0^{n+1}Q}{\varepsilon^{2b+2}}
                                  = a(tR)^n v .
\tag{8}
\]
The right side is \(t^n\Re(w^n)\) under the chosen real basis, which has exactly the two distinct characteristic roots \(tw,t\bar w\), with nonzero coefficients. The left side is a fixed linear combination of actual word probabilities, with a prefix of \(n\) zeros followed by bounded-length suffixes. In any other matrix realization of that same law, the same scalar combination is a transfer of the \(n\)-th power of its zero-emission matrix. Cayley–Hamilton forces both roots to be eigenvalues of that matrix: an annihilating polynomial of the sequence must vanish at both distinct characteristic roots.

The \(b\)-block condition gives \(s(0^n)=p_0^n\), so by §1 the zero-emission matrix, after a stationary replacement and deletion of unused states if necessary, has spectral radius \(p_0\). Dividing it by \(p_0\), its eigenvalue \(tw/p_0=(1-\theta)w=w'\) meets (1). It needs at least \(m\) states. This lower bound uses only the scalar word observation (8), not any assumption that an equivalent representation preserves hidden eigenvectors or our choice of hidden coordinates. The scale of the spectrum is pinned by the count law for the zero word, even though the total hidden transition has a uniform mixing bound.

## 6. The signed order is exactly \(3b+3\)

It remains to prove that the compressed dimension is the actual Hankel rank. The span of right word columns is invariant under the compressed \(B_i\) and contains \(\mathbf1\), so one can subtract the scalar component of any of its columns. It contains \(v_0\) by (7) before the bracket powers. The internal actions \(T_0-tI,T_1\) from \(v_0\) give \(x_1,y_1\), and by (4) give every successive \(v_j,x_j,y_j\). They also give \(v\) and hence the whole plane, using the nonreal matrix \(R\) on \(E\). Thus the right word span is all of \(V\).

Similarly, the left word span contains the scalar row \(\pi\) and contains \(a\) after taking \(\pi B_1-p_1\pi\). Its internal component is closed under left multiplication by \(T_i\) after scalar subtraction. First \(aT_1=\varepsilon x_b^*\) gives the terminal \(x_b\) coordinate row. Let \(q(X)=X^2-2t\Re(w)X+t^2|w|^2\). The row \(a q(T_0)\) is zero on \(E\), by the two-dimensional characteristic identity, and zero on all basis columns in \(G\) except possibly \(y_b\): only \(y_b\) has a \(T_0\)-path to \(E\). Since \(T_0y_b=t y_b-\varepsilon v\),
\[
                       a q(T_0)y_b=-\varepsilon t(1-\Re w)\ne0.
\]
This supplies \(y_b^*\); subtracting the \(y_b^*\) part of \(aT_0\) also gives the second independent plane row. To descend the earlier grades, \(x_j^*(T_0-tI)=\varepsilon v_{j-1}^*\); if \(j>1\), the products \(v_{j-1}^*T_1\) and \(v_{j-1}^*(T_0-tI)\) give \(\varepsilon x_{j-1}^*\) and \(-\varepsilon y_{j-1}^*\). This identifies every remaining coordinate row. Both word spans are therefore full. Selecting bases of each from actual finite sets of words gives a square invertible submatrix of \(\mathcal H\), since \(\mathcal H(u,v)\) pairs those left and right word vectors. Conversely the compressed realization bounds its rank above by \(\dim V=3b+3\). This proves the exact rank, and it also establishes non-independence since the iid word Hankel matrix has rank one.

Finally the standard deterministic-label lift replaces hidden state \(j\) by \((j,i)\) with observed label \(i\), and uses transition \(\widetilde P((j,i),(k,\ell))=B_\ell(j,k)\). It is positive and stochastic, with stationary law \(\widetilde\pi(k,\ell)=(\pi B_\ell)_k\). Marginalizing along a hidden path gives the original word law exactly. Any deterministic-label realization is already an edge-emitting one by multiplying its transition matrix by the label projections in stationarity. The same lower bound therefore applies, as claimed.

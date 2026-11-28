# Widening a finite alphabet without changing its polynomial trajectory exponent

The exact polynomial rate below is an invariant of the quasi-unipotent linear action on the space visible to the alphabet. It is not an invariant of how densely the alphabet samples that space. A finite-block recoding realizes independent bounded coefficients while using only the original, possibly very narrow, alphabet.

## 1. Setting and result

Let \(T\) be a rational linear map on a finite-dimensional rational vector space and \(A\) a nonempty finite set of rational vectors. Define
\[
  \mathcal S_n(T,A)=A+TA+\cdots+T^{\,n-1}A
\]
as a set of distinct vectors, not a multiset of words. Fix \(a_0\in A\) and let \(V\) be the rational span of all \(T^j(a-a_0)\) for \(a\in A\), \(j\ge0\). This space does not depend on the chosen \(a_0\). Suppose that on \(V\) every eigenvalue is zero or a root of unity; no hypothesis is imposed on an unobserved complementary space.

Split \(V=V_0\oplus V_1\) into the nilpotent and the invertible parts. Choose any positive \(M\) divisible by the orders of the eigenvalues on \(V_1\), and write \(N=T^M-I\) on that part. Define
\[
 J=\sum_{k\ge0}(k+1)\dim_{\mathbb Q}\bigl(N^k V_1/N^{k+1}V_1\bigr).
 \tag{1}
\]
Equivalently, sum \(m(m+1)/2\) over all nonzero-eigenvalue Jordan blocks of \(T|_V\) over \(\mathbb C\), where \(m\) is the block size. Indeed, raising to \(M\) leaves each block's nilpotent filtration ranks unchanged because the derivative of \(X^M\) at its nonzero eigenvalue is nonzero. The quantity \(J\) is therefore independent of \(M\).

**Theorem.** For fixed \(T,A\) as above,
\[
                 |\mathcal S_n(T,A)|=\Theta_{T,A}(n^J).
 \tag{2}
\]
In particular, for any primitive \(Q\in\mathbb Z[X]\) of Mahler measure one, taking remainders modulo \(Q\) of all length-\(n\) words from **any** fixed finite alphabet \(A\subset\mathbb Z\) with at least two distinct symbols gives \(\Theta_{Q,A}(n^J)\) residues. Here \(J=\sum_\lambda m_\lambda(m_\lambda+1)/2\) over distinct nonzero roots of \(Q\). A singleton alphabet gives one residue. No optimal constants, uniform alphabet transition length, or asymptotic density inside a zonotope are claimed.

Translation of \(A\) by \(-a_0\) translates each trajectory by a single vector and preserves its size. We can work with \(0\in A\) on \(V\). The projection onto \(V_1\) takes the trajectory onto the trajectory of the projected alphabet. For every length, all nilpotent-part coordinates occur in the fixed finite set obtained from the first \(k_0\) powers of the projected alphabet, or a subset of it by zero padding, where \(T^{k_0}\) kills \(V_0\). Thus the trajectory cardinalities before and after projection differ by at most a fixed factor. We assume henceforth that \(T\) is invertible on \(V\); the case \(V=0\) is immediate.

## 2. Lossless alphabet widening using finite moment-balanced blocks

Write \(B=A\setminus\{0\}\). For \(H\ge2\) put
\[
 A_H=\left\{\sum_{b\in B}a_b b:a_b\in\{0,\ldots,H\}\right\},
\]
the alphabet of independent contributions from the original nonzero symbols. There is no assumption that this representation of an \(A_H\)-symbol is unique. Let \(e\ge1\) satisfy \((T^M-I)^e=0\) and set \(r=H|B|\ge2\).

Partition \(0,\ldots,r^e-1\) into \(r\) sets according to the base-\(r\) digit sum modulo \(r\). Write \(P_c(Z)=\sum_{j\text{ in group }c} Z^j\). These are the classical Prouhet classes: the \(P_c\) agree modulo \((Z-1)^e\). To verify it, for a primitive \(r\)-th root of unity \(\zeta\) and \(1\le l<r\), the digit expansion gives
\[
  \sum_c\zeta^{lc}P_c(Z)
    =\prod_{\nu=0}^{e-1}\left(\sum_{a=0}^{r-1}\zeta^{la}Z^{a r^\nu}\right).
\]
Every factor vanishes at \(Z=1\). Inverting the finite Fourier transform shows that all \(P_c\) have the same image modulo \((Z-1)^e\). Each has \(P_c(1)=r^{e-1}\), either by direct counting of digits or by the same Fourier identity.

Replace \(Z\) by \(X^M\). The polynomial blocks \(P_c(X^M)\) have pairwise disjoint supports and agree after evaluation at \(T\). Their common operator \(U=P_0(T^M)\) is invertible: \(T^M=I+N\) with \(N\) nilpotent, and \(P_0(I+N)\) is \(r^{e-1}I\) plus a nilpotent polynomial in \(N\) with zero constant term.

Allocate \(H\) distinct groups to each \(b\in B\). To emit \(\sum_b a_b b\) as one block, place the symbol \(b\) at every index in the supports of its first \(a_b\) groups, and place 0 at the other indices. Since the supports are disjoint, every emitted letter is in the original alphabet. The block's contribution is exactly \(U\sum_b a_b b\). Take block length \(m=Mr^e+1\), larger than every exponent used and with \(m\equiv1\pmod M\). Set \(S=T^m\). Emitting consecutive blocks proves the exact inclusion
\[
                  U\,\mathcal S_n(S,A_H)\ \subset\ \mathcal S_{mn}(T,A).
 \tag{3}
\]
The map on the left is injective on observations, even when many source words had the same observation. Its length overhead is constant for fixed data, but we make no polynomial-size claim in variable orders or multiplicities.

The power \(S\) has the same rational cyclic subspaces and minimal annihilating polynomials as \(T\), including on each vector \(b\). In fact composition with \(X^m\) acts bijectively on \(\mathbb Q[X]/(Q_T)\), where \(Q_T\) is the monic minimal polynomial of \(T\). Over \(\mathbb C\), \(\lambda^m=\lambda\) at every root and the substitution on the jet space at \(\lambda\) is triangular with nonzero diagonal entries (Taylor's formula); hence it is a well-defined and invertible rational linear map. The same holds modulo any divisor of \(Q_T\). Thus \(\mathbb Q[S]=\mathbb Q[T]\), and \(S\) has the same Jordan block sizes and eigenvalues. In particular, the choice of \(H\) for the next step can be made from \(T\) before \(m\) is chosen.

## 3. A wide product alphabet fills enough volume

We give the estimates to control both the independent contributions in \(A_H\) and the eventual narrow alphabet. In this section let \(S\) denote any rational invertible map of this quasi-unipotent kind with \(\operatorname{span}_{\mathbb Q}\{S^j b:b\in B,j\ge0\}=V\). Let \(Q_b\) be the monic minimal annihilating polynomial of \(b\) for \(S\), and \(d_b=\deg Q_b\). It is a product of powers of cyclotomic polynomials, hence integral. On the cyclic space \(V_b\), the vectors \(b,Sb,\ldots,S^{d_b-1}b\) are a basis, and generate a lattice containing all later powers of \(S\) applied to \(b\).

Choose \(H\ge 1+\max_b\|Q_b\|_1\), where \(\|Q_b\|_1\) is the sum of absolute coefficients; also take \(H\ge2\). Put \(\tau_b=\|Q_b\|_1/2\). If a lattice point in \(V_b\) is a real observation of a coefficient vector in \([\tau_b,H-\tau_b]^n\), it has an integral coefficient lift in \([0,H]^n\). In fact for \(n\ge d_b\) it has an integral lift with no bound, using the initial basis. Subtract it from the real lift, express the difference polynomial as \(Q_b R\), and round the coefficients of \(R\) to integers, keeping the degree at most \(n-d_b-1\). The change in each coefficient of \(Q_b R\) is at most \(\tau_b\). This is the coefficient-kernel rounding argument for one cyclic space; it need not be applied to a joint kernel for all the \(b\)'s.

Let \(E_b=\sum_{j<d_b}[-1/2,1/2]S^j b\), a closed bounded fundamental parallelepiped in that cyclic lattice. Make a continuous body \(K_b\) by fixing the first \(d_b\) coefficients at \(H/2\) and allowing all later coefficients to vary over \([\tau_b,H-\tau_b]\). For any point of \(K_b\), subtract some element of \(E_b\) to land in the cyclic lattice. It changes only the first \(d_b\) coefficients by at most \(1/2\); they remain in \([\tau_b,H-\tau_b]\). The lattice point therefore has the integral lift just proved. Hence
\[
    K_b\ \subset\ \mathcal S_n(S,\{0,b,\ldots,Hb\})+E_b.
\]
Sum the inclusions over \(b\). The sum \(\sum_b E_b\) is a fixed bounded body of positive volume, since the \(V_b\) span \(V\). The sum of the discrete sets on the right is exactly \(\mathcal S_n(S,A_H)\). Therefore the volume of \(\sum_b K_b\) is at most \(|\mathcal S_n(S,A_H)|\,\operatorname{vol}(\sum_b E_b)\), regardless of overlap. On the other hand, \(\sum_b K_b\) is a translate of a zonotope containing the centered body
\[
       Z'_n=\sum_{b\in B}\sum_{d_*\le j<n}[-1/2,1/2]S^j b,\qquad d_*=\max_b d_b,
 \tag{4}
\]
because \(H-\|Q_b\|_1\ge1\) for every \(b\).

Here is the volume lower bound for (4). Write \(D=S^M-I\) and \(W_k=D^kV\); take a rational basis adapted to the decreasing filtration \(W_k\), with a complementary coordinate space at each level \(k\) and projection \(\pi_k\). On level \(k\) divide by \(n^{k+1}\), giving an invertible linear scaling \(L_n\) with determinant \(n^{-J}\). Write \(j=Ml+c\), \(0\le c<M\). The binomial expansion of \(S^j b=(I+D)^l S^c b\) gives, uniformly for \(0\le j<n\),
\[
 nL_n S^{Ml+c}b
     = P_{b,c}(l/n)+O_{S,B}(1/n),
 \qquad
 P_{b,c}(t)=\sum_{k\ge0}\frac{t^k}{k!}\pi_k D^k S^c b.
 \tag{5}
\]
Indeed \(\pi_k\) vanishes on \(W_{k+1}\), the terms of binomial degree below \(k\) contribute \(O(1/n)\) after the scaling, and \(n^{-k}\binom{l}{k}=(l/n)^k/k!+O(1/n)\). Terms at \(k=0\) have no error.

For the centrally symmetric zonotope in (4), the support function is the sum of half the absolute dual pairings with its generators. By (5), the support functions of \(L_n Z'_n\) converge uniformly on the dual unit sphere to
\[
     w\ \longmapsto\ \tfrac12\sum_{b,c}\int_0^{1/M}|\langle w,P_{b,c}(t)\rangle|\,dt .
 \tag{6}
\]
The removed finite prefix contributes \(O(1/n)\); each Riemann sum is uniform because the finitely many vector polynomials and their derivatives are bounded on a compact interval. If (6) is zero, every scalar pairing polynomial is identically zero. The images of the \(S^c b\), \(0\le c<M\), span \(V/DV\), because the full orbits generate \(V\) and give the same vectors modulo \(DV\) after shifting \(j\) by \(M\). Applying \(D^k\) shows that \(\pi_k D^k S^c b\) span the level-\(k\) coordinates: \(D^k\) maps \(V/DV\) onto \(W_k/W_{k+1}\). Thus every component of \(w\) is zero. The continuous form (6) has a positive minimum on the unit sphere. For all large \(n\), \(L_n Z'_n\) contains a ball of fixed positive radius, so \(\operatorname{vol}(Z'_n)\gg_{S,B} n^J\).

Apply this lower bound with \(S=T^m\). Its \(Q_b\)'s are the same as for \(T\), which makes the choice of \(H\) in §2 legitimate. By (3), \(|\mathcal S_{mn}(T,A)|\gg_{T,A}n^J\). Since \(0\in A\), trajectories are nested in length. Taking \(n=\lfloor n'/m\rfloor\) gives the lower bound at arbitrary sufficiently large length \(n'\).

## 4. The matching upper bound and the cyclic interpretation

For the upper bound use \(S=T\) in the filtration and binomial expansion. Every generator lies in a single fixed rational lattice: it is an integral linear combination of the finitely many vectors \(N^k T^c b\) with \(k<e\), \(0\le c<M\), \(b\in B\). In the chosen rational filtration basis, one common coefficient denominator covers these finitely many vectors. A generator at level \(k\) has all coordinates \(O_{T,A}((j+1)^k)\) because higher-degree binomial terms vanish there. Thus every trajectory coordinate at that level is a fixed-denominator rational in an interval of length \(O_{T,A}(n^{k+1})\). Counting all such tuples gives \(O_{T,A}(n^J)\). Together with §3 this proves (2).

For the cyclic consequence use multiplication by \(X\) on \(\mathbb Q[X]/(Q)\) and the given integer letters times the class of 1. An alphabet with two distinct letters generates the whole cyclic space by its differences. Primitive \(Q\) of Mahler measure one is monic up to sign and all its roots are zero or roots of unity by the classical Kronecker theorem. Its nonzero Jordan blocks are exactly the individual root multiplicities, so (1) gives the stated \(J\). More explicitly, when \(Q(0)\ne0\), applying the emission to scalar coefficients \(0,\ldots,H\) with \(B=\{1\}\) takes a word polynomial \(F\) to a binary word whose observation is \(P_0(X^M)F(X^m)\); multiplication and substitution are invertible in the rational quotient. For any other pair of integer letters \(a<b\), use \(a\) as the letter at every unused position and \(b\) where the binary letter is one. This composes the binary observation with a common translation and multiplication by \(b-a\), preserving the number of distinct residues.

There is also a boundary for this specific algebraic recoding step. If \(Q(0)\ne0\) and \(m\ge2\), the assignment \(F(X)\mapsto F(X^m)\) is well-defined on the whole quotient only if the root set of \(Q\) is closed under \(\lambda\mapsto\lambda^m\), because one must have \(Q(X)\mid Q(X^m)\). Repeated powering in a finite nonzero root set implies that each root is a root of unity. Conversely, once all roots are roots of unity, the prescribed \(m\equiv1\pmod M\) works even at repeated roots, as in §2. This is a statement about substitution endomorphisms, not an impossibility result for all possible alphabet codes or observations outside the quasi-unipotent class.

## 5. Scope

The two mechanisms are separate: the product alphabet lets each cyclic contribution be rounded independently; a finite equal-moment block sends it into the original alphabet without losing any observation from the stepped dynamics. The argument applies whether or not the visible space is cyclic and whether or not the original digit representations are unique. It counts distinct positive-time observations, not arbitrary signed words in a group ball, probabilities of individual words, or cardinalities of individual fibres. No representation algorithm at the full continuous boundary is asserted.

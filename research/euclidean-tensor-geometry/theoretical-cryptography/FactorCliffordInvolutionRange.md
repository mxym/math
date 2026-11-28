# Exact signed stabilizer range of qubit Clifford involutions

Let \(B\) be a phase-aware Hermitian Clifford unitary on \(n\) qubits, with binary symplectic action \(S\). Write \(r={\rm rank}(S-I)\), and, when \({\rm Tr}(B)\ne0\), write \(\sigma={\rm sign}({\rm Tr}(B))\). Its **exact** set of expectations on pure stabilizer states is as follows.

- For \(B=\pm I\), it is the singleton \(\{\pm1\}\).
- If \({\rm Tr}(B)=0\), it is
  \[
       \{0\}\ \cup\
       \bigl\{\ \pm2^{-e/2}:0\le e\le r,\ e\equiv r\pmod2\ \bigr\}.
  \]
- If \(B\) is nonscalar and \({\rm Tr}(B)\ne0\), then \(r>0\) is even and the set is
  \[
       \{0,\ \sigma2^{-r/2}\}\ \cup\
       \bigl\{\ \pm2^{-e/2}:0\le e<r,\ e\equiv0\pmod2\ \bigr\}.
  \]

In particular every nonscalar qubit Hermitian Clifford takes both signs on stabilizer states; both extremal values are attained by stabilizer eigenstates exactly when \(r\) is even. If \(r\) is odd, the exact maximum absolute value is \(1/\sqrt2\). This contrasts with the fixed weak sign of odd-prime Hermitian Clifford readouts. The same reduction identifies an explicit monomial basis and an inverse-polynomial deterministic estimator for conditional phase states with supplied low-degree coordinate access in that basis (Section 4). It makes no general simulation or separation claim for P and BQP.

## 1. A normal form with at most two one-qubit blocks

On the binary symplectic label space \(V\), let \(N=S-I\), \(W={\rm im}\,N\), and \(K=\ker N\). Since \(S^2=I\), \(N^2=0\); also \(N\) is self-adjoint for the symplectic form \([\, ,\,]\), because \(S^{-1}=S\). It follows that \(W\) is isotropic and \(K=W^\perp\). There is a nondegenerate symmetric binary form on \(W\) given by
\[
      \beta(Nx,Ny)=[x,Ny].
\]
The equality \(K=W^\perp\) makes this well-defined and nondegenerate. By completing a basis of \(W\) to a symplectic basis, choose symplectically isotropic dual lifts \(u_i\) paired with basis vectors \(w_i\) in \(W\). On their symplectic span \(N\) sends the \(u_i\) to \(W\) by a nonsingular symmetric matrix \(M\) and vanishes on \(W\). On its orthogonal complement \(N\) vanishes, since that complement lies in \(W^\perp\). Changes of the \(u_i\) basis and inverse-transpose changes of the \(w_i\) allow arbitrary congruence of \(M\). Equivalently, one may choose the vectors \(Nu_i\) as the basis in which \(\beta\) is displayed as \(M\).

An elementary normal form of a nonsingular symmetric binary form is a sum of alternating two-dimensional blocks \(\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}\) and at most two one-dimensional blocks \((1)\). To see the sharper “at most two” directly, let \(c\) be the characteristic vector, defined by \(\beta(c,x)=\beta(x,x)\). Its norm satisfies
\[
                    \beta(c,c)=r\bmod 2 .
\]
One can prove this by peeling any vector of norm one, then decomposing the alternating remainder into hyperbolic pairs; the norm of \(c\) is the parity of the one-dimensional blocks. If \(c=0\) the form is alternating. If \(c\) has norm one, peel \(c\) itself; its orthogonal complement is alternating. If \(c\ne0\) has norm zero, choose \(x\) with \(\beta(c,x)=1\), so \(x,x+c\) are orthogonal vectors of norm one and span \(c\). Their orthogonal complement is again alternating. In particular, precisely \(a=0,1,2\) one-dimensional blocks are needed in these three situations.

Conjugate by a Clifford taking the adapted symplectic basis to standard labels with \(W\) on \(Z\) coordinates. A one-dimensional block is implemented by \(J=(X+Y)/\sqrt2\), which swaps \(X,Y\) and negates \(Z\); an alternating pair block is implemented by \(CZ\). Both are Hermitian Cliffords. Thus \(B_0=J^{\otimes a}\otimes CZ^{\otimes t}\otimes I\), with \(a+2t=r\), has exactly the required symplectic action. Any other lift is \(e^{i\theta}P_v B_0\) for a Pauli label \(v\). Since this lift is an involution, the Pauli label of its square, \(v+Sv=Nv\), vanishes. Consequently \(v\in K\), which splits into \(W\) plus the unused symplectic summand. Conjugating by a Pauli changes \(v\) by a freely selectable element of \(W\), so its \(W\) part can be removed. The remaining Pauli acts on the unused qubits and commutes with \(B_0\); hence the remaining global scalar is a sign. We conclude that up to fixed Clifford conjugation
\[
           B=\sigma_0 J^{\otimes a}\otimes CZ^{\otimes t}\otimes P_{\rm rem}.
           \tag{1}
\]
Here \(\sigma_0\in\{\pm1\}\), and \(P_{\rm rem}\) is an ordinary Hermitian Pauli (possibly identity). The conjugation can be found via finite-field linear algebra and standard symplectic Clifford synthesis, with signs tracked. The trace is zero exactly when \(a>0\) or \(P_{\rm rem}\ne I\); otherwise its normalized absolute value is \(2^{-r/2}\) and its sign is \(\sigma_0\).

## 2. A parity obstruction for every nonzero overlap

Let \(U\) be the Lagrangian of the supplied pure stabilizer state and let \(M_U=U\cap W\). On a fixed Pauli label \(w=Nx\in W\), the Clifford sign is
\[
       B P_w B^\dagger=(-1)^{\beta(w,w)}P_w .
       \tag{2}
\]
Indeed \(B\) exchanges the labels \(x\) and \(x+w\), with the same operator sign in the two directions since \(B^2=I\). Their product is a scalar times \(P_w\); exchanging their order contributes \((-1)^{[x,x+w]}=(-1)^{\beta(w,w)}\). This proves (2) in any fixed Hermitian Pauli convention.

If the expectation is nonzero, every \(w\in M_U\) must be fixed with positive sign in (2); otherwise the stabilizer state's definite eigenvalue for \(P_w\) forces the expectation to equal its own negative. Thus \(M_U\subseteq c^{\perp_\beta}\). Now
\[
                  NU=M_U^{\perp_\beta}.
\]
One inclusion follows by pairing \(Nu\), \(u\in U\), with \(w\in U\cap W\). For dimensions, the symplectic pairing from \(U\) to \(W^*\) has rank \(r-\dim(U\cap W)\), since \(U^\perp=U\). It has the same kernel as \(N|_U\), namely \(U\cap K\). This proves equality. In particular \(c\in NU\).

Put \(e=n-\dim(U\cap S U)\). For nonzero overlap the standard two-projector stabilizer trace formula gives \(|\langle\psi,B\psi\rangle|^2=2^{-e}\): the signed stabilizer projectors overlap on their common labels, with the sum either cancelling entirely or giving \(2^{\dim(U\cap SU)-n}\). Here \(U\cap S U=\{u\in U:Nu\in U\}\). Because \(U^\perp=U\), \(e\) is the rank of the symmetric form \((u,v)\mapsto[u,Nv]\) on \(U\); equivalently \(e={\rm rank}(\beta|_{NU})\). It follows that \(e\le r\). As \(c\in NU\), the class of \(c\) is the characteristic vector of the nonsingular quotient by the radical of \(\beta|_{NU}\). Its norm is still \(\beta(c,c)=r\bmod2\). Applying the norm parity formula in Section 1 to this quotient gives \(e\equiv r\bmod2\). In particular odd rank excludes every stabilizer eigenvector.

In the nonzero-trace case the full-defect value \(e=r\) has forced sign. The condition \(e=r\) implies \(\dim NU=r\), hence \(U\cap W=0\). In the canonical nonzero-trace form the entire Pauli support of \(B\) lies inside \(W\) (each \(CZ\) uses only \(I,Z_i,Z_j,Z_iZ_j\)). Conjugation preserves this statement. Therefore in the expectation only the identity coefficient survives, giving exactly \({\rm Tr}(B)/2^n=\sigma 2^{-r/2}\).

## 3. All permitted values occur

In (1) a \(CZ\) block has stabilizer expectations \(+1,-1\) on \(|00\rangle,|11\rangle\), \(+1/2\) on \(|++\rangle\), and zero on \(|1+\rangle\). The \(J\) block has \(\pm1/\sqrt2\) on the two \(X\) eigenstates and zero on a \(Z\) eigenstate. For a pair of \(J\) blocks, the stabilizer states \((|01\rangle\pm|10\rangle)/\sqrt2\) are respective \(\pm1\) eigenstates: the two opposite eighth-root phases cancel. Individual \(X\) eigenstates for the two blocks give \(\pm1/2\). On a nonidentity residual Pauli both unit signs and zero are available from stabilizer states. Products of all these witnesses are stabilizer states.

If \(a=1\), the one \(J\) sets initial \(e=1\) and either sign, and each \(CZ\) optionally adds two. If \(a=2\), the pair contributes either \(e=0\) or \(2\), both signs in either case, and the \(CZ\)'s optionally add two each. If \(a=0\) and \(P_{\rm rem}\ne I\), the latter supplies either sign while the \(CZ\)'s set \(e=0,2,\ldots,r\). If \(a=0\) and \(P_{\rm rem}=I\) with \(t>0\), all smaller exponents permit either sign from a \(CZ\) with defect zero, but the top exponent has the already-proved unique sign. Zero occurs in every nonscalar case. This proves exact attainability and the full set.

## 4. A deterministic inverse-accuracy consequence in the monomial basis

The adapted basis turns \(B\) into a **monomial** Clifford: in (1), \(J|0\rangle=\zeta_8|1\rangle\), \(J|1\rangle=\zeta_8^{-1}|0\rangle\), \(CZ\) supplies a diagonal quadratic sign, and a residual Pauli supplies a fixed bit shift and a linear phase. Explicitly \(B|y\rangle=\zeta_8^{g(y)}|y+a_0\rangle\) for one fixed binary vector \(a_0\), where \(g\bmod8\) has bounded degree as an integer polynomial in the basis bits. A fixed Clifford change of basis is part of this statement; finding such a basis does not say that a given phase-state description remains low-degree after that change.

In this basis suppose two conditional states (which need not be stabilizers) have supports
\[
       y_\nu=b_\nu(z)+M_\nu(z)t_\nu,\quad
       t_\nu\in\mathbb F_2^{k_\nu},\quad \nu=L,R,
\]
with bounded-degree Boolean entry functions, full column rank for each \(M_\nu(z)\), and supplied bounded-degree left inverses \(Q_\nu(z)M_\nu(z)=I\). On the support let their amplitudes be \(2^{-k_\nu/2}\zeta_8^{h_\nu(z,t_\nu)}\), with the three bits of \(h_\nu\) of bounded joint degree. Uniform \(z\) is supplied explicitly. Then the mean of \(\langle\psi_z^L,B\psi_z^R\rangle\) is deterministically approximable within additive \(\epsilon\) in time polynomial in the explicit input length and \(1/\epsilon\), with exponent depending only on the degree bound. The supports may have moving directions; in particular graph supports \((t,M(z)t+b(z))\) have the required coordinate access.

To prove this, enumerate implicitly the support word of the state with the smaller \(k_\nu\), using its uniform \(t_\nu\). The unique possible partner is the word \(y+a_0\), on the other side. Compute its candidate coordinates using the other side's left inverse on the translated word. Verify that those coordinates recover the word by a binary residual \(R(z,t_\nu)\); this uses only fixed-depth arithmetic on bounded-degree bits. Multiplying by \((-1)^{w\cdot R(z,t_\nu)}\) with independent uniform \(w\) imposes exact membership after averaging. On matched pairs the phase is \(g(y_R)+h_R(z,t_R)-h_L(z,t_L)\bmod8\); away from the match the same candidate-coordinate formula is a total extension. The normalization outside this uniform average is \(2^{-|k_L-k_R|/2}\le1\). Composition of the coordinate maps and bounded-place integer bit extraction leaves a fixed bound on the three phase-bit degrees. The fixed eight-point Walsh expansion of a three-bit eighth-root phase, with the residual sign factor, writes the required mean as a fixed linear combination of averages of bounded-degree Boolean signs. Enumerate [Viola low-degree generator](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf) seeds of size \(O_d(\log(N/\epsilon))\) and round fixed algebraic factors; this gives the claimed bit complexity. In particular a single conditional state in the displayed basis can have nonlinear phase far beyond degree two in its support coordinates. The theorem does not supply low-degree coordinates from an arbitrary circuit or tableau in an unrelated basis.

## Prior scope and replay

The binary symplectic Clifford model is standard, e.g. [Dehaene–De Moor](https://arxiv.org/abs/quant-ph/0304125). [Pllaha–Rengaswamy–Tirkkonen–Calderbank](https://doi.org/10.22331/q-2020-12-11-370) analyze fixed and residue spaces, hyperbolic and nonhyperbolic involutions, and Pauli expansions of Clifford operators; no claim here is about first finding these group invariants. The point of Sections 1–3 is the exact **signed expectation range on stabilizer states**, including the characteristic-vector obstruction on every nonzero state and the forced top-defect sign when trace is nonzero. Section 4 is a direct consequence in the adapted basis, with an explicit coordinate-access assumption. It complements the odd-prime signed-moment and binary rank-defect averaging results, not a claim to handle the full non-Clifford circuit class.

Run `python3 verify_factor_clifford_involution_range.py` normally. The finite replay explicitly enumerates the signed stabilizer states for small binary dimensions, then checks the total allowed range and individual defect exponents against exact Pauli coefficients of the canonical forms.

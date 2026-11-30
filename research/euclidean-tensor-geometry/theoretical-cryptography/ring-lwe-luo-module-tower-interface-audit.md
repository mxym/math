# Audit of a claimed polynomial quantum Module-LWE attack

**Status, 2026-11-30.** This note checks two explicit interfaces in Luo's 2026 [Part II](https://arxiv.org/pdf/2604.22900) and [Part IV](https://arxiv.org/pdf/2605.17412) against the goal of a polynomial-time algorithm for standard Ring-LWE. It gives exact counterexamples to the published module-splitting identity and to two steps of the proposed tower PIP subroutine. These counterexamples invalidate the algorithms *as stated*; they do not rule out repaired module algorithms or a polynomial-time Ring-LWE solver by another method.

## 1. The orthogonal lines omit an exponential glue group

Part II §5.4 defines \(L_i=K\widetilde b_i\) and \(M_i=M\cap L_i\), then states \(\sigma(M)=\bigoplus_i\sigma(M_i)\) and the product-covolume identity (70). Theorem 5.8 uses that identity to infer its rank-independent module factor. Orthogonality of the **ambient lines** only implies that \(S:=\bigoplus_i M_i\) is an orthogonal submodule of \(M\); it does not imply \(S=M\).

Here is a counterexample within every power-of-two cyclotomic family. Let

\[
R=\mathbb Z[X]/(X^N+1),\quad K=\mathbb Q(\zeta_{2N}),\quad
M_a=R(1,a)+R(0,q)=\{(x,y)\in R^2:y\equiv ax\pmod q\},
\]

where \(N\ge4\) is a power of two, \(q\) is an odd prime, \(a\in\mathbb Z\), and \(D:=1+a^2\) is coprime to \(q\). The displayed basis is free over \(R\), with \(\det_R M_a=q\). Its \(K\)-Hermitian Gram–Schmidt vectors and lines are

\[
\widetilde b_1=(1,a),\qquad
\widetilde b_2=\frac qD(-a,1),\qquad
L_1=K(1,a),\quad L_2=K(-a,1).
\]

Directly intersecting these lines with \(M_a\) gives

\[
M_1=R(1,a),\qquad M_2=qR(-a,1).
\]

For the second equality, \((-at,t)\in M_a\) exactly when \(Dt\in qR\). Since \(D\) is invertible modulo \(q\), this means \(t\in qR\). Therefore \(S=M_1\oplus M_2\) has \(R\)-determinant \(qD\), and

\[
[M_a:S]=|N_{K/\mathbb Q}(D)|=D^N.
\tag{1}
\]

The exact missing quotient has a simple coordinate description:

\[
M_a/S\ \cong\ R/DR,
\qquad (x,y)\longmapsto\frac{y-ax}{q}\pmod{DR}.
\tag{2}
\]

The map is well defined because \(y-ax\in qR\). It is onto using \((0,qz)\), and its kernel is exactly \(S\). Consequently the correct covolume formula is

\[
\prod_{i=1}^2\det\sigma(M_i)
= [M_a:S],\det\sigma(M_a)=D^N\det\sigma(M_a),
\tag{3}
\]

not Part II Eq. (70). Both Gram–Schmidt vectors have embedding-independent squared lengths, respectively \(D\) and \(q^2/D\); thus the paper's balance constant is **\(C=1\)**. The balance hypothesis does not repair the omitted index.

The omitted cosets can contain the shortest vectors. Set \(a=q-1\), for which \(D\equiv2\pmod q\). Then \(v=(1,-1)=(1,a)-(0,q)\in M_a\) has coefficient norm \(\sqrt2\), and its image under (2) is \(-1\pmod{DR}\), so \(v\notin S\). Every nonzero vector on \(L_1\cap M_a\) has coefficient norm at least \(\sqrt D\); every nonzero vector on \(L_2\cap M_a\) has norm at least \(q\sqrt D\). Even an *exact* shortest-vector oracle on both lines followed by `arg min` can therefore have approximation ratio at least

\[
\frac{\sqrt D}{\sqrt2}
=\sqrt{\frac{1+(q-1)^2}{2}}=\Omega(q).
\tag{4}
\]

In the canonical embedding, all these norms acquire the same factor \(\sqrt N\). The basis is deliberately unreduced; Part II §5.3 calls size reduction optional, and Theorem 5.8 claims its bound for any \(C\)-balanced basis. A repaired theorem could impose extra basis conditions, but it must prove that those conditions control the index and recover short vectors in nonzero glue classes.

For a small exact instance \((N,q,a)=(4,17,16)\), \(\det_\mathbb Z M_a=17^4=83521\), \(\det_\mathbb Z S=(17\cdot257)^4=364357890361921\), and \([M_a:S]=257^4=4362470401\). The line-only/short-vector ratio is at least \(\sqrt{257/2}=11.33578\). The attached verifier checks these numbers without floating-point lattice reduction.

### The stated CRT-scaled implementation can leave the module

Part II §6, Algorithm 1 additionally chooses a rounding coefficient \(c_{ji}\in P^{-1}R\) and executes \(b_j\leftarrow b_j-c_{ji}b_i\). If \(b_1,\ldots,b_d\) is a free **\(R\)-basis**, this is an \(R\)-basis operation only when \(c_{ji}\in R\): uniqueness of basis coordinates shows that \(b_j-c_{ji}b_i\in M\) itself requires \(c_{ji}\in R\). The stated denominator allowance is therefore incompatible with preserving the input module.

This happens under the algorithm's own rounding instructions. Set \(N=4\), \(R=\mathbb Z[X]/(X^4+1)\), \(P=p=17\), and take the free basis \(b_1=(1,4),\ b_2=(0,1)\) of \(M=R^2\). The Gram–Schmidt coefficient is \(\mu_{21}=4/17\). Algorithm 1 forms \(\alpha=P\mu_{21}=4\); its NTT values are all \(4\), so symmetric lifting, rounding, and inverse NTT return \(\widehat\alpha=4\). It then sets \(c_{21}=4/17\) and obtains

\[
b'_2=b_2-\frac4{17}b_1=\left(-\frac4{17},\frac1{17}\right)\notin R^2.
\tag{4a}
\]

The input has \(C=1\). In coefficient norm the non-module vector has length \(1/\sqrt{17}\), whereas \(\lambda_1(R^2)=1\). Multiplying \(b'_2\) by any ring **unit** cannot restore membership in \(R^2\), since that would require the unit to be divisible by \(17\). In fact the correct line intersection is \(M\cap Kb'_2=R(-4,1)=17R\,b'_2\). Algorithm 1's Phase 2 instead runs its short-generator routine on \(R b'_2\), omitting this multiplier ideal. This is a second, implementation-level manifestation of the missing glue: its line candidate need not be a vector of the original module at all.

## 2. The determinant generator does not contain the module direction

Part IV Algorithm 1 explicitly outputs a short generator \(g_0\) of \((\det B)\), not a vector in the input module. For the whole family \(M_a\), this ideal is \((q)\), independent of \(a\). The missing step is a **direction-preserving lift** from an ideal generator back to a short module vector. Part II's proposed line selection does not supply that lift because of (1)–(4).

This is an information-loss statement about the stated interface, not an impossibility theorem for algorithms retaining the full basis \(B\). For example, \(M_0\cap M_1=qR^2\), while \(M_0\) contains \((1,0)\) and \(M_1\) contains \((1,1)\). A vector selected from the common determinant ideal alone cannot represent both short directions.

## 3. The tower PIP base case and finite HSP group fail exactly

Part IV Algorithm 2, base case \(L=3\), calls \(\xi_3=\zeta_8+\zeta_8^{-1}=\sqrt2\) a unit and claims every input ideal \(I_3\) can be written \((\xi_3^e)\). But \(|N_{\mathbb Q(\zeta_8)/\mathbb Q}(\sqrt2)|=4\), so \(\sqrt2\) is not a unit. Already \(I_3=(3)\) has ideal norm \(3^4=81\) and cannot equal \((\sqrt2)^e\) for any integer \(e\). The actual simple real unit is \(1+\sqrt2\), but substituting a unit cannot generate arbitrary nonunit ideals either. Thus the stated induction has no valid base case.

At \(L=4\), the same algorithm chooses \(G_L=(\mathbb Z/2^{b_L}\mathbb Z)^{\Delta r_L}\) and defines its alleged HSP oracle by exponentiating cyclotomic units modulo an ideal. This is a homomorphism on the stated group only if every chosen unit has order dividing \(2^{b_L}\) modulo that ideal. The paper does not establish this, and one of its **specified** level-4 units gives a direct counterexample.

Write \(R_4=\mathbb Z[X]/(X^8+1)\) with \(X=\zeta_{16}\). The selected unit with \(a=7\) is

\[
\xi_7=\frac{\sin(7\pi/16)}{\sin(\pi/16)}
=\sum_{j=-3}^{3}X^j
=1+X+X^2+X^3-X^5-X^6-X^7.
\]

In \(R_4/(5)\), exact polynomial multiplication gives

\[
\xi_7^{13}=3,\qquad \xi_7^{26}=-1,\qquad
\xi_7^{52}=1,\qquad \xi_7^4\ne1.
\tag{5}
\]

Its order is exactly \(52=4\cdot13\). Hence \(\xi_7^{2^b}\ne1\pmod5\) for **every** \(b\). Taking the valid principal input ideal \(I=(5)\) gives a relative norm ideal \((25)\); failure modulo \((5)\) implies failure modulo \((25)\). Choosing canonical representatives \(0,\ldots,2^{b_L}-1\) still defines a set function, but not the required group homomorphism or hidden-subgroup promise. Its Fourier measurement cannot be asserted to land in \(H_L^\perp\) by the cited HSP argument.

The same defect occurs at the ML-KEM modulus \(q=3329\), not just at the small test modulus. The map \(R_4/(3329)\to\mathbb F_{3329}\) given by \(X\mapsto2699\) is valid because \(2699^8=-1\pmod{3329}\). It sends \(\xi_7\) to \(183\), for which \(183^{104}=-1\), \(183^{208}=1\), and \(183^{16}\ne1\pmod{3329}\). Thus this selected unit has order \(208=16\cdot13\) in that CRT component. No power-of-two exponent gives a period there. Taking \(I=(3329)\) and its norm ideal \((3329^2)\) leaves the defect intact.

Using a group exponent divisible by the actual unit orders might repair this particular periodicity defect, but requires a new order computation and complexity proof. Neither that repair nor the base-case repair supplies the missing module-direction lift.

## 4. Consequence for the polynomial Ring-LWE objective

The cited preprints do not currently give a verified polynomial-time Ring-LWE algorithm: the module decomposition, tower PIP, and final lift each need a corrected proof. In particular, a short determinant-ideal generator for a \(q\)-ary Ring-LWE graph lattice is just a short generator of \((q)\), which is already known and does not recover the secret.

The constructive research target exposed by (2) is sharper than merely shortening principal ideals: find, in polynomial time, a short vector in a **nonzero glue class** of \(M_a/(M_a\cap L_1\oplus M_a\cap L_2)\), or prove a different basis transformation controls that quotient while preserving the Ring-LWE decoding threshold. The quotient has \(D^N\) elements in the displayed family, but its size alone is not a hardness proof.

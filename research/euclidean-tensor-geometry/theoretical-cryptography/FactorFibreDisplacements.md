# Fibre-independent displacements after joint Gaussian elimination

[Triangular pencil symmetries](FactorTriangularPencilGroup.md) are affine maps on the original summation variables and keep its nonconstant coefficients affine in the multipliers. After exact Gaussian elimination, the coupled affine support may expose more symmetries, and their scalar signs can be **quadratic** rather than affine in the remaining multipliers. The theorem here finds an entire such displacement space by linear algebra and splits a genuine signed echo into independent conditional pieces. It is not a universal bound on the remaining quotient.

## 1. Eliminate a quadratic subspace jointly with its multiplier dependence

Start from a pencil
\[
 \beta=\Gamma\,\mathbb E_{\lambda,x}(-1)^{q_\lambda(x)},\qquad
 q_\lambda(x)=Q(x)+\lambda\cdot P(x)+\chi(\lambda),
\]
where \(Q,P_i\) have degree at most two in \(x\), and \(\chi\) can include a multiplier chirp from earlier reductions. Assume the full polynomial is cubic-or-less. Take the common polar radical \(R=\bigcap_i\ker B_{P_i}\) and write \(x=x_0+y\) with \(y\in R\). Because the \(P_i\) polar pairings with \(R\) vanish, their \(y\)-dependence is linear, and its coefficients are affine in \(\lambda\). The terms of \(Q\) involving \(y\) also have affine coefficients in the jointly retained \(x_0,\lambda\).

Split \(B_Q|_R\) into \(u\) pairs and its radical, exactly as in [Clifford elimination](FactorLocalKernelCancellation.md). Nondegenerate pairs contribute \(2^{-u}\) to the *normalized* average and a quadratic signed correction in \((x_0,\lambda)\). The radical gives joint affine constraints in \((x_0,\lambda)\). An inconsistent constraint means zero; otherwise restrict to this affine space, paying \(2^{-c}\) for codimension \(c\) in the retained joint domain. Using the projection to \(\lambda\), choose affine coordinates \((\lambda',z)\) on the solution space, with the \(z\)'s a basis of the fibre kernel of that projection. The resulting scalar has form
\[
       \beta=\Gamma\,2^{-u-c}\,
                  \mathbb E_{\lambda',z}(-1)^{\phi(\lambda',z)}. \tag{1}
\]
Here the full phase \(\phi\) is cubic-or-less, and conditional on \(\lambda'\) it has degree at most two in \(z\), since the old multipliers are then fixed. Affine sections need not keep the terms involving only \(\lambda'\) quadratic. No extra factor may be assigned to a particular multiplier without tracking the full affine codimension. This exact polynomial-time Gaussian step applies, in particular, to the sparse physical echo of [normalized quadratic aggregation](FactorEchoQuadraticAggregation.md).

## 2. Detect all fibre-independent displacements by linear algebra

Work now with the cubic \(\phi\) on \(V=\Lambda\oplus Z\), where \(Z\) is the Gaussian fibre direction space. For \(d\in V\) write \(\Delta_d\phi(v)=\phi(v+d)+\phi(v)\) and let \(T\) be its trilinear third polarization. Define
\[
 D=\{d:\Delta_d\phi\text{ depends only on the multiplier coordinate}\}.
\]
The following two linear computations find \(D\) exactly.

First require \(T(d,z,w)=0\) for all basis \(z\in Z,w\in V\). These linear equations eliminate the linear-in-\(v\) part of the affine function \(\Delta_z\Delta_d\phi(v)\). For each basis \(z\) the remaining constant condition is
\[
              \phi(d+z)+\phi(d)+\phi(z)+\phi(0)=0.             \tag{2}
\]
On the already determined linear nullspace, the left side of (2) is linear in \(d\): its quadratic polar at \(d_1,d_2\) is \(T(z,d_1,d_2)=0\) by the first equations, and its value at \(d=0\) is zero. Thus its kernel is obtained by testing a basis, not by solving nonlinear equations. A displacement in the resulting space satisfies \(\Delta_z\Delta_d\phi\equiv0\) for basis \(z\), exactly the asserted independence. This completeness is for **joint displacements after the affine change of domain**, not general coordinate permutations or all congruences.

Let \(p\) be the projection rank of \(D\) on \(\Lambda\). Choose a basis of \(D\) including \(p\) independent multiplier projections and a basis of the remaining hidden fibre directions. Extend it by multiplier-complement directions, then enough original fibre directions to obtain coordinates \((s,t,z')\). Thus \(s\) indexes \(D\), \(t\) has dimension \(\dim\Lambda-p\), and the old multiplier coordinate depends only on \(s,t\). The complete phase decomposes exactly as
\[
                    \phi=A(s,t)+B(t,z').                      \tag{3}
\]
Indeed each derivative in an \(s\) variable is independent of \(z'\). In the unique Boolean multilinear representation this means no monomial contains both kinds of variable. One can assign terms involving no \(s\) to \(B\), so \(A(0,t)=0\). The remaining \(B\) is conditionally quadratic in \(z'\) because the multiplier value for \(s=0\) is fixed by \(t\).

If \(T|_{D\times D\times D}=0\), another direct coefficient test, \(A\) is conditionally quadratic in \(s\) at each fixed \(t\). Then the *normalized signed* scalar in (1) needs just two binary Gauss sums per \(t\), not one per original multiplier: deterministic bit time \(2^{\dim\Lambda-p}\operatorname{poly}(\dim V)\). One may use any identified subspace of \(D\) satisfying this condition when all of \(D\) does not. This theorem does not require that all changes have affine scalar phase as in the earlier pencil translations.

## 3. Constant conditional polar; exact additional scale reduction

A stronger checked condition \(T(D,D,V)=0\) makes the \(s\)-polar independent of the remaining \(t\). Let it have rank \(2u'\). In a fixed symplectic basis, linear coefficients of \(s\) are now quadratic functions of \(t\). Averaging over the \(u'\) nondegenerate pairs produces the phase correction \(R_4(t)\) of degree at most four (products of two quadratic coefficients), and exact magnitude \(2^{-u'}\). The radical conditions are specified quadratic equations \(J_i(t)=0\), which need not all be affine. Thus there is an exact identity
\[
    \beta=\Gamma\,2^{-u-c-u'}\,
       \mathbb E_{t,z'} (-1)^{B(t,z')+R_4(t)}
                                    1_{\{J_i(t)=0\;\forall i\}}. \tag{4}
\]
Affine conditions can be restricted first, reducing the scale further by their exact measure factor. Otherwise expressing the indicators as an **average** over binary characters introduces a new term \(\sum_j e_jJ_j(t)\) of degree at most three, without any inverse probability prefactor. The resulting unweighted Boolean phase has degree at most four. Consequently the explicit bounded-degree generators of [Viola](https://eccc.weizmann.ac.il/eccc-reports/2007/TR07-132/index.html) apply at physical error \(\epsilon\) in polynomial time if \(|\Gamma|2^{-u-c-u'}\) and inverse requested error are polynomial; use ordinary-bias accuracy \(\epsilon/(|\Gamma|2^{-u-c-u'})\). This is only a sufficient condition. The quartic reformulation does not create a general decision-gap estimate by itself.

A strict example of the extra structure is
\[
 \phi=s_1s_2+s_1t_1t_2+s_2t_3t_4+\sum_{i=1}^4 t_i z_{i,1} z_{i,2}.
\]
Here \(D\) is exactly the span of \(s_1,s_2\): shifting any \(t_i\) creates a \(z\)-quadratic derivative and any nonzero \(z\) shift creates a mixed derivative. Neither nonzero direction of that plane is a common cubic radical, and its derivatives need not be affine in the multipliers. The fixed rank-two \(s\)-polar gives \(\tfrac12(-1)^{t_1t_2t_3t_4}\) on summation, a genuinely quartic sign. The \(z\)-sum gives \(2^{-\mathrm{wt}(t)}\), and the normalized value is
\[
                    \tfrac12\big((3/4)^4-2/256\big)=79/512.
\]
It arises by the previous joint-elimination procedure from a pencil: introduce copies \(x_i\) and helper bits \(y_i\), replace \(t_1t_2,t_3t_4\) in the \(s\)-terms by \(x_1x_2,x_3x_4\), and add \(\sum y_i(x_i+t_i)\). The helpers impose \(x_i=t_i\), with earlier exact factor \(2^{-4}\). Its variable \(x,z\) quadratic parts are disjoint optional edges; the \(s_1s_2\) term is a known multiplier chirp. This is an algebraic residual example, not a claim that a particular physical echo has this exact residual.

## Replay and scope

`python3 verify_factor_fibre_displacements.py` uses the neighboring exact helpers. It checks the complete displacement space against direct evaluation on 96 small cubics, the joint normalization and two-Gauss decomposition on 70 exact physical echoes (12 had a removed nonzero multiplier dimension for the chosen split), and the quartic correction and its exact value on the algebraic example. The new movement is discovering these directions *after* joint affine restrictions and proving separation even when every nonzero useful displacement has a quadratic sign. The old quadratic Gauss identity and ordinary bounded-degree pseudorandom generator are not claimed new. None of this proves that arbitrary BQP instances admit enough displacements or low enough effective scale.

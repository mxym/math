# Recovering bounded-degree physical pivot sections by linear algebra

A pointwise solvable pivot system need not have a globally narrow dependency graph, a joint-nilpotent coefficient algebra, or a supplied inverse. For a parameterized binary matrix \(A(z)\) of fixed Boolean degree, the largest constant output space admitting a preimage of any prescribed fixed degree can be found by deterministic coefficient linear algebra. A section of dimension \(k\) pays exactly \(2^{-k}\) in the signed path calculation, **without** choosing a low-degree complementary basis and without assuming a unique solution of the remaining equations. This extends the earlier pivot certificates to some unbounded cyclic blocks, while retaining physical precision.

An explicit uniform Clifford+CCZ constant-gap example below has growing irreducible normalized pencil blocks in the stated chart. No constant row and column basis choices make them small triangular blocks, and its joint-nilpotent quotient is zero. Nevertheless an affine-in-the-parameters inverse is recovered by the section method and pays the entire remaining physical normalizer. This is not a compiler for arbitrary BQP.

## 1. Degree-bounded sections, including partial ones

Work in the Boolean ring on the exposed word \(z\), with each \(z_i^2=z_i\), and let \(A(z)\in\mathbb F_2^{m\times n}\) and \(b(z)\in\mathbb F_2^m\) be given by explicit ANFs. For a fixed bound \(D\), define
\[
 U_D=\{u\in\mathbb F_2^m:
     \text{there is a vector ANF }v(z),\ \deg v\le D,\ A(z)v(z)=u\}.
 \tag{1}
\]
To construct \(U_D\), write independent unknown coefficients for \(v\) and impose that every nonconstant coefficient of \(A v\) is zero. This is one binary linear system, not a nonlinear search over parameter values: the matrix coefficients of \(A\) are already known, and Boolean multiplication only unions monomial supports. On the kernel of that system take the rank of the map to the constant coefficient of \(A v\). Retain polynomial preimages of a basis of its image. In particular a fixed-degree inverse of an everywhere nonsingular square matrix is recognized and reconstructed by the special case \(\dim U_D=m=n\). The cost is polynomial bit time for fixed input degree and \(D\), including when the number of \(z\)'s grows. This is a maximality statement precisely for **constant output** sections at the specified degree; it does not assert easy inverse computation at unbounded degree.

Write \(C\) for the matrix of the \(k=\dim U_D\) constant basis columns, \(R(z)\) for their chosen polynomial lifts, and choose constant row maps \(P,Q\) such that \(PC=I_k\) and \(\ker Q=U_D\). Take \(w\) uniform in the full \(n\)-bit input space and set
\[
 x(z,w)=w+R(z)P\bigl(A(z)w+b(z)\bigr).
 \tag{2}
\]
Because \(A(z)R(z)=C\), one has \(PA(z)x=Pb(z)\). The linear part \(I+RPA\) is the projection onto \(\ker PA\) along \(\operatorname{im}R\); it has rank \(n-k\) at every \(z\). Thus (2) is uniform on the desired affine fibre with exactly \(2^k\) preimages per point. The residual constraints are \(QA(z)w=Qb(z)\), since the correction lies in the lifted constant space and the map \(Q\) kills its image. This gives an exact signed identity for any \(\varphi\):
\[
 \mathbb E_x\left[\varphi(z,x)1_{\{A(z)x=b(z)\}}\right]
   =2^{-k}\mathbb E_w\left[\varphi(z,x(z,w))1_{\{QA(z)w=Qb(z)\}}\right].
 \tag{3}
\]
Any other consistency bits or signs in the original integrand are evaluated after the same substitution. No weighting by the relative sizes of parameter fibres is assumed.

If a fixed **row projection** \(P\) is given in advance, one can instead solve \(PA(z)R(z)=I\) directly by the same coefficient method. Equation (2) still pays the number of projected rows; now the residual constraints are evaluated at \(x(z,w)\), not necessarily unchanged on \(w\). This can beat the largest constant-output section: a column \(A(z)=(1,z)^\mathsf T\) has no nonzero constant-output section, but selecting its first row pays one bit. We do not optimize over unknown \(P\)'s.

In a physical path expression \(\Gamma\,\mathbb E_{z,x}[\cdots]\), the new factor is exactly \(\Gamma 2^{-k}\). All phases and surviving consistency polynomials have fixed degree when the original degrees and the section degree are fixed. For bounded polynomial numerical scale \(|\Gamma|2^{-k}\), [Viola's fixed-degree generator](https://eccc.weizmann.ac.il/report/2007/132/download/) gives deterministic physical additive approximation by seed enumeration, as in the previous two-sided certificate. For any number of final consistency bits, use the character identity for their simultaneous vanishing to bound error by one generator tolerance, and test all of them directly on each seed. This does not replace physical precision by raw-bias precision.

## 2. A degree-one inverse with no small constant triangular chart

Let \(K=\mathbb F_{2^d}\), \(d\ge4\). Choose \(\nu\in K\) of degree \(d\) over \(\mathbb F_2\) with absolute trace 1, set \(\mu=\nu^{-1}\), and write \(M\) for multiplication by \(\mu\) in any binary basis. Such a \(\nu\) exists: the trace-one half has \(2^{d-1}\) elements, and all proper subfields together have at most \(\sum_{i=1}^{\lfloor d/2\rfloor}2^i<2^{d-1}\). This count may overcount the subfields and is still strict. For one independent Boolean selector \(z\), consider two \(d\)-bit pivots \(Y,X\) with equations
\[
 Y=\phi+zX,\qquad X=\psi+(1+z)MY .
 \tag{4}
\]
The actual inverse is affine in \(z\):
\[
 Y=\phi+z\psi,\qquad X=\psi+(1+z)M\phi ,
\]
since \(z(1+z)=0\). In particular it is recognized by (1) with \(D=1\) even if the input and equation coordinates have been uniformly mixed by dense constant matrices.

The coefficient pencil is \(A_0+zA_1\), where
\[
 A_0=\begin{pmatrix}I&0\\M&I\end{pmatrix},\qquad
 A_0^{-1}A_1=\begin{pmatrix}0&I\\M&M\end{pmatrix}.
\]
The latter acts on \(K^2\) with irreducible quadratic characteristic polynomial \(x^2+\mu x+\mu\) over \(K\). Indeed rescaling \(x=\mu y\) gives \(y^2+y=\nu\); the image of \(y\mapsto y^2+y\) is the trace-zero hyperplane. If \(\alpha\) is a root, then \(\mu=\alpha^2/(\alpha+1)\); hence \(\mathbb F_2(\alpha)\) contains \(K\), and is the degree-\(2d\) extension. The normalized coefficient is consequently a simple multiplication operator over \(\mathbb F_2\): no proper nonzero invariant binary subspace exists.

For independently switched direct sums of these blocks, each normalized selector coefficient acts as an invertible irreducible operator on its own \(2d\)-block and zero on the others. A suitable positive power is the projection to that block, so any common invariant subspace splits across the blocks and within each block is zero or full. A constant row and column change making the full pencil simultaneously block triangular would yield a common invariant flag for the normalized coefficients, by first inverting the transformed constant matrix. Such a flag must have a jump of at least \(2d\) (in fact every nontrivial change is a sum of whole blocks). Thus the [bounded cyclic block solver](FactorCyclicPhysicalPivots.md) cannot use an everywhere constant size triangular pencil reparametrization here as \(d\) grows. Also, the normalized coefficient images span all pivot coordinates, so the [joint-nilpotent quotient](FactorNonlinearNilpotentQuotient.md) is zero. These are comparisons for the stated constant linear chart, not obstructions to every nonlinear change, symbolic solver, or separate treatment of a particular selector.

## 3. A uniform constant-gap physical family with growing blocks

Use the \(M_{\rm mod}\) 12-bit modules, variable names, local \(f_0,f_1,g_0,g_1\), and bilinear kernel of the [two-sided gap construction](FactorTwoSidedPhysicalPivots.md). Omit its special defect. Arrange its \(3M_{\rm mod}\) coordinate positions into \(J\) groups of size \(d\). In each group use one left selector \(z\) and one right selector \(w\), tied by the two extra bits per side and phase/pairing \(\ell z+\rho w+\ell w+z\rho\) described in the [independent selector model](FactorCyclicPhysicalPivots.md). Use two more such selector pairs for the macro switch: the tied macro bits \(t_1,t_2\) have \(T=t_1t_2\) on the left and the matching switch \(S=s_1s_2\) on the right. Put \((1+T)f_0+T f_1\) and \((1+S)g_0+Sg_1\) in every module. Add the left marker \(\vartheta(1+T)A_{\rm first}\), where \(\vartheta=0\) or 1. In a group, in addition to selector ties, add the following phase terms, using column notation for the group words:
\[
 \begin{aligned}
 &\text{left: } U^\mathsf T(zX)+(1+T)(1+z) B^\mathsf T M A,\\
 &\text{right: } V^\mathsf T((1+w)MY)+(1+S)w\, C^\mathsf T D .
 \end{aligned}
\]
All lowercase circuit phase data are explicit Boolean coordinate combinations as in the earlier construction; here \(A,B,C,D\) are its four lists of free data bits, not the matrix pencil. The written degree is at most five and each such sign has a uniform clean-scratch Clifford+CCZ implementation. The total Hadamard pairing is nondegenerate on \(n=12M_{\rm mod}+2J+4\) wires before the clean phase scratch.

Average the \(J+2\) left selector multipliers to tie all corresponding flags; the right selector-scratch signs cancel. Average the \(3M_{\rm mod}\) left and \(3M_{\rm mod}\) right ordinary multipliers. Their constraints are exactly (4), group by group, with
\(\phi=(1+T)A+T(A\odot B)\) and \(\psi=(1+T)D+T(C\odot D)\).
The ordinary group matrix is affine in its independent \(z\); using its degree-one inverse or the section search pays \(6M_{\rm mod}\) bits in addition to the tied flags. The total \(6M_{\rm mod}+J+2=n/2\) pays the entire Hadamard multiplier. No selector is measured or postselected.

In the \(T=0\) sector the solutions are \(Y=A+zD,\ X=D+(1+z)M A\). Their substituted \(Y^\mathsf T C+X^\mathsf T B\) cancels the original cross term \(A^\mathsf T C+B^\mathsf T D\) plus exactly the two added quadratic corrections. Thus the sector amplitude is 1 for \(\vartheta=0\) and 0 for \(\vartheta=1\) by the remaining balanced marker. In the \(T=1\) sector the same signed mean \(a\in[-1,1]\) appears for both choices, since the marker is off. Two independent uniform macro bits make the real amplitudes \(\frac34+\frac14 a\) and \(\frac14a\), respectively. The first is at least \(1/2\) and the absolute second is at most \(1/4\). Four independent all-zero tests followed by OR acceptance then give YES probability at least \(175/256>2/3\) and NO probability at most \(1/4<1/3\). These inequalities apply to the physical normalized circuit, not to a factorized bias assumed to equal it.

For arbitrarily large blocks and arbitrarily many independent selectors, one uniform choice is \(M_{\rm mod}=d2^d,\ J=3\,2^d\). Find an irreducible \(d\)-degree polynomial by deterministic enumeration and a standard polynomial gcd irreducibility test, then enumerate \(K\) for a trace-one degree-\(d\) \(\nu\). Since \(2^d\) is polynomial in circuit width on this family, all compilation is uniform polynomial time. The old one-sided obstruction also remains in this written representation: in either phase the pure selector-scratch variables pair only with the flags. If an affine-in direction space has flag projection rank \(h\), at most \(J+2-h\) independent pure scratch directions can lie in it. With all flag directions fixed and at base points \(T=1,z=0\), the data cubic top is \(4M_{\rm mod}\) disjoint triple volumes, so a double-isotropic projected data space has dimension at most \(4M_{\rm mod}\). Adding all parts gives at most \(4M_{\rm mod}+J+2<n/2\), a linear deficiency.

## Replay and scope

Run `python3 verify_factor_physical_polynomial_sections.py` in normal mode. It compares the maximum section with exhaustive coefficient enumeration in 60 small rectangular systems, tests signed fibre weights and incomplete projections, checks irreducible normalized pencil examples of dimensions 8, 10 and 12, and verifies 480 exact field-coordinate substitutions of the physical cancellations. The main proof concerns low-degree sections and an explicit restricted return-circuit family. It does not justify low-degree sections, suitable affine-in charts, or polynomial numerical scale for arbitrary BQP.

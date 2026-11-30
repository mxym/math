# Signed affine-orbit pruning for cubic readouts and quadratic echo pencils

These are two techniques for certifying that a collection of terms makes an **exact signed zero contribution**, plus a rank witness when exact elimination is not available. They supplement [local kernel cancellation](FactorLocalKernelCancellation.md) and [normalized echo aggregation](FactorEchoQuadraticAggregation.md); they do not guarantee a generic polynomial or small-error contraction.

## 1. Monitor descriptor rank, not the number of touched cubics

Use the notation of [local kernel cancellation](FactorLocalKernelCancellation.md), with affine guard \(E\), monitored triples \(J\), descriptor \(z(a)=(a_J,(b+Ba)_J)\), and monitored direction space \(L_J\). Put \(\rho=\operatorname{affdim}z(E)\), let \(D\) be the direction image of \(L_J\) on \(z\), and let \(K\) be its kernel there. Outside \(J\) the local terms do not change under \(L_J\). For \(\ell\in K\), also \(B\ell=0\) and the descriptor does not change at all. Thus \(q(\ell)=Q(\ell)+Q(0)\) acts as a linear sign character on \(K\). If it is nonzero the whole affine cell \(E\) cancels. All these spaces and the character test are binary Gaussian elimination.

Otherwise pick a linear lift \(d\mapsto u_d\in L_J\) of \(D\). For a descriptor \(z_0=(a_J,w_J)\) at the start of an orbit of \(D\) on \(z(E)\), compute
\[
 F(z_0)=\sum_{d\in D}(-1)^{q(u_d)+(Bu_d)_J\cdot a_J}
                       \prod_{e\in J}L_e(z_{0,e}+d_e).          \tag{1}
\]
For any \(a\in E\) with descriptor \(z_0\), this equals its entire \(L_J\)-coset's contribution after factoring out the common outside product, the initial quadratic sign, and the multiplicity \(2^{\dim K}\). This follows by writing each direction uniquely as \(u_d+k\) and using \(B k=0,\ q(k)=0\). Moving the starting descriptor by \(d_1\) merely reindexes the same signed sum and multiplies (1) by the sign from \(u_{d_1}\), independent of all other coordinates. In particular the zero condition is invariant over the whole orbit. If (1) vanishes, its **entire affine preimage** in \(E\) can be dropped without any enumeration of outside keys. Nonzero values also give an exact weight on representatives modulo \(L_J\).

There are \(2^{\rho-\dim D}\) descriptor orbits, each needing \(2^{\dim D}\) summands to test. Thus the total time given \(E,J\) is \(2^\rho\operatorname{poly}(n)\), not exponential in \(|J|\). This need not efficiently find a useful guard or monitored set. Use the bounded-touch discovery from the predecessor when applicable, or test given large sets of low descriptor rank.

To see why the parameter differs, take \(r\) disjoint CCZ triples \((p_j,u_j,v_j)\) with two extra bits \(t,s\) and quadratic \(Q=t\sum_j u_j+s\sum_j v_j\). In an affine guard fix each \(a\) triple to \((1,0,0)\), allow \(a_t,a_s\) freely, and take \(b=0\); all noncubic \(w\) vanish. Then \(w\) on every triple is \((0,a_t,a_s)\), so descriptor dimension is two even for arbitrarily many monitored triples. For odd \(r\), the guard \(a_s=1\) cancels by flipping \(a_t\); the direction touches all \(r\) triples. This is an algebraic guard example, not a claim that this particular guard appears in every physical compiler.

## 2. Exact sign cancellation on multiplier cells

Write the quadratic pencil of the echo as \(q_\lambda(x)=q_0(x)+\sum\lambda_jP_j(x)\). The \(P_j\)'s are taken independent modulo constant polynomials, as they are after the affine quotient in the predecessor. Let \(C\) be an affine multiplier cell and \(F\) an affine involution on the summation variables \(x\). Reparameterize \(C\) by free multiplier coordinates \(\mu\). For fixed \(F\), test for an affine map \(\pi:C\to C\) with
\[
 q_{\pi(\lambda)}(F x)=q_\lambda(x)+h(\lambda),                 \tag{2}
\]
where \(h\) is an affine constant-in-\(x\) function. This involves only linear solves on the coefficients of the nonconstant \(x\)-monomials: solve for the multiplier image of the origin, and for each direction column, using the transformed \(P_j(Fx)\)'s. Compare constants afterwards to get \(h\). If the solve succeeds, \(\pi\) is unique and invertible because the pencil is injective modulo constants and \(F\) is invertible. Applying (2) twice shows \(\pi^2=I\) and \(h(\pi\lambda)=h(\lambda)\).

For \(\lambda\in C\cap\{h=1\}\), the Gauss values of \(\lambda,\pi(\lambda)\) have opposite signs because \(F\) permutes the \(x\)-sum. Fixed points individually vanish. Hence this **entire affine portion** contributes zero in the physical echo, with no rank requirement and no amplification error. One may search over involutions supported on a fixed number of coordinates (reading and writing only those coordinates) in \(n^{O(d)}2^{O(d^2)}\) time for support at most \(d\), checking (2) with coefficient solves. A supplied large-support \(F\) is itself easy to verify.

A three-bit illustration with opposite nonzero Gauss values uses
\[
 q_0=x_1x_2+x_2x_3,\qquad P_1=x_1x_3+x_1+x_2+x_3,\qquad
 F(x)=(x_1,x_2+x_1+1,x_3+1).
\]
Then \(F^2=I\) and \(q_{\lambda+1}(Fx)=q_\lambda(x)+1\). The two Gauss values are \(+1/2,-1/2\). Adjoin any number of untouched quadratic terms on other coordinates: all multiplier pairs still cancel. This is a concrete pencil example, not an assertion of physical circuit realizability for the arbitrary added terms.

### A polynomial shear search without enumerating the support of \(F\)

Here is a second discovery rule for one multiplier flip. Suppose the chosen \(P_i=\ell m+p+c\) where \(\ell,m,p\) are binary linear forms, and \(c\) a constant. Write \(Q=q_0\), \(B_Q\) its polar, and \(\bar Q(v)=Q(v)+Q(0)\). Compute the common direction space \(V\) of translations preserving every \(P_j(x)\) identically. First intersect their polar kernels, then impose the vanishing of their constant derivatives there, which are linear conditions on this joint kernel.

Seek \(v_0,v_1\in V\cap\ker\ell\cap\ker m\) and \(\delta\in\mathbb F_2\) such that
\[
 B_Qv_1=m+\delta\ell,\qquad
 B_Qv_0=p+(\bar Q(v_1)+\delta)\ell,\qquad
 \bar Q(v_0)=c+1 .
\]
The search is polynomial: for each choice of \(\delta,\bar Q(v_1)\), solve the two affine linear systems, and test the nominated quadratic value on each affine solution space. A nonconstant quadratic on a binary affine space attains both values; checking the origin, individual basis vectors and basis pairs also finds a witness. The map \(F(x)=x+v_0+\ell(x)v_1\) is an involution, preserves every \(P_j\), and satisfies \(Q(Fx)+Q(x)=P_i(x)+1\). Indeed the mixed constant \(B_Q(v_0,v_1)=m(v_0)+\delta\ell(v_0)\) vanishes, and \(\ell(x)^2=\ell(x)\). Thus the whole pencil splits into cancelling pairs under \(\lambda\mapsto\lambda+e_i\).

For an example with the fixed-path plus matching-edge shape, let \(Q=xz+yw+pu+qv+z\) and \(P_i=pq+x+y\) in eight distinct variables. Take \(v_0\) flipping \(z,w\) and \(v_1\) flipping \(u\), with \(\ell=q,m=p\). This discovers the same exact signed cancellation with an optional edge joining two distinct fixed paths. There is no assumption that a shear satisfying the equations exists for arbitrary input.

## 3. A robust rank witness, and the limitation of rank-only tails

On an affine multiplier cell, consider a specified principal submatrix of the alternating pencil. Build its union graph: an edge is present if its affine entry is nonzero for *some* multiplier in the cell. Suppose this union graph admits a unique perfect matching and every edge of that matching is fixed to one throughout. Then the submatrix is nonsingular for *every* member of the cell. Indeed the determinant of an alternating matrix over \(\mathbb F_2\) is the square of its matching Pfaffian. Directly in the determinant expansion, permutations with a cycle of length at least three cancel with the reversed first such cycle; only products from disjoint two-cycles remain. Every point of the cell retains the unique perfect matching with value one. Uniqueness can be checked by deleting each matching edge in turn and finding a maximum matching ([Edmonds](https://doi.org/10.4153/CJM-1965-045-4)); on paths or other leaf-strippable instances simple forced-edge reduction suffices. This proves a rank lower bound for the rank-tail certificate beyond literally constant submatrices. A four-vertex path with fixed end edges and a variable middle edge is the smallest instance.

There is still an intrinsic limit to using only rank upper bounds on magnitudes in the raw padded echo. Let \(r\) be the original number of cubic events, \(d\) the number of wires with a Hadamard, \(N=H_{\rm tot}-d\), and \(s\) the number of affine restrictions removed from the \(N-r\) retained \(x\) variables by the predecessor. For an omitted multiplier fraction \(\theta\), the numerical right-hand side of that rank-only bound is at least
\[
 \theta\,2^{N-H_{\rm tot}/2-s-(N-r-s)/2}
      =\theta\,2^{(r-d-s)/2},
\]
because even the maximal possible polar rank is \(N-r-s\). This is a lower bound on **the certificate size of the error bar**, not on the true physical error. When \(r-d-s\) is large, rank-only omission of a fixed fraction cannot certify small error even if every omitted quadratic has full rank. Exact zero tests or **signed** aggregation, as in §2, may still delete those terms with no error. The inequality makes no complexity-separation claim.

## Replay

`python3 verify_factor_signed_orbit_pencils.py` with the neighboring exact helpers checks 1,838 descriptor orbits, a 65-triple guard, a coefficient-verified symmetry over 32 multiplier coordinates, the optional-edge shear search, and 255 full-rank matrices in variable-path cells. The known Gaussian and determinant identities are not new; the certificate statements identify what can be checked and combined without assigning small magnitudes to large cancelling physical contributions.

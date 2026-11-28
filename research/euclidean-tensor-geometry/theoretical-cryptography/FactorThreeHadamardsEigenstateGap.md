# Three Hadamards are the exact eigenstate-gap hardness threshold

The **exact eigenstate-gap test** for an explicit reversible-classical-plus-H circuit asks whether its acceptance operator on its designated quantum input register has all eigenvalues in [0,1/4] ∪ [3/4,1]. Work qubits outside that register start at zero. The test does not ask whether the expected acceptance is gapped on *all superpositions*, and does not promise an inverse-polynomial distance of an eigenvalue from a threshold.

**Theorem.** For a fixed budget h of Hadamard gates the test is trivial at h=0, coNP-complete at h=1,2, and PSPACE-complete at every h≥3. The lower bound at h=3 uses three individual Hadamards, reversible classical gates, and one output bit indicating acceptance. It does not use an oracle or any approximation.

The h≤2 and general upper bounds are proved in [the four-H theorem](./FactorFourHadamardsEigenstateGap.md) and [the general gap work](./FactorGlobalAcceptanceGap.md); see the latter also for the addressed reversible clock. This manuscript closes the previously open h=3 case. The principal-angle identity used below is standard; see for example [Childs, Quantum Algorithms, lecture 16](https://www.math.uwaterloo.ca/~amchilds/teaching/w13/l16.pdf). The exact all-state expectation variant continues to have the different [four/five boundary](./FactorFiveHadamardsSharpGlobalGap.md). Nothing here gives P=BQP or P≠BQP.

## 1. Two coordinate Hadamard reflections with three gates

Two real symmetric involutions A and B will each be assembled by applying H on each of the pairs in an explicitly addressed perfect matching of computational basis labels. The two labels in a pair are ordered; swapping their order conjugates H by X on that direction. **Each entire matching reflection requires just one physical H gate**: a reversible permutation of the computational basis labels identifies the pair and places its direction in a single designated bit. Apply H there, then undo the permutation.

Prepare one clean selector in |+⟩ using H, apply A when the selector is zero and B when it is one, and apply H to the selector again. Accept when that bit is zero. To do the selector operation, condition the *classical permutation* on the selector, use the one unconditional direction H, then undo the conditional permutation. This is not an extra controlled-H operation. The accepted amplitude operator is K=(A+B)/2 and the acceptance operator is K².

Write P=(I+A)/2 and Q=(I+B)/2 for the positive-eigenspace projections, with cross-overlap matrix C between orthonormal bases of their ranges. The eigenvalues of K² in (0,1), as a multiset, are precisely the non-endpoint squared singular values of C, each appearing twice. This is the two-projection principal angle decomposition. Indeed if x∈ran P satisfies PQP x=σ²x with 0<σ<1, take y=Qx/σ. Then Qx=σ y and Py=σ x, so K=P+Q−I acts by sending x to σ y and y to σ x. The constructed pair planes for an orthonormal compression eigenbasis are mutually orthogonal, and on their remaining orthogonal complement the projections commute. Only endpoints 0 and 1 occur on the latter complement. Thus it suffices to count overlap eigenvalues in (1/4,3/4).

## 2. The marked cycle

Let a cyclically ordered list of sites i have two physical coordinates e_i,o_i at each site. The A matching pairs e_i with o_i; the B matching pairs e_i with o_(i−1), using cyclic indices. Put
```
s = sqrt(2),   h=(2+s)/4,   l=(2−s)/4,   g=sqrt(hl)=s/4.
```
Here 0<l<1/4<3/4<h<1, h+l=1 and hl=1/8. The positive H eigenvector in the chosen ordered coordinate pair is (sqrt(h),sqrt(l)); either order of these two coefficients is allowed by permuting the pair. At site i let the probabilities of e_i in the positive A and B vectors be respectively p_i and q_i, each in {h,l}. Denote their positive amplitudes by
```
u_i=sqrt(p_i), v_i=sqrt(1−p_i), w_i=sqrt(q_i), z_i=sqrt(1−q_i).
```
In particular u_i v_i=w_i z_i=g. The cross-overlap is the cyclic bidiagonal matrix with entries C_(i,i)=u_i w_i and C_(i,i+1)=v_i z_(i+1), and no others.

Use an odd number m≥3 of ordinary periods, each consisting of two sites, type H=(h,h) followed by type L=(l,l). There are at most two marked positions, with each mark inserting one site of type D=(l,h) between an L and the next H. The two marks, if both present, are at different period boundaries. Let J=C Cᵀ. Its ordinary H and L diagonal entries are h and l, unaffected by inserting marks. A D diagonal is 2hl=1/4. The entries on neighboring sites are
```
H–L: gl,   L–H: gh,   L–D: g²,   D–H: gh .
```
This follows from J_(i,i)=p_i q_i+(1−p_i)(1−q_(i+1)) and J_(i,i+1)=g v_i u_(i+1). These formulas apply because the active cycles have at least six sites; dormant sites in the later construction are separate.

We prove:
```
no marks or one mark:   no eigenvalue of J in (1/4,3/4);
two marks:             exactly one eigenvalue of J in (1/4,3/4).
```

## 3. Upper threshold and the ordinary principal submatrix

At t=3/4 consider J−tI. The principal part on all L and D sites is a sum of negative singleton L blocks and blocks for L and its following D. The latter are
```
[ l−3/4      g² ]
[ g²      −1/2 ] .
```
They are negative definite, since (3/4−l)/2>1/4>g^4=1/64. The H principal part is diagonal positive with entry h−3/4. Eliminating the L,D part adds a positive semidefinite term to it. Thus J has exactly m eigenvalues >3/4 and none equal to 3/4, for any of the three mark counts.

At t=1/4 remove all D vertices. The remaining matrix has positive H diagonal block and negative L diagonal block; all other nonzero entries cross the split. Hence it has precisely m positive and m negative eigenvalues and no zero, also when some L–H links have been removed. When there are no marks the same statement applies to the whole J−tI and proves the desired gap. For one or two marks, the residual Schur complement on the D sites has dimension one or two. Its determinant sign will determine its inertia.

## 4. Lower-threshold determinant sign

Set λ=1/2 and use the coupled equations λx=Cy, λy=Cᵀx. These eliminate to Jx=λ²x. For the boundary variables (v_(i−1) x_(i−1), z_i y_i) the update across site i to (v_i x_i, z_(i+1)y_(i+1)) is the determinant-one matrix
```
T(p_i,q_i) =
[ −g²/(p_i q_i)     λ/p_i              ]
[ −λ/q_i             (λ²−p_i q_i)/g²  ] .
```
For example λy_i=u_i w_i x_i+z_i v_(i−1)x_(i−1) determines x_i from the incoming pair, then λx_i=u_i w_i y_i+v_i z_(i+1)y_(i+1) determines the outgoing pair. The boundary variables are an invertible, site-dependent linear transform of (x_i,x_(i−1)) at λ≠0, periodic along the ring. Hence the cyclic product of these transfer matrices has the same trace as the usual Jacobi transfer of J at t=1/4.

For completeness, if J has N≥3 distinct cyclic sites and edge weights w'_i>0, and M is its Jacobi transfer product at t, the determinant identity is
```
det(tI−J) = (∏_i w'_i)(tr M−2).
```
In a boundary twist multiply the two conjugate corner entries of J by ζ and ζ⁻¹, allowing nonzero complex ζ. In the determinant expansion, terms with either net power ±1 are precisely the two full cyclic permutations; each has coefficient −∏_i w'_i. Thus the twisted determinant is a constant minus (∏_i w'_i)(ζ+ζ⁻¹). The ordinary transfer around the cycle has determinant one, by telescoping the update determinants w'_(i−1)/w'_i. Its eigenvalues are exactly allowed multipliers of the boundary recurrence; picking such a ζ makes the twisted determinant zero, proving the identity at ζ=1. This elementary Floquet formula does not rely on nondegenerate spectrum.

In chronological order the product for one H,L period is T=T(l,l)T(h,h), and a D site contributes D=T(l,h). Direct arithmetic over Z[s] gives
```
T = [  −1        −8−6s ]
    [ 8−6s         −9  ],
D = [  −1         2+s  ]
    [ −2+s         1   ] .
```
Both have determinant one, tr T=−10, tr D=0. Also D²=−I and tr(D(T+5I))=0. The traceless two-by-two matrices D and T+5I anticommute (by the polarized Cayley–Hamilton identity), so DTD⁻¹=T⁻¹.

With one mark the transfer is cyclically D T^m. Its trace is zero: D exchanges the two distinct real eigenlines of T, and multiplication by any power of T preserves that off-diagonal form. Thus det(J−I/4) has sign positive, since N=2m+1 is odd and tr(DT^m)−2<0. The ordinary principal submatrix has determinant sign (−1)^m=−1. The scalar Schur complement must be strictly negative, so J has exactly m eigenvalues >1/4, with no zero at this comparison.

With two marks, let a,b be the counts of periods between their successive positions, a+b=m odd. The transfer is cyclically DT^bDT^a=−T^(a−b), whose trace is strictly greater than two. Indeed the eigenvalues of T are −5±2sqrt(6), negative and reciprocal, and a−b is a nonzero odd integer. Now N=2m+2 is even and det(J−I/4) again has positive sign. Therefore the two-dimensional Schur complement has negative determinant, one positive eigenvalue and one negative. There are exactly m+1 eigenvalues >1/4 and none equal it. Subtracting the upper inertia count yields one eigenvalue in the claimed open interval. This also shows why using *odd* m is necessary for the one-mark part of this construction.

## 5. Uniform classical clock and exact gate count

Start from the addressed reversible history as in [the general gap work](./FactorGlobalAcceptanceGap.md): an explicit initial work word z₀, a sequence of polynomially addressable work-register permutations (and their inverses), and a final acceptance predicate. The sequence has length T bounded singly exponentially, with a polynomial-bit time address. Evaluating the permutation at a given time or its inverse needs only polynomial-time classical computation. This evaluates local steps, not the entire computation. The construction can display forward and backward rails in a single permutation on addressed labels.

More precisely, use forward labels (F,t,z) for 0≤t≤T, backward labels (R,t,z) for the same t, and one extra label (E,z) for each work word. From (F,t,z) advance to the next time with its prescribed work permutation, and from (F,T,z) go to (R,T,z). The backward labels undo those work permutations while decrementing time. From (R,0,z) go to (E,z), then to (F,0,z). Both successor and predecessor are polynomial-time computable. Each cycle has exactly m=2(T+1)+1 odd periods, one for each of its labels. This goes back through the reversible history, not through a shortcut computing its exponentially many steps. Increase the original time padding if needed so the two endpoint addresses are different.

In the period at (F,0,z₀) insert a D mark. In each accepting period (F,T,z) insert a D mark, and do not mark other labels. Every cycle has zero, one or two marks; the one with start z₀ has both exactly when its history accepts. This is an exact many-one reduction to **failure** of the eigenstate-gap test. PSPACE closure under complement and the prior upper bound give the claim for the gap test itself.

The site-label register can represent a possible H,L,D slot at every period. Use H→L, L→D if marked, otherwise L→H of the next period, and D→H of the next period when marked. An unmarked D is its own site cycle; use identical A and B orientation there so the isolated pair contributes only acceptance eigenvalue one. Any out-of-range addresses similarly form identical isolated pairs. This permutation of sites and its inverse are explicit: use the preceding period and its marker to find the predecessor of H, and the local type to find the others. For A, the pair number is the site index. For B, the raw o_i leg belongs to the pair numbered by the successor of i. The direction and ordering of each pair are computed by the relevant site-type rule. Thus maps from raw basis labels to (pair number, ordered direction) and the inverses are ordinary polynomial-time computable permutations. Reversibly compiling them with clean scratch (then uncomputing it) uses only classical reversible gates, with the scratch zero at every H. The selector uses two H, and the common direction operation one H, exactly three total. The accepting event depends on one selector bit only. No steps exploit ancillary measurements or an implicit issue of checking an eigenvector.

Normal replay:
```
python3 theoretical-cryptography/verify_factor_three_h_eigenstate_gap.py
```
The checker uses exact quadratic-field arithmetic, tests marked-cycle inertia and transfer identities, and separately reconstructs the full three-gate acceptance operator from the two directed coordinate matchings. The uniform theorem follows from the proof, not from the finite checks.

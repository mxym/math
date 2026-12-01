# Centroid decomposition and a non-radical Gaussian step for physical cubic return paths

This starts with a **complete** gap problem for ordinary bounded-error quantum computation, not an oracle function or a raw signed mean. The cubic path tensor has a canonical, polynomial-time computable indecomposable factor decomposition. One can therefore evaluate physical returns exactly whenever the recovered factors and cross-factor quadratic rank are small. A connected family at physical amplitude \(1/2\) shows that even after confluent ordinary Gaussian reduction, neither small factors nor large Gowers norm follows from a physical gap. A different, non-radical quadratic-fibre elimination solves that family directly. None of these criteria is claimed for arbitrary inputs of the complete problem.

## 1. A physically normalized, complete cubic path problem

Take explicit real circuits over \(H,X,\mathrm{CNOT},Z,\mathrm{CZ},\mathrm{CCZ}\), all-zero input, and the signed return amplitude \(A=\langle0|U|0\rangle\). The promise distinguishes \(A\ge1/3\) and \(A\le-1/3\). Either choice of which side is called YES is PromiseBQP-complete. Membership is the ordinary real-part Hadamard test, using controlled elementary gates to polynomial precision. Hardness follows by starting with a bounded-error real circuit \(C\) accepting with probability \(p\) on flag \(f\), and constructing \(U=C^\dagger Z_f C\). Then \(A=1-2p\) exactly. Real Hadamard–Toffoli circuits suffice by [Shi](https://arxiv.org/abs/quant-ph/0205115) and [Aharonov](https://arxiv.org/abs/quant-ph/0301040); \(H\,\mathrm{CCZ}\,H\) on the target writes the Toffoli in the specified alphabet. This uses no physical postselection.

Use one fresh binary path bit for each Hadamard output. At any cut each wire is an affine function of bits introduced so far, since the other basis changes are affine or diagonal. A Hadamard contributes the product of its incoming and outgoing bits to a Boolean sign exponent. \(Z,\mathrm{CZ},\mathrm{CCZ}\) contribute terms of degree at most three. The final zero condition is an explicit system of linear-affine equations. Solve it, substitute affine coordinates \(x\) on its solution space, and obtain
\[
 A=\lambda\sum_{x\in\mathbb F_2^D}(-1)^{f(x)},\qquad \lambda=2^{-H_{\rm tot}/2},\quad \deg f\le3 .
\tag{1}
\]
The empty space gives zero. The resulting ANF, its scalar, and the affine solution basis are constructed in polynomial bit time. Standard cubic path reductions are surveyed for this purpose by [Montanaro](https://arxiv.org/abs/1607.08473). Scale \(\lambda\), and every multiplier from further elimination, is retained **exactly**: approximating the normalized uniform mean alone generally has the wrong physical precision.

Write \(T(a,b,c)=\Delta_a\Delta_b\Delta_c f\) for the constant alternating trilinear form over \(\mathbb F_2\), where \(\Delta_a f(x)=f(x+a)+f(x)\). First apply the [cubic-radical Gaussian reduction](FactorCubicGaussianReduction.md) in its Boolean specialization. In one step, let \(R=\{v:T(v,\cdot,\cdot)=0\}\), choose a complement, and write \(f(x,y)=f_0(x)+q(y)+B(x,y)\), where \(y\in R\), \(q\) is Boolean quadratic, and \(B\) is bilinear. On the radical of the polar form of \(q\), summing over \(y\) imposes affine conditions on \(x\); on a nondegenerate complement it gives a signed power of two and a quadratic correction by completing the square. This is repeatable in polynomial time until the chart is zero or its cubic form has zero radical. That earlier theorem proves confluence for these linear-radical steps. If the whole remaining phase is quadratic, evaluate it by ordinary Gauss elimination.

## 2. A computable canonical direct-sum invariant

For a nonzero reduced alternating form \(T\) of zero radical on \(V\) define its **centroid**
\[
\mathcal C(T)=\{E\in\operatorname{End}_{\mathbb F_2}(V):
 T(Ea,b,c)=T(a,Eb,c)=T(a,b,Ec)\ \text{for all }a,b,c\}.
\]
These are linear equations in the entries of \(E\). For \(E,F\) in the centroid,
\[
 T(EFa,b,c)=T(Fa,Eb,c)=T(a,Eb,Fc)
            =T(Ea,b,Fc)=T(FEa,b,c),
\]
so zero radical gives \(EF=FE\). Transferring both factors through the slots and using commutativity proves multiplicative closure. This is the standard center-to-decomposition mechanism for multilinear forms; see [Huang, Lu, Ye and Zhang](https://arxiv.org/abs/2110.07915). Here the argument applies directly in characteristic two, without identifying the Boolean cubic polynomial with a polarization via division by \(3!\).

In characteristic two squaring is linear on this commutative matrix algebra. Therefore the set \(\mathcal E=\{E:E^2=E\}\) is a linear subspace obtained by another binary linear solve, using the squares of a computed basis. It is a Boolean algebra. Start with the identity projector and split each current \(P\) by \(P E\) and \(P(I+E)\) for each basis idempotent \(E\), dropping zero parts. At the end every basis idempotent restricts either to zero or to identity on each surviving part, so no part can be split by any more idempotents. This is a deterministic polynomial-time computation of the primitive projectors, without factoring polynomials over unspecified extensions. Their images
\[
 V=V_1\oplus\cdots\oplus V_s
\]
are the intrinsic indecomposable direct summands of the form, up to order. Indeed, across different images moving the projector from one argument to another gives a zero mixed tensor entry. Conversely a direct-sum decomposition with all mixed terms zero has its projections in the centroid, so no indecomposable factor is missed.

The phase, not just its top derivative, can now be written
\[
 f(x)=f(0)+\sum_i f_i(x_i)+h(x),\qquad
 h(x)=\sum_{i<j}B_{ij}(x_i,x_j).
\tag{2}
\]
There are no mixed cubic monomials in block coordinates, and \(B_{ij}\) is the restriction of the cross-block second derivative, which is independent of base point because the corresponding third derivative is zero. Thus the block dimensions, rank of the whole off-diagonal polar matrix, and graph of nonzero \(B_{ij}\) do not depend on the within-block bases or affine shift.

**Exact aggregation.** Let \(b=\max_i\dim V_i\) and let \(q\) be the rank of the polar matrix of \(h\). The Walsh support of \((-1)^h\) is an affine coset of size \(2^q\). To see it, translating by a vector of the polar radical enforces one linear constraint on each nonzero frequency; on the complementary nondegenerate form completing the square gives magnitude \(2^{-q/2}\) and a computable sign. Enumerate this support and its exact Walsh coefficients \(\widehat g(\xi)\), where \(g=(-1)^h\). Then
\[
 A=\lambda(-1)^{f(0)}
       \sum_\xi \widehat g(\xi)
               \prod_i \left(\sum_{x_i\in V_i}
                        (-1)^{f_i(x_i)+\xi_i(x_i)}\right).
\tag{3}
\]
Here \(\lambda\) includes the full actual scalars of earlier reductions. Equation (3) gives deterministic exact bit time \(2^{O(b+q)}\operatorname{poly}(N)\). Even if \(q\) is large, a forest coupling graph is recognized immediately and its standard sum-product messages over \(2^b\) states per factor give time \(2^{O(b)}\operatorname{poly}(N)\). All arithmetic is over a fixed real quadratic number field with polynomial bit heights at every exact arithmetic operation: the original dyadic exponent, dimensions removed, and the total dimension of each finite sum are polynomial in the input size.

This is an oracle-free sufficient test from the gate table. It can discover many hidden small factors in a dense binary coordinate system, even if a Gowers test applied to the entire residual form is exponentially small. The top-derivative factors alone do not suffice: one must contract the explicit physical quadratic couplings in (2).

## 3. A non-radical Gaussian fibre that can remove a large indecomposable chart

There is also an exact test in a chosen coordinate basis that eliminates a subspace **not** in the cubic radical. Suppose a linear space \(L\) satisfies \(T(L,L,V)=0\); no vanishing condition with only one argument in \(L\) is required. In a complement write
\[
 f(a,u)=f_0(a)+q_L(u)+\ell(a)\cdot u,\qquad u\in L,
\]
where \(q_L\) is quadratic, \(q_L(0)=0\), and \(\ell\) has degree at most two with zero constant. The stated tensor condition rules out cubic monomials with at least two \(L\)-indices, including any data-dependent quadratic part on \(L\). Let \(\beta_L\) be the polar form of \(q_L\). If it is nondegenerate, \(w(a)=\beta_L^{-1}\ell(a)\) is well defined (identifying the dual in those coordinates), and completing the square gives
\[
 \sum_{u\in L}(-1)^{f(a,u)}
   = G(q_L)\,(-1)^{f_0(a)+q_L(w(a))},
 \qquad |G(q_L)|=2^{\dim L/2}.
\tag{4}
\]
The effective phase after exact substitution has degree at most four. All its coefficients can be constructed in polynomial time by ordinary Boolean-ring multiplication; if the degree is at most two, evaluate the full physical scalar exactly. If it is three the previous sufficient tests may be tried on the new chart. Otherwise this test gives a reduction to a quartic chart, not an unrestricted simulation theorem. Singular \(\beta_L\) can introduce quadratic rather than affine consistency equations and is not handled by this use of the test.

One explicit way to obtain a testable \(L\), used below, is to span coordinate directions \(e_i\) for which the alternating bilinear contraction \(T(e_i,\cdot,\cdot)\) has rank two, and then verify \(T(L,L,V)=0\) and nondegeneracy. This is a sufficient certificate and not a method to find every possible \(L\) after arbitrary unknown affine mixing. Exact conditional Gaussian elimination is standard; the point here is that this condition and the polynomial degree of the reduced **physical** phase are verifiable without a semantically supplied scalar, and can pass when both the canonical direct-sum and cubic-radical tests fail.

## 4. A connected constant-gap family beyond both cubic invariants

For \(m\ge3\), let \(x_i,y_i,u_i\) be three registers of \(m\) wires, with index \(i+1\) taken modulo \(m\). The real circuit starts in zero, performs \(H^{\otimes 2m}\) on \(x,y\), computes \(u_i=x_i y_i\) by Toffoli, applies the diagonal sign
\[
 (-1)^{\,x_1x_2+\sum_i u_i(1+x_i)y_{i+1}},
\]
uncomputes the Toffolis and finally applies \(H^{\otimes 2m}\) to \(x,y\). This is an explicit Clifford/CCZ word. All nonlinear middle-phase terms vanish on the computed bits, and the remaining \(x_1x_2\) has signed uniform mean \(1/2\), so the original physical return is exactly \(1/2\). An overall negative sign, if desired, is physically realized by a separately prepared \(|1\rangle\) with a \(Z\) phase and its preparation undone in the return.

Expand the two Toffoli layers as \(H\)-CCZ-\(H\) on each scratch wire. The \(8m\) Hadamards give scale \(2^{-4m}\). The scratch paths use \(a_i,u_i,c_i\), where \(u_i\) is the middle value and the path \(a_i+c_i\) has sign coupling \(u_i+x_i y_i\). Summing the \(m\) free directions that shift \(a_i,c_i\) together gives the chart
\[
 f=x_1x_2+\sum_i\big[v_i(u_i+x_i y_i)+u_i(1+x_i)y_{i+1}\big],
 \qquad A=2^{-3m}\sum_{x,y,v,u}(-1)^f .
\tag{5}
\]
Its alternating cubic \(T\) has precisely the triples \((v_i,x_i,y_i)\) and \((u_i,x_i,y_{i+1})\). It has zero radical: the contractions against \((x_i,y_i)\), \((x_i,y_{i+1})\), \((v_i,y_i)\), and \((v_i,x_i)\) separately read the coordinates \(v_i,u_i,x_i,y_i\). Thus (5) is already the ordinary Gaussian-reduced chart, not a dummy radical that was left unevaluated.

**No nontrivial centroid idempotent.** For a private leaf \(v_i\) the single-slot contraction has row space \(\operatorname{span}\{x_i^*,y_i^*\}\), and for \(u_i\) it has row space \(\operatorname{span}\{x_i^*,y_{i+1}^*\}\). Its radical is preserved by any centroid element \(E\), since \(T(p,Ea,b)=T(p,a,Eb)\) for that fixed private leaf \(p\). Accordingly these row spaces are preserved by \(E^*\); intersecting the two incident spaces proves that every \(x_i^*,y_i^*\) is preserved individually. The same slot equality on a private leaf and its two adjacent basis directions forces the two scalar actions equal. The alternating cycle on the \(x,y\) coordinates connects all of them, hence their common scalar is \(e\in\mathbb F_2\). Thus \(E-eI\) takes values in the private-leaf span. On a private-leaf argument \(a\), test \(T(Ea,x_i,y_i)=T(a,Ex_i,y_i)\) and the corresponding \(u_i\) pair. The leaf part of \(Ex_i\) contributes zero because no term contains two private leaves. It follows that \(E-eI\) vanishes on all private leaves. Therefore \((E-eI)^2=0\), and idempotence forces \(E=eI\). The whole \(4m\)-dimensional chart is one intrinsic centroid factor.

**Low analytic density.** Put \(\mu(T)=\mathbb E_{a,b,c}(-1)^{T(a,b,c)}=\Pr_{a,b}[T(a,b,\cdot)=0]\). Restricting to \(u=0\) cannot decrease this density: restrict one argument at a time, and average first in the argument being restricted, which is an indicator of annihilation by a linear functional. The restricted tensor is a direct sum of \(m\) alternating triples. One triple has density \(1/8+(7/8)(1/4)=11/32\), since the contraction by any nonzero first vector has rank two. Thus \(\mu(T)\le(11/32)^m\) and the \(U^3\) norm is at most \((11/32)^{m/8}\). A constant **physical** return did not force high density.

**But the non-radical test passes.** In (5) each private direction has contraction rank two, and each \(x_i,y_i\) direction has rank four (two disjoint pairs in its contraction). The stated coordinate test finds \(L=\operatorname{span}\{v_i,u_i\}\). The polar form of \(q_L=\sum_i v_i u_i\) is nondegenerate and \(T(L,L,V)=0\). Equation (4) has correction
\[
 q_L(w)=\sum_i(x_i y_i)(1+x_i)y_{i+1}=0
\]
in the Boolean function ring. Hence the only remaining phase is \(x_1x_2\), and the multiplier \(G(q_L)=2^m\) yields the physical answer exactly at the scale in (5). This is a nonlinear conditional shift, not insertion of independent spectator gadgets and not the summation of an ordinary cubic radical. The physical circuit is an intentionally simple invariant test, not a decision-hard family.

## 5. What the complete problem still requires

The positive tests are uniformly computable and preserve the true sign and scale in (1), but the complete promise \(|A|\ge1/3\) does not supply small indecomposable factors or inverse-polynomial analytic density after linear-radical elimination. The example does not rule out a different reduction of arbitrary acceptance circuits, a different chart, or a uniform constructive search for other useful conditional fibres. It pinpoints a concrete next question: can one constructively eliminate sufficiently large non-radical constant-polar fibres, or otherwise cheaply aggregate their new quartic terms, on some **universally** gap-preserving chart family? Neither existence, detectability nor degree control is known on arbitrary circuit diagrams. A uniform deterministic answer for the whole normalized signed-return promise would decide the standard PromiseBQP-complete acceptance gap (and imply \(P=\mathrm{BQP}\) for languages). No oracle separation or general classical lower bound is asserted.

## Reproduction

Run `python3 verify_factor_cubic_centroid_return.py` with Python 3.10+ and no external packages. It verifies hidden tensor decompositions after dense binary changes of basis, the exact signed Walsh contraction with cross terms, the radical and idempotent tests on connected phases, the actual real gate-word return using integer amplitudes, and the conditional quadratic contraction on finite cases. The analytic bounds and complete promise reduction are proved above, independently of these finite tests.

# Normalized signed quadratic-Fourier aggregation of quantum echo path sums

This note provides a uniform reduction of a genuine quantum **decision bias** to a sparse, affine family of signed quadratic Gauss sums. It gives a polynomial-time deterministic aggregation *when* an efficiently checkable rank-tail certificate is furnished. Neither the uniform existence of such certificates nor \(P=BQP\) is proved. The tail bounds apply to the actual signed physical observable, not to unscaled ordinary bias.

## 1. A sparse quadratic family for any echo

Use the real universal gate set \(H,CCZ\), also allowing \(Z\) for basis initialization, and leave input/output basis states fixed to zero. Let \(U\) be the decision circuit and \(V=U^\dagger Z_t U\). Its desired \(Z_t\) bias is exactly \(\langle0|V|0\rangle\); for the accepted outcome \(1\), probability is \((1-\langle0|V|0\rangle)/2\).

Introduce the outgoing path bit of each Hadamard, except the last Hadamard on each wire sets that bit to the fixed final zero. Wires with no Hadamard have fixed zero throughout. Diagonal gates add their usual degree-one or degree-three phase; a Hadamard contributes the product of its two endpoint bits. Thus for \(N\) free bits and \(H_{\rm tot}\) total Hadamards the physical normalization is *exactly*
\[
       \beta=2^{-H_{\rm tot}/2}\sum_{u\in\mathbb F_2^N}(-1)^{f(u)}
             =\gamma\,\mathbb E_u(-1)^{f(u)},\qquad
       \gamma=2^{N-H_{\rm tot}/2}. \tag{1}
\]
There is no probability approximation in this reduction. \(H_{\rm tot}\) is even on the echo. When the outer-layer convention of [Montanaro, Prop. 1](https://arxiv.org/abs/1607.08473) is used instead, this is the known factor \(2^{h/2}\) for the specified number of interior Hadamards. Polynomial overhead from the real universal set is as usual ([Shi](https://arxiv.org/abs/quant-ph/0205115), [Aharonov](https://arxiv.org/abs/quant-ph/0301040)).

For every CCZ event insert \(HH\) before and after the event on each of its three wires. Each two-H block is exactly identity and the physical quantity is unchanged; both \(N,H_{\rm tot}\) in (1) refer to the padded list. Each new triple has three free bits and no bit belongs to two cubic events. Nor are two distinct cubic sites neighbors along any Hadamard wire edge, since two H operations separate each gate's operands from every adjacent cubic event. Choose one distinct site per triple as \(y_i\), and let \(x\) be every other free bit. The padded echo polynomial is now
\[
 f(x,y)=g(x)+\sum_{i=1}^r y_i P_i(x),\quad \deg g,\deg P_i\le2. \tag{2}
\]
Each \(P_i\) has one product of two other sites unique to this triple and affine terms from its incident wire edges and any linear phase. There is no quadratic interaction between two \(y\)'s. The polar of \(g\) is a union of wire paths after deleting the \(y\)'s; the degree-two parts of the \(P_i\)'s are mutually vertex-disjoint matching edges. Thus for any multiplier \(\lambda\), the polar matrix of \(g+\sum\lambda_iP_i\) has adjacency described by fixed wire paths plus the selected edges of a matching. This sparsity statement is for the raw padded reduction; arbitrary affine simplifications can destroy the graphical degree bound.

By summing over the \(y\)'s first, (1) is precisely
\[
 \beta=\gamma\,\mathbb E_x (-1)^{g(x)}1_{\{P_i(x)=0\;\forall i\}}.
 \tag{3}
\]
The ability to evaluate one multiplier by Gaussian elimination does not automatically give a polynomial aggregation of (3); \(r\) is polynomial in the circuit size, not generally logarithmic.

## 2. Affine simplification and exact signed formula

The following also applies to any specified phase of form (2). Find all combinations of the \(P_i\)'s with zero degree-two part by Gaussian elimination on their quadratic coefficients. Impose those affine equations simultaneously, returning zero if inconsistent. Retain a complementary basis of the original equations modulo these affine combinations. Reparameterize the solution space and repeat if new affine relations appear. The procedure stays quadratic and terminates since each round with any relation removes a redundant constraint from the remaining list. For total codimension \(s\) in the original \(x\)-space, and \(r'\) remaining independent equations after restriction, their common zero probability is integrated on the affine space with measure factor \(2^{-s}\). The signed identity is
\[
 \beta=\gamma\,2^{-s-r'}\sum_{\lambda\in\mathbb F_2^{r'}}
     {\cal G}\big(g'+\lambda\cdot P'\big),\qquad
 {\cal G}(q)=\mathbb E_z(-1)^{q(z)}. \tag{4}
\]
All signs and case of inconsistent affine constraints are essential. Any prior common-radical elimination from [local kernel cancellation](FactorLocalKernelCancellation.md) multiplies \(\gamma\) by its exact computed factor before (4). Not all radical quotients preserve (2), so either check this form on the residual or use the raw padded one, which always satisfies it.

## 3. A deterministic physical-error certificate

Partition multiplier space into a list \(L\) of retained individual points and affine cells \(C\) to omit (a point may also be an omitted cell). Each cell is given by one point and a binary direction basis. For each omitted cell supply a verified lower bound \(R_C\) on the polar rank of \(g'+\lambda\cdot P'\) for all its members. It suffices to exhibit a rectangular submatrix whose entries are unaffected by the free cell directions and whose rank at its origin is at least \(R_C\). This can be checked from the affine pencil by ordinary elimination. The whole partition can be validated by testing pairwise disjointness and checking that summed cardinalities are \(2^{r'}\). Even lower bounds may be used without loss of the needed accuracy.

For a quadratic with polar rank \(R\), its Gauss value is either zero or \(\pm2^{-R/2}\): pair coordinates of the alternating form and sum any residual linear directions exactly. Hence the deterministic approximation retaining only \(L\) has absolute physical error at most
\[
 |\gamma|\,2^{-s-r'}\sum_C |C|\,2^{-R_C/2}. \tag{5}
\]
In particular, if (5) is at most \(\epsilon\), this is a true signed \(\epsilon\)-estimate of (1). The certificate can be polynomial in the circuit size even when the omitted cells cover exponentially many multipliers. Evaluating the retained quadratic sums and verifying the error use deterministic bit time polynomial in the description and \(|L|+\#C\). In the gate-set echo all quantities in (5) are dyadic of bit length polynomial in the circuit size. A branch with a *certified* common rank and Gauss sign given by an affine character of its free coordinates can instead be summed exactly using character orthogonality. This last rule is conditional on the sign certificate, not a general assertion that ranks determine signs.

For example, independently of the circuit compiler, consider \(r'\) constraints on disjoint sets, each \(1+\sum_{j=1}^m u_jv_j\), and \(g'=0,\ \gamma2^{-s}=2^{r'}\). On each omitted prefix cell identified by its first nonzero \(\lambda\)-bit, the corresponding \(2m\)-square polar block is fixed and of full rank. Keep only \(\lambda=0\). Equation (5) is less than \(2^{r'-m}\), with only \(r'\) omitted cells; the exact signed value is \((1-2^{-m})^{r'}\). This is a synthetic phase/certificate example, not a claim that this arbitrary normalizer and polynomial came from a physical circuit.

**Comparison.** There is already deterministic additive approximation for *unscaled* quadratic-system density in [R. Ryan Williams, SOSA 2018](https://doi.org/10.4230/OASIcs.SOSA.2018.6). In (4), a \(\delta\)-biased multiplier sample set approximates the average of the signed Gauss values to at most \(\delta\): interchange the \(z\)-average, and use the small-bias property whenever \(P'(z)\ne0\). Thus existing small-bias constructions also give a polynomial-time estimate whenever the effective scale \(|\gamma|2^{-s}\) is polynomial. In general \(\delta\) needs to be \(\epsilon/(|\gamma|2^{-s})\), and their polynomial dependence on \(1/\delta\) gives no uniform polynomial time. The rank certificate (5) is a separate sufficient condition when the scale is large. Character orthogonality, rank evaluation of one quadratic, and ordinary deterministic low-degree approximate counting are not asserted novel here.

## 4. Why an unscaled inverse-Gowers threshold is not general

Write \(\phi=(-1)^f\) for a raw echo polynomial. Since the third difference of a Boolean cubic is the trilinear polarization \(T\),
\[
 \|\phi\|_{U^3}^8=\mathbb E_{a,b,c}(-1)^{T(a,b,c)}
                 =\Pr_{a,b}[T(a,b,\cdot)=0]. \tag{6}
\]
For a single cubic triple the condition means that \(a,b\in\mathbb F_2^3\) are dependent, giving \(8+7\cdot2=22\) of \(64\) pairs. For disjoint triples and an arbitrary quadratic coupling, the third polarities split and this factor multiplies. The Gowers–Cauchy–Schwarz inequality bounds correlation with *any* quadratic phase by \(\|\phi\|_{U^3}\); this is standard ([Samorodnitsky](https://arxiv.org/abs/math/0604353)).

For a genuine decision circuit, attach fresh triples of initially zero wires, one copy of
\[
 H^{\otimes3}CCZ\,H^{\otimes3}H^{\otimes3}CCZ\,H^{\otimes3}=I
\]
on each, and then a CNOT from each such wire into the final designated output. The appended controls are again zero, so both the original signed bias and its gap are unchanged. All auxiliary triples are in the syntactic readout cone through the parity fan-in; the construction can be transcribed using \(H\), diagonal \(CZ\), and \(CCZ\). In the raw echo paths there are four separated CCZ monomials per auxiliary triple, on entirely distinct free path sites (the forward and reverse blocks each have their own Hadamards). No cubic mixes these sites with a different block or the data circuit. Therefore with \(k\) such triples the raw \(U^3\) norm is at most \((11/32)^{k/2}\), even if the signed physical bias is one. This is a limitation of a universal inverse-polynomial threshold on the raw representation, not a lower bound against preprocessing or signed Gauss cancellation; the identity padding itself is removable.

## Exact replay

`python3 verify_factor_echo_quadratic_aggregation.py` with the neighboring aligned-inventory helper compares (1)–(4) to 100 independent exact quantum-bias calculations, including a physical echo with 51 padded path bits. It also checks general quadratic affine quotients, a 23-coordinate / 2,300-state-bit structured rank-tail test, and the exact disjoint cubic polar count in the readout-linked padding. It does not claim a polynomial certificate for the general instances.

# Fixed-record tilted Bell purities and compressed signed-Pauli decoders

The [flat-phase flag receiver](FactorFlatPhaseBellFlags.md) can keep an arbitrary number of independent computationally diagonal flags at exact normalization. Two additional readouts work on the same globally entangled resource, without independent block assumptions:

1. **One specified record, arbitrary retained cut.** After removing the exactly known diagonal factor, assume the remaining success probability is at least \(q_*>0\). The purity across any specified cut of that conditional pure state is deterministically additively estimable in time polynomial in the description, \(2^{r_S}\), \(1/q_*\), and \(1/\varepsilon\), where \(r_S\) is the reference stabilizer cut rank parameter of the previous note. There is no exponential dependence on the number or rank of the remaining checked axes. This is about a fixed record, not collision weighting.
2. **All records, nonlinear classical decoding.** After a single specified Clifford on a flat bounded-degree dyadic phase state, measure any set of commuting output computational bits. One may use **all** those bits to choose the sign and axis of a final Pauli on the unmeasured outputs, as long as the Boolean formulas have bounded degree and the rank of the active, truly non-diagonal flags is logarithmic. This retains the ordinary Born averaging over the records, not postselection or a collision-biased mean. The smallest active rank, after extracting any free linear parity, can be computed from the fixed-degree Boolean label and sign formulas.

The resource has the form \(2^{-n/2}\sum_x \zeta^{f(x)}|x\rangle\) for fixed dyadic root \(\zeta\) and fixed degree \(f\), as in the preceding note. Both algorithms are deterministic bit algorithms based on [Viola's PRG](https://eccc.weizmann.ac.il/eccc-reports/2007/TR07-132/index.html) for uniform bounded-degree phase averages. This is not a claim about arbitrary quantum adaptation. [Hangleiter–Gullans](https://arxiv.org/abs/2306.00083) use Bell samples of arbitrary circuits for several quantum estimation tasks; here the known flat source and low vertical rank permit evaluation of specific signed moments *without* sampling the complete Bell law.

## 1. A two-copy identity retaining off-diagonal Bell amplitudes

Use Bell vectors
\[
 |\mathcal B_{x,z}\rangle=d^{-1/2}\sum_s(-1)^{z\cdot s}|s,s+x\rangle,
 \qquad d=2^n,
\]
with the non-Hermitian label matrices \(X^xZ^z\), changing some Bell vector phases but not any Bell measurement. On two identical copies of the flat source their amplitudes are
\[
 b(x,z)=d^{-3/2}\sum_s(-1)^{z\cdot s}\zeta^{f(s)+f(s+x)}.
\]
For fixed \(x,u,v,h\) one has the identity
\[
 \sum_z \overline{b(x+u,z+v)}b(x,z)(-1)^{z\cdot h}
 =d^{-2}\sum_s(-1)^{v\cdot(s+h)}
        \zeta^{f(s)+f(s+x)-f(s+h)-f(s+h+x+u)}.
 \tag{1}
\]
It follows directly by Fourier orthogonality, which sets the second summation variable to \(s+h\). Summing over \(x\) makes the right hand side a **normalized uniform** average over \(x,s\). There is no exponential normalization even when the two Bell shifts \(u,v\) are nonzero.

Indeed a pair of Paulis \(P=i^p X^aZ^b\) and \(Q=i^q X^c Z^e\) maps \(\mathcal B_{x,z}\) to \(\mathcal B_{x+a+c,z+b+e}\) times
\[
          i^{p+q}(-1)^{e\cdot x+z\cdot a+(b+e)\cdot a}.
 \tag{2}
\]
Use \(Q (X^xZ^z)P^T\) and multiply its Pauli monomials in order. For Pauli subgroups the parameters \(a,b,c,e\) are linear in their index bits and \(p,q\) are quadratic modulo 4, with even mixed coefficients. Thus all phases can be regarded as bounded-degree functions jointly of the labels and the group indices.

## 2. Fixed-record cut purity

Fix the Pauli record of a Clifford \(C\) on the flat source. First condition on its maximal diagonal subgroup exactly, as in the [earlier flag receiver](FactorFlatPhaseBellFlags.md). Write the flat restriction on free variables, with fixed \(|0\rangle\) wires adjoined and an affine Clifford encoding \(A\) that embeds them as the selected affine support. Regard the rest as a word \(C'=CA\) from these free and clean wires. The residual input projector \(\Pi_R\) is the signed stabilizer projector for the remaining checks. Each check commutes with the clean \(Z\)'s because it preserves the diagonal code. This part's success probability is \(q\). The removed factor might be exponentially small; it does not enter \(q\).

Let \(\mathcal D_S=(C'^\dagger\otimes C'^\dagger)\mathrm{SWAP}_S(C'\otimes C')\) where \(S\) uses only unmeasured wires. The cut purity of the normalized actual record is
\[
        \frac{\langle\psi,\psi|(\Pi_R\otimes\Pi_R)\mathcal D_S
                             |\psi,\psi\rangle}{q^2},
 \tag{3}
\]
with the clean wires understood. There is only one projector factor per copy because \(\mathrm{SWAP}_S\) commutes with the measured-record projectors on both copies.

In the chosen Bell basis \(\mathcal D_S\) is diagonal, a quadratic sign \(Q_S(x,z)\) from the affine Bell action of \(C'\). As before let \(r_S\) be the polar rank of its quadratic-in-\(z\) part. It is twice the logarithmic Schmidt rank of \(C'|0\rangle\) across the cut. Moreover \(A|0\rangle\) is a computational basis state (the translation of the chosen affine point); \(C'|0\rangle\) differs from \(C|0\rangle\) by a Pauli, so this rank parameter has not increased through the diagonal removal. Here the fixed wires are kept as \(|0\rangle\), not turned into extra flat wires by Hadamards that might alter the reference rank.

Expand the vertical sign in \(2^{r_S}\) Fourier characters of total mass \(2^{r_S/2}\). Expand \(\Pi_R\otimes\Pi_R\) as a **uniform** average over two residual Pauli group indices \(t,t'\). For each Fourier label, apply (2) after the diagonal sign. Its remaining \(z\)-character index is affine in \(x,t,t'\). Apply (1) on the free labels. On every fixed zero wire the Bell \(x\)-label is zero and each Bell \(z\)-amplitude is the same positive number \(2^{-1/2}\). The \(X\)-shift on these wires is zero for each of the two checks (even without this restriction, a nonzero total \(X\)-shift contributes zero). Their \(z\)'s can be left as independent uniform bits while integrating (1) on the free wires. The resulting expression for each Fourier term is a normalized average of a bounded-degree algebraic phase of uniform free \(s,x,z_{\rm clean},t,t'\). The small Fourier expansion affects the rank parameter, not the number of raw flags or the number of group index bits.

Thus the numerator in (3) is deterministically approximable with polynomial cost in \(2^{r_S}\) and inverse additive tolerance. Estimate \(q\) by the [one-copy phase average](FactorFlatPhaseBellFlags.md), with exact diagonal normalization as already applied. Since the true numerator lies in \([0,q^2]\) and \(q\ge q_*\), computing both estimates with additive error at most \(\varepsilon q_*^2/32\) suffices before taking the ratio; this also keeps the approximate denominator positive for \(0<\varepsilon\le1\). Fixed cut size \(O(\log n)\) is not required: an extensive cut can have small *reference* Schmidt rank. Exponentially small **residual** probabilities are not covered by this cut-purity result.

## 3. A nonlinear final Pauli with ordinary record averaging

Consider \(g\) raw output bits \(y\) of one Clifford, and a Hermitian Pauli \(B_y\) on the untouched outputs, with possible sign, chosen by fixed bounded-degree Boolean polynomials in \(y\). This includes a scalar sign of a classical decoded output, by taking the identity as the Pauli. We want
\[
                  E=\sum_y\langle\psi_f|\Pi_y C^\dagger B_y C|\psi_f\rangle
\]
where \(\Pi_y\) is the full input-side record projector. No fraction of records is dropped. Suppose
\(B_y=(-1)^{\ell\cdot y}\widehat B(Ly)\) for a full-row-rank binary \(L\) (possibly with zero rows), a fixed parity \(\ell\), and a bounded-degree signed Pauli formula \(\widehat B\). A construction of the optimal \(L\) is below. At the spectral projectors,
\[
           \sum_{y:Ly=u} (-1)^{\ell\cdot y}\Pi_y
                     = (C^\dagger Z^\ell C)\Pi^{(L)}_u ,
 \tag{4}
\]
where the measured \(Z^\ell\) occupies the raw record wires only. This identity can discard all inactive measured combinations except for a **single** fixed Pauli, irrespective of their number or how mixed they are.

Use active check generators from the rows of \(L\). Split their outcome \(u\) into diagonal labels \(c\), jointly uniform, and \(r\) residual bits \(s\), with \(r\) their \(X\)-label rank. On the diagonal record the free coordinates \(w\) embed as \(x=x_0(c)+Aw\), with \(x_0\) affine in \(c\). Choose each \(s\) in turn. The residual projector is one uniform Pauli group sum, indexed by \(t\); its sign for this record is a known \((-1)^{s\cdot t}\) times the basis-generator signs. On its input coset both the fixed Pauli in (4) and \(\widehat B(c,s)\) preserve all diagonal equations, since their originals commute with every raw record generator. A selected Pauli's label remains bounded-degree in \(c\) after Clifford conjugation; signs are computed from the Clifford's quadratic mod-4 label phases. To verify the last assertion, multiply the known images of the individual \(X\) and \(Z\) generators according to their bounded-degree label bits; the cocycle uses pairwise products of those bits, and the finite-precision phase's Boolean bits have bounded degree by the same finite-sum bit argument as before. The \(X\) shifts in the affine code are translated back to its free-coordinate shifts using a binary linear left inverse of \(A\). Consequently the contribution for this \(s\) to \(E\) has the form
\[
                        \mathbb E_{c,w,t}\zeta'^{\,F_s(c,w,t)}
\]
for a uniformly computable fixed-degree Boolean phase at a fixed dyadic root \(\zeta'\). All \(c,w,t\) are free uniform bits: the factor \(2^{-\dim c}\) is the exact diagonal record law, while the residual projector's factor \(2^{-r}\) is inside the \(t\)-average, not an assumption that residual outcomes are uniform. Summing over \(2^r\) choices of \(s\), estimating each contribution to error \(\varepsilon/2^r\), gives deterministic polynomial time in the input size, \(2^r\), and \(1/\varepsilon\). In particular this is not a logarithmic bound on the number of bits controlling the decoder, only on the non-diagonal rank of its active combinations.

The optimal active quotient can be found without searching over decoders. Write \(B_y=(-1)^{h(y)}P_{a(y),b(y)}\), with canonical Hermitian \(P_{a,b}\), Boolean sign \(h\) and label bit polynomials \(a_j,b_j\). For a Boolean polynomial \(h_0\) of degree \(d_0\), let \(V_j\) be the space of directions \(v\) for which \(\Delta_v h_0=h_0(y+v)+h_0(y)\) has degree at most \(j\). For \(j\ge0\), \(V_j\) is a subspace. On \(V_j\), the degree-\(j\) homogeneous part of this difference is a linear map, because
\(\Delta_{v+w}h_0=\Delta_v h_0+T_v\Delta_w h_0\), and translation \(T_v\) preserves the top homogeneous part. Starting from all directions at \(j=d_0-1\), compute kernels downward by evaluating the homogeneous-part map only on current basis directions. This is polynomial using monomial arrays of fixed degree. Thus compute the zero-period spaces for the label bits, and the constant-derivative space for the sign. Intersect to get \(V\). The constants \(\Delta_v h\) for \(v\in V\) form a linear functional; extend it to a full parity \(\ell\). Now all labels and \(h(y)+\ell\cdot y\) factor through a matrix \(L\) with kernel \(V\), and a linear section gives explicit bounded-degree polynomials on the quotient bits. Any other representation after extracting a fixed parity must have its quotient kernel contained in \(V\). Its active row span therefore contains \(V^\perp\), so it cannot improve the rank of the true \(X\)-label map on those active rows. This is optimal among such linear quotients, not among arbitrary circuit restructurings.

These results treat either a known single Clifford with rare diagonal flags, or a known single Clifford with a broad final classical controller. An arbitrary BQP circuit would need a globally uniform reduction preserving its gap while meeting these data and rank conditions. In particular the controlled non-Pauli injection choices during a generic circuit are not assumed to be final Pauli decoding. This distinction is consistent with the [one-copy data-port bound](FactorStaticCliffordDataBarrier.md), and no conclusion about \(P=BQP\) itself follows.

Run \(\texttt{python3 verify_factor_flat_phase_tilted_bell.py}\) in normal mode. Exact cyclotomic replays test (1), the fixed-record swap numerator with and without genuine clean wires, and (4) followed by removal of the active diagonal checks against complete dense circuit evaluations. The nonlinear-quotient calculation is also checked against exhaustive translations on small Boolean functions.

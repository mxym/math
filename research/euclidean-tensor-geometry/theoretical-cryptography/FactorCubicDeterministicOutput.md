# Deterministic basis-label recovery after two cubic phase layers

A rank-one probability estimator does not explain how to find an unknown output label among exponentially many words. In a different promise regime, exact signed Pauli responses can do so. We show that a circuit with two weighted cubic diagonal layers and arbitrary Cliffords can be simulated **deterministically in polynomial time when its entire output word is promised to occur with probability one**. The number of Pauli responses is linear in the qubit count. If deterministic on all computational inputs, it induces a Boolean permutation of degree at most $2d+2$ when the terminal shift rank has defect $d$; in particular the full-rank case is quadratic.

A quantitative robustness condition and a precise Pauli-oracle obstruction are given below. Neither concerns general bounded-error acceptance with one measured bit. The unrelativized P versus BQP problem is not resolved.

## 1. Decoding a known cubic-dressed stabilizer basis

On $n$ qubits use Hermitian Weyl representatives $W(u,v)=i^{\sum_j u_jv_j}X^uZ^v$, with $u,v\in\mathbb F_2^n$. Let $\chi_\rho(u,v)={\rm tr}(\rho W(u,v))$. All these responses are real.

Let $P_i$ be independent commuting signed Hermitian Paulis, with common orthonormal eigenbasis $s_z$ labeled by $P_i s_z=(-1)^{z_i}s_z$, for $z\in\mathbb F_2^n$. Given a diagonal weighted cubic $D_f={\rm diag}(\zeta^{f(y)})$, $\zeta=e^{\pi i/4}$, set $\phi_z=D_f s_z$. Weighted cubic means the qubit mod-eight convention: degree-two monomial coefficients are even and degree-three coefficients are divisible by four, with no higher monomials. Signs can be reversed for the inverse phase. Suppose an exact signed Pauli evaluator is given for the comparison state $\rho$, promised initially to be a projector onto some unknown $\phi_z$.

Write $u_i$ for the displacement of $P_i$, let $L=\mathrm{span}\{u_i\}$, and put $\ell=\dim L$. The kernel of the map $a\mapsto\sum_i a_i u_i$, as $a$ ranges over $\mathbb F_2^n$, has dimension $n-\ell$; choose a basis. For each basis element $a$, the product $P(a)=\prod_i P_i^{a_i}$ is a signed **diagonal** Pauli and commutes with $D_f$. Evaluate its sign on $\rho$, obtaining $a\cdot z$ exactly. Choose any label $z_0$ satisfying these $n-\ell$ linear equations, by Gaussian elimination.

For every other label $z$ satisfying the same equations, $z-z_0$ is in the image of the transpose of the displacement map. Equivalently there is $b\in\mathbb F_2^n$ with $z_i-z_{0,i}=b\cdot u_i$. The eigenbasis property and the commutation of $Z^b$ with $D_f$ give
$
 \phi_z=Z^b\phi_{z_0}\ \text{up to phase},\qquad
 \chi_{\phi_z}(u,v)=(-1)^{b\cdot u}\chi_{\phi_{z_0}}(u,v).
$
This is why the initially found coset of labels, rather than an arbitrary cubic reference, suffices.

Choose $\ell$ of the $u_i$ forming a basis of $L$. For each $u_i$, find one frequency $v_i$ with $\chi_{\phi_{z_0}}(u_i,v_i)\ne0$. This is polynomial time: a stabilizer state has a single explicit affine computational support $A$ with direction $L$. The band with shift $u_i$ is a nonzero constant-modulus quadratic phase divided by $|A|$ on $A$; first phase differences of the weighted cubic are Clifford-quadratic. Its Fourier transform has an explicit nonempty affine support, obtainable by quadratic Gauss elimination and solving linear equations, as in the [Pauli-response construction](./FactorCubicPauliFidelity.md). The same calculation gives the exact real response and its nonzero magnitude $2^{-r_i/2}$, where $r_i$ is the rank of the quadratic polar form on $A$. Choose any one ambient lift of a permitted frequency.

Evaluate the actual $\chi_\rho(u_i,v_i)$ and divide by the corresponding nonzero reference value. Its sign is precisely $(-1)^{z_i-z_{0,i}}$. These $\ell$ selected equations, together with the $n-\ell$ diagonal-subgroup equations, determine $z$ uniquely: the selected unit coordinate vectors span a complement to the displacement kernel. Thus the decoder uses **$n$** Pauli responses to the unknown state. It never enumerates the labels in the coset. The cases $L=0$ and $L=\mathbb F_2^n$ simply omit one of the two phases.

### A quantified concentration variant

If instead $\langle\phi_z|\rho|\phi_z\rangle\geq1-\delta$, then every Pauli response differs from its value on $\phi_z$ by at most $2\sqrt\delta$, by the trace-distance bound for a pure comparison. Let $r=\max_i r_i$, taking $r=0$ if none is used. If
$
       \delta\leq 2^{-r}/16 ,
$
all sign decisions just described remain correct, since their intact magnitudes are one or at least $2^{-r/2}$. The $r_i$ are those of the chosen directions, not a rank-optimization promise. On changing the reference within its diagonal coset, the directions and polar ranks are unchanged because the reference changes by $Z^b$. The decoded high-mass word is unambiguous. Although the candidate label is found deterministically, a guarantee of large mass when the promise does not hold is not implied.

## 2. Application to two cubic diagonal layers

Consider a known circuit
$
       C_2 D_2 C_1 D_1 C_0
$
with Clifford $C_j$, weighted cubic diagonal $D_j$, and a specified computational input word. At the comparison cut just after $C_1$, the state is a cubic-dressed stabilizer state followed by a Clifford. Its Pauli responses are exactly computable in uniform polynomial bit time: pull a Pauli across $C_1$ by its signed tableau, then evaluate the affine quadratic phase difference of $D_1$ by Gaussian elimination. This is the same efficient response evaluator as in the [fidelity note](./FactorCubicPauliFidelity.md); exact comparisons do not consume exponentially many samples.

Pull the computational output basis backward through $C_2 D_2$. Its vectors are $\phi_z=D_2^\dag C_2^\dag|z\rangle$, of exactly the form in Section 1 with $P_i=C_2^\dag Z_i C_2$. If one output word has probability one, the comparison state is its basis projector. Thus all output bits can be recovered on a deterministic classical machine in polynomial time, uniformly in the explicit circuit descriptions. The concentration variant also applies to this model under its stated leakage/rank bound. Amplitudes exponentially small in magnitude cause no bit-cost obstruction: all quantities are finite cyclotomic numbers of bounded field degree times $2^{-O(n)}$, represented exactly with polynomial-size data.

This assertion requires a **full** deterministic output word, not just one exact answer bit with unknown garbage. In particular it does not give a bounded-error simulation for arbitrary two-layer circuits.

## 3. Algebraic degree of the resulting permutations

Assume additionally that the displacements of $C_2^\dag Z_i C_2$ span all of $\mathbb F_2^n$, and that the circuit is deterministic on every computational input $x$. Then its induced permutation $F:x\mapsto z$ has coordinate Boolean degree at most two. The full-rank assumption means that the pre-$D_2^\dag$ stabilizer output basis has a single full affine support, so no input-dependent diagonal-coset decoding is needed. All the reference queries in Section 1 can be fixed once and for all.

The needed lemma is a property of the first cubic layer. Take $s_0=C_0|0\rangle$, and note that $C_0|x\rangle=P_x s_0$ with a Pauli $P_x=C_0X^x C_0^\dag$ whose displacement and frequency are linear in $x$. Global Pauli phases are irrelevant to the state. Fix any Hermitian Pauli at the comparison cut, and pull it back through $C_1$. If its response after the first cubic layer is nonzero for all $x$, then the ratio to its response at input $0$ is
$
               (-1)^{R(x)}
$
for a Boolean polynomial $R$ of degree at most two.

To prove the lemma, denote the pulled-back Pauli displacement by $u$. Conjugation by $D_1$ introduces a diagonal $i^{q_u(y)}$, where $q_u$ is a mod-four Clifford quadratic. Conjugation by $P_x$ translates its argument by the linear displacement $t(x)$ and multiplies the Pauli by a sign linear in $x$. A nonzero response requires that $u$ preserve the support of $s_0$, or the shifted band is zero. On that affine support write $y=y_0+Mz$. The effect of the fixed pulled-back Pauli compared with a stabilizer having the same shift is a constant times a linear phase in $z$. Thus, after separating factors depending only on $x$, the Gaussian to be evaluated is
$
  G(x)={\mathbb E}_z i^{Q(z)+2 L_x(z)} ,
$
where $Q$ is one fixed mod-four Clifford quadratic, and $L_x$ is a linear functional on $z$ depending linearly on $x$. This follows by the polar identity for $q_u$: shifting by $t(x)$ adds a constant in $z$, which is a mod-four quadratic in $x$, and a bilinear polarization $2B(Mz,t(x))$. A Clifford quadratic stays in this class under binary affine substitution, as also follows by expanding each XOR modulo four.

Let $B_Q$ be the polar form of $Q$, defined by its additive polarization divided by two. Nonvanishing of $G(0)$ implies that $Q$ is phase-constant along its radical: translating by a radical vector multiplies the entire sum by one fixed scalar, which must be one. Nonvanishing of all $G(x)$ then forces $L_x$ to annihilate that radical. Equivalently $L_x=B_Q(s(x),\cdot)$ for a choice of $s(x)$ linear in $x$, by taking a fixed linear right inverse on the image of the polar map. Translating $z$ by $s(x)$ evaluates the ratio $G(x)/G(0)=i^{-Q(s(x))+Q(0)}$. The omitted factors from the displacement and Pauli sign are also mod-four Clifford quadratics in $x$. So the response ratio is $i^{R_4(x)}$ for a mod-four weighted quadratic $R_4$. It is real, because the computed observable is Hermitian and both numerator and denominator are nonzero. Thus $R_4(x)$ is always even. In the usual monomial representation its constant and each linear coefficient must be even (evaluate at $0,e_i$), and the degree-two coefficients are even by definition. Dividing by two gives the claimed ordinary Boolean quadratic.

Now take the fixed reference $\phi_{F(0)}$. Pick for each independent terminal shift $u_i$ any frequency with nonzero reference response. The comparison state $\phi_{F(x)}$ changes that response by the sign $(-1)^{F_i(x)-F_i(0)}$, and it is never zero. The lemma says that this sign is quadratic in $x$. All $n$ shifts are independent, so all output coordinates are quadratic. The map is a permutation since the unitary sends distinct basis vectors to orthogonal rays. Its explicit ANF can be recovered by evaluating the decoder on inputs of Hamming weight zero, one and two, a polynomial number of inputs.

### A bound for deficient terminal shift

For arbitrary shift rank $\ell$, put $d=n-\ell$. The $d$ independent diagonal-subgroup parities of $F(x)$ are ordinary quadratic functions: each is the sign of a fixed diagonal Pauli at the comparison cut, and the same lemma applies to its everywhere-nonzero response. Write their vector as $c(x)\in\mathbb F_2^d$. On each nonempty fiber $c(x)=c$, the decoder chooses one fixed reference label and fixed Pauli queries. The signs of those responses, hence all coordinates of $F(x)$ on that fiber, extend to quadratic Boolean functions on the input cube.

Here is the extension justification, since the responses can vanish off that fiber. For any one fixed Pauli, the set where the response is nonzero, if nonempty, is affine. With $x_0$ there, replace $Q$ by $Q+2L_{x_0}$ and write $x=x_0+y$. The radical condition is now the homogeneous linear condition that $L_y$ annihilate the radical. It is both necessary and sufficient, the latter by the same square-completion translation of the nonzero sum at $x_0$. The phase ratio is a mod-four quadratic on this affine support. In affine coordinates on the support its values are even because the Pauli is Hermitian, so the sign is Boolean quadratic there. Extending by an affine projection onto the support gives an ambient quadratic. The physical output fiber is contained in that support for each decoder query. Its $d$ already known label parities are constant, and the remaining label coordinates are affine linear combinations of the query signs on the fiber.

Finally an indicator of $c(x)=c$ is the product $\prod_{j=1}^d(1+c_j(x)+c_j)$ over the binary field. Its degree is at most $2d$. Sum the fiberwise quadratic extensions times their indicators to represent each coordinate of $F(x)$ with degree at most $\min(n,2d+2)$. This is only a degree proof, not an exponential enumeration in the decoding algorithm.

The full shift degree-two bound is attained (a Toffoli can have final $H^{\otimes n}$ in this factorization by putting complementary Hadamards in $C_1$ and taking $D_2=I$). The full terminal shift restriction matters. Two ordinary Toffoli layers can first compute $s\leftarrow s+x_1x_2$, $t\leftarrow t+x_3x_4$, and then $z\leftarrow z+st$. They are two cubic diagonal layers with suitable surrounding Cliffords, and the final $z$ contains the quartic monomial $x_1x_2x_3x_4$.

## 4. An exact-response oracle barrier at constant leakage

The decoder exploits the equality promise in a real way. Here is a limitation for **deterministic adaptive algorithms with only an exact Pauli oracle for a general mixed comparison state**, even if the known target basis is extremely explicit.

Use $n=2m+1$, let $y\in\mathbb F_2^{2m}$, and choose the Boolean cubic
$
     f(x_0,y)=x_0\sum_{j=1}^m y_{2j-1}y_{2j}.
$
Let $\rho_0$ be the projector onto its normalized phase state, and $\rho_1=Z_0\rho_0 Z_0$. They are different orthogonal basis labels of one cubic-dressed $X$ basis. Their Pauli responses differ only on shifts whose first coordinate is one. In any such derivative, the restriction to the $y$ directions is a nondegenerate quadratic polar form of rank $2m$; this is the rank also in dimension $2m+1$ because the Boolean polar form is alternating. Indeed for $u=(1,a)$ the derivative on the slice $x_0=0$ is the nonsingular product-pair quadratic translated by $a$. Hence for every Pauli,
$
       |\chi_{\rho_0}(W)-\chi_{\rho_1}(W)|\leq 2^{1-m}.
$

Fix $0<\delta\leq1/2$. Simulate a deterministic adaptive oracle transcript by answering each nonidentity query $W$ with $(1-\delta)(\chi_{\rho_0}(W)+\chi_{\rho_1}(W))/2$; answer the identity with one. For the set $S$ of distinct nonidentity queries in this transcript, of size at most $\delta\,2^m$, define
$
  \tau_i=2^{-n}\left(I+\sum_{W\in S} c_{i,W}W\right),\qquad
  c_{i,W}=\frac{1-\delta}{2\delta}\bigl(\chi_{\rho_{1-i}}(W)-\chi_{\rho_i}(W)\bigr).
$
The coefficients satisfy $\sum |c_{i,W}|\leq1$, so $\tau_i$ is positive semidefinite of trace one, using the Pauli norm and tracelessness. By orthogonality of the Pauli basis, the mixed states $(1-\delta)\rho_i+\delta\tau_i$ produce exactly the simulated transcript. Each has fidelity at least $1-\delta$ with its own, different label. For a unique concentrated label take $\delta<1/2$. Therefore an exact-response-only deterministic decoder for this mixed-state promise can need exponentially many queries at constant leakage. Adaptive queries are included because the two fixed states constructed after tracing the answers reproduce those answers along the entire chosen path.

This is an oracle statement about arbitrary mixed states, not a hardness result on explicit first-layer cubic circuit descriptions, and does not bound randomized oracle algorithms.

## Prior scope and replay

[Zhang–Zhang](https://doi.org/10.1103/PRXQuantum.6.010337) analyze exact Pauli responses at one magic layer and exact hardness upon allowing a second without a deterministic-output promise. Their additive results for a single diagonal layer and the [two-cubic fidelity estimator](./FactorCubicPauliFidelity.md) do not locate an unknown full output word. The decoder here uses the algebra of the supplied target basis, not tomography nor a probability scan. No priority claim is made for the individual stabilizer or Gaussian rules.

Run `python3 verify_factor_cubic_deterministic_output.py` in normal mode. The finite replay checks full and partial affine-support target bases, exact sign decoding under a small mixture, the fixed-response quadratic lemma on nonvanishing instances, and the mixed oracle witness coefficients with exact cyclotomic arithmetic.

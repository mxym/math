# Relative Clifford matrix-product transitions and an explicit all-frame obstruction

**Scope.** This builds a deterministic simulator for a class of genuine,
normalized quantum decision circuits with arbitrary gate geometry and
low Schmidt tails in specified changing Clifford frames. The relative
Clifford transitions, rather than the absolute Clifford frames, need
small matrix-product operators. One important frame sequence is
mechanical, with no frame discovery. An explicit cubic-phase family
nevertheless has exponential approximate bond requirement in *every*
Clifford frame and every site order, even with stabilizer padding.
Neither part decides unrelativized \(P\) versus \(BQP\).

## 1. Extract a minimal-width ordered MPO from a stabilizer tableau

For a normalized stabilizer state on \(m\) qubits, the computational
amplitudes, up to global phase, have the form
\[
 \psi(\xi)=2^{-h/2}i^{P(t)}\quad
 \text{if }\xi=\xi_0+A t,\quad t\in\mathbb F_2^h,
 \qquad
 P(t)=\sum_\nu p_\nu t_\nu+2q(t)\pmod4,                            \tag{1}
\]
and are zero off this affine support. Here \(A\) has full column rank
and \(q\) is a Boolean quadratic with \(q(0)=0\). This form can be
obtained by eliminating the \(X\) columns of the signed Pauli
stabilizers. The all-\(Z\) generators impose the affine support
equations; the independent \(X\) labels span its directions. Their
signed Pauli action on \(\xi_0\) and on previously applied directions
gives the linear mod-four and quadratic Boolean terms in (1).
Everything uses polynomial-size binary linear algebra.

Fix a site order, allowing either one qubit or a pair of qubits per
site. Regard the state as a matrix indexed by a prefix and a suffix
at a chosen site boundary. All nonzero rows have equal-modulus
coordinates. The support for each nonzero row is an affine coset of
one common suffix subspace: solve the prefix equations for \(t\),
with homogeneous kernel \(K\), and map \(K\) injectively into suffix
coordinates. Thus two row supports coincide or are disjoint.
Choose one canonical suffix \(c\) of each coset, and use \(t_v\)
for the unique free-variable vector producing the row's prefix
and this \(c\). At suffix \(c+A_{\rm suffix}w\), \(w\in K\), the
difference of its phase from \(P(w)+P(t_v)\) is a linear character
of \(w\). Indeed
\[
 P(v+w)-P(v)-P(w)
   \equiv 2\bigl(B_q(v,w)+\sum_\nu p_\nu v_\nu w_\nu\bigr)\pmod 4.   \tag{2}
\]
The \(p_\nu\) only matter modulo two in this identity. Therefore a
nonzero row, modulo its leading fourth-root scalar, has key
\((c,\ell_v|_K)\). Different keys give either disjoint supports or
orthogonal row functions by the binary character sum. Equal keys
give proportional rows. **The number of keys at that boundary is
exactly the Schmidt rank**, not a loose count of support patterns.

To build the representation, start with the empty prefix. At any
depth keep just one representative prefix for each key. Extend it
by each local symbol (two or four choices), solve the new prefix
equations and deduplicate by the new key. A zero row gives no
transition. For a nonzero child the transition's phase is
\(i^{P(t_{\rm child})-P(t_{\rm parent})}\), because the canonical
row functions have had their own leading phases removed. Descendants
of proportional rows are proportional with the same scalar before
this canonicalization, so no key or amplitude is lost by
representatives. Multiply once by the common initial phase and
magnitude from (1). The resulting MPS uses one transition per
representative and local symbol at most, has exact minimal bond
dimension at every cut, and takes time polynomial in the tableau
size and the maximum cut rank. One may abort once a specified
polynomial-width cap is exceeded.

For a Clifford \(V\) take its normalized Choi state with input and
output qubits of each wire grouped into one site. A tableau is
obtained by applying the action of \(V\) on one half of the standard
Bell pairs. The resulting MPS gives an MPO for \(V\) after the
single multiplier \(2^{n/2}\), where \(n\) is the number of wires.
Possible undetermined global phase is immaterial, or can be
consistently chosen at every transition. The coefficient list is
Gaussian units and zero with one common \(2^{(n-h)/2}\) scale.
In particular neither a dense \(4^n\)-entry Choi array nor a circuit
decomposition with small intermediate MPO rank is required.

## 2. Robust simulation with active cuts only

Take a uniform, explicitly listed \(g\)-site-gate circuit, with
fixed \(g\), on \(n\) wires in a specified order, on a basis-state
input. Gate entries are efficiently approximable to specified bit
precision. Provide Clifford frames \(C_t\) as signed tableaux or
explicit circuits, with \(C_0=I\). The framed state is
\(\varphi_t=C_t^\dagger\psi_t\), where \(\psi_t\) is the actual state
after gate \(U_t\). Up to scalar phases its transition has the
factorization
\[
 W_t=C_t^\dagger U_t C_{t-1}=V_t R_t,\quad
 V_t=C_t^\dagger C_{t-1},\quad R_t=C_{t-1}^\dagger U_t C_{t-1}.
\]
The signed Pauli expansion of \(R_t\) has at most \(4^g\) terms:
expand only the original local gate, then conjugate each Pauli as
a tableau operation. Let \(B\) be a supplied upper bound on the
maximum Choi cut rank of the relative Cliffords \(V_t\) that are
used. The algorithm constructs their MPOs as in §1 (or rejects
a violated bound).

Each \(R_t\) has a sum-of-products MPO of width at most \(4^g\).
It can use bond dimension one outside the interval between the
first and last sites where its written Pauli labels differ.
The common product outside that interval factors out. When there
are no differing sites it is a scalar times a product; if only one
site differs the varying sum is a single-site operator.
This dimension-one statement uses the written labels and remains
true even after rounding coefficients. Use exact nonzero-term
labels where the local gate algebra permits this, or a known
larger label list safely. Call a cut **active** for this transition
if the Clifford's MPO rank is more than one there, or if it lies
inside the interval that can carry the varying Pauli sum. There
are \(K\le T(n-1)\) active pairs, where \(T\ge1\) is the gate count.
This is a safe computable set; actual product cancellations may
permit fewer cuts.

Let \(\delta_{t,j}\) be the Euclidean (Schmidt/Frobenius) tail after
\(r\) retained values of the **true** framed state \(\varphi_t\)
at an active cut \((t,j)\). Assume
\[
             \sum_{(t,j)\ {\rm active}}\delta_{t,j}\le\epsilon/32,
          \qquad 0<\epsilon\le1 .                                  \tag{3}
\]
Then the physical one-output \(Z\) expectation can be computed
within \(\epsilon\) in deterministic time polynomial in
\(n,T,B,r,\log(1/\epsilon)\) and the written input size. In particular
no frame-state MPS, Schmidt basis or separation gap is supplied.

Use bond cap \(D=2r\max(1,K)\). Apply the computed MPO \(V_t R_t\)
to the current MPS. Before truncation its written dimensions
are at most \(D B4^g\), and are still at most \(D\) at every
inactive cut, by the factorization of the written dimensions.
Sequentially filter each active cut using the
[sharp relative spectral filter](FactorSpectralTailCircuit.md).
An individual cut update changes only its two central tensors
in canonical left/right environments; the other stored dimensions
need not increase. The argument in that note works for a single
cut of *any* given dyadic MPS: the small matrix is embedded
isometrically into the full cut even when the true rank-\(r\)
reference is outside the environments. Consequently the new
approximate state remains within the declared cap after the sweep,
and at each filter the reference is the **same** \(\varphi_t\)
for that gate.

For completeness, approximate the coefficients of \(R_t\) with an
operator norm error bounded by the sum of their entry errors,
since each term is a norm-one Pauli. The Clifford MPO is exact
apart from rounding the one common \(2^{(n-h)/2}\) multiplier,
which can be done in relative error with polynomially many bits.
Thus their composed MPO can be applied as dyadic tensors with
operator norm error prescribed in advance. Intermediate entries
can have large magnitude but at most polynomial bit length: all
matrix dimensions are polynomial, the common Clifford factor
has \(O(n)\) bits on either side of the binary point, and the
stored MPS was dyadic at adequate precision. After every active
filter use the canonical Gram/rounding sweep of the preceding
note. In particular written dimension one at inactive cuts is
preserved despite rounding.

More explicitly, charge at most \(\eta=\epsilon/(32(T+K))\)
in state norm to each approximate MPO application, and at most
\(\eta\) before and after each active filter. This can be arranged
as long as the current norm is below 2. That bound holds
unconditionally by induction: exact transitions are unitary,
exact filters do not increase norm, and total charged numerical
error at most \((T+2K)\eta<1\) keeps the run below 2.
Every active filter increases the comparison envelope by at
most
\[
 e\longmapsto q e+(q+1)(\delta_{t,j}+\eta),\qquad
 q^2=(D+1)/(D+1-r).
\]
Each gate application is \(e\mapsto e+\eta\).
The product \(q^K<2\); all additive coefficients in the unfolded
recurrence are less than 4. From (3) the final Euclidean error is
at most \(\epsilon/4\). No state normalization or postselection
is used. The final \(C_T^\dagger Z C_T\) is a signed Pauli string,
whose expectation on the stored MPS is an ordinary contraction.
Its error is at most \(9\epsilon/16\), as in the one-dimensional
case. Uniformly sized circuit families with polynomial \(r,B\)
and the promise (3) therefore have deterministic simulations of
their decision gap, even with non-nearest-neighbour gates.

**A mechanical sequence of frames.** At any Clifford gate choose
\(C_t=U_t C_{t-1}\), so \(W_t=I\); skip it in the framed dynamics.
At any other gate set \(C_t=C_{t-1}\). The remaining transitions
are just the sums of at most \(4^g\) conjugated Paulis, so no
relative Clifford MPO larger than identity is needed. Which
cuts to charge is then determined by their written Pauli labels.
For a genuine single Pauli rotation with both coefficients
nonzero this is the interval spanned by the string. In particular
a Clifford may create many actual Bell pairs across the middle
with no cost in this frame. The low-tail promise is on the
remaining true trajectory, not on the physical states without
frames. This standard dressing (and bond-two Pauli rotation) is the
[HSMPO construction](https://arxiv.org/abs/2405.06045), implemented by
[MPStab](https://arxiv.org/abs/2607.24258v1). Our claim here is an
a priori true-tail error analysis for a specified frame choice and
an extension to small nontrivial relative MPOs, not a new
Clifford-stripping rule or a general Clifford disentangler.

## 3. An explicit obstruction in all Clifford frames and orders

Use the [uniform trace cubic and its Pauli bound](FactorCliffordFrameBlocks.md):
on \(n=2^j\ge8\) data qubits let
\[
 |\Phi_n\rangle=2^{-n/2}\sum_{x\in\mathbb F_{2^n}}
                (-1)^{\operatorname{Tr}(x^7)}|x\rangle .
\]
The cubic can be prepared by a uniform polynomial-size H/CCZ
circuit with Z and CZ. Its nonidentity Pauli expectations have
absolute value at most \(\mu=2^{-(n-4)/2}\). Append any number of
qubits in any pure stabilizer state and apply any Clifford frame
change. The Pauli expectations of absolute value one are the
transported ancilla stabilizers; everything else is at most
\(\mu\) (including logical Paulis with ancilla factors).
For any subsystem \(S\), let \(g_S\) be the number of independent
such stabilizers supported in \(S\) and \(u=|S|-g_S\). A local
Clifford inside \(S\) reduces its marginal to a fixed stabilizer
factor and a logical density matrix \(\rho\) on \(u\) wires.
Every traceless logical Pauli has expectation at most \(\mu\),
as its representative supported in \(S\) lies outside the
supported stabilizer subgroup. Hence Pauli orthogonality gives
\[
 \|\rho-I/2^u\|_F\le \mu\,2^{u/2},
 \qquad
 \sum_{i\le D}\lambda_i(\rho)\le D2^{-u}+\mu\sqrt{D2^u}.             \tag{4}
\]
Eigenvalues are sorted and padded with zeros. The latter
inequality also follows by evaluating on the maximizing rank
\(\le D\) projector and applying Hilbert--Schmidt Cauchy--Schwarz.

In **every** site order, prefixes start at \(u=0\) and end at
\(u=n\). Adding a single qubit increases \(u\) by at most one,
because \(g_S\) is nondecreasing. For any \(u_0\in[0,n]\) a prefix
therefore reaches exactly \(u_0\), even if some steps decrease.
For \(1\le D\le 2^{n/2}\) choose
\(u_0=\lfloor\log_2(D/\mu^2)/3\rfloor\) in (4). It follows that
every normalized MPS \(v\) of bond at most \(D\) in the specified
arbitrary frame and order satisfies
\[
       |\langle v|\Phi_{\rm framed}\rangle|^2
       \le \min\{1,\ 3D^{2/3}\mu^{2/3}\}.                            \tag{5}
\]
Indeed the Schmidt squared overlap with any vector of rank
\(\le D\) across this cut is at most the top-\(D\) marginal
weight. Equation (5) is uniform over pads, frames and order;
for any fixed positive squared overlap it enforces bond
\(\Omega(2^{n/2})\). It is stronger than a small-block-product
bound alone, but it is a state representation obstruction,
not a lower bound on simulating chosen observables.

The same estimate with \(\mu\) replaced by \(\sqrt2\,\mu\) holds
on unpadded data after a \(\pi/8\) rotation about any Pauli
string: conjugation fixes commuting labels and replaces an
anticommuting label by two nonidentity labels with coefficients
of magnitude \(1/\sqrt2\). This gives a stress case for the
mechanical frame schedule in §2. After preparing the trace
state, insert a known Clifford so that the next physical
single-qubit \(T\) gate is mapped in that stripping frame to a
full-support Pauli rotation. Such a Clifford is found by
conjugating the desired string back through the previous frame
and using Pauli transitivity of Clifford gates. All cuts are
then active at that step in any qubit order of the unpadded
data, and (5) forces a large true tail at some active cut for
polynomial \(D\). Different compilers, observables or dynamically
chosen frames can give other outcomes; this does not exclude
them.

## Prior work and replay

[Dehaene--De Moor](https://arxiv.org/abs/quant-ph/0304125) give
stabilizer binary quadratic normal forms.
[Vinkhuijzen et al.](https://arxiv.org/abs/2108.00931) study
decision diagrams, stabilizer states and MPS representability,
including exponential examples for scalar diagrams at
unfavourable widths. The explicit prefix construction here
uses the **same** polynomial width as the true ordered Choi
Schmidt rank; it does not claim a universal polynomial scalar
diagram. The Clifford-dressed strategy is prior art, e.g.
[Clifford-augmented MPS](https://arxiv.org/abs/2412.17209) and
[Clifford-dressed TDVP](https://arxiv.org/abs/2407.01692).
Here the distinctions are a relative-frame MPO construction,
a true-active-tail deterministic bit guarantee without a
gap, and the quantitative explicit all-frame/order bond
obstruction. Also compare
[recent limits of Clifford disentangling](https://arxiv.org/abs/2602.15942).

Run `python3 verify_factor_clifford_relative_tail.py` in normal
mode. It independently expands exact Gaussian-integer Choi
amplitudes for 120 Clifford circuits and checks every ordered
cut rank against the reduced-stabilizer dimension formula. It
also checks a normalized SWAP Choi example with exact widths
1/4/16/4/1 and the common-factor/active-cut algebra on a
full-support Pauli-rotation example. The simulator's bit and
error guarantee follows from the arguments above, not from
dense tests.

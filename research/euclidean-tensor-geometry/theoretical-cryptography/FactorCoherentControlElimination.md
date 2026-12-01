# Coherent affine elimination with read-only controls

We give a positive gate-table result, not a claim to simulate all BQP. Arbitrarily many nonlinear gates and large active Clifford bodies can be handled without sampling or enumerating their control branches. The quantity retained is interference between **distinct** control strings in the physical one-bit measurement. We also describe a checkable whole-word extension that can handle conditional Clifford gates with genuinely varying binary linear actions.

## 1. A native circuit class of unbounded width and depth

Split initially zero wires into control and active registers. Prepare the control register in a uniform plus state. During a middle word its basis labels `x` are never changed. The middle word permits:
 
* arbitrary fixed real Clifford gates on the active register;
* active real Pauli gates triggered by Boolean functions `f_i(x)` of degree at most a fixed `d>=1` over the binary field;
* a control-only phase `(-1)^{g(x)}` of fixed bounded degree.

Functions are explicit bounded-degree ANFs (squarefree Boolean polynomials), or native monomial controls in the obvious gate description. In the native case `d=2` permits unrestricted Toffoli and CCZ occurrences whose two controls are read-only and whose target is active. Control-only cubic phases are permitted. The final word is an arbitrary fixed real Clifford on both registers, followed by a designated computational-basis bit. The native Clifford gates can be H, X, Z, CNOT and CZ. General fixed-degree triggers can also be implemented using clean computation and uncomputation as specified macros; the simulator needs their explicit truth polynomials, not a claim that arbitrary Boolean circuitry has bounded-degree expansions. For a native word the static controls and final Clifford suffix can be specified or read directly from the wire roles; all operations below on the word are verifiable.

**Theorem.** For every fixed degree bound, a deterministic algorithm computes the actual acceptance probability to additive `epsilon` in time polynomial in the gate-table length and `1/epsilon`. More precisely, the physical bias is the normalized mean of a sign of degree at most `max(2d-1,deg(g)-1)` after an explicitly solvable affine condition when `d<=2`. For arbitrary fixed `d` a normalized mean over additional uniform constraint bits has this same degree bound. The two cases of a standard complete source gap would remain distinguishable if one could uniformly compile them into this class; no such general compilation is assumed.

### Exact phase-sensitive elimination

Represent a real Pauli by `P(a,b)=X^a Z^b` using binary tensor labels. Its product rule and inverse are determined by
~~~text
P(a,b) P(c,d) = (-1)^(b dot c) P(a+c,b+d),
P(a,b)^T = (-1)^(a dot b) P(a,b).
~~~
Push the fixed active Cliffords to the right, conjugating each triggered Pauli by the fixed Clifford suffix through which it passes, keeping the sign. This is an exact word manipulation computed by standard binary tableau updates, or by the identities below. For all classical values of `x`, the conditional active operator, with the control-only phase included, has the form
~~~text
(-1)^r(x) P(A(x),B(x)) C0,
deg(A),deg(B) <= d,     deg(r) <= max(2d,deg(g)).
~~~
Indeed the labels are linear combinations of the `f_i` and the Pauli multiplication phase is a degree-two polynomial in the triggers. The fixed matrix `C0` contains the fixed active Cliffords. No per-branch sign is discarded.

Conjugate the designated output Z by the final fixed real Clifford. It becomes a single signed Pauli, with control label `P(u,v)` and active label `P(a0,b0)`. The control matrix element insists on the other branch `x'=x+u` and gives sign `(-1)^(v dot x)`. Put primes on `A,B,r` at `x'`. The relative active Pauli prior to conjugating by `C0` has labels
~~~text
a0+A'+A,              b0+B'+B,
~~~
and the entire phase exponent up to a fixed sign is
~~~text
r'+r + v dot x + B' dot (A'+A) + B' dot a0 + b0 dot A .
~~~
The signs here include the transpose of the bra Pauli. In particular just propagating ordinary symplectic labels would not suffice.

The cross difference of any degree-`j` Boolean polynomial under a fixed shift has degree at most `j-1` (and is zero if the shift is zero). Thus both relative labels have degree at most `d-1` after their constants. The displayed phase has degree at most `max(2d-1,deg(g)-1)`: the product term uses one differenced label. Conjugation by `C0^T` adds only a quadratic polynomial in the relative labels, and changes them linearly. For example H interchanges two labels and adds their product to the exponent; CZ adds the product of the two X labels and toggles the corresponding Z labels; CNOT applies inverse-transpose on Z labels relative to X and adds no phase. X and Z contribute linear signs. Hence the stated degree bound survives, including if both control and active factors of the final Hermitian Pauli separately are real skew matrices.

Write the resulting X-label as `a(x)` and total sign exponent as `F(x)`. The actual bias is exactly
~~~text
1-2p = E_x [ (-1)^F(x) 1[a(x)=0] ].
~~~
The reason is the literal computational-zero matrix element of a real Pauli. For `d<=2` the support condition `a=0` is affine. Solve it by Gaussian elimination, keeping its exact uniform mass `2^{-rank}` (or zero on inconsistency); substituting an affine parametrization does not raise the degree. For arbitrary fixed `d`, instead replace its indicator by `E_lambda (-1)^(lambda dot a(x))`. The degree of this additional term is at most `d`, which is covered by `2d-1`. This gives an honest normalized mean, not an exponentially rescaled path average. If the final reduced phase is quadratic, its mean is computable exactly by binary quadratic elimination.

For the other cases use [Viola's degree-d polynomial generator](https://www.khoury.northeastern.edu/home/viola/papers/d.pdf), choosing its error for sign expectation at most `epsilon`. For fixed degree its explicit seed length is `O(log L + log(1/epsilon))`. Enumerate the seeds and evaluate the verified low-degree polynomial; the signed average and any affine-support mass can be maintained with polynomial bit arithmetic. This is deterministic. The additive bound is on the original physical bias, so probability error is at most half the bias error. E.g. cubic phases need not be resolved exactly to decide the original constant gap. This argument is independent of how many branch states are different or how much entanglement occurs within the active Clifford register.

A short check that coherent interference and the cubic degree can really occur: prepare four control bits in plus states; act on an active zero bit by `X^{x1*x2}` and then `Z^{x3*x4}`, and measure X on control 4. No diagonal mixture of the branches gives this readout. The cross-phase is `x1*x2*x3`, all endpoints are compatible, and the actual bias is `3/4`. The algorithm applies to arbitrary words of the stated class, not only to this check.

## 2. White-box extension to nonconstant Clifford branches

One can sometimes allow a frozen bit to control a CZ or CNOT on **two** active bits, which does not just trigger a Pauli. For each fixed control string the active trace is still Clifford. Allow native active H and affine gates whose Boolean coefficients may depend on frozen bits; importantly the H schedule is fixed. Each gate can be represented by an affine update of active bit labels, phases quadratic in them, or a fresh binary path label at H. A shifted bra branch is read with `x'=x+u`, where the shift comes from the actual final Clifford and designated output.

Make a path sum for the literal relative active circuit (bra word reversed, active output Pauli, ket word). Suppose the symbolic propagation succeeds with a fixed coefficient-degree cap in the Boolean ring of the frozen bits. Each active bit label is affine in the Hadamard path labels, with entries in that ring. Each reported final-zero constraint is therefore affine in the path labels, and the accumulated phase is at most quadratic in them. This can be checked gate by gate by exact ANF arithmetic; if degrees surpass the cap, the test may reject rather than truncating. Encode each final constraint with one uniform Fourier multiplier. If `h` is the total number of native H gates in the relative active word, the resulting formula is
~~~text
bias = 2^(h/2) E_{x,t} (-1)^Q(x,t)
~~~
with all variables uniform, including the multiplier bits. For example the original path sum has factor `2^(-h/2)` and a sum over `2^h` H choices; an endpoint indicator is itself a normalized average. This is why simply fooling the original phase at constant error is not a valid algorithm.

Check a proposed invertible binary-linear change of the path variables `t=(l,r,w)` independent of `x`, and write the resulting phase in a hyperbolic chart
~~~text
Q = l^T B(x) r + l^T b(x,w) + c(x,w)^T r + D(x,w).
~~~
Here `B` is a square `s` by `s` matrix, and there must be no additional within-left or within-right quadratic terms. The chart and its identities are checked on the exact polynomial derived from the word. One admissible certificate is an explicit inverse of `B(x)` with fixed degree, checked by polynomial matrix multiplication in the Boolean ring. A directly computable special case is `B=I+N(x)`, when some fixed positive power of `N(x)` is identically zero: check that identity and use the finite geometric sum. The entries of `B` need not be constant; for example arbitrary upper off-diagonal polynomial blocks in a two-block unitriangular matrix qualify. The inverse is not an oracle for the conditional state.

Sum the whole left variable exactly. It forces `r=B(x)^(-1)b(x,w)` independently of its other appearance. Thus summing both variables, including the original physical factor, gives
~~~text
bias = 2^(h/2-s) E_{x,w} (-1)^[D(x,w)+c(x,w)^T B(x)^(-1)b(x,w)].
~~~
There is no unchecked Gauss sign or determinant scale: the constraint has precisely one solution for every fixed `x,w`. The new phase has bounded total degree provided the verified coefficients and inverse have bounded degree (in `w` the original phase is quadratic and the linear channels are linear). If `h/2-s=O(log L)` above, choose the generator accuracy `epsilon min(1,2^(s-h/2))` and enumerate in polynomial time. This permits elimination of a large parameter-dependent Gaussian block across the complete two-branch word. The chart may be supplied as a polynomial-size *checked* witness. We claim automatic testing of a proposed chart, and automatic elimination for the core class in section 1, **not** general discovery of a chart.

General real BQP can be written with H and CCZ, as in the usual real circuit and [structured Fourier](https://arxiv.org/abs/2609.34659) forms. That alone does not make the same controls read-only, does not bound the symbolic degree of path coefficients, and does not provide inverse-certified blocks absorbing the physical normalization. In particular the broad H/CCZ low-degree path reduction in [Montanaro](https://arxiv.org/abs/1607.08473) does not imply the polynomial normalization required here. This is a checkable positive route for a nontrivial class of genuinely coherent measurements, not a claim that the source compilation extends to all BQP, and not a separation.

[The companion exact verifier](verify_coherent_control_elimination.py) tests the signed Pauli formulas against direct physical statevectors, including different control branches, and checks the variable hyperbolic fibre (normalization and sign) by exhaustive small calculations. The resource bound follows from the proofs and the explicit polynomial generator, not from those finite checks.

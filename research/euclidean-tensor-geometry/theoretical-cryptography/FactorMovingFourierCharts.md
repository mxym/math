# Tracking genuine alternating cubic layers by recognized Fourier-dual permutation charts

The [nonlinear block-code compiler](FactorNonlinearCodeBridges.md) permits an extensive initial cubic phase but checks that its subsequent logical gates are Clifford. Here a different restricted simulator allows **arbitrarily many genuine logical cubic phase layers**, alternating with Hadamard on every qubit. It checks a strong flat-Fourier-chart condition at every layer. The transformation used is the classical Maiorana–McFarland bent-function duality (see [Roetteler](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/Roetteler200811.3208v2.pdf)); our addition is a verified sequence recognizer with an unknown quadratic inverse and explicit tests against the frozen difficult inputs. No general tractability or new bent-function construction is asserted.

## A layer test with no inverse oracle

Use two specified \(m\)-wire registers. Start all \(2m\) qubits in plus. A physical layer is a list of Boolean signs of degree at most three (native Z, CZ, CCZ and optional global sign), followed by \(H^{\otimes 2m}\). In the currently oriented registers \((u,v)\), represent the actual state by amplitudes \(2^{-m}(-1)^{F(u,v)}\). Fold the entire next diagonal layer into \(F\) by symmetric difference. Read the resulting multilinear polynomial from the listed physical wire indices; reject unless it is
\[
 F(u,v)= u\cdot P(v)+h(v), \qquad \deg P_i\le2,\ \deg h\le3.
\]

Decide *exactly* whether \(P\) admits an inverse of degree at most two. Over the binary Boolean ring form \(1,P_i,P_iP_j\) for \(i<j\). Express each as an ANF coefficient column of degree at most four and row-reduce them, carrying along their corresponding output monomials \(1,w_i,w_iw_j\). For each input coordinate \(v_i\), solve column membership. Success for all \(i\) constructs \(V_i\) with \(V(P(v))=v\) identically, hence \(P\) is an injective and thus bijective self-map of the finite cube and \(V=P^{-1}\). Conversely any quadratic inverse gives those expressions. No unverified permutation or interpolation assumption is required. Compute \(h(V)\) exactly (pretest degree at most six); reject if its reduced Boolean degree exceeds three.

For destination frequency coordinates \((a,b)\) of \((u,v)\), direct orthogonality gives
\[
 2^{-2m}\sum_{u,v}(-1)^{u\cdot P(v)+h(v)+a\cdot u+b\cdot v}
 =2^{-m}(-1)^{b\cdot V(a)+h(V(a))}.
\]
Exchange the *roles* of the registers, not the physical wires, to continue. Thus the transformed amplitudes have their exact physical magnitude and sign, without postselection or a growing normalization factor. At the end the prior phase \(F\) has total degree at most three. For a real Hermitian Pauli \(X^\alpha Z^\beta\) the physical bias is
\[
 \mathbb E_z(-1)^{F(z+\alpha)+F(z)+\beta\cdot z}.
\]
A negative signed Pauli flips this result. A final Clifford readout can be absorbed in the tested Pauli. Binary Gaussian elimination computes the exact zero or signed inverse power of two since the exponent is quadratic. Width of the ANF coefficient space used in the largest substitution is \(O(m^6)\), with only \(\operatorname{poly}(m)\) columns, splits and coefficient bits per layer. This yields deterministic polynomial **bit** time in the raw list length and \(m\), independent of the number of underlying state amplitudes. The two-register partition and the full-H boundaries are specified, not found by searching for hidden affine gauges.

## What the positive tests do and do not say

The generated deep controls plant a target quadratic permutation at each Fourier boundary in order to manufacture positive instances, but the executing simulator receives only the actual diagonal polynomial lists in fixed physical coordinates. It recomputes every inverse from those lists. The planted maps use nonsingular linear transformations on two blocks and add an arbitrary quadratic of the first into the second; inverses remain quadratic. Cubic offsets are also exercised. The tests use a fixed-gap final Pauli with bias \(1/2\) and probability \(1/4\). On an independent eight-wire instance (seed 11, three layers), literally swapping the first two *physical diagonal banks* while leaving the global H boundaries and measured Pauli unchanged changes the bias from \(1/2\) to zero, checked by integer physical state vectors. The later cubic layers are not mere diagonal gates through a commuting entire circuit. Planted instances are not evidence that arbitrary inputs admit the chart, or that no more efficient rewrite exists.

| Wires | Full-register H layers | Listed diagonal sign monomials | Largest retained phase terms | End-to-end chart computation |
|---:|---:|---:|---:|---:|
| 12 | 8 | 158 | 22 | ~1 ms |
| 20 | 16 | 1,026 | 59 | ~13 ms |
| 32 | 24 | 5,308 | 157 | ~193 ms |
| 48 | 32 | 20,772 | 354 | ~3.54 s |

In the last row every one of the 32 diagonal layers contains degree-three terms (13,853 cubic monomials in total). Times on one JS runtime include sign parsing, finite-field inverse recognition, all dual updates and the physical readout, excluding fixture generation. On the same 12-wire input an actual uncompressed integer Walsh–Hadamard state-vector calculation took ~67 ms and returned the identical result. No infeasible dense controls were timed or extrapolated. Fifty-five independently applied small physical readouts agreed with exact integer state vectors. The quadratic-inverse decision also agreed in 120 comparisons with explicit image enumeration and ANF interpolation of the inverse when the image was the full cube.

## Two sharp reasons to decline

1. Even a genuinely bent Maiorana–McFarland input can have a dual outside this representation. The triangular permutation \(P=(x_1,x_2,x_3+x_1x_2,x_4,x_5+x_3x_4)\) is bijective; its inverse's fifth coordinate contains the cubic term \(y_1y_2y_4\). The recognizer correctly declines it. Reversible-circuit representations of high-degree inverse maps alone do not make the final derivative expectation easy.
2. On the actual frozen 15-wire/16-layer and 18-wire/10-layer controls, the **first** full-H transition already fails the constant-magnitude prerequisite, independently of how the two rails might be linearly labeled. The first diagonal phase consists of respectively five or six independent CCZ triples. The unnormalized Walsh coefficient at zero is \(6^k\); at a frequency flipping a single bit it is \(2\,6^{k-1}\), with unequal magnitudes. Direct enumeration yields respectively \((7776,2592)\) and \((46656,15552)\). The 15-wire case also lacks equal-sized rails as written. This is a rigorous negative certificate for this flat-chart trajectory, not evidence of a quantum speedup or a complexity separation.

For earlier use of a bent contraction with an affine-leaf lower bound, see [the polarized leaf note](FactorPolarizedBentLeaves.md). The unresolved step is a physically stable representation for nonflat intermediate Fourier spectra, or a different recognizer still producing a small *readout* representation when no global flat state chart exists. Run `node verify_factor_moving_fourier_charts.js`.

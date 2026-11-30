# Phase-independent conditional memory of the actual target
**Scope.** This is one bounded deterministic simulation attempt, not a complexity separation. The circuits are the same frozen real H/CCZ schedules on 15 wires and 16 banks and on 18 wires and 10 banks. Use their generated three matchings and \(t=\lfloor n/2\rfloor\) as the target. Do not vary the layout, target, horizon, or memory cap after seeing the data.

## Factorization and budget

In the alternating Fourier frame an even bank is diagonal and an odd bank is its Hadamard conjugate. Write a bank as environment-only \(E_j\) and the target-controlled environment involution \(C_j\). In an even (odd) bank the control basis is Z (X); \(C_j\) is a CZ (CZ conjugated by both environmental Hadamards). The factors commute within the bank, not necessarily between banks. The true input in this frame is all plus.

At a cut immediately after the \(k\)-th target interaction, let \(v_s\) be the normalized environment vector from target label history \(s\) of length \(k\). Evolve in the physical environment frame rather than explicitly forming conjugated influence words. The same last \(E_{k-1}\) can be omitted from every record: it conjugates the environment subspace and leaves all overlaps and projection losses unchanged. Each branch is unitary. The actual coherent state at the cut, up to this environment-only transformation, is
\[
 \psi_k=2^{-k/2}\sum_{s\in\{0,1\}^k}(-1)^{\sum_{j=0}^{k-2}s_j s_{j+1}}
     |s_{k-1}\rangle\,v_s.
\]
The last target ket is in the last control basis. Initial plus gives the first uniform factor; every staggered X/Z basis change gives the displayed adjacent phase. This is not a measurement or a classical mixture during the simulation.

The proposed memory is a single environment subspace per time, reused across all target branches, built by principal-component projection of the **phase-independent** record ensemble \(\rho=(1/h)\sum_s|v_s\rangle\langle v_s|\), \(h=2^k\). With orthonormal embeddings \(B_j\), two dense transfers \(B_{j+1}^*E_j C_j^b B_j\), \(b=0,1\), would update the \(2r\) logical coordinates, with the exact target basis change. The predeclared budget was \(2dr^2\le 2^{n-1}\) real transfer coefficients in total, i.e. at most half the full state's entry count over the whole plan. This is a restricted arithmetic budget, not a lower bound for structured or streamed transfer matrices. The timing gate was at least 10% faster on both circuits including construction and checking. Test the first cut with \(2^k\ge 2r\) at maximum \(r=\lfloor\sqrt{2^n/(4d)}\rfloor\), before constructing the other transfers.

An all-bank memory would replace each unitary output by its orthogonal projection. For the retained, possibly unnormalized incoming vector \(x_j\), the local squared error is \(\|x_j\|^2-\|x_{j+1}\|^2\), obtained from the verified compressed transfer. Telescoping under unitary propagation bounds the final physical vector error by the sum of local square roots; the signed bias of any norm-one measurement differs by at most twice that sum. For a single normalized cut projection with discard \(q\), pure-state trace distance gives a bias-error bound \(2\sqrt q\) for any measurement after any true unitary suffix. A certificate promising absolute bias error 0.05 using this bound alone must therefore have \(q\le 1/1600\). No final probability or full simulated trajectory is needed to check this sufficient condition. If only the phase-independent average discard \(\tau\) is tracked, Cauchy–Schwarz within the two last-target bins gives \(q\le 2^{k-1}\tau\); this sufficient bound is inspected separately and is not a lower bound on \(q\).

## Certified computation at the fixed cuts

Construct the raw environment history rows from all ones and set \(G_{ss'}=\langle v_s,v_{s'}\rangle\) by their Gram matrix divided by the environment dimension. The omitted final \(E\) affects neither \(G\) nor \(q\). For a selected dyadic \(h\times r\) matrix \(V\) of Gram eigenvector proposals, the mathematical memory is exactly the span of the corresponding environment combinations, not a presumed exact eigenbasis. Let \(C\) be the \(h\times2\) matrix of the signed coefficients in the coherent state. Its entries are dyadic at both tested even cuts. The actual discarded squared amplitude is
\[
 q=\min_W \operatorname{tr}((C-VW)^*G(C-VW)).
\]
For any proposal \(W\), put \(K=V^* G V\), \(R=V^*GC-KW\), and \(e=\operatorname{tr}((C-VW)^*G(C-VW))\). Completing the square gives \(q=e-\operatorname{tr}(R^*K^{-1}R)\). A positive Gershgorin lower bound \(\kappa\) on \(K\) therefore gives \(e-\|R\|_F^2/\kappa\le q\le e\). This uses the actual adjacent phases and is not inferred from the phase-independent ensemble loss.

The raw history rows are exact in binary64: a reflection touching \(2^\ell\) entries is \(I-(2/2^\ell)ww^T\) with signs \(w_x=(-1)^{|x|}\), \(\ell=2\) or \(3\). It increases the common denominator by a factor of at most \(2^{\ell-1}\). Every input row has norm \(\sqrt{2^{n-1}}\), and the largest intermediate signed sum is bounded by eight times this norm. The script checks the bit margin before each such gate (final denominator exponents 19 and 34). A Gram-entry binary64 dot product then has absolute error at most \(\gamma_{2^{n-1}+8}\) plus slack for subnormals, because the normalized absolute dot product is at most one. Remaining small matrix checks use rational entry-error enclosures on binary64 products and sums. Neither eigensolver nor linear-solver proposals are assumed accurate.

For the phase-independent optimum, take the complete approximate orthogonal eigensystem \(V_0,\Lambda\). If \(a\ge\|V_0^*V_0-I\|\), \(a<1/2\), and \(b\ge\|GV_0-V_0\Lambda\|\), its polar factor \(U\) obeys \(\|V_0-U\|\le a\). Using \(\|G\|\le h\), triangle inequalities yield
\[
 \|G-U\Lambda U^*\| \le 2b+(h+3\|\Lambda\|)a.
\]
Weyl bounds the top-\(r\) eigenvalue sum of \(G\); its nonzero eigenvalues divided by \(h\) equal those of \(\rho\). The reported interval is for the **minimum average** discard over all \(r\)-dimensional environment spaces, while the actual coherent loss interval is for the implemented principal projection only.

## Results

| Frozen schedule | Selected cut | Dense memory \(r\) | Optimal average discard (outward) | Actual coherent discard (outward) |
| --- | ---: | ---: | ---: | ---: |
| 15/16 | 6 | 22 | [0.05425378, 0.05425379] | [0.04900382, 0.04900383] |
| 18/10 | 8 | 80 | [0.05342334, 0.05342365] | [0.05472387, 0.05472392] |

The one-cut norm-based **bias bounds**, rounded upward, are 0.442737 and 0.467863, not bias-error lower bounds. The \(1/1600\) squared-mass gate fails even when the actual coherent phases are retained. This neither rules out a subspace specially optimized for the known coherent state or measurement, nor proves that the actual final biases differ materially after the projection, nor addresses other noncommuting memories. In particular the physical vector at a single cut always has target/environment Schmidt rank at most two; obtaining those two environment directions without doing full evolution is a different problem.

The complete screen alone already cost **48.18 / 1550.10 ms** versus **21.45 / 71.62 ms** for the full alternating Fourier frame on the same pinned CPU, seven cold interleaved trials, including matching generation, history construction, Gram matrix, proposals, and rational certificates. The screen visits \(h\,2^{n-1}\) history entries at the selected cut; that cost counts, but is not asserted to be inherent to all Gram constructions. No transfer or final shortcut was accepted. No final answer was used to determine this comparison. Independent full Walsh matrices checked the history phases and exact recombination in 48 small circuits; nondegenerate projections there were also checked against independently formed environment QR factors.

Run the default for refusal certificates using only the gate schedule; pass `--test` for the independent small controls and `--benchmark` for the cold matched reference costs. The default does not import the full solver.

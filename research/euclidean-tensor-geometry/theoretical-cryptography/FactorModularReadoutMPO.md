# Exact joint MPO/MPS attempts on the original two hard readouts

After the coordinate [conditional-sector tests](FactorConditionalReadoutBlocks.md), we tested a genuinely non-coordinate joint tensor path. The operator propagates backwards as an exact matrix product operator (MPO) in the real Pauli monomial basis. It could either meet the uniform product input at time zero, or meet a forward state given as an exact MPS on the same wire order. This tests **both** actual frozen readouts, not a generic width proxy or a replacement by an easy example.

The concrete requirements were to retain fewer coefficient and contraction-work cells than a dense state, and not exceed the existing exact-physics numerical route in total time. A completed residue path would have zero field error and combine with enough odd moduli for zero physical error by [the proved dyadic reconstruction bound](FactorByteCRTFrame.md). On these fixtures the tested paths fail **before** a complete residue, and none of the available meeting boundaries solves the storage problem for a single dense-core MPS and MPO.

## 1. Actual target tensor and exact gates

Work in the [alternating Fourier frame](FactorAlternatingFourierFrame.md). At the final cutoff of both instances the true readout is
\[
 Z_t\,(I+X_a+X_b-X_aX_b)/2
\]
on the measured wire and the two controls of its last triple. The opposite parity is analogous (\(X_t\) and the two \(Z\) controls). These are four product Pauli words. For each chronological earlier triple:
* If \(D\) is its CCZ sign, conjugating \(X^\alpha Z^\beta\) gives the same shift \(\alpha\), multiplied by the signed derivative \((-1)^{P(x)+P(x+\alpha)}\), \(P(x)=x_1x_2x_3\). The exact three-bit integer Walsh expands that derivative. The \(64\times64\) local map has dyadic entries.
* If the frame is conjugated by local H, swap the \(X,Z\) bits and include the exact sign \((-1)^{\alpha\cdot\beta}\), apply the same map, and swap back.

A disjoint gate outside the actual backwards cone is not executed. Terminal contraction with the physical uniform plus input only selects the \(I,X\) entries per wire. All operations in this probe are exact in the prime field of order 65,521, including the rank splits. Local map orthogonality is checked in that field.

We implemented two layouts with joint rather than computational-coordinate tensors:
1. **Bank alignment with swaps.** Among triple orders respecting the current within-triple order, find the minimum adjacent swap count by a subset dynamic program. Bring the triple sites together and contract the superoperator into those tensor cores. Each internal bond is determined by actual matrix rank over the field.
2. **Non-adjacent zip.** Keep a fixed order. Compile the three-site superoperator as a little three-core tensor, transmit its bond through the gap sites as identity on the physical terms, and absorb it by left-to-right exact rank splits. A reverse sweep compresses the completed operation. Two fixed orders were tested: numerical and the best total span among the numerical order and the three supplied matching orders.

A resource test counts live dense core cells, the local superoperator tables and the planned tensor/rank-factor work blocks. This is **implementation admission accounting**, not a measured process peak or a mathematical lower bound on raw workspace for another kernel. The live core count is separate. With the swap algorithm, the bond ranks in a completed operation are the exact unfolding ranks in its current order: terminal ranks are initialized by exact splits, and a contiguous invertible gate or swap leaves the two exterior environment ranks unchanged. Inside ranks are computed with full-rank exterior environments. This does not imply that different wire orders or sparse core storage require the same count. Transient nonswap bonds before its reverse sweep also need not be minimal.

Eighteen smaller exact controls check both kernels against the physical signed readout. Their unnormalized decimal integers and powers of two are within exact binary64 range in those controls; the frozen paths themselves are checked only by the algebraic field operations and resource tests.

## 2. Refusals on the two actual inputs

Backward bank numbers are zero based. The strict cap is the dense state count \(2^n\) for core plus planned work cells, and the table contains the probe elapsed time with **input generation and all executed construction**. The matched existing complete method is the certified alternating frame on the same machine/thread. It is not a different circuit or weaker bias budget. Refusal times are representative single diagnostics; the existing complete run is a five-run median.

| Wires / banks | Mode | Last completed backward bank under strict cap | Refusal bank | Partial cost | Complete existing |
|---|---|---:|---:|---:|---:|
| 15 / 16 | aligned swaps | 13 | 12 | 31 ms | 24 ms |
| 15 / 16 | non-adjacent, numeric order | 14 | 13 | 37 ms | 24 ms |
| 15 / 16 | non-adjacent, span order | 14 | 13 | 39 ms | 24 ms |
| 18 / 10 | aligned swaps | 6 | 5 | 137 ms | 73 ms |
| 18 / 10 | non-adjacent, numeric order | 7 | 6 | 192 ms | 73 ms |
| 18 / 10 | non-adjacent, span order | 7 | 6 | 268 ms | 73 ms |

None of these costs includes a finished result for even **one** residue. Relaxing the cap to \(4\cdot2^n\) still refuses. In the aligned-swap path a transient completed tensor update then needs 41,528 and 386,768 live dense cells before the next refusal; these exceed a full raw state. The independently attempted zipper paths also generally hit a big work block; in the respective span-order relaxed runs their largest live core counts already reach 33,204 / 366,756 cells. Even though these spectra are irrelevant to the existence of smaller representations in another order, they are useful limits for the actual paths tested.

## 3. An exact joint meeting obstruction, not just a tensor allocation choice

For each completed bank boundary under the **strict** cap, as well as the terminal cutoff, assume one stops the backward readout train and uses a forward exact pure-state MPS in its current order. If the readout has omitted identity wires, append them in the deterministic layout used in the test. To bound that forward representation we advance the actual prefix in a separate dense **diagnostic** over the same prime and reshape only at the stated boundary. Gaussian elimination on the central state matrix unfolds certifies maximal ranks in every tested join:
* 15 wires: the adjacent 7|8 and 8|7 bond ranks are both 128. The central physical-dimension-2 core by itself is \(2\cdot128^2=32,768\) dense cells.
* 18 wires: ranks at the 8,9,10 prefix lengths are \(256,512,256\). Either central core alone is \(2\cdot256\cdot512=262,144\) dense cells.

Reduction modulo the prime cannot inflate the real rank of a dyadic tensor. Thus those are necessary real exact ranks too, for the displayed layouts and cuts. The **single** forward core already fills the entire strict potential memory budget, before holding the backward observable train or a contraction environment. This rules out the contemplated exact joint implementation there, not just one MPS builder or one over-eager scratch allocation. The dense prefix diagnostic does not read the final output.

The stop here is limited. We do not claim a lower bound for all layouts, non-chain operators, sparse-gauge processing, or joint readout-specific approximation. An approximate direction would require a certificate of the signed contribution of discarded joint tensors, not just inspecting exact ranks or a local fractional norm. No error estimate for a refused solve is reported. A standard one-vector alternating solver remains the faster complete route for the two actual cases.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_modular_readout_mpo.py --test**.

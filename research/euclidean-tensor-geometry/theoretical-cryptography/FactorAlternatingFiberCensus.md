# Exact causal-component and active-fiber limits in the alternating frame

The [alternating Fourier frame](FactorAlternatingFourierFrame.md) removes the global H gates from the written simulation. This does not itself produce independent basis-state components or sparse rank-one update fibers. We test both possibilities on the original two nonflat circuits, not on synthetic easy trajectories.

## 1. No independent coordinate components across a whole odd bank

An odd-frame CCZ is \(R=I-2|---\rangle\langle---|\). In the computational basis each diagonal entry of its eight-by-eight matrix is \(3/4\), and every off-diagonal entry is \(1/4\) or \(-1/4\). A complete matching bank is, up to wire relabeling, a tensor product of these operators. Consequently **every** input-output matrix entry of the bank is nonzero. The bipartite support graph from input coordinates to output coordinates is complete.

In particular no nontrivial partition into independent computational-coordinate blocks can be carried across that bank for **arbitrary** input vectors. Allowing different coordinate partitions at its two ends does not help: each output coordinate has a neighbor in every nonempty input block. This argument says nothing about other bases, actual state cancellations, correlated sum-of-products representations, or the support of only a specified readout.

## 2. Exact activity of the true orbit's reflection fibers

At a single triple update, fix the other \(n-3\) coordinates. Let \(s\) be the signed sum of the resulting eight amplitudes against the \(|---\rangle\) character in the unnormalized-one numerical scale. The reflection changes **all eight** amplitudes of that fiber iff \(s\ne0\). The verifier propagates the actual alternating-frame input and counts these fibers, not local matrix connectivity alone.

Every coefficient is dyadic. After at most \(r\) reflections its denominator divides \(4^r\), since each update adds a signed quarter of a sum. The real physical frame state has norm \(2^{n/2}\) in this scale. Consequently a signed eight-cell sum written with denominator \(4^r\) has numerator of absolute value at most \(4^r 2^{(n+3)/2}\). Evaluate the exact gate operations modulo pairwise coprime odd integers; division by four is invertible. The product of the listed moduli is above twice this numerator bound. Thus a fiber has zero residue for **all** moduli iff its actual sum is zero. This is an exact counting argument, not a prime collision probability. Individual modular array products and accumulated sums are within signed 64-bit bounds.

| Wires / banks | Fibers per reflected gate | First odd-bank exact activity | Minimum activity at any later gate | Latest condition |
|---|---:|---|---:|---|
| 15 / 16 | 4,096 | 64, 64, 196, 568, 4,096 | 4,002 / 4,096 | all gates in the last three odd banks fully active |
| 18 / 10 | 32,768 | 512, 512, 896, 1,592, 7,168, 32,768 | 31,928 / 32,768 | last odd bank has exactly one zero fiber across its six gates |

Both minima exceed 97%. Moreover after **each** complete odd bank the first modulus already proves every basis amplitude in the unnormalized-one scale differs from \(0,1,-1\) (including the very first bank). Thus exact sparse exception storage around the initial constant or a sign vector has full coordinate support after that bank. A more structured analytic backbone might still help, as in the separate exact prefix stencil, but the tested zero-fiber method cannot skip a meaningful fraction of the later arithmetic. A different gate order may change within-bank activity; the table uses the frozen order.

The verifier includes ten independent small rational signed-sum controls, but all limit conclusions use the two fixed full cases. It does not evaluate or consult the final measurement. The result rules out limited computational-coordinate compression mechanisms; it is not a hardness statement.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_alternating_fiber_census.py --test**.

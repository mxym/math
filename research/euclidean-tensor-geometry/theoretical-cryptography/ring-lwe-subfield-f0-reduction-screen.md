# A finite screen of bottom-field module reduction

**Status, 2026-11-30.** This is a reproducible negative screen of one concrete bottom-field heuristic for the polynomial-time Ring-LWE recovery goal. It does not rule out recursive tower reduction or other module algorithms. The script is `tower_module_reduce_experiment.py`.

## Construction and metric

Let \(N\in\{16,32\}\), \(R=\mathbb Z[X]/(X^N+1)\), and \(F_0=\mathbb Q(X^{N/4})\cong\mathbb Q(\zeta_8)\). For uniform \(a\in R_q\), compare bases of the rank-two graph lattice

\[
\Lambda_a=\{(x,y)\in R^2:y\equiv ax\pmod q\},\qquad \det_{\mathbb Z}\Lambda_a=q^N.
\]

The module basis over \(\mathcal O_{F_0}=\mathbb Z[X^{N/4}]\) consists of the \(N/4\) shifts of \((1,a)\) and the \(N/4\) shifts of \((0,q)\). Each module basis vector gives a four-row integer orbit under multiplication by \(1,X^{N/4},X^{N/2},X^{3N/4}\). The heuristic performs nearest-four-dimensional coefficient reduction by earlier module blocks and adjacent block swaps based on projected Gram volumes. Every elementary operation preserves the module lattice. The floating-point nearest-plane and swap scores make this an experimental heuristic, not a certified module LLL theorem.

The reported quantity is \(\delta_{\min}=(\min_i\|b_i\|_2/\sqrt q)^{1/(2N)}\), where \(b_i\) runs through **basis rows**; lower is better. This is a basis-quality measure, not a Ring-LWE secret recovery rate. Integer baselines use `fpylll` LLL followed by BKZ with block size 20 or 30 and at most four loops. `F0+BKZ` starts those same BKZ runs from the module-reduced basis.

## Finite results

| \(N\) | \(q\) | Seed | \(F_0\) alone | Integer LLL | BKZ-20 | BKZ-30 | \(F_0\)+BKZ-20 | \(F_0\)+BKZ-30 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 257 | 17 | 1.016005 | 1.015689 | 1.013257 | 1.013257 | 1.013257 | 1.013257 |
| 16 | 257 | 29 | 1.021456 | 1.015389 | 1.015389 | 1.015389 | 1.015389 | 1.015389 |
| 16 | 257 | 43 | 1.017065 | 1.017127 | 1.016981 | 1.016981 | 1.016981 | 1.016981 |
| 32 | 641 | 17 | 1.018973 | 1.016896 | 1.012556 | 1.013564 | 1.014134 | 1.013134 |
| 32 | 641 | 29 | 1.018611 | 1.017697 | 1.014227 | 1.012763 | 1.014979 | 1.013370 |
| 32 | 641 | 43 | 1.019275 | 1.016690 | 1.012783 | 1.013352 | 1.013370 | 1.013671 |

The bottom-field pass did not produce a systematic improvement over integer LLL, BKZ-20, or BKZ-30. BKZ-30 can return a slightly worse *minimum basis row* than BKZ-20 because finite BKZ loops optimize a basis globally rather than monotonically optimizing this particular metric. One \(N=32\) seed improved slightly after bottom-field preprocessing; the other two did not. These six graph lattices are too small and few to justify an asymptotic conclusion.

## Reproduction and remaining algorithmic question

Under WSL Ubuntu with `numpy` and `fpylll`:

```sh
python3 tower_module_reduce_experiment.py --n 16 --q 257 --seed 17 --max-swaps 5000
python3 tower_module_reduce_experiment.py --n 32 --q 641 --seed 17 --max-swaps 5000
```

The script prints JSON with the initial and reduced quality, elapsed time, operation counts, and a `complete` flag. More seeds can be run with the same flags. The route still needs a genuine tower mechanism that controls the successive minima or obtains Ring-LWE decoding success with polynomial work. A single pass over \(\mathcal O_{F_0}\) did not supply one.


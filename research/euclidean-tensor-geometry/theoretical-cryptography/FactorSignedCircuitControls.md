# Controls beyond the repeated-matching circuit

The earlier [fixed-error six-layer comparison](FactorVectorizedSixLayerScaling.md) reused three matchings. The earlier [depth profile](FactorSignedDepthProfile.md) also reused them. This note checks two substantially different input constructions without changing the physical bias target or fitting to the reference. None of these finite benchmarks is an assumption or theorem about general BQP circuits.

## 1. Independently drawn nonlocal matchings

Use n divisible by three. For each layer, draw another uniform-index shuffle from the stated seeded generator and divide consecutive positions into triples. Put CCZ on each triple and a global Hadamard layer between CCZ layers. Start from zero, prepare the all-wire Hadamards, and end with Hadamard on wire floor(n/2), measured in Z. There is no selection or resampling of matchings based on the answer; the listed seeds happened to give distinct matchings within every circuit. There are two seeds at each of ten (n,D) settings.

The same prior phase-to-factor transforms, fixed 24-trial structural selection, and deterministic signed-grid verification were used. Resource caps are 23 for a selected bucket's remaining width and 30,000,000 total output cells. The exact support mass bounds the accumulated local rounding error in physical normalization. No reference result is required to produce a bias certificate; all accepted estimates below are verified against separately bounded state-vector output. Acceptance probability error is half the bias error. "Nonzero" is a count of stored nonzero signed bucket entries, not a count of independent Pauli or phase terms.

| n/D | Seed suffix | Nonzero | Width/slots | Bias error bound | Plan+solve s | Hard state s |
|--:|--:|--:|--:|--:|--:|--:|
| 9/6 | 379 | 9,112 | 11/18,055 | 0.04717 | 0.2141 | 0.0007000 |
| 9/6 | 380 | 4,622 | 10/7,967 | 0.02984 | 0.2059 | 0.0005000 |
| 9/8 | 379 | 14,180 | 10/21,967 | 0.03562 | 0.4346 | 0.001000 |
| 9/8 | 380 | 12,439 | 11/19,247 | 0.03143 | 0.4269 | 0.0005000 |
| 12/6 | 385 | 44,444 | 14/101,543 | 0.03013 | 0.3231 | 0.0009000 |
| 12/6 | 386 | 6,568 | 11/12,191 | 0.04679 | 0.3491 | 0.001400 |
| 12/8 | 385 | 208,111 | 15/320,591 | 0.04528 | 1.054 | 0.001400 |
| 12/8 | 386 | 96,602 | 15/161,799 | 0.04051 | 1.252 | 0.005400 |
| 15/6 | 391 | 136,435 | 17/497,727 | 0.04370 | 1.176 | 0.01770 |
| 15/6 | 392 | 121,741 | 15/221,103 | 0.02557 | 0.6785 | 0.004200 |
| 15/8 | 391 | 1,312,477 | 17/1,959,087 | 0.02910 | 2.191 | 0.006000 |
| 15/8 | 392 | 1,388,070 | 18/3,048,879 | 0.02732 | 1.805 | 0.005600 |
| 18/6 | 397 | 87,521 | 16/250,903 | 0.03258 | 0.5843 | 0.04400 |
| 18/6 | 398 | 85,517 | 17/343,623 | 0.02514 | 0.7899 | 0.03340 |
| 18/8 | 397 | – | 25/128,094,111 | – | 2.842 | 0.06210 |
| 18/8 | 398 | – | 22/35,551,079 | – | 3.837 | 0.1436 |
| 21/6 | 403 | 7,502 | 11/14,703 | 0.02533 | 0.6221 | 0.5597 |
| 21/6 | 404 | 90,770 | 16/309,511 | 0.04733 | 1.002 | 0.4302 |
| 24/6 | 409 | 902,203 | 19/2,643,223 | 0.02536 | 2.273 | 6.232 |
| 24/6 | 410 | 241,550 | 16/499,295 | 0.03025 | 0.9558 | 5.097 |

The two 18-wire depth-eight cases hit different parts of the chosen cap: widths 25 and 22, with 128,094,111 and 35,551,079 slots. Everything else met the requested 0.05 threshold. The width-22 rejection is not a theorem that these circuits require exponential precision or cannot be approximated. For the 24-wire depth-six rows, both measured end-to-end (including planning) times are lower than the hard state-vector comparison. This verifies that the measured crossing does not require repetitively using the same three matchings; it does not give a crossover theorem for independently sampled circuits.

The initial exact greedy tensor cap rejected three of the four 21/24-wire circuits. The additional replay increased it to width 25 and 80 million slots, keeping the same contraction order, single-thread machine and exact centered-CRT recovery. It completed all four, with the following four comparisons. For rows where the compressed method is slower, the exact state/tensor routines remain useful baselines.

| n/seed suffix | Compressed s | Hard state s | Exact greedy tensor s | Tensor width/slots | Exact bias |
|--:|--:|--:|--:|--:|--:|
| 21/403 | 0.3603 | 0.3151 | 0.06141 | 13/58,315 | 114655/2097152 |
| 21/404 | 0.8636 | 0.3597 | 23.83585 | 25/78,339,619 | 7448889/134217728 |
| 24/409 | 1.4714 | 5.6050 | 20.78015 | 24/67,042,627 | 604125/16777216 |
| 24/410 | 0.9194 | 5.6244 | 19.20466 | 24/50,151,067 | 1781511/16777216 |

These numbers do not compare against all tensor contraction orders or other circuit optimizations. The common root certification check is exact; elapsed seconds are machine measurements and timing changes across runs are expected.

## 2. A structured reversible arithmetic control

For word width m, the input bits are a,b in {0,1}^m and a carry-in t. Use one fresh zero work bit per carry step, compute

    c_0 = t,
    c_(j+1) = a_j b_j XOR a_j c_j XOR b_j c_j.

Each step uses three Toffolis with shared fresh target, each Toffoli exactly H/CCZ/H on its target. Apply a Z to the last carry and undo the computation, thus resetting all work bits exactly. The circuit has 3m+1 wires and 20m+3 gates including leading superposition preparation and final Hadamard on t. There are no external moduli or secrets.

For any fixed a,b, changing carry-in propagates through one digit if and only if a_j XOR b_j=1. At the output it changes c_m if and only if all m independent digit parity bits are 1. The interference on t after the sign phase therefore gives the exact bias 1−2^(1−m). This independent value is checked against a bounded state vector when n<=22. It verifies the complete implemented arithmetic normalization, not an assumption about the approximate solver. The family has a simple transfer structure; it is an explanatory positive control, not a representative hard quantum calculation.

| Word width | Wires/gates | Raw/active path bits | Width/slots | Nonzero | Bias error bound |
|--:|--:|--:|--:|--:|--:|
| 2 | 7/43 | 53/0 | 0/0 | 0 | 0 |
| 3 | 10/63 | 78/2 | 1/3 | 3 | .0468751 |
| 4 | 13/83 | 103/4 | 1/7 | 7 | .0351563 |
| 5 | 16/103 | 128/6 | 1/11 | 11 | .0395508 |
| 6 | 19/123 | 153/8 | 1/15 | 15 | .0395508 |
| 7 | 22/143 | 178/10 | 1/19 | 19 | .0370789 |
| 10 | 31/203 | 253/16 | 2/33 | 32 | .0389329 |

The last run's plan+solve time was about 1.45 s on the 31-wire arithmetic case, with no full state-vector attempt; the linear-time mathematical ideal is faster for this particular structure. Structure discovery, rather than the numerical solve, dominates these greatly reduced arithmetic cases. The deeper random tests are instead blocked by width/slot counts. Neither claim implies a uniform compiler for general circuits.

## Replay

From this research directory with the earlier checkers available:

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_signed_circuit_controls.py --tensor
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_signed_circuit_controls.py --wide-tensor

Run ordinary Python, not -O. The first runs all 27 cases with the original exact comparator limits; the second replays the four widened tensor comparisons. Each exact CRT result also checks both the rounded estimate's bound and the independent state-vector bound. The CSV contains the matrix of signed measurements with full displayed errors and exact estimate fractions.

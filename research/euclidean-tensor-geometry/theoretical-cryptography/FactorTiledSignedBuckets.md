# The frozen deep signed contractions without the widest resident table

This note follows the online signed-message tests at physical error \(0.05\). Most nonzero coefficients survived online thresholding, and the sparse search incurred a heavy insertion/indexing cost. Here the same two frozen physical instances are contracted **exactly**, with low-memory integer messages. This is an observed memory/solve-time improvement over the earlier exact raw bucket code on the 18-wire case. It is **not** a speedup over the state vector on either instance, a change in the circuit family, or a polynomial-time simulation of general BQP.

## Exact rules

The same real circuit, output \(X_6\), signed path representation, affine radical elimination, and original greedy order are used. The physical bias is
\[
2^{e-|V|}\sum_{x\in\{0,1\}^V}
  (-1)^{p(x)}\prod_i \mathbf 1\{q_i(x)=0\}.
\]
The inner factors are \(0,1\) or \(-1,1\). No quantum Pauli expansion, state vector, positive global support table, or dropped coefficient is used by the new solve.

1. **Use actual integer ranges.** For child integer tables \(f_i\) with verified maxima \(M_i=\max|f_i|\), the two summed products of a bucket have absolute value at most \(2\prod_i M_i\). If a maximum is zero the whole bucket vanishes; otherwise this also bounds all partial products. Pick a signed integer type accordingly, process chunks, measure the actual resulting maximum exactly, and retain the narrowest valid type. Use Python integers in the few small cases above the machine-word range. The allocation report and actual process RSS are different quantities; Python object payloads need not be captured by ndarray byte counts.
2. **Fuse the final large separator with its true exterior.** Choose a node with large separator \(R\) but at most two remaining exterior free bits \(X\), independent of the variables summed in that node's descendants. Its signed internal message \(M(r)\) and its original exterior leaf factors \(f_i(r,x)\) partition all factors, so the answer before physical scaling is
\[
 \sum_r M(r)\,\underbrace{\sum_x\prod_i f_i(r,x)}_{E(r)}.
\]
Eliminate \(X\) exactly from the original signed exterior, preserving the remaining product of small separator factors rather than creating one \(E\) table. Multiply each exact tile of \(M\) by those factors and sum the tile immediately. No resident output table is kept at the cut; later bucket messages are not executed. If the selected tile cap is below the cut width, the full cut array is never allocated even temporarily (it is below the 18-wire cut width in all fused benchmark modes). The exterior is **signed**, not assumed to be a normalized conditional expectation. This avoids the expensive repeated exterior per-assignment enumeration of an earlier sparse cut.
3. **Slice selected separator variables when memory is more important.** Pick \(k\) pins greedily, minimizing the projected peak widths and aggregate slots of the original structural plan. In each of the \(2^k\) assignments substitute the pins in every original polynomial (combine equal terms modulo two), remove the pinned variables from the same order, and repeat the exact fused solve. The result is the average of those subproblem biases when each uses its own \(2^{e-(|V|-k)}\) scale. No branch is silently truncated; an inconsistent constant constraint can immediately return zero. Slicing may take more arithmetic and can slow the full run.

Every operation used to produce the two resulting rational biases is exact, so the deterministic physical error certificate is **zero**, stronger than the requested \(0.05\). Reference state-vector errors below are separate checks.

## Same-instance measurements

Three separate freshly forked solve processes per row, sequentially run with Python 3.12, NumPy 2.3.5 and one BLAS/OMP thread. The figure is median solve time and largest process RSS. Width is the structural binary separator width *before the final fusion*; the listed pivot, when fused, is not allocated. Slots count completed resident output table positions across the run, including zeros and summing over slices; this is **not** a sparse retained-nonzero count. Every nonzero is retained logically even when its tile is summed immediately. Earlier raw variants reported 7,161,901 and 81,821,682 nonzeros in those complete tables, respectively. The new exact narrow raw mode and fused modes cannot be compared to online approximation by calling all their slots nonzeros.

| Wires / CCZ layers | Solve | Width | Materialized output slots | Solve seconds | Peak MiB | Bias error |
|---|---|---:|---:|---:|---:|---:|
| 15 / 16 | prior raw exact | 18 | 9,768,015 | 0.327 | 56.7 | 0 |
| 15 / 16 | range-typed, fused | 18 | 9,243,440 | 0.202 | 57.9 | 0 |
| 15 / 16 | two pins, range-typed, fused | 18 | 28,845,096 | 0.513 | 40.0 | 0 |
| 18 / 10 | prior raw exact | 25 | 195,518,271 | 2.661 | 678.0 | 0 |
| 18 / 10 | range-typed, tiled, no fusion | 25 | 195,518,271 | 1.614 | 435.2 | 0 |
| 18 / 10 | range-typed, fused | 25 | 128,409,152 | 1.741 | 184.1 | 0 |
| 18 / 10 | two pins, range-typed, fused | 23 | 163,927,848 | 2.212 | 70.8 | 0 |
| 18 / 10 | three pins, range-typed, fused | 22 | 214,866,384 | 2.738 | 53.1 | 0 |
| 18 / 10 | four pins, range-typed, fused | 21 | 288,942,112 | 4.141 | 46.7 | 0 |

The 18-wire unsliced fused run doesn't allocate the width-25 output (33,554,432 separator keys); its signed exterior has one free bit, and the folded small arrays require at most 784 simultaneously counted cells in this exterior construction. This reduces the earlier exact raw peak by \(3.68\times\). Two pins (path variables 106 and 148) reduce it by \(9.58\times\), at a lower solve median but with overlapping trial times. Three pins give approximately \(12.8\times\) lower peak, without a convincing solve-time gain over raw exact. Four pins are slower: this is a memory/work trade rather than an across-the-board speedup. The [earlier approximate, sparsely indexed](https://github.com/mxym/math/commit/d2ec17ba15af9d7da98f84e58d8a381410a3f1b8) 18-wire run used about 264 MiB even with one streamed projection and took about 20 s; it is not needed for this exact comparison.

The exact biases were
\[
\begin{array}{ll}
 (15,16):&265563071560977371675/2361183241434822606848,\\
 (18,10):&42647995605099/281474976710656.
\end{array}
\]
The shared factor-plan construction took 12.723 s and 5.489 s, respectively, in these runs; add that planning time to all solve figures if that plan is not already available. The independent same-machine state-vector solve took 0.0159 and 0.0975 s, with enclosing differences below \(1.0\cdot10^{-9}\) and \(7.5\cdot10^{-9}\). Thus the physical end-to-end crossover versus a state vector was **not** reached on these deep frozen inputs. The earlier fixed-6-layer crossover is a different experiment.

## A separate early-filter diagnosis

One might avoid generating enormous messages by rejecting any separator key that cannot extend to a satisfying exterior assignment. A Boolean (phase-free) mini-bucket projection is safe: splitting an existential witness into separate witnesses for disjoint groups only enlarges the set of extendable separator words. If a key fails any projected exterior guard, even all signed completions of that key vanish. This support-only rule remains safe if applied at several different internal messages: every original globally satisfying assignment passes every guard. The diagnostic computed those guards but did **not** use them in the benchmark above.

It yielded no projected guard at the three other width-18 nodes of the 15-wire graph; the late width-18 pivot had a guard of density \(5/8\). At the principal early 18-wire width-24/23 chains (nodes 132–133 and 135–136, zero-based after the leaves) exact Boolean elimination produced just one guard of density \(3/4\). At the other wide branch (138–139), even cap 15 yielded no nontrivial guard. The late width-25 and its next width-24 stage again gave only density \(3/4\). Local support exclusion alone did not give a reason to expect orders-of-magnitude less candidate generation. The actual memory gain above comes instead from exact integer ranges, fusion, and slicing.

Variable slicing is standard, e.g. [Gray and Kourtis](https://arxiv.org/abs/2002.01935); bounded mini-bucket inference follows [Dechter and Rish](https://ics.uci.edu/~dechter/publications/r62.pdf). The contribution here is the measured exact implementation and verified physical normalization on the two frozen signed instances, not priority for general contraction techniques. All the algorithms can still have exponential width, exterior work, or slices.

## Replay

From this directory, standard Python (not optimized), NumPy, and the existing sibling checkers:
```sh
python3 verify_factor_tiled_signed_buckets.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_tiled_signed_buckets.py 18 10 suite 3
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_tiled_signed_buckets.py 15 16 suite 3
python3 verify_factor_tiled_signed_buckets.py guards
```

The ordinary mode compares 150 signed networks per implementation against direct exhaustive integer sums, and also checks a 151-variable chain with an analytic exact transfer identity and Python-integer buckets. The benchmark suite uses Linux fork to separate solve RSS. Time and RSS vary by machine, but the two exact biases and widths are invariant for the frozen construction.

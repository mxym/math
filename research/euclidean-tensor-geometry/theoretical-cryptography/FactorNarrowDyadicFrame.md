# Lower-peak exact alternating-frame simulation with dyadic words

The [exact active-fiber census](FactorAlternatingFiberCensus.md) found no persistent basis sparsity in the two frozen cases. A different mechanism, lossless arithmetic storage rather than sparse coordinates, makes their **total tracking allocation smaller than a single float64 vector**. The full state still has \(2^n\) entries. This version prioritizes memory and exact rational output over speed.

## 1. Exact word scale verified online

Use the [alternating Fourier frame](FactorAlternatingFourierFrame.md) with state written as numerators \(a(x)\) divided by a shared \(2^h\), with the original physical normalization \(2^{-n/2}\) separate. Consider a conjugated three-wire reflector. On every eight-cell fiber independently, compute the signed integer sum \(s\) against its parity character \(\chi\). The update is \(a_i-\chi_i s/4\) before the common denominator. A first, low-two-bit-only scan of **all** fibers finds the largest \(v\le2\) for which each \(s\) is divisible by \(2^v\). This is exact even for signed integers: only their residues modulo 4 matter. Then update on small tiles as
\[
                  a_i' = 2^{2-v}a_i-\chi_i (s/2^v),
           \qquad h'=h+(2-v).
\]
No unproved scale can silently overflow. The computed values are range-checked before being stored. A wider comparison route uses the same arithmetic; intermediate sums and shifts operate in checked int64 on each small tile. Even diagonal banks just change signs at their prescribed coordinates.

On the two actual instances the final \(h\) is **35 and 24**. The largest numerator magnitude throughout the staged solve has **39 and 29 significant binary bits**, respectively. The resulting physical-array representation uses:
* 15 wires: one uint32 low limb and one signed int8 high limb per entry (a signed 40-bit integer).
* 18 wires: one signed int32 per entry.

The sign operation on the 40-bit form uses the exact borrow across limbs; stored words never use the most negative endpoint, so negation is safe. The code decodes only bounded tiles, never an entire int64 vector. Its final target norm and projected two-control Walsh dots split signed amplitudes into base-\(2^{22}\) limbs. Each local int64 dot is bounded by its tile size and operand bit limits, and its contribution is then accumulated in Python integers. The output is a true exact rational, without a floating certificate or reliance on either comparison answer:
\[
\begin{array}{ll}
15/16:&265563071560977371675/2361183241434822606848,\\
18/10:&42647995605099/281474976710656 .
\end{array}
\]

## 2. Compile the first two banks to avoid their dense update scans

The uniform initial state in the numerical scale becomes the first matching sign \(\sigma_A\) at the first even bank. Expand the first odd bank as \(\prod_{b\in B}(I-2P_b)\), with \(P_b=|---\rangle\langle---|\) on that triple. For a chosen subset \(J\subseteq B\), let \(s=|J|\), \(V\) be its union of wires, \(t\) be the number of touched first-matching \(A\) triples, and \(P\) be their wires outside \(V\). The subset term is
\[
 (-1)^t 2^{t-2s}
      \mathbf 1\{x_P=1\}\,(-1)^{\sum_{i\in V}x_i}
      \prod_{\substack{g\in A\\g\cap V=\varnothing}}\sigma_g(x_g).
\]
Indeed the local \(A\)-triple Fourier signed sum on its nonempty set of \(k\) selected bits is \(-2(-1)^k\) if the other bits are all one, and zero otherwise. Multiplying those signed sums with the projector's scale and \((-2)^s\) gives the displayed sign and power. The pins have size \(3(t-s)\). With \(m=n/3\), scale all terms by \(2^m\). The full subset then has coefficient \((-1)^m\) and no pins, and every proper subset has even coefficient because \(t\ge s\). Thus **every** amplitude after this odd bank is odd over denominator \(2^m\).

The code writes the empty and full terms in a single scan and enumerates each proper term on its pinned coordinate subcube only. The two gate tables give **31,040 / 364,160** proper-term additions, rather than repeated whole-vector signed-sum/update passes for the first odd bank. This count is not a FLOP rate: some amplitudes receive several signed contributions and the pin-plan construction also costs work. The proper-term supports together cover 16,451 of 32,768 and 157,813 of 262,144 coordinates, so this is a prefix compiler, not the claim that a sparse correction survives deep.

The remaining staged shifts per odd bank in order are \([0,0,1,2,2]\) and \([0,0,0,2,2,2]\), respectively, on these particular frozen instances. They are replayed from low residues, not assumed as a general theorem. Fifty small mixed-parity independent controls compare the compiled words, uncompiled words and an untransformed direct vector.

## 3. Peak and total cost

Nine one-thread timing rounds with rotated order, including recreating matching tables, building index tiles and prefix plan, all range and divisibility checks, the exact contraction and bias. The wide exact comparator uses the **same** compiled entry and block size (256 entries on 15 wires, 2,048 on 18), but an int64 state, isolating memory storage. The fast float comparator is the prior fastest certified exact-physics alternating frame, which only promises a binary64 error bound rather than the exact rational.

| Wires / banks | Exact narrow compiled | Exact narrow uncompiled | Exact int64 compiled | Fast float |
|---|---:|---:|---:|---:|
| 15 / 16 time | 135.18 ms | 144.13 ms | 99.33 ms | 23.51 ms |
| 18 / 10 time | 159.18 ms | 166.93 ms | 165.91 ms | 71.20 ms |
| 15 / 16 peak | **0.21962 MiB** | 0.21965 MiB | 0.31291 MiB | 1.64060 MiB |
| 18 / 10 peak | **1.38369 MiB** | 1.38371 MiB | 2.39151 MiB | 13.01600 MiB |

Peaks are separately measured Python/NumPy-tracked allocations during the operation, not process RSS or a comparison of resident interpreter modules. The narrow physical arrays contain exactly 163,840 and 1,048,576 bytes; bounded tiled temporaries account for the rest. A **single** raw float64 array alone would cost 0.25 or 2 MiB, respectively, even before work buffers or phase tables. The matched int64 implementation goes through exactly the same stages, so the peak reduction does not require comparing to a baseline with avoidable phase caches. This is a time–memory trade: the lower-peak exact route is slower than the fastest float result on both cases. Its state count remains exponential, the successful word widths are instance-specific verified witnesses, and nothing here implies classical polynomial time for general BQP.

Run **OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify_factor_narrow_dyadic_frame.py**. Add **--benchmark** for the controls, comparisons and footprint measurements.

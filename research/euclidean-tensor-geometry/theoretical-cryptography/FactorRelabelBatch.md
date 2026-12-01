# A relabel-and-batch rule for an actual fourth sector label

The complete frozen 18-wire, 10-bank circuit can be simulated
exactly with a single 14-wire amplitude lane and a **384 KiB** main
numeric arena. The extra split uses the true gate-32 relabel in the
middle of the circuit, not a different Fourier chart or narrower
amplitude words. It is a space/time trade: the previous 640 KiB
[doubly hinged scheme](FactorConditionedFourthBank.md) is faster.

## A one-bit structural rule

Suppose a cut state is generated on demand in lanes
\(\Phi_{\ell,d}(p)\), where \(\ell\) is a set of other sector labels,
\(d\) is one bit, and \(p\) denotes the remaining payload. Suppose
a true classical basis gate, at one admitted scheduling position, has
the action
\[
             (\ell,d,p)\longmapsto
             (\ell,a=d\mathbin\oplus f_\ell(p),p).
\]
After it, all remaining coherent seam operations and the detector
must preserve the **new** bit \(a\), possibly after absorbing
readout-preserving classical relabels. Other sector labels may still
mix. Then the output can be evaluated exactly one \(a\)-batch at a
time. It is enough to assemble
\[
              V_{\ell,a}(p)=
                    \Phi_{\ell,a\oplus f_\ell(p)}(p)
\]
before each batch's coherent processing. The contributions of the
two output batches add because the actual detector and all the
remaining transformations are block diagonal in \(a\). No sector is
discarded and there is no postselection. Within one \(a\), later
operations may interfere between states taken from different old \(d\).

There is a simple one-lane join when the original lane generator
overwrites its workspace. Of the two old routes, generate first the
one whose selected coordinate set is smaller. Save only that set's
amplitudes, generate the other route into the same lane, and overwrite
its incorrect entries from the saved list. If the smaller part has
\(s_\ell=\min(|f_\ell^{-1}(0)|,|f_\ell^{-1}(1)|)\) coordinates, the join
uses one payload lane plus \(s_\ell\) scratch coefficients, not two
lanes. This count is optimal for the **sequential full-overwrite,
linear-summary protocol** with two independently arbitrary old
lanes: hold the second lane fixed to zero, and the final output
still carries the first lane's selected \(s_\ell\) independent real
coordinates. Their linear summary must have at least that rank.
This is not a lower bound for an actual structured source,
arbitrary coding/memory models, or an algorithm that keeps the
two lanes together.

The separate batches can also reuse all later seam panels if those
panels have no cross-couplings in \(a\). It is essential to verify the
last property on the **true** schedule; an arbitrary bit that changes
later cannot be batched this way.

## The actual gate-32 test

Use the fixed \(h=53186\) chart and the same audited order as the
640 KiB proof: gate 25 moves past its disjoint same-bank gates 26–29,
and gate 32 commutes left across 31, 30, 25. In the source tiles
immediately after the early gate-21 mixing and gate-22 label
assignment, keep one extra old bit \(d=x_5\), alongside
\(b=(x_3,x_4), k=x_6\). Between that tile output and the moved gate
32 no gate flips any of \(b,k,d\). In particular, gate 29 may
*read* \(x_5\) in a guard but does not mix its lanes. Each
\(\Phi_{b,k,d}\) is therefore generated exactly in one 14-wire lane.

The true gate 32 is
\[
                      a=d\oplus x_1 x_{14}.
\]
For a selected \(a\), exactly one quarter of its payload addresses
take the old route \(d=1-a\), namely those with \(x_1=x_{14}=1\).
Save only those 4,096 amplitudes before generating \(d=a\).
The 32 KiB scratch fits, together with the tile scratch, in the
unused part of the packed initial-source segment after preparation.

Both genuine successive coherent crossings, on \((x_6,x_9)\) with
guard \(x_{16}\) and on \((x_3,x_4)\) with guard \(x_9\), preserve
\(a\). The same signed \(H_b,W_k\) panel formulas apply independently
in each batch, but each panel is half as long and is reused for the
other \(a\). Subsequent local gates do not target \(x_5\).
The remaining Toffoli relabel of \(x_6\) is absorbed into the true
three-bank detector exactly as before: its lookup uses
\(x_6=k\oplus x_3a\), and the permutation preserves \(a\). It also
preserves \(x_3,x_4,x_6\) and always flips \(x_9\).

The formulas preserve the actual single-bit physical bias,
\(42647995605099/281474976710656\), with the same exact dyadic scales
as in the 640 KiB implementation (14 at the source, 15 and 16 in the
two types of signed panels, at most 21 at the detector). An original
order full-array check, separate from the solve, compares all
262,144 amplitudes exactly at the two-crossing cut. The full bias
also agrees with the previously audited original-frame integer Walsh
reference.

## Space and end-to-end cost

| Main numeric arena segment | KiB |
|:---|---:|
| Packed source; also contains tile and 32 KiB join scratch | 128 |
| One 16,384-amplitude binary64 lane | 128 |
| Four 4,096-entry signed \(H_b\) panels | 64 |
| Two 8,192-entry signed \(W_k\) panels | 64 |
| **Total** | **384** |

This is 40% less than 640 KiB and 18.75% of the dense 2 MiB
amplitude arena. These numbers do not measure process RSS.
Each \(a\)-batch takes two sweeps of eight joined lanes, each
join regenerating **two** old lanes. The two batches therefore
generate 64 old lanes in total. The extra source work is real.

On one Xeon Platinum 8573C core, Node 24.22.3, 17 rotated calls per
method and process after warm-up gave these complete-call medians.
They include fixed-table and reorder verification, preparation,
all recomputation and the scalar; optional all-amplitude validation
is excluded from each solve.

| Run | 384 KiB batch | 640 KiB | 896 KiB | 2 MiB dense |
|---:|---:|---:|---:|---:|
| 1 | 34.858 ms | 15.570 ms | 10.759 ms | 7.333 ms |
| 2 | 34.413 ms | 14.908 ms | 10.231 ms | 6.020 ms |
| 3 | 34.649 ms | 15.384 ms | 10.239 ms | 6.472 ms |

This is about 2.24–2.31 times slower than the 640 KiB solution
and 4.75–5.72 times slower than dense on these runs. The scope is the
actual 18/10 gate-32 extension. No conclusion about general circuits
or a speed/space result on 15/16 follows. In particular the
[prior 15/16 seed-connected component screen](FactorNonlinearSectorScreen.md)
would still reject a literal transplant at that earlier fixed seed
cut with at most three exceptional complete banks; this new rule
does not bypass its hypotheses.

~~~sh
node verify_factor_relabel_batch.js
node verify_factor_relabel_batch.js --verify-cut
node verify_factor_relabel_batch.js --benchmark
~~~

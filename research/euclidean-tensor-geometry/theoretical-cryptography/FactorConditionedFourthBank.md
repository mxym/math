# Condition the fourth readout bank on an extra actual prefix sector

For the complete frozen 18-wire, 10-bank circuit, the three-bank
permutation detector can be preceded by the **genuine fourth bank**
without a 16-wire live state. A gate-table reorder and a conditional
readout reduce the live amplitude lane to 15 wires. The exact
end-to-end scheme uses **640 KiB** of main numeric arena, down from
896 KiB for the [one-pass direct guard scalar](FactorDirectGuardScalar.md)
and 2 MiB for the fastest dense exact comparison. This is a space/time
trade on the same physical bias; the new method is slower.

No new Fourier chart or uniform operator approximation is used.
All eight sectors are simulated, not postselected. The fourth-bank
nonmonomial obstruction in [the CSS-witness note](FactorTerminalCSSWitness.md)
does not conflict with this conditional, nonmonomial calculation.

## 1. A third label that survives the actual suffix

Use the frozen \(h=53186\) frame, with the same gate numbering and
[two-bank sparse tile source](FactorSectorSourceTiles.md) as before.
A two-axis reflected gate is identity on guard zero, and on guard one
it subtracts half the signed four-term sum with signs
\((-1)^{u+v}\) on its two flipped bits. Computational Toffoli gates
have one flipped bit and two guards.

Move gate 25 past gates 26–29 in its disjoint bank. Gate 32, a
Toffoli that flips \(x_5\) when \(x_1x_{14}=1\), commutes with gates
31, 30 and 25. Move it back across them. The two remaining cuts are
then consecutive:

| Gate | Flipped bits | Positive guard |
|---:|:---|---:|
| 25 | \(x_6,x_9\) | \(x_{16}\) |
| 30 | \(x_3,x_4\) | \(x_9\) |

Immediately before gate 25 let \(b=(x_3,x_4)\) and \(k=x_6\). The
actual source vectors \(\Phi_{b,k}\) can be generated one at a time
on the other 15 wires. In the established source tiles the early
mixing on \(x_6\) and the first crossing of \(x_3\) have already
taken place, and the gate-22 relabel is included in the output
assignment \(x_4\). The remaining gates ahead of 25 do not target
any of \(b,k\).

After gate 30 the physical \(x_5\) is fixed along each address
trajectory (gate 32 has already run). Until the detector, the only
gate targeting one of \(b,k\) is gate 39, a Toffoli that changes
\(k\) to
\[
                  \ell=k\mathbin\oplus x_3x_5.
\]
It is disjoint from the other gates of that last processed bank.
The actual three-bank permutation \(\pi\) preserves \(x_3,x_4,x_5,x_6\)
and always flips \(x_9\); see [its audited formula](FactorTerminalPermutation.md).
Evaluate the permutation address with \(\ell\) substituted for
\(x_6\) inside the old \((b,k)\) lane. After the lookup, undoing
the relabel would give the same old \(k\) because \(x_3,x_5,\ell\)
have not changed. Thus there is no need to reunite those two source
lanes, even for \(x_3=1\). The other genuine local gates are still
applied exactly within each lane.

## 2. Shared exact panels for both crossings

Write \(p=(x_9,x_{16},r)\) for the 15 payload coordinates; \(r\)
contains the other 13. Write \(\epsilon_b=(-1)^{x_3+x_4}\),
\(s_k=(-1)^k\), and \(\tau_9=(-1)^{x_9}\).
For each \(b\) store one quarter-lane panel
\[
 H_b(r)=\tfrac12\sum_{k=0}^1
 s_k\,[\Phi_{b,k}(0,1,r)-\Phi_{b,k}(1,1,r)].
\]
Then the exact amplitude after gate 25 is
\[
 \Theta_{b,k}(p)=\Phi_{b,k}(p) -
       s_k\tau_9\,1_{\{x_{16}=1\}}H_b(r).
\]
For gate 30 only its guard-on half is needed. Store two half-lane
panels \(W_k\):
\[
          W_k(p)=\tfrac12\,1_{\{x_9=1\}}
                        \sum_b \epsilon_b \Theta_{b,k}(p).
\]
The exact post-crossing sector is
\(\Psi_{b,k}=\Theta_{b,k}-\epsilon_b W_k\).
At \(x_9=1\) the contribution of \(\Theta_{b,k}-\Phi_{b,k}\) to
the sum for \(W_k\) is \(s_k1_{\{x_{16}=1\}}H_b(r)\). Therefore
one sweep of the eight \(\Phi\) lanes accumulates both panels:
first add \(\epsilon_b\Phi_{b,k}/2\) into the guarded \(W_k\)
and, once \(H_b\) is ready, add its correction for both \(k\).
There is no additional generation for either crossing.

A second sweep produces each lane again, inserts its two stored
corrections, and evaluates the complete conditional detector. In
particular, it does not sum signed probabilities of projected routes;
linear amplitudes from different incoming sectors are added *before*
the final quadratic expression.

## 3. Exact endpoint, space and time

Before gate 25 the common dyadic exponent is 14. The stored \(H_b\)
and \(W_k\) have exponents 15 and 16. The norm of the unnormalized
input and every whole reordered state is \(\sqrt{512}\). A partial
panel sum, including intermediate assembly of \(W_k\), is bounded
in absolute value by \(4\sqrt{512}\), so both scaled panel types
fit signed 32-bit integers with margin. The remaining five
two-axis reflected gates bring the final exponent to at most 21.
The absolute sum of products in the final permutation contraction is
bounded by the squared norm, so integer numerators at the common
denominator \(2^{42}\) fit binary64 exactly. The actual physical bias,
including the factor two for one representative per detector pair,
is
\[
                   \frac{42647995605099}{281474976710656}.
\]
It is unchanged from the independent original-frame integer Walsh
replay. A separate full-frame cut check compares all **262,144**
amplitudes at the new two-crossing boundary, with a literal
original-order reference through gate 32 and only gate 31 undone.
The split algorithm itself never constructs that array.

| Main numeric arena | KiB |
|:---|---:|
| Packed initial source and reused tile scratch | 128 |
| One 32,768-amplitude binary64 lane | 256 |
| Four 8,192-entry \(H_b\) panels | 128 |
| Two 16,384-entry \(W_k\) panels | 128 |
| **Total** | **640** |

This is a 28.6% reduction from the 896 KiB exact low-memory scalar,
and 31.25% of the 2 MiB dense amplitude arena. It is **not**
process RSS. The two passes generate 16 half-size lanes, while
the prior direct scalar used only four larger generations.
On one Xeon Platinum 8573C core, Node 24.22.3, three processes
with rotated order and 21 timed calls per method after warm-up
gave the following medians. Timing includes checking the frozen
table and schedule, source and buffer preparation, both sweeps,
and the physical scalar; the optional independent verifier is not
part of the solve.

| Run | Eight lanes, ms | Prior 896 KiB scalar, ms | Dense exact, ms |
|---:|---:|---:|---:|
| 1 | 27.092 | 17.987 | 10.764 |
| 2 | 26.238 | 18.284 | 12.038 |
| 3 | 26.548 | 18.403 | 11.214 |

The additional conditional label works because of the actual
two-crossing schedule and subsequent classical relabel. It does
not give a space improvement on 15/16 or on general schedules.

Reproduce:

~~~sh
node verify_factor_conditioned_fourth_bank.js
node verify_factor_conditioned_fourth_bank.js --verify-cut
node verify_factor_conditioned_fourth_bank.js --benchmark
~~~

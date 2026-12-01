# Replace the three-bank seed by exact eight-wire tiles

This is a further space and time improvement for the exact streamed
evaluator of the original 18-wire, 10-bank word. It changes which
physical contraction is stored at the sector boundary, not the
precision or the memory layout of the old seed. The previous
one-MiB panel method retained the exact sparse state after three
banks. Here only the first two banks are retained; an eight-wire
local tensor supplies the remainder of the source directly to the
sector calculation.

## Source cut and gate locality

Use the same verified mixed chart h=53186, same gate numbering,
same moving sector labels, common panel at gate 30, and terminal
detector. After gates 0 through 11, the actual sparse seed has
21,440 nonzero records, exact common denominator 64 and largest
integer numerator 64. Its capacity can drop from 65,536 records
to 32,768. Neither the old three-bank seed (58,654 records) nor
the larger post-relabel boundary (82,691 records) is stored.

The six gates of the next bank are disjoint; the stored source
addresses can first apply the Toffoli at gate 12, which toggles
bit 9 controlled by bits 3 and 4. Keep gates 15 and 17 for later:
they commute not only with the other gates of that bank but also
with the first seam at gate 21 and the label-changing Toffoli at
gate 22, by disjointness. The remaining nonmonomial source block
consists of gates 13, 14, 16, and 21. The union of their changed
Fourier axes is exactly

~~~
U = {1,3,5,6,7,8,14,15}.
~~~

All other bits are fixed during this block. Partition the two-bank
seed by its values outside U after the gate-12 address update.
For each occupied key, construct one 256-entry tile, apply the
four true local guarded reflections, then select its rows for the
requested label (x3, x4 XOR x14*x15). Gate 22 performs that
label conversion to physical (x3,x4), so it does not change the
16-bit payload address. Different exterior keys cannot collide at
one payload address for a fixed sector: its sector bit and retained
x14,x15 uniquely determine the omitted physical x4. This makes
the tile outputs ordinary assignments, after the coherent sums
*inside* each tile have been computed.

Now apply gates 15 and 17 and the previous middle-sector suffix
to the resulting payload. The shared second-seam panel and the
final readout are unchanged. The independent integer checker
compares every entry at the post-relabel boundary against literal
local evolution in the original gate order, not merely the final
bias. It also checks 768 occupied keys; external guards x13 and x2
are enabled on 376 and 422 keys, respectively. No full prefix
amplitude vector is needed by the measured tile algorithm.

## Alternative and memory accounting

The same two-bank source can also be evaluated by explicitly
scattering the weighted local paths into each selected sector.
The checker finds exactly 2,019,544 such emissions across the
eight sector reconstructions. Grouping into tiles sums the shared
local transformations *before* the destination scatter. For each
middle-sector generation the gate-table count is 100,224
four-entry reflector block updates and 768*256 row visits. Those
counts measure different work units, so benchmark rather than
comparing the counts as a speed ratio.

The single numeric arena holds 32,768 packed 32-bit source
records, one float64 vector of length 65,536, and the half-length
float64 common panel. This totals 917,504 bytes, or **896 KiB**.
The 256-entry tile and the decode table use 3,072 bytes inside the
unused part of the source capacity; the spare early construction
view aliases the later payload vector. This is 12.5 percent below
the previous 1 MiB implementation and 56.25 percent below the
2 MiB dense state array. It is not a process-RSS measurement.

All tile and panel arithmetic remains exact binary64 dyadic
arithmetic. The four local reflections advance the common source
exponent from 6 to at most 10. The later prefix uses at most 21,
as before. The intermediate tile is a part of the true unitary
trajectory and obeys its norm bound; the same 51-bit bound for
the signed physical dot applies. The entire untruncated bias is
**42647995605099/281474976710656**, matching the independent
original-frame integer Walsh reference.

## End-to-end comparison

Three interleaved benchmarks on one Xeon Platinum 8573C core,
Node 24.22.3, medians in ms. Setup, sparse construction, in-place
grouping, panel construction, recomputation and readout are included.

| Repeat | Tiles | Literal scatter | Prior panel | Dense prefix |
|---|---:|---:|---:|---:|
| 1 | 25.427 | 38.745 | 34.143 | 14.044 |
| 2 | 24.947 | 39.252 | 34.216 | 13.642 |
| 3 | 24.714 | 37.946 | 37.827 | 13.984 |

The tile method saves 25–35 percent relative to the prior low-memory
panel solver and remains approximately 1.8 times slower than dense
in these same runs. This verifies a better time-space point on
the fixed word, not a general complexity reduction or a method
automatically applicable to the other fixture.

~~~sh
python -B verify_factor_sector_source_tiles.py --full-reference
node verify_factor_sector_source_tiles.js --benchmark
~~~

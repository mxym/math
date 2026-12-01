# Exact moving-sector slicing on the full 18/10 word

This is a space-time tradeoff for the actual frozen 18-wire, 10-bank
word, with its verified three-bank permutation detector. It reduces
the principal numeric workspace from 2,097,152 bytes to **1,310,720
bytes**, including the retained source records and both live sector
vectors. It does not truncate amplitudes or change the physical
readout. It is slower than the dense-prefix evaluator.

## Sector labels that follow a gate

Use the audited partial Fourier mask 53186 and the terminal permutation
detector of the previous construction. The remaining seven banks
contain 42 local gates: each is a classical Toffoli or a guarded
two-Fourier-axis reflection. Use the listed gate order and number the
gates 0 through 41. The detector never changes bits 3 and 4.

At the cut after gate 17, take the sector labels to be
(x3, x4 XOR x14*x15). Until gate 22 these are the moving labels.
Gate 22 is precisely the Toffoli that toggles bit 4 under bits 14
and 15, so the second label becomes the physical bit 4 **without
changing the sector**. The compacted coordinates are the other
16 physical bits throughout. A label and those coordinates always
determine one physical string, including before gate 22.

The true gate table then gives just two sector-changing gates in
the suffix:

- Gate 21 is the guarded reflection with Fourier bits 3 and 5, guard
  bit 6. It can mix the two values of the first sector label, preserving
  the second. Its diagonal sector block on bit 5 is the equal-sum
  two-by-two matrix divided by two. The offdiagonal block is the
  signed-difference matrix divided by two. When the guard is zero,
  only the identity diagonal block remains.
- Gate 30 is the guarded reflection on sector bits 3 and 4, guard
  bit 9. For input sector a and output sector b, its coefficient
  when enabled is I[a=b] - (-1)^parity(a XOR b)/2, acting diagonally on
  the 16 retained coordinates. Off the guard, only the identity
  diagonal block remains.

Every other suffix gate preserves the current sector. In particular
gate 22 acts as the identity on the payload with the moving labels,
rather than requiring another branch. These facts are checked on the
local scopes of the actual gates, not on a simulated final state.
They are exact despite nonzero coherent transitions at both seams.

## Stream the full scalar through the sectors

The first three banks start from the exact sparse subcube in this
chart. A sparse record stores the 18-bit basis address and a signed
14-bit integer numerator under the currently common power-of-two
denominator. A two-axis reflection is handled by grouping records
on the external coordinates, then visiting a four-element block.
In-place binary radix partitioning needs only a short recursion
stack; there is no full label-indexed hash, permutation cache or
array for the early state. Two packed views of the arena alternate
during this stage. Every true early support fits in 65,536 records;
the cut has 58,654 exact nonzero records, maximum numerator 512 and
denominator 512. The independent checker rederives these counts from
integer local gates.

For one final sector b, keep one accumulator and one working vector,
both of length 65,536. Replay the four initial sectors and the two
first-seam outgoing labels for each. After crossing gate 30, add
the appropriate block into the accumulator for b. Apply gates
31 through 41 once to that sum. The terminal permutation stays in
b, so its quadratic dot can be accumulated immediately and the
vector reused. There are 32 branch histories total. Importantly,
same-sector path amplitudes are summed **before** the quadratic dot;
no interference between different paths is dropped.

The implementation uses one arena, with capacity for one packed
source of 4 times 65,536 bytes and two vectors of 8 times 65,536
bytes. The second sparse construction view aliases a later
sector-vector region. The largest allocated numeric arena is
20 times 65,536 bytes, exactly 5/8 of the dense float64 state array.
Small scalar plans and recursion stacks are separate. This is an
explicit numerical-buffer count, not a claim about the process RSS
of Node or of its temporary compiler memory.

## Exact arithmetic and replay

Each routed branch is a composition of norm-nonincreasing blocks
of the actual unitaries. A final-sector partial accumulator holds
at most eight such branch vectors. With initial squared norm 512
and common dyadic exponent at most 21, even these intermediate
sums and the local butterfly arithmetic fit in binary64. After
the accumulators are complete, they contain disjoint pieces of the
actual state, so the sum of absolute dot products is at most the
original squared norm. Clearing the dot denominator requires at
most 2*21+9=51 bits. The result is **exactly**
42647995605099/281474976710656, agreeing with the independent
full original-frame integer Walsh reference.

The implementation below measures wall time including setup,
sparse-source construction, branch replays, and detector evaluation.
The reference is the same verified terminal permutation with a
single dense, in-place seven-bank prefix.

On one Xeon Platinum 8573C core, Node 24.22.3, the two
interleaved runs of the archived code gave medians 62.854 and
57.343 ms for slicing, versus 11.181 and 10.786 ms for the dense
control in those same processes. The earlier dense implementation
was faster on quieter runs, so these are same-run comparisons,
not a permanent throughput ratio. The lower-buffer option incurs
substantial extra work.

~~~sh
python -B verify_factor_moving_sector_arena.py
python -B verify_factor_moving_sector_arena.py --full-reference
node verify_factor_moving_sector_arena.js --benchmark
~~~

This gives an exact memory-saving option on one original complete
word. It does not establish an asymptotic reduction, a speedup,
a general sector certificate, or the same tradeoff on the 15/16 word.

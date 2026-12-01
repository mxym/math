# Unrestricted partial-Fourier terminal screen for 15/16

The 18-wire result used a proper two-coloring, so every gate was either
a classical Toffoli or a guarded two-bit Clifford in its partial Fourier
chart. The 15-wire/16-bank fixture had no three-bank monomial detector in
that family. This check removes the coloring restriction at the same
three-bank horizon. It tests both continuous pullback and possible
endpoint recovery after nonmonomial intermediate operators. There is no
new 15-wire full-state run or timing claim.

## Exact test with nonflat three-bit factors

A partial Fourier gauge may leave a gate with zero or three Fourier
axes. The zero-axis gate is a diagonal sign and can be stripped together
with the one-axis Toffoli. After monomial conjugation call the incoming
operator P, a signed permutation. The remaining bank C is block diagonal,
with each block a tensor product of

- always-free three-bit reflectors, arising from gates with three
  Fourier axes, and
- flat two-bit factors for the enabled guards of gates with two axes.

The three-bit reflector has entry magnitude 3/4 on its diagonal and
1/4 off it. The sign exponent is the parity of the XOR of the two
labels, plus one when they differ. In a block with r such factors and
s flat pairs, the magnitude is
3^(r-dist_R(y,x))/(4^r 2^s), where dist_R counts mismatching whole
three-bit labels.

Suppose Q=C^T P C is also a signed permutation. The intertwining identity
P C=C Q forces P to map each column support block onto an equal-size
block: entries of C are nonzero everywhere within a block. Its maximal
absolute entries at any column are exactly those rows with the same
three-bit labels as that column, with all flat coordinates free. Therefore
P also maps each such sublayer onto a sublayer, inducing a permutation
p_R of the tuples of three-bit labels. Magnitudes at every other row
force p_R to preserve dist_R. It suffices to verify pairs differing in
one three-bit label: the map is bijective, so preserving the edges of
the finite product of complete graphs implies preserving all distances.

For a source sublayer r and its image p_R(r), compensate the row sign
by parity(r XOR p_R(r)). The remaining sign intertwining is then
exactly the flat-block test from the terminal permutation result:
the flat permutation must be affine and its sign corrected by the input
and output pair-quadratics must be affine. Moreover the resulting
conjugated flat signed permutation must be **identical across all r
sublayers**. To see the latter, compare the entries for one fixed
input column and every source row sublayer. The mismatch-count sign has
already canceled by the distance isometry. The input and output
three-bit column parities depend only on the fixed column, while all
rows have nonzero entries. Thus every sublayer must give the same
flat action and phase. Conversely, block matching, sublayer isometry,
and that common flat action give a valid signed permutation Q: use
p_R on the three-bit column labels, the common flat action on the flat
labels, and the compensated column sign.

The checker compares this rule against direct integer K D K matrices
on 96 six-wire controls, including nonflat reflectors and both successful
and failing monomial transports.

## One horizon on the actual 15-wire word

The checker audits **all 32,768 fixed product Fourier masks**, including
the 32,340 not permitted by the earlier proper-coloring restriction. It
cancels gates disjoint from the current readout support and uses local
block witnesses when the dependency cone becomes wide. The first failing
bank counted from the detector is:

| Bank | Number of masks |
|---|---:|
| 1 | 8,192 |
| 2 | 18,944 |
| 3 | 5,632 |

Thus no fixed mask permits a continuously monomial pullback across the
three true terminal banks. Failure may occur by block splitting,
mismatched support sizes, a flat sign obstruction, or disagreement
across nonflat sublayers. These are properties of the actual detector,
not just of the forward gates.

For the potentially competitive subset, the checker also tests the
**three-bank endpoint directly**, even if intermediate banks are not
monomial. The structural traffic proxy charges a prefix gate 2^k units
for k Fourier axes (one unit is one entry visit per exterior gate block).
The cheapest proper-mask control uses 222 such units for its 15-bank
prefix before its one-bank detector. We screen masks whose 13-bank
prefix needs at most 205 units, leaving 17 units for the new detector
and margin. This is a fixed gate-traffic filter, not a measured runtime
or a necessary bound on every conceivable implementation.

There are 3,139 masks below that cutoff. For each, an exact integer
column of the three-bank observable has at least two nonzero entries,
even after all cancellations across those banks. The witnesses are
basis inputs 0, the all-one word, and the mask itself, with 1,346,
1,752, and 41 masks first rejected at those inputs. Only these selected
columns of the terminal cone are propagated, not a full matrix or the
physical all-plus trajectory. There are also 32 exact small-column checks
against independent original alternating-frame Walsh evolution. So none of these budget-screened masks
can recover a monomial detector at the terminal three-bank endpoint
either.

This closes the fixed partial-Fourier, three-bank permutation test
for the 15-wire fixture under the stated forecast. It does not rule
out a nonmonomial but small detector, different product unitary axes,
arbitrary earlier endpoints, moving charts with an untested endpoint,
or a different simulation mechanism.

~~~sh
python -B verify_factor_unrestricted_terminal_blocks.py
~~~

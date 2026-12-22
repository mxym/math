# Joint parity of the eight physical 232 angles

Zhang, Yongxian

Assume rank42, selected support contained in {026,125,230}, no eligible
Fano line and exactly 52 eligible Hoffman 22-cocliques. There are eight
genuine 232s, one in each signed residue of norm 6, by commit 8b56d4ef.
Every coclique meets these fields at product 1 or 8. The two quartets
have equal angle-eight counts and equal real field sums by b2f54f29.

The resulting 52-by-4 binary angle matrices have equal Gram matrices
over F2. If any actual coclique has odd common angle-eight weight,
its Hoffman family of centered indicators has real rank at most 42.
Neither assertion says the M52 case is excluded.

## Physical characters and joint shell counts

For an actual ordered pair A,B of eligible 22-cocliques write
K_232(A,B) for the signed χ total of all raw 232 fields with product
8 against each negative indicator. Write K_444(A,B) for the signed χ
total of all raw 444 fields with both products 16. The signed
class form is 6(x²+y²) mod 7. On each of the two norm circles in
question χ is + on the four axial points and − on the four diagonal
points: axial coordinate magnitudes are 1 for raw232 and 2 for
raw444. These are unscaled actual counts. Every raw444 is
genuine: its squared norm equals its negative coordinate sum,
so every coordinate lies in {0,−1}. In particular its product
with a coclique is the physical number of coincident negative
sites.

For two distinct eligible cocliques their overlap s is either 1
or 8 because there is no Fano line. For one marked coclique we
also allow A=B and s=22. The exact identities are:
  * if s=1 or s=8, K_232(A,B)+2 K_444(A,B)=0;
  * for A=B, K_444(A,A)=0.

The angle orbit is averaged over exchanging A and B; for these
equal-angle targets that is the very same physical count, not an
extra division by two. A negative-charge canonical key replaces
the signed residue by its negative; χ is unchanged.

## Exact signed-character reduction

Use the same published companion projection and rank48 harmonic
equations as the prior signed two-axis and one-axis charts.
Multiply a fixed phase matching by each of the eight norm-one
rotations and combine the eight valid equations with alternating
sign. The character value of (2,2), a generator of the cyclic
rotation group, is −1. At any nonzero norm the indicator of a
phase match, after this weighted group sum, gives the physical
signed χ shell count with the accessory phase carrying its
character sign. A norm-zero phase contributes zero because it
is fixed by all eight rotations. This is why the character
chart has only one weighted count per angular orbit, rather than
eight signed counts. We use both possible base accessory phase
orientations, with and without conjugation. Match each nonzero
norm circle using its lexicographically first phase as positive;
for norms 6 and 3 this is axial. Changing the arbitrary
anisotropic frame switches both quartets together, leaving the
identities invariant.

For overlap s the centered two-axis Gram has diagonal numerator
154 and off-diagonal 9s−44, with denominator nine. The physical
ordinary angles enter with centered numerators 9d−22a,
9e−22a. Coclique shifts, constant-fold, antipodality and
axis interchange identify columns exactly. At s=22 the two
axes coincide, so the same Cauchy filter simply forces d=e.
Absent 335 and the original terminal-palette floors are
applied to full raw shells as in the signed balance proof.
The total χ232 count is zero because there is one field per
signed residue.

Only degree-two rank48 polar rows are needed:
  s=1: 134 orbits, 673 rows, exact rank 34, 8 source terms.
  s=8: 156 orbits, 673 rows, exact rank 34, 8 source terms.
  s=22: 90 orbits, 655 rows, exact rank 28, 5 source terms.
The filed identities are exact on every orbit coordinate.
For s=1 or 8 the two nonzero target coefficients are 1 at
canonical orbit (−2,32,−8,−8) and 2 at
(−4,44,−16,−16). For s=22 the target is just the latter orbit
with coefficient 1. This is a direct signed linear-combination
proof, not an integer approximation or HNF assumption.

## Binary matching and the odd-row rank restriction

Let X and Y be the two 52-by-4 binary matrices indicating whether
each field of an axial or diagonal quartet makes angle eight.
Their corresponding row weights are equal by the existing
angle balance. The off-diagonal entry of XX^T−YY^T is
K_232(A,B), an even integer by the displayed two-axis law;
the diagonal entries vanish. Thus XX^T=YY^T over F2.

If a row has odd weight, its unique included column (weight one)
or unique missing column (weight three) in each matrix gives a
pair of columns whose entire entries agree. Indeed product
mod two with this row records membership of this coordinate, up
to the known parity of the other row in the missing-column case.
Delete the matching column on both sides. The remaining three
columns have equal corresponding row weights and equal binary
row Grams. If a row uses one or two of them, its unique included
or missing coordinate pins another matching column by the same
argument. Otherwise every remaining row is all zero or all one,
which already matches. With two columns left, a weight-one row
pins the last match; if there is none, the weights alone force
a match. This gives a single permutation matching all four
columns over the ordinary integers, not just a row-dependent
permutation.

Each of the resulting four field differences (axial field minus
its matched diagonal field) is a nonzero neutral integer
minus-four field orthogonal to every actual centered Hoffman
indicator. If their span had dimension one, two nonzero
differences could have proportionality other than ±1 only by
ratio ±2 or ±1/2, since the coordinates lie in {0,±1,±2}.
In that case the larger difference would be all even: its two
genuine 232 fields would have the same support and could
differ only by switching the signs of at most ten sites,
because each field has exactly five positives. Half that
difference would then be a nonzero neutral integer field of
squared norm at most ten, impossible. Thus all four
residue differences would have to equal ±r for one nonzero r.

This is impossible in the anisotropic plane. For each axial
u=±e_i, the point u±r would have to be diagonal of the same
norm. The norm condition implies both coordinates of r are
nonzero with r1=±r2=t, and t=±t², so t=±1 in F7. But the
same-norm point obtained from e1 by the permitted ±r then has
first coordinate zero and is again axial. Therefore the four
differences span at least two real dimensions, and the
Hoffman Gram has real rank at most 44−2=42 when an odd row
exists. No such conclusion is asserted if all rows have
even weights.

A useful literal 444 restriction: three pairwise-one cocliques
cannot all have product 16 with one true444; their three
16-subsets of its negative support would have union of size
at least 48−3=45, greater than its 44 negative sites.

## Replay

Run python verify.py to check the three signed combinations and
the finite residual/binary matching arithmetic. For independent
regeneration, using the public one-Fano source directory and
the same python-flint/SymPy prerequisites, run
    python regenerate.py 1 PUBLIC_ONE_FANO_DIRECTORY rebuilt-1.json
    python regenerate.py 8 PUBLIC_ONE_FANO_DIRECTORY rebuilt-8.json
    python regenerate.py 22 PUBLIC_ONE_FANO_DIRECTORY rebuilt-22.json
    python verify.py rebuilt-1.json rebuilt-8.json rebuilt-22.json
No optimizer or integer-kernel routine is required.

# The M52 no-Fano palette has one genuine 232 in each signed residue

Zhang, Yongxian

Suppose rank42, the selected marking support is contained in
{026,125,230}, there is no eligible Fano line, and M=52 eligible
Hoffman cocliques. The exact census of commit 330f5059 gives
the actual raw content of the 232 and 335 shells combined as eight.
The signed anisotropic polar equations and the mark transport
below imply that the 335 shell is empty and the 232 shell consists
of exactly eight genuine signed-unit fields, one in each signed
residue of its quadratic norm in the rank42 two-dimensional
nondegenerate residue space. This is not an exclusion of M52.

## Actual counts and station transport

Write X_x for the number of raw charge-2 norm-32 fields of signed
residue x, and Y_x for the genuine charge-3 norm-35 count in the
same signed residue. These are unscaled physical counts.
There are eight signed residues at their shared nonzero norm.

Every raw335 is genuine, by the charge floors: a positive double
would station-shift to charge2 cost at most 18, and a negative
double to charge4 cost at most 42. It has exactly one positive
site z. Subtracting D_z=(3I−A)e_z gives one raw232 with a −2 at
z and preserves its signed residue. Conversely a negative double
of a raw232 shifts to a genuine 335, whose unique positive site
is that double's inverse mark. A raw232 has no positive double
(which would shift to charge1 cost at most 19), and cannot have
two negative doubles (one would survive shifting at the other,
contrary to a genuine 335). Thus X_x ≥ Y_x, separately for each
signed residue. The actual counts obey the exact sum
   sum_x (X_x+Y_x)=8.
Consequently an exhaustive inventory may let Y sum to t=0,1,2,3,4
and independently distribute the 8−2t remaining genuine 232s.

## Signed rank-48 angular equations

Use the public rank-48 companion neighbor projection and its
polar harmonics, with the same four shifts and degrees
2,4,6,8,10,14 as in the earlier angular charts. Here the full
anisotropic residue is retained rather than only the projective
residue. The simple signed version of the companion phase is
    phase(w) = ((w0+5w1), (w2+5w3))/scale  modulo 7,
acted on by each of the 16 orthogonal maps of the anisotropic plane.
This is the phase map of the earlier fixed-angular-source
calculator. A global change of phase sign is already one of the
16 maps. For nonzero charge a take signed phase, and include a
factor of 2 for the antipodal field of charge −a and auxiliary
projection −w: every harmonic used is even, and this gives
exactly the same count in the paired shell. For neutral a=0,
the usual antipodal phase grouping is valid because sign reversal
does stay in the same shell. For the equations below both sides
are differences of nonzero-charge, nonzero-residue shell
populations; the coefficient normalization is the same on the
two sides, so the equations apply to the unscaled signed counts.

The only extra omissions in the projection source are full short
shells implied by this palette and its absence of Fano. The same
charge/translation floors justify the omissions as in the
public one-Fano and no-Fano census. No per-residue crystallographic
automorphism of the graph is assumed. Code uses the displayed
phase over all allowed companion gluing isometries.

The direct projection makes 4,480 harmonic rows on 291 counts,
of exact rank 278. Let V be the vector of eight 232 signed
residue keys in the matrix file, ordered from V[0]=(0,1),
and let W be the eight keys of the longer raw shell 458.
Write Z for its eight actual signed counts. Elimination gives
the 14 exact equations
    ((X_i−X_0) for i=1..7, (Y_i−Y_0) for i=1..7) = R Z.
Here R is the filed 14-by-8 rational matrix and has rank six.
All row sums are zero. No upper bound, lower bound, assumed
integral uniformity, or graph interpretation of Z is used:
the test only asks whether the left side belongs to the image of R
even over the rationals.

The standard-library checker performs the row reduction with an
identity on the right, obtaining eight left-kernel tests. It
enumerates all 36,693 nonnegative candidates obtained by the
two independent compositions described above. Exactly one obeys
these kernel tests: Y=(0,...,0), X=(1,...,1). The absence of 335
then makes every member of the 232 stock genuine by the transport.

## Replay

Run python verify.py for the finite integer and rational check.
To independently regenerate the projection matrix call

```sh
python regenerate.py PUBLIC_ONE_FANO_SOURCE_DIRECTORY rebuilt.json
python verify.py rebuilt.json
```
where the source directory contains the publicly filed
hoff-source.py and user/unpublished-neighbor-sieve/shared-norm-18/
prerequisites from the one-Fano companion package ([commit 2b6a274d](https://github.com/mxym/math/commit/2b6a274df0a988b4701d0367b72dd661968ee9f5)).
Generation uses python-flint; verification of the frozen matrix,
its image and the whole enumeration requires only Python's standard
library. No linear optimizer is used.

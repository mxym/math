# Exact balance of the eight genuine 232 fields in the M52 no-Fano case

Zhang, Yongxian

Assume rank42, selected marking support contained in {026,125,230},
no eligible Fano line and 52 Hoffman 22-cocliques. By commit
8b56d4ef, there is no raw335 and there are exactly eight genuine
232 fields, one at each signed residue of nonzero quadratic norm
6. Use the same anisotropic coordinates as in that certificate,
so the residue form has value 6(x²+y²) over F7. The eight signed
points are the four axes (±1,0),(0,±1) and the four diagonals
(±2,±2). Let χ be +1 on the axes and −1 on the diagonals.
Changing the anisotropic orthonormal frame can interchange the
two groups but cannot change any of the equalities.

The two conclusions are:

* For every actual Hoffman 22-coclique C, as many axial fields
  as diagonal fields have ordinary product 8 with −1_C.
* The sum of the four actual axial fields equals the sum of the
  four actual diagonal fields as a vector on the 99 stations.

These narrow an existing necessary pattern but do not exclude M52.

## Physical angles and signed counting

For any actual 232 and any eligible coclique, the only products
are 1 and 8: the charge floors leave 1,8,15, and 15 would yield a
forbidden neutral norm24 difference. This is the physical
short-shell observation in commit 330f5059. For a fixed actual
coclique C, retain both the ordinary angle and the signed
anisotropic residue of every field. Translate by the native
coclique indicator, constant fold, and antipodality as in the
previous polar charts. The centered C Gram numerator is 154
over denominator nine; a field of charge a and product d has
centered product numerator 9d−22a. Translation preserves its
residue, so these angular orbit counts are actual signed counts.
The rank44 unweighted terms are scaled consistently with the
usual W=G/8 on a nonzero residue norm, whereas the rank48 glued
coefficients may use all the actual signed populations directly.

The resulting angle chart has 681 orbits and 1,168 labeled
occurrences. From the basic rows and degree-two signed polar
identities, its exact rank is 267. In the ordered target slots
(−2,32,−8,ξ) the coefficient is χ(ξ), so the exact relation is
    x0+x1+x2−x3−x4−x5−x6+x7=0.
Negative-charge canonical representatives use −ξ in place of
ξ but χ is even, so this counts the ordinary positive-charge
angle-eight fields without ambiguity. The 36-term exact
combination is filed in angle.json. There are 70 admissible
binary angle patterns rather than 256. No higher weighted
angular rows are needed for this conclusion.

## Mixed derivative and actual vector equality

For each shell and signed residue, use the vector sum of the
centered actual fields rather than its scalar population:
    S_{a,t,ξ} = sum over g of (g+(a/9)·1).
Choose any real linear test functional on the graph eigenspace.
In a rank48 accessory zonal harmonic, add the test direction
with formal coefficient s, orthogonally to the accessory
direction, and differentiate once at s=0. The first derivative
of the direction's squared norm vanishes. Thus the coefficient
is the graph-linear evaluation times the derivative of the
accessory polynomial with respect to its product variable.
It has odd accessory degree and one graph-linear factor, so
total degree is even. Under simultaneous reversal of field and
accessory projection the two signs cancel. Hence the +a term in
a specified signed phase legitimately receives the same paired
−a contribution as in the scalar signed identity. At a=0,
the vector sum of phase −ξ is the negative of that of phase ξ;
native phase zero has zero vector sum. Both cases are handled
explicitly in the independent source. This first mixed derivative
is a necessary consequence of the same harmonic shell identities
on each genuine glued rank48 neighbor, not a numerical identity
for a putative orientation.

Use the public one-Fano companion projection source, four shifts,
all sixteen residue isometries, the ten displayed accessory
directions, and even harmonic weights 2,4,6,8,10,14. The mixed
rank reduction starts with 4,480 rows before zero-row removal
and has 279 vector-sum slots and exact rank 256. Its exact
eighteen-term certificate (mixed.json) isolates
    sum_ξ χ(ξ) S_{232,ξ} = 0.
All short, positive-charge, nonzero-norm sectors use the same
physical signed scaling; in particular this row compares only
the eight same-shell counts and is invariant under a common
normalization. Because each signed residue has exactly one field,
this is an equality of the actual centered eight vectors. The
four +2/9 constant shifts on each side cancel, proving the
unshifted vector equality on the physical stations.

## Replay

Run python verify.py for exact standard-library verification of
the two signed rational row combinations. Independent source
regeneration requires the published one-Fano source directory
containing hoff-source.py and the rank-48 projection helpers
under user/unpublished-neighbor-sieve/shared-norm-18/. For example:

    python regenerate.py angle /path/to/one-fano-rich rebuilt-angle.json
    python regenerate.py mixed /path/to/one-fano-rich rebuilt-mixed.json
    python verify.py rebuilt-angle.json rebuilt-mixed.json

Generation uses Python, SymPy and python-flint, but no optimizer.
The independently generated rows can be byte-compared to the
filed certificates. A simple eight-vector Euclidean Gram
relaxation with the new zero linear combination still has
solutions; no exclusion is inferred from that relaxation.

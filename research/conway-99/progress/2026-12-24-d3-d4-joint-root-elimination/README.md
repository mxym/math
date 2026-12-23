# d=4 D3 systems cannot carry two A2 tickets on their common physical line when 022 is absent

This is a statement about actual ordinary signed-unit 018s, valid in every
host rank. Assume only the absence of a genuine 022 beyond the D3 premises.
We do not exclude an unmarked D3 with four doubles per axis. See 22dd3b56 for
the six physical lines and 5ac25b23 for at most one ticket per physical A2.

Let f=(v0+v1)/2 after relabeling and sign. In the notation of the preceding
double-cap note, the 12 double stations are three mutually anticomplete
induced four-cycles, and the 20 common odd stations have signatures
s in {−1,+1}³. Each of the other 67 stations has zero signature. Every axis
has zero total sum, exactly two doubles per sign and is orthogonal to the
other two axes. Thus among odd stations, all one-sign sums and all two-sign
products sum to zero. Fourier inversion on the 3-cube gives count t for each
signature with positive three-sign product and 5−t for each negative one.
Flipping the third axis preserves the chosen line f and permutes its two faces;
hence t=0,1,2 exhaust all cases. Use 15 groups: the eight odd signatures in
lexicographic order, the two signed double groups on each axis, each of size
two, and the 67 common zeros. These groups need not be orbits or equitable.

For a station of type i enumerate the word c_j=its number of neighbors in
each type j. Each row sums to 14, respects type sizes (no self), and its
coordinate sum on each axis is −4v_l(x). At a station not itself on one of
the four-cycles, at most one of the two doubles of any given signed type
is adjacent: the two common neighbors of this pair are already the opposite
two corners of its cycle. At a double station the double neighbors are
exactly the opposite two members of its own cycle. An odd station cannot see
a double of its own sign on any axis: one half-sum with a second axis is then
nonzero with equal signs on adjacent sites, impossible for a true018. Two
odd stations with at least two matching coordinates similarly cannot be
adjacent. A double x thus sees precisely four odd sites: in its signed
coordinate (A+4I)v=0 gives −8; two opposite doubles contribute −4 and all
other nonzero neighboring contributions have value −1. All other neighbors
are of zero type. These are all preliminary restrictions in the enumerator.

Check the six physical fields L_ij±=(vi±vj)/2 at each row: a support site
sees exactly four opposite and no same sign; outside L, the two counts agree
and each is at most three. Globally there is at most one outside height-three
station per line (ordinary 018 support theorem). Enumerate the four faces
by signs a,b=±1: use the lines v0−a v1, v1−ab v2, v0−b v2, understood
up to half and orientation. Their dependence implies two nonzero entries or
none at a given station. A face is paid at station x exactly when two are
nonzero and the third is zero everywhere on N[x]: orient the two fields to
be positive at x, their difference is the third up to sign. This gives the
same four negative neighbors; they are independent as a subset of the
negative shore. Conversely a common slot implies this criterion. Therefore
each face has at most one such station. Both faces containing chosen f must
have exactly one station paying it in which f is one of the two nonzeros.

The remaining equations hold for every partition. If n_i is the size of
type i, sum n_i local words. Count i−j edges in opposite directions.
Finally A²+A=12I+2J gives for i<=j<14:
sum over all stations x of c_i(x)c_j(x) + sum_{x in i} c_j(x)
=12[i=j]n_i+2n_i n_j. Omission of index 14 here is safe.
Every true graph would supply a nonnegative combination of the words with
all these equalities, each face/h3 count bounded above as stated and the
two specified f-paying rows exact. The accompanying Python-stdlib checker
generates all words, then combines these rows with given integer prices.
At t=0/1/2 the totals are 127/944/1559 columns, with each combined column
nonnegative and combined right side respectively −99999217/−99999284/
−99999429. All upper-bound rows have nonnegative multiplier. Contradiction.

After this removal d=1,2,3 remain possible at a jointly root-bearing
delta-zero intersection without 022. No global low-B exclusion follows.

A separate fresh Python-stdlib replay independently recovered all three column counts and integer contradictions with PASS.


# Exact critical measures and automatic frequency envelopes

Aperiodic linearly recurrent subshifts have exact Hausdorff and
radius-packing measures in the reciprocal centered-prefix metric.
Their constants are obtained from the largest and smallest
normalized factor frequencies, respectively. A short translation
spreads a near-extremal word to a set of uniformly positive measure;
ergodicity converts global extrema to almost-sure densities.

For every primitive aperiodic constant-length substitution, the
full joint minimum/maximum frequency profile has a computable
finite table. In a padded digit-length tier k, each pair of
normalized frequencies is constant on a length interval. Once k
is large, each endpoint is exactly s*b^k+t, with rational s,t
depending on a finite length phase. Consequently the joint
accumulation set is a finite union of rational line segments,
and both critical metric measures have computable rational totals.
The classical Thue–Morse frequencies give total Hausdorff mass
3 and total radius-packing mass 12 for the specified centered
normalization.

No claim of polynomial automaton size or of a result for variable
substitution lengths is made. The packing cost uses the radius,
not the actual diameter of a ball. See PROOF, UPSTREAM and the two
standard-library checks for details.

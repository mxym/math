# Compressed factor frequencies of primitive substitutions

For each fixed primitive aperiodic substitution, a binary length
query returns the entire exact factor-frequency table in polynomial
bit time in the length of the query. The full table includes
multiplicities, not the individual factors. A recognizable central
tile fixes the offset; all possible left and right coincidences are
controlled by bounded-state prefix and suffix recurrences.

The same table gives a continuous normalized multiplicity profile.
The extreme frequencies need a separate calculation because classes
of zero limiting multiplicity can still change an extreme. An exact
integer projection treats those classes and gives both critical
measure constants in the Perron field for every primitive aperiodic
substitution. With irreducible incidence, the entire joint profile
is computable, including thin length intervals.

For a -> aab, b -> abbbb the Perron root is 3+sqrt(2) and
its conjugate is greater than one. In the centered reciprocal
metric the critical Hausdorff mass is -8+20 sqrt(2)/3 and the
radius-packing mass is 32+20 sqrt(2).

See PROOF.md and UPSTREAM.md for exact promises and prior work.
Preprocessing is effective, but no uniform polynomial bound in the
substitution description is claimed. No arbitrary noninjective
coding, imprimitive substitution, or unrecognized factor system
is included.

    python3 check_offset_frequency_tables.py
    python3 check_nonpisot_critical.py
    sha256sum -c SHA256SUMS

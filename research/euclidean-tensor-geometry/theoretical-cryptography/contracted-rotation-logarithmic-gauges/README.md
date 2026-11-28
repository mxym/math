# Exact logarithmic Hausdorff gauges for contracted rotations

For every fixed contraction, the exceptional parameter fibre has zero Hausdorff measure at the inverse-square logarithmic gauge and infinite measure at every lower positive logarithmic power. For the irrational limiting Cantor set at fixed slope, the inverse-logarithm gauge gives positive finite measure exactly for slopes with bounded continued-fraction partial quotients; unbounded partial quotients give zero measure. In the positive case the invariant measure is Ahlfors regular for that gauge.

The two proofs use related but distinct adaptive covers: Farey cells selected by denominator imbalance for the parameter fibre, and two orbit depths around consecutive continued-fraction denominators for the attractor. A Diophantine positive-length pushforward supplies the sharp parameter exponent from below. See PROOF.md for definitions, complete arguments, and the optional dimension bounds away from the attractor endpoint. See UPSTREAM.md for the explicit comparison with Problems 6.4 and 6.5 of Janson and Öberg.

The two Python scripts check the exact finite Farey and circular geometry using rational/integer arithmetic. They are reproducibility checks, not substitutes for the proofs or evidence about confinement of fractional powers.

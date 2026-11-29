# Stationary occupation covariance fibres

This note gives the complete fibre of the sequence of stationary
labelled occupation covariances. A compressed resolvent turns the
inverse problem into an orthogonal commutant slice on the range of
the antisymmetric transition part. For rank at least four, a sharp
prefix ends at the dimension of its mean-zero kernel plus four.
Four horizons already suffice generically up to time reversal;
exceptional fibres can be continuous.

Realizability is NP-hard even from three covariance matrices
(horizons 2, 3, 4) with polynomially bounded rational data and
strictly feasible symmetric lag laws. On an explicit planar-sign
subclass the decision problem is NP-complete and the count modulo
time reversal is parsimoniously #P-complete.

This is about exact stationary **second-order** occupation data
on a fixed labelled state set. It is not an inverse theorem for
one complete count law, unknown internal labels, ordered lag laws,
noisy data, or unrestricted hidden-state realizations.

Run the two Python scripts from this directory. The first requires
SymPy and uses exact arithmetic; the second uses Python's standard
library and integer matrices. Expected output is in RESULTS.txt.

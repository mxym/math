# The constrained logarithmic rate of monomial gcds

For a fixed family of monomial gcds in a growing integer rectangle, a finite linear program gives the exact exponent of the probability of exceeding a growing threshold. A valuation type consumes one amount of each side's logarithmic budget and has a cost given by its sum of coordinates minus one. The linear program trades these costs against the required gcd order and the coordinate caps.

The formula covers every strictly feasible choice of side exponents, including the cold region where the finite box tail exponent is strictly larger than the independent-prime one. It has an exact binary polynomial-time representation in fixed dimension, using integer hull compression rather than enumeration of the numerical valuation window. Below feasibility the event is empty; on feasibility equality, leading multiplicative constants can matter and only an upper bound is stated.

`PROOF.md` gives the exact rate, the polyhedral reduction and a strictly cold example. `UPSTREAM.md` identifies the relevant multivariate Euler and polyhedral background. The two exact finite checks are explained in `RESULTS.md`.

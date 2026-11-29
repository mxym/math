# Sharp field-index growth for finite autocorrelation order

Let D cap the degree of the intersection of a real coefficient field with
the exponent's cyclotomic field. The worst oriented autocorrelation order
for exact translation recovery at group rank r is of order rD log log D.
If the exponent has at most two distinct prime divisors it is of order rD.
Both orders already hold for odd exponents. The comparator may be any real
probability law, not necessarily defined over the target's coefficient
field.

The upper proof has two parts. First, short unit words on live Fourier
rays and primary projection alignment give exact integral relation
generation at an order controlled by the scalar Galois subgroup's
additive radius. Second, a projected-subgroup match and signed CRT lifts
confine the overhead to primes p with p−1 dividing the actual index J.
A classical upper-bound sieve controls that overhead by O(log log J).
The lower examples use strictly positive laws over explicit real
cyclotomic subfields and distinguish first at order rM+1, with M allowed
to contain many primes. The same bounds apply to rational-point
separating degree over those coefficient fields.

This is an exact finite observation theorem, not a computational or
noise-stability guarantee. PROOF contains the arguments; UPSTREAM
records the underlying Galois, invariant and sieve results. The two
standard-library Python checkers reproduce the finite tests in RESULTS.

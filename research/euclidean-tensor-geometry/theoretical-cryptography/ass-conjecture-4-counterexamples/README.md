# The bounded auxiliary-prime assertion in ASS Conjecture 4 is false

Agrawal, Saxena and Srivastava's MFCS 2016 paper *Integer Factoring Using Small Algebraic Dependencies* asserts in Conjecture 4 that a short interval depending on μ and d always supplies a prime with three properties. We give infinitely many counterexamples, even when the largest input prime is a primitive root at **every** prime of that interval. The small-discrete-log condition fails at all of them.

For an explicit family of supplied dependencies, we also give the exact limiting failure proportion for two independently sampled primes in separated dyadic intervals, first with d and μ fixed. In the subsequent large-degree limit, the count of eligible auxiliary primes has a Poisson law of mean 5μ times Artin's constant. In particular the failure probability does not tend to zero in that limit.

The result denies the conjecture's stated universal quantifier. It is not a claim about how the paper's factoring algorithm behaves on any input and does not give a factoring or discrete-log method. The finite scripts use only the standard library, without external data or arguments. Run `sha256sum -c SHA256SUMS`, `python3 -B verify_fixed_pair.py`, and `python3 -B verify_density_cells.py`. See PROOF.md, UPSTREAM.md, and RESULTS.txt.

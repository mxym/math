# Coefficient supports coincide in an infinite family for ASS Conjecture 2

Agrawal–Saxena–Srivastava [MFCS 2016, §4.3](https://doi.org/10.4230/LIPIcs.MFCS.2016.6) predict a support difference with high probability between the two reductions in their equation (4), for a uniformly random element of the full quotient ring. For every fixed integer r > 1202, there are infinitely many admissible pairs of consecutive primes p < q for which the support-difference probability is exactly

    1 − (1 − 1/p − 1/q + 2/(pq))^r.

It tends to zero, not one. In fact the two output coefficient vectors are independent and uniform across their respective base fields. The only prime-gap input is Maynard's unconditional bound of 600 for infinitely many consecutive gaps.

[Proof](PROOF.md) · [Source versions and scope](UPSTREAM.md) · [Exact toy checks](RESULTS.txt) · [SHA-256 manifest](SHA256SUMS)

This concerns only the probability assertion in printed Conjecture 2 and its full-ring sampling model. It neither analyzes a factoring algorithm nor extends the assertion to a different input distribution.

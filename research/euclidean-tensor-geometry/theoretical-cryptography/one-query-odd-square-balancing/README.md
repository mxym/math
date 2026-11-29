# One-query balancing by a known square

For every fixed positive integer A, ordinary integer splitting reduces in deterministic polynomial bit time to one search for a divisor pair of ratio at most 1 + L^(-A), where L is the bit length of the query integer. The query is made on a known odd square multiple of the original integer; every admissible answer, not just a selected pair, gives a genuine split. Both queried factors may be composite. If the input has an undisclosed split whose smaller side is exponentially large in its bit length, the same construction gives a relative window exp(-Omega(sqrt(L))).

The reduction constructs a single known integer with a sufficiently fine set of divisors in a central range. The accompanying carry identity states exactly what the normalization reduces and what remains large. A counting bound excludes exponentially narrow relative windows for subexponential menus of bit-length-bounded padding multipliers.

- PROOF.md: theorem, construction, arithmetic cost, carry identity, and menu bound.
- UPSTREAM.md: exact scope relative to multiplier methods and dense-divisor literature.
- check_divisor_net.py and check_balanced_split.py: exact standard-library Python checks.
- RESULTS.txt and SHA256SUMS: expected outputs and raw-file checksums.

This is a reduction to a search problem, not a polynomial-time factorization algorithm. It uses no external instances or hidden arithmetic inputs.

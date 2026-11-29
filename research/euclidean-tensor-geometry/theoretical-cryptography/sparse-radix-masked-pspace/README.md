# Exact complexity of sparse radix observations

This is a pure mathematics follow-up to the fixed sparse carry compiler. A digit filter can change what the finite formal observation problem costs, even when the filter is a fixed elementary language.

- Unrestricted readings always separate a nonzero output by a coefficient whose address has polynomially many bits.
- Masked equality and injectivity for sparse binary exponents are PSPACE-complete, already for one free constant and a fixed binary mask. The upper bound works with all the finite automaton masks supported by the explicit model.
- A separate one-coordinate family gives an exponential shortest actual address even with a fixed two-state partial filter.

[PROOF.md](PROOF.md) defines the exact input encoding and proves the statements. [UPSTREAM.md](UPSTREAM.md) locates the prior machinery and distinguishes degree complexity, explicit automata, and fixed-mask bit complexity. No computing implementation used as evidence is needed by the proof. These statements do not concern practical cryptographic targets.

To reproduce the small exact consistency checks, use Python 3.8 or later, with no external packages:

```sh
python3 -B check_rotating_register.py
python3 -B check_streamed_evaluation.py
sha256sum -c SHA256SUMS
```

Expected summaries are in [RESULTS.txt](RESULTS.txt). The programs check both the formal coefficients and a separately interpreted rotating bounded tape, and compare independent evaluations of the interpolation coordinate and matrix product. They also exercise duplicate NFA paths, short unmasked examples, and the explicit modular-order address family. These finite checks are not replacements for the asymptotic proofs.

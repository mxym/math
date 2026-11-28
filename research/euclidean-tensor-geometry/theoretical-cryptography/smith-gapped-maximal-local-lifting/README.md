# Smith-gapped matrix lifting

For a monic irreducible polynomial f and a square-zero matrix N over a principal ideal domain, this note classifies when f(B)=N has a solution as long as the monogenic order is maximal at the nonuniform Smith-gap primes.

- Local ramified and unramified factors contribute explicit blocks of base valuation levels. Their packings glue to a single lattice by CRT, then an integral divided-difference identity gives B without dividing by f'.
- Over the integers the fixed-degree decision problem is polynomial with the stated prime and, in the ramified case, type data. Variable degree is NP-complete even for one supplied unramified gap prime. This is a decision theorem, not a count of matrices or an integer factoring algorithm.

- With a fixed rational similarity type, local integral solutions always glue for square-zero outputs, even without any maximality or separability hypothesis. Without the type condition, an irreducible polynomial of every degree at least three has an explicit all-local-but-not-global counterexample at an unramified gap.

Read [PROOF.md](PROOF.md) for the exact statement and [UPSTREAM.md](UPSTREAM.md) for prior results. Replay with Python 3.10+ and no third-party files:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_lattices.py
python3 -B verify_packing.py
```

Expected exact output is in [RESULTS.txt](RESULTS.txt).

# Square-zero matrix lifting

The three results in [PROOF.md](PROOF.md) describe where integral lifting from simpler data does and does not work for square-zero targets.

1. For every monic quadratic over a principal ideal domain, solving f(B)=N with N^2=0 is equivalent to explicit conditions on the ranks and Smith factors, and to at most one scalar congruence. The proof includes characteristic two and the repeated-root case.
2. A pure nilpotent power B^k=N lifts from the fraction field to the PID for every k>=2, with a direct construction.
3. Over the integers the quadratic case has a local-global principle. For each k>=3 the shifted equation B^k=I+N has rational and p-adic integer solutions at all primes for one explicit square-zero N, but no integer solution.

See [UPSTREAM.md](UPSTREAM.md) for prior results and precise distinctions. The checkers use only exact arithmetic on small abstract matrices and run without any third-party files:

```sh
sha256sum -c SHA256SUMS
python3 -B verify_witnesses.py
python3 -B verify_residues.py
```

[RESULTS.txt](RESULTS.txt) records exact expected output. Enumeration verifies fixtures; the general claims use the proof.

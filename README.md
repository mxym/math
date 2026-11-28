# Mackall’s conjecture on the average number of factoring bases

For each integer n, consider the bases from 2 through its square root. Eoin Mackall counts a base when the polynomial of base digits is nonprimitive or reducible. His **Conjecture 3.5** asks for a power-law asymptotic for the sum of this count over all integers up to x.

[The proof](PROOF.md) gives **c·x^(3/2) + O(x^(4/3))**, with an explicit convergent series for c. The leading term comes from a common divisor of the digits in degree two, as suggested qualitatively in the author’s revised note. Positive-degree factorizations of primitive quadratics make a lower-order contribution. This is an average count of bases, not a general or average-case polynomial-time factorization algorithm.

[Source and prior-art scope](UPSTREAM.md) identifies the author’s 2025 and revised 2026 versions. They are not copied here. The proof is self-contained. To replay finite cross-checks, from this directory run:

```sh
python3 verify_definition.py
python3 verify_cells.py
```

The definition checker uses SymPy; the lattice-count and constant checker uses only Python’s standard library. Expected output and scope are in [RESULTS.txt](RESULTS.txt). Run `sha256sum -c SHA256SUMS` for the six content files. No external data, author code, or cryptographic samples are required.

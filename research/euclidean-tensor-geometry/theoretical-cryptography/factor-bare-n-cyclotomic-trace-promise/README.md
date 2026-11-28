# A spectral promise for integer factorization from N alone

Fix a radix b and an integer polynomial P. A prime at least b is eligible when its base-b digit polynomial is monic and P sends every root of that polynomial into the real interval [−2,2]. Kronecker's theorem forces each image to be a trace of a root of unity. An explicit degree bound gives a polynomial-size list of exact algebraic certificates; polynomial factorization then gives a deterministic polynomial-bit procedure to recognize and factor integers composed of eligible primes. No factor, root, rounding data, small prime gap, or digit-carry model is supplied.

The proof also gives a separate nonmonic version using a scaled root and the same fixed radix. This is a thin, explicitly stated polynomial-spectral promise, not a general spectral-house theorem or an algorithm for unrestricted integer factorization. The b=125 examples are fixed small arithmetic certificates, not a claim of infinitely many prime values.

[Proof](PROOF.md) · [Sources](UPSTREAM.md) · [Results](RESULTS.txt)

Run `sha256sum -c SHA256SUMS`, `python3 -B verify_trace_catalogue.py`, and `python3 -B verify_quotient_witnesses.py`.

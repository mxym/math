# Counting exact uniform progression representations

The exact convolution-law recognition and the maximum and minimum number of independent uniform progression factors are polynomial-bit problems. But counting the representations is #P-complete, even for explicitly listed one-dimensional laws in polynomial-sized integer ranges with a known representation. This holds for unrestricted total counts, minimum-factor counts, and prescribed-length counts, including a permitted list made only of primes.

[PROOF.md](PROOF.md) encodes bounded-degree bipartite perfect matchings with tag primes. The absence of four-cycles makes directed paths vertex-disjoint and gives the full factor-count polynomial, not only existence. It also gives the standard feasibility-guided polynomial-delay enumeration specialized to these finite fibres. Exact counting is not approximate counting.

Run `python3 check_matching_gadgets.py`, `python3 check_divisibility_flows.py`, and `sha256sum -c SHA256SUMS`. See [UPSTREAM.md](UPSTREAM.md) for scope and source attribution.

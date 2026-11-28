# Multiscale equivocation of uniform integer products

We prove the full positive moment spectrum and a uniform law for the logarithm of the number of representations of a product sampled from independent uniform integer boxes of arbitrarily different heights. At each log-log scale only the number of coordinates still large enough to participate enters. The upper proof uses one maximum-weight transportation tree to absorb the independent entry degrees of freedom at all nested scales. The higher-transport version applies to every fixed positive real moment and yields a large-deviation law on the entire fixed right tail.

This is the size-biased product law, not the number of distinct products and not a procedure for finding representations. [PROOF.md](PROOF.md) is self-contained apart from the cited standard prime estimates and Kubilius theorem. [UPSTREAM.md](UPSTREAM.md) distinguishes the prior special-regime result and the established multiplication-table literature.

Replay the supplementary, exact synthetic checks with Python 3:

    sha256sum -c SHA256SUMS
    python3 -B verify_transport_tree.py
    python3 -B verify_nested_prime_pool.py
    python3 -B verify_tensor_transport.py

[RESULTS.md](RESULTS.md) records the output. The finite checks do not substitute for any asymptotic argument.

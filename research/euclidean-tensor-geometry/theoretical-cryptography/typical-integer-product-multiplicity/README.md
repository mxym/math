# Typical multiplicity of an integer product

For fixed k independently sampled positive integers up to fixed positive powers of N, the information lost in observing only the product is (k log k − k + 1) log log N up to O(log log log N). The logarithm of the fibre size at the sampled product also obeys a Gaussian limit.

The proof uses uniformly distributed small-prime reallocations for the lower bound, and a critically weighted transportation-polytope estimate for the upper bound. It concerns the probability law of an abstract integer counting model, not an algorithm for finding factors. See [the proof](PROOF.md) and [prior context](UPSTREAM.md).

Exact finite replays: `python3 -B verify_small_prime_pool.py` and `python3 -B verify_transport_faces.py`; both use only the Python standard library. [Expected output](RESULTS.md). Verify the full packet using `sha256sum -c SHA256SUMS`.

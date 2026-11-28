# Output-sensitive counting by projective directions

A bounded-width network with explicit finite state tables can carry exponentially many vector sums but only a few projective directions. If the constraints ensure there are no zero vectors, we can recover every direction and its exact unweighted configuration count in time polynomial in the number of directions, without knowing that number in advance. The algorithm compresses long affine lines using a feasible exterior completion, while retaining actual counts rather than just attainable values.

For ratios this includes an infinity direction, and it covers an exactly supplied local exclusion of zero pairs. A separate result recovers unweighted ratio multiplicities with a small squared-denominator spectrum, even when the chart exclusion is global. A planar Boolean result bounds the number of active increments in the nondegenerate case.

[Proof](PROOF.md) · [Prior work and scope](UPSTREAM.md) · [Exact checks](RESULTS.txt)

Run `sha256sum -c SHA256SUMS`, `python3 -B verify_projective_compression.py` and `python3 -B verify_geometry_and_inverse_weight.py`.

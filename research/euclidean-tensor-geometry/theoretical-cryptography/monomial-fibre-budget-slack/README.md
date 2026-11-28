# Order cores and sharp budget slack for formal monomial fibres

For explicitly given local exponent observations, we characterize exactly when every weighted coordinate-capped fibre is connected under one-label moves, and when it has an efficiently computable least element. A sharp positive buffer for one-dimensional mixed kernels and a separate signed-transfer theorem show how the connectivity can fail and how much budget restores it. For disjoint one-dimensional blocks, the sharp convex-hull-to-integer feasibility buffer is exactly half the connectivity buffer, and a bit-polynomial rounding procedure realizes it. The model does not infer any implicit prime labels or attack any representation used in an actual system.

Read [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md). To check the small exact examples:

    sha256sum -c SHA256SUMS
    python3 -B verify_order_core.py
    python3 -B verify_budget_paths.py

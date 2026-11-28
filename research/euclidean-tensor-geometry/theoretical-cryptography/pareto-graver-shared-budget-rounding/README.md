# Pareto-Graver smoothing and rounding under shared budgets

For explicitly supplied integer fibres, one-sided smoothing removes the pure Graver directions before rounding the local integer hulls under shared nonnegative weights and upper caps. At most the mixed-span dimension of excess support choices survives, and the largest-coefficient choices give a sharp universal half-factor. A fixed-matrix polynomial-bit algorithm either rejects the local-hull relaxation or returns an integer array satisfying the specified expanded caps.

This is an abstract statement about supplied arrays, not the extraction of unknown factors or an algorithm for exact integer feasibility without expansion in the general case. See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md).

    sha256sum -c SHA256SUMS
    python3 -B verify_pareto_smoothing.py
    python3 -B verify_half_buffer.py

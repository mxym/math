# Dimension–entropy profile of finite integer-sum fibres

Apply the same row of binary coefficients to each coordinate of letters from a fixed finite set of integer vectors. At \(m\log(n\min(\theta_n,1-\theta_n))/n\to c\), we prove that the typical compatible fibre has exponential rate
\[
 \max_V\{H(X\mid X\bmod V)-(c/2)\dim V\}.
\]
The maximization is over spaces spanned by alphabet differences; it can be restricted to any subspace if the corresponding quotient word is already given. The all-zero ambiguity regime gives an exact strict statistical uniqueness threshold. Even before exact uniqueness, the greatest maximizing subspace identifies the coordinates' quotient that becomes predictable in Hamming distance. The result applies to arbitrary finite integer-vector alphabets; ordinary one-hot pooling thresholds were already known.

This is pure finite-alphabet observation geometry, not a recovery runtime theorem, cryptographic attack or security analysis. See [PROOF.md](PROOF.md) and [UPSTREAM.md](UPSTREAM.md).

Exact replay (standard Python only):

    sha256sum -c SHA256SUMS
    python3 -B verify_flat_profile.py
    python3 -B verify_pool_fibres.py

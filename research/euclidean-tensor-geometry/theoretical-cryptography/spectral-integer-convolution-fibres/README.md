# Spectral integer convolution fibres

A finite integer word is fed into a declared fixed-width matrix linear convolution. All padded outputs have rational interval constraints. We prove:

- A positive least singular value \(g\) of the matrix symbol on the unit circle gives a sharp order \(1/g\) bound for the coefficientwise inverse norm, uniformly at fixed dimensions and tap length.
- One rational feasible point and that bound give exact integer fibre counts and a canonical first member, with running width depending on the tolerances, not input amplitudes. The same finite-state method finds the exact global minimum output separation and its shortest witness at fixed normalized gap.
- When unit-circle rank drops only at isolated points, the inverse norm grows exactly as \(n^R\), where \(R\) is the largest unit-circle Smith multiplicity. This still gives polynomial-time exact finite-fibre computation for fixed filter and tolerance (or numerical tolerance bounded polynomially).

- For scalar polynomials in \(k\ge2\) variables the fixed-degree inverse norm has gap power \((k+1)/2\) up to a possible logarithm in the universal upper bound. A multi-affine family attains the power; integer examples can keep the actual minimum of the symbol fixed at one while the padded inverse norm diverges.

The model is pure integer/matrix polynomial mathematics. It assumes full padded observations, not actual protocols, systems, or hidden target data. Precise bit bounds, excluded regimes and proofs are in [PROOF.md](PROOF.md).

    sha256sum -c SHA256SUMS
    python3 -B verify_fibre_paths.py
    python3 -B verify_spectral_scaling.py
    python3 -B verify_hankel_tensor.py

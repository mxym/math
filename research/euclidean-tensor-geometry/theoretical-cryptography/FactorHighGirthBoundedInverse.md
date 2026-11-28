# Constant-precision cubic high-girth inverse hardness with bounded entries

This strengthens the [logarithmic-girth positive inverse reduction](./FactorHighGirthPositiveInverse.md) in two respects: the final operator norm is at most 1, and a **constant** additive gap is retained without making the nonzero edges weak. The real rational positive definite matrix is again specified by a classical row program.

**Result.** Estimating a specified inverse diagonal at constant additive error is PromiseBQP-complete already when the support is simple, connected, bipartite, exactly 3-regular, and has girth at least (log₂ D)/7, where D is the matrix order. The matrices can satisfy simultaneously
```
||A_fin||₂ ≤ 1,
||A_fin^(-1)||₂ ≤ 65536 (log₂ D)^3,
1/1024 ≤ |(A_fin)_uv| ≤ 1   on each off-diagonal edge.
```
All absolute entries can again be fixed within a circuit shape; only edge signs encode the program. Neither unweighted adjacency nor equality of the total classes P and BQP is asserted.

## 1. Mix the port and subdivision scales

Start with the same sign-only source matrix A, marked vertex i and rational threshold h, with spectrum in [λ,2], diagonal 1 and gap δ=24/[25(T+2)], as in the preceding note. Put k=5 and C=1+2k. Use k ports per vertex, one external port per original edge as before. Let D₀ have diagonal 1 and external port edges k A_ij. Denote the direct sum of unit path Laplacians on the port clusters by L_port. Instead of making its physical edges stiff, define the intended Schur core to be
```
B_ℓ = L_port + D₀/ℓ .
```
Scale it by ℓ for analysis only. The marked-port estimate from Section 2 of the preceding note applies to ℓ B_ℓ with J=ℓ. Choose ℓ even and so large that
```
ℓ ≥ k² (C + max(C, 2 C²/λ, 40 k C²/(δ λ²))),
ℓ ≥ 2k/δ,    ℓ ≥ 1/λ .
```
In particular B_ℓ is SPD, its inverse norm is at most 8ℓ/λ, and at the chosen port q
```
|(B_ℓ^(-1))_qq − (ℓ/k)(A^(-1))_ii| ≤ ℓ δ/(4k).
```
This is the same block estimate with the new scale, not an assumption that local equality of amplitudes is exact.

Now realize B_ℓ exactly as a Schur complement of a physical sparse matrix M. Within each cluster replace every unit path bond by a length-two spring chain, each bond having conductance 2 and positive relative sign. Its effective spring is the original unit bond. For each external link e assigned between two ports, use a chain of length ℓ, with constant conductance w_e=k|A_ij| throughout, and sign product −sgn A_ij. Thus its effective diagonal and off-diagonal spring magnitude is w_e/ℓ. Add at every port i₀ the onsite term
```
(1 − Σ_(external links at i₀) w_e)/ℓ .
```
The sum has at most one term. The external spring diagonals and this onsite term give exactly D₀'s diagonal divided by ℓ. Signed linear interpolation on each chain gives its stated effective spring, so eliminating all interior vertices leaves precisely B_ℓ. Every old-port inverse entry is therefore exact at this stage. All physical chains have even length, so the core support is bipartite; the cluster-only part is a forest. Every cycle crosses an entire external chain, so has length at least ℓ. The support still has maximum degree three.

The inverse of an interior Dirichlet block of an external chain has norm at most ℓ²/w_e≤16ℓ², and the length-two cluster chain's inverse interior norm is 1/4. Squared norm of the aggregate harmonic extension is at most 3ℓ by convexity and maximum degree three at the ports. Block triangular factorization as before bounds
```
||M^(-1)||₂ ≤ K₀ = 8ℓ max(8ℓ/λ,16ℓ²) ≤ 128 ℓ³.
```
Crucially the physical off-diagonal weights are now all between 1/16 and 2k in absolute value, instead of growing with the long chain length. At a port the total of physical bond weights is at most 4+2k, and the absolute onsite correction at most (1+2k)/ℓ. At an interior vertex the sum of its diagonal and absolute off-diagonal entries is at most 8 for the length-two chain and 8k for an external chain.

## 2. Keep the same cap compensation and bounded norm

Use the connected cubic cap at modulus 3^K and bipartite double cover of the preceding note, taking K=ℓ. Require also ℓ≥16+2 ceil(log₂ N), where N is the source order. Compute the least r₀≥0 satisfying
```
(3/2)(3/5)^(r₀+1) ≤ min(1/(2K₀), δ/(8k K₀²)),
```
and double ℓ if necessary until r₀<ℓ. This is still polynomially bounded: ℓ starts polynomial in source parameters and r₀ grows only logarithmically in ℓ and the source polynomial bounds. All cap coefficient computations are the same finite Neumann series with r₀=O(log(source length)). Its compensation c lies between 1/5 and 1/2 since the cap has no odd closed walk of length <K. In the even and odd sheet sectors, unit-strength bridges to the cap matrices 5I±A_cap give the two diagonal Schur corrections. The residual per site from switching both sectors to c is at most (3/2)(3/5)^(r₀+1). The two core inverse errors at q are each at most δ/(4k), which is at most ℓδ/(4k). The full inverse norm of the combined matrix before rescaling is at most 8K₀. These estimates are exactly the preceding note's cap argument with the new K₀.

Direct row sums bound the unscaled operator norm by 64. At ports one counts at most twice the incident spring weights, plus the stated onsite term and at most three cap bridges and compensations; at chain interiors one adds at most a 1+1/2 cap contribution; cap sites have diagonal 5 and at most three bonds of magnitude 1. Division of the whole completed matrix by 64 yields A_fin of norm at most 1 and all off-diagonal weights at least (1/16)/64 in magnitude. The marked inverse diagonal is multiplied by 64, so the known threshold is now 64ℓh/k and the gap is at least
```
64ℓδ/(2k) ≥ 64.
```
In particular error 1 suffices. The upper inverse norm after division is at most 64·8·128 ℓ³.

The core has at most 12ℓN vertices: kN ports, (k−1)N cluster connectors, and at most (ℓ−1)(5N/2) external interiors. The same cap count as before gives D≤240ℓN·3^(3ℓ) and log₂D<7ℓ. There is at least one cap (cluster connectors need a third edge), so D includes at least 2|SL₂(Z/3^ℓ Z)| vertices, and log₂D≥ℓ. The cap and double-cover girth bound is thus ≥(log₂D)/7, and the inverse norm bound above is ≤65536(log₂D)³. The indexing alteration is simply a separate length-two connector block for cluster bonds, each such connector with one cap; the fixed-shape external-edge and deficit indexing is unchanged. All spectral and precision quantities needed by the algorithm, and the construction's label bit lengths, are polynomial in the classical row program length. Phase estimation gives PromiseBQP membership as before.

The fixed absolute-entry and first g−1 sign-independent marked-moment properties continue to hold, because no compensation or magnitude depends on the circuit signs and the support stays high-girth. An algorithm for all such promised inputs would give a deterministic simulation of bounded-error circuit acceptance. The reduction is an obstruction in a definite weighted inverse model, not a lower bound for arbitrary classical algorithms and not a statement about unweighted single-time quantum walk return.

The general constant-precision inverse hardness is due to [Cifuentes–Wang–Silva–Berta–Aolita, Theorem 36](https://arxiv.org/html/2410.13937v2). Here constant precision and bounded nonzero entries are obtained together with the positive, connected, logarithmic-girth cubic and sign-only restrictions. This is the reason for separating the physical port couplings from their large analysis scale.

Run `python3 verify_factor_high_girth_bounded_inverse.py` in normal mode. It imports exact integer/rational helpers from the adjacent `verify_factor_high_girth_positive_inverse.py`.

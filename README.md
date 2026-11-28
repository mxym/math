# Four counterexamples to the printed ASS 2016 conjectures

Manindra Agrawal, Nitin Saxena and Shubham Sahai Srivastava formulated four conjectures in *Integer Factoring Using Small Algebraic Dependencies* ([MFCS 2016, DOI 10.4230/LIPIcs.MFCS.2016.6](https://doi.org/10.4230/LIPIcs.MFCS.2016.6)). This package records independently checked counterexamples to each, with supplementary mathematical statements. It does not show that all algorithms in the source fail, propose a factoring method, or settle unrestricted factoring.

1. A fixed small example has zero probability of full support.
2. For each fixed integer r > 1202, infinitely many admissible consecutive prime pairs make the support-difference probability tend to zero. The two whole-ring coefficient vectors are independently uniform and their coincidence probability is exact.
3. A dependency allowed by the printed off-diagonal definition has identically zero Laurent specialization. A separate irreducible example with nonzero specialization gives zero residues throughout any prescribed finite sparsity-only window; it does not cover windows allowed to grow with the polynomial or its degree.
4. For every fixed allowed multiplicity and degree, simultaneous arithmetic progressions force failure of the small-log condition throughout the finite window. The supplementary ordered prime-box limit chooses one dependency polynomial for each pair, not one shared by every pair.

| Statement | Official / expanded pages | Proof and provenance | Ordinary source |
| --- | --- | --- | --- |
| 1 | 6:7 / 7:7 | [Proof](conjecture-1/PROOF.md), [sources](conjecture-1/UPSTREAM.md) | [Pinned ordinary files](https://github.com/mxym/math/tree/1d066f97a073cd07532db76fe669203b04c10be6/research/euclidean-tensor-geometry/theoretical-cryptography/ass-conjecture-1-full-support-counterexample) |
| 2 | 6:9 / 7:9 | [Proof](conjecture-2/PROOF.md), [sources](conjecture-2/UPSTREAM.md) | [Pinned ordinary files](https://github.com/mxym/math/tree/11fc4a882ec08abda17065d8db4ff119c876d2b0/research/euclidean-tensor-geometry/theoretical-cryptography/ass-conjecture-2-support-coincidence) |
| 3 | 6:10 / 7:10 | [Proof](conjecture-3/PROOF.md), [sources](conjecture-3/UPSTREAM.md) | [Pinned ordinary files](https://github.com/mxym/math/tree/06615dea2091bd2a5efab6f56a78cdb77ed4f8c8/research/euclidean-tensor-geometry/theoretical-cryptography/ass-conjecture-3-laurent-obstruction) |
| 4 | 6:12 / 7:12 | [Proof](conjecture-4/PROOF.md), [sources](conjecture-4/UPSTREAM.md) | [Pinned ordinary files](https://github.com/mxym/math/tree/4679f7075922f4d0cbf52ec31ff0db8fbbee1521/research/euclidean-tensor-geometry/theoretical-cryptography/ass-conjecture-4-counterexamples) |

The official PDF is 533564 bytes (SHA-256 `57ea21e1c45e5f1ec0dbd94513f8bc20302597854b99319ca1f455fae67f2158`); the expanded author-hosted copy is 626391 bytes (SHA-256 `62164d7774413f279d01b9f0c974295d3a62d659fe77c0b87df21c470f4b80e1`). The PDFs are linked in the provenance files, not redistributed.

Run `sh replay.sh` with Python 3 and SHA-256 utilities. This checks the byte manifests and runs all eight fixed arithmetic checks. No network or supplied inputs are needed. The analytic arguments are in the proofs, not inferred from samples.

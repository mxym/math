# Compressed leading residues

For integral linear observations with individual binary contact depths over an explicitly represented unramified mixed-characteristic ring, this note computes the lattice index and a small finite-field arrangement by Gaussian comparisons without expanding high uniformizer powers. The arrangement gives exact finite-level counts, affine charts, unramified-base-change feasibility, and every residual rank.

For marks involving at most two coordinates in the returned basis, a forest of observation supports admits an exact polynomial-bit count even when the residue field grows. A single simple cycle already gives one-query metric #P-complete counting in characteristic two, even at depth zero with guaranteed feasibility and at most two forbidden ratios per edge. One forbidden ratio per cycle edge remains easy. At residue field F2, arbitrary scalar marks are linear-algebraic, but blocks of size two can already encode four-coloring. All hardness statements concern the small residual count, not the number of bits of a raw high-depth count.

Reproduce the independent finite tests with:

    python3 check_scaled_rows.py
    python3 check_support_counts.py

See PROOF.md for the proofs and UPSTREAM.md for the exact comparison. These results only concern explicit abstract linear observations and finite combinatorics.

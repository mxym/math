# Minimum complex lift fields of finite rational projective groups

For a fixed finite rational projective group in its given matrix coordinates, let D be its positive determinant magnitude-class group. The minimum complex lift degree is |D|. The number of distinct embedded minimum-degree fields is exactly |D| if the actual square-root-of-two class is absent, and 3|D|/2 if it is present.

The proof gives every field, identifies its maximal cyclotomic subfield, and gives a separate isomorphism criterion over that core or over Q. The key arithmetic is a phase-independent Kummer degree over the core, and a saturation classification of the core using unramified valuations and the four possible root-of-unity groups of orders 2, 4, 6, 12. There is no assertion about all possible lift subgroups or changing the original matrix coordinates.

    sha256sum -c SHA256SUMS
    python3 -B verify_phase_stabilizers.py
    python3 -B verify_quadratic_cores.py

PROOF.md is complete. Both verifiers use only the standard library. RESULTS.txt gives finite exact output and UPSTREAM.md distinguishes prior radical results from the new classification and count.

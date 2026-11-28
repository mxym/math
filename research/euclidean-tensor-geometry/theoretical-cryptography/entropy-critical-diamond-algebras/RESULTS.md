# Exact finite checks

Run with Python 3 and the standard library:

    python3 check_module_entropy.py
    python3 check_subfield_and_algebra_charts.py
    sha256sum -c SHA256SUMS

The first program enumerates all subspaces of the doubled space at each indicated prime and compares the exact conditional entropy (as a product of intersection cardinalities) to the predicted common invariant-subspace lattice:

    prime / operator families / exact entropy tests / critical subspaces: 2 28 1876 86
    prime / operator families / exact entropy tests / critical subspaces: 3 93 19716 302

The second independently verifies scalar graph intersections over `GF(4)`, including the case in which different coarse classes cut the chart down to its prime field. It exhausts the entire doubled-space slope set for the algebra of dual numbers over `GF(2)`, and verifies the full commutant for upper triangular (2 by 2) matrices over the same field, where the surviving chart is noncommutative:

    subfield panels / scalar graph checks: 4 16
    dual-number chart / noncommutative commutant: (65536, 4) (512, 8)

The finite checks support the exact algebra and counting identities. They do not replace the arbitrary-field diamond proof or the general realizations.

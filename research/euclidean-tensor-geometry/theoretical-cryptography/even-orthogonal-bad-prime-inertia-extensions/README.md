# Even orthogonal inertia extension at the bad prime two

For a regular even-dimensional quadratic form over a finite local ring with square-zero maximal ideal, every congruence character in the isometry and similitude groups extends to its full inertia group in residue characteristic two. This compares their irreducible degrees, orbit by orbit, across mixed and split square-zero rings of the same residue field and ideal dimension. It includes the two ordinary finite quadratic-form signs, the residual Dickson-kernel groups and their congruence quotients.

The proof constructs a tester-stable and Sylow-stable singular flag separately in each coadjoint primary space. It deliberately leaves a terminal two-dimensional quadratic plane: its residual Sylow image has an exact commuting reflection lift. A block trace handles everything else. The same obstruction test proves exact neutral orientable surface fibres, including over imperfect residue fields.

This treats the even quadratic orthogonal families of the bad-prime question in Stasinski–Vera-Gajardo, not all type-D central covers or trialitarian twists, odd orthogonal groups, or higher congruence levels.

- [Proof](PROOF.md)
- [Sources and scope](UPSTREAM.md)
- [Exact replay results](RESULTS.md)

Run:
    python3 verify_orthogonal_orbits.py 0
    python3 verify_orthogonal_orbits.py 1
    python3 verify_nilpotent_primary.py
    sha256sum -c SHA256SUMS

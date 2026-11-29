# Symplectic inertia extension at the bad prime two

Every congruence character of a symplectic or symplectic-similitude group over a finite local ring with square-zero maximal ideal and residue characteristic two extends to its full inertia group. This gives identical irreducible-degree distributions, orbit by orbit, over mixed and split rings with the same residue field and ideal dimension. The projective quotients are included.

The proof uses a Sylow subgroup and a Lagrangian that is isotropic for both the ambient symplectic form and the polar of an arbitrary coadjoint quadratic tester. The induced matrix centralizer and fixed covector can be lifted simultaneously. Two elementary block characters then annihilate the commutator defect. The same mechanism gives exact neutral orientable surface-word fibres, even with imperfect or infinite residue field.

For length two this addresses the type-C residual characteristic-two case of the further-direction question in Stasinski–Vera-Gajardo, not its general arbitrary-group version. No assertion is made about higher nilpotence thickness or character-table equality.

- [Proof](PROOF.md)
- [Primary sources and scope](UPSTREAM.md)
- [Exact replays](RESULTS.md)

Run:
    python3 verify_sp4_orbits.py
    python3 verify_surface_and_similitudes.py
    sha256sum -c SHA256SUMS

# Sparse triple laws: exact reconstruction and TV stability

We prove a cardinality-uniform inverse for third-order difference laws on
torsion-free abelian groups, with an arbitrary probability comparator.
The oriented law gives linear total-variation control up to translation.
Erasing sign gives a sharp square-root bound up to translation and
inversion; the sharper joint bound includes the distance of each input
to inversion symmetry. Here “uniform” means after fixing the target's
atom count: a cyclic collision lifted to longer integer intervals shows
that the constants cannot stay bounded as that count grows.

On the real line the sign-erased law is precisely the ordinary labeled
three-point distance law. In higher rank the data are vector differences
modulo simultaneous negation, not distances modulo all rotations.
The TV theorem compares exact masses. The Wasserstein theorem also
permits continuous motion of sites: the oriented inverse is linear in
observation error; the sign-erased inverse for finite p is a sharp square
root with the reference diameter as scale, with a linear endpoint for
W-infinity. No spacing or minimum positive mass is assumed.

For sparse exact rational inputs the proof gives an unpromised,
deterministic polynomial-bit reconstruction and recognition algorithm,
including when the positions are encoded in binary and the reconstructed
weights are irrational. They always lie in a real quadratic field at
most. The nonrational case is exactly the possible Galois/reflection
ambiguity, not an ambiguity of the reconstructed geometric orbit.

`PROOF.md` states and proves the results. `UPSTREAM.md` separates the
classical exact directed and real-bispectrum mechanisms, and existing
sparse square-root calculations, from the stability and recognition
claims. Run the three self-contained Python 3 checkers from the directory;
their exact outputs appear in `RESULTS.txt`. They verify finite
instances and identities, not the infinite quantifiers of the proof.

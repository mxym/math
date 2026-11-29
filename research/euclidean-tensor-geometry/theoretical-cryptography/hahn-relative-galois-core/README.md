# Relative Galois cores of Hahn fields

For a monomial-preserving inclusion \(K((B))\subset K((A))\) in
characteristic \(p\), this note identifies the maximal Galois subfield
of the ambient Hahn field. The pro-\(p\) layers descend to a smaller
Hahn field built from the perfect coefficient core and the actual
infinitely \(p\)-divisible value directions. Two general character-space
lemmas promote this descent from degree \(p\) to all finite \(p\)-groups.

The full relative Galois group has a canonical tame section. For each
available finite tame quotient, the image of those actual divisible
directions determines exactly which actions on arbitrary finite
\(p\)-groups occur. Two inclusions with the same base Hahn field, the
same abstract exponent quotient, and the same degree-\(p\) character
space can therefore realize different finite mixed groups. No
classification of nonnormal elements in the full ambient algebraic
part is claimed.

Replay with Python 3.10 or later:

    sha256sum -c SHA256SUMS
    python3 verify_root_towers.py
    python3 verify_tame_actions.py

The first check computes exact finite coefficient fields, formal root
relations, trace maps, and conjugation in mixed towers. The second
enumerates small exponent charts, verifies the weight/annihilator
criterion, and checks finite nonabelian Frattini examples. These are
finite mathematical checks, not substitutes for the proof.

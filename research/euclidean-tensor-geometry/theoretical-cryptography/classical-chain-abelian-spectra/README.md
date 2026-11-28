# Abelian subgroup orders in symplectic and unitary groups over finite chain rings

Over any finite commutative chain ring of odd residue characteristic, we determine every possible order of an abelian subgroup in a free symplectic group and in a full unitary group for the unramified quadratic extension. The answers are divisor sets of explicit profiles of unramified scalar blocks. They include the sharp order when an embedded prime-to-p subgroup is specified as the entire prime-to-p part.

The proof gives a strict symplectic centralizer-dimension inequality, pairs complementary congruence layers, and computes the nonsplit unitary middle layer. Over even-length rings the symplectic maximum p-subgroup is the unique middle principal congruence subgroup. Over odd-length rings the proof gives the complete symplectic equality cases and their counts. The two groups also have explicit unrestricted maxima; the field unitary case respects Wong's odd-rank exponent rather than the split Schur exponent.

* [PROOF.md](PROOF.md): all statements and proofs.
* [UPSTREAM.md](UPSTREAM.md): exact sources, dependencies, and bounded prior search.
* [RESULTS.txt](RESULTS.txt): exact independent replays.

Replay with Python 3.10 or later, standard library only:

~~~sh
sha256sum -c SHA256SUMS
python3 -B verify_isometry_group_graphs.py
python3 -B verify_nonsplit_and_profiles.py
~~~

The graph replay uses actual matrix isometries in mixed and equal characteristic, checks small Sylow groups, and detects the distinct 13 odd-length rank-one symplectic extremizers with residue size three. The second replay independently enumerates profile exponents and checks explicit unitary middle-layer bases, Cayley products, and preservation of the induced alternating trace form. These are finite abstract classical groups, not special or projective versions of the unitary group, and no characteristic-two, ramified unitary, or general torsion-form theorem is asserted.

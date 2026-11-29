# No finite inner resonances in trace algebras

A cyclic coefficient functional and multiplicative leading coefficient on ordered group series exclude finite nonfixed adjoint and conjugation spans. Tensor contraction then gives exact full centralizers for separated sums and products; an equivariant norm on PBW symbols gives exact primitive-probe centralizers over every field. A weighted-PBW filtration proves that the full paired-multiplier annihilator has only radical coordinate-diagonal strata. This gives exact centralizers for arbitrary polynomials in independent primitive probes, including in positive characteristic when substitution degrees are divisible by the characteristic. In characteristic zero the ordinary Lie theorem of Poroshenko supplies explicit generators of the resulting associative centralizer, including mixed trace degrees.

- `PROOF.md`: statements and complete proofs, including exact input scope and limitations.
- `UPSTREAM.md`: primary source map and distinctions from earlier results.
- `verify_commutator_ranks.py`: exact finite-field commutator ranks.
- `verify_table_partitions.py`: a separate exact check of sparse table decompositions.
- `verify_primitive_pbw.py`: exact tensor norm checks and rational/finite-field primitive examples.
- `verify_multiplier_strata.py`: exact ranks of arbitrary mixed multiplier polynomials.
- `RESULTS.txt`: exact replay outputs.
- `SHA256SUMS`: hashes of these files other than itself.

Run `bash replay.sh` from this directory. Python 3 (standard library only) and sha256sum are sufficient. The finite checks illustrate and test the mathematics; they are not inputs to the proofs.

This is a study of abstract trace algebras. It does not classify all inhomogeneous centralizers, or all restricted Lie centralizers. The algorithms operate on explicit finite trace tables over exactly represented fields, not succinct circuit descriptions.

# Exact orders of abelian subgroups of finite chain-module automorphism groups

For a finite commutative chain ring of residue size q, the orders of abelian subgroups of the automorphism group of any mixed-length module are determined entirely by its cyclic length multiplicities and q. The answer is a union of divisor sets indexed by partitions of those multiplicities into unramified residue degrees and shorter lists of cyclic lengths. The same construction gives the sharp maximum when a prime-to-residue-characteristic abelian subgroup is fixed as the entire prime-to-characteristic part.

The maximum order is (q−1)q^(D−1), except for the two classical field cases of dimensions 2 and 3; D is the exact additive centralizer bound of the pinned companion. We also identify the largest pure p-power and prime-to-p orders. The answer concerns orders, not abstract group types or the enumeration of conjugacy classes.

* [PROOF.md](PROOF.md): statements, proofs, examples, and explicit scope.
* [UPSTREAM.md](UPSTREAM.md): fixed additive dependency and prior work.
* [RESULTS.txt](RESULTS.txt): exact outputs of both independent replay methods.

Replay with Python 3.10 or later, standard library only:

~~~sh
sha256sum -c SHA256SUMS
python3 -B verify_unit_commutation_graphs.py
python3 -B verify_profiles_and_lifts.py
~~~

Graph output columns are base arithmetic (Z for Z/q^E with q prime, F for F_q[t]/t^E), q, type, total endomorphisms, automorphisms, number of inclusion-maximal abelian subgroups, then the full set of attained orders. The second replay instead uses labelled set partitions and exact split enumeration; its Newton tests use finite quotient arithmetic directly.

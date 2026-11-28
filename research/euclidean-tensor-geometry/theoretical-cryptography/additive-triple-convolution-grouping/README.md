# Additive triple grouping of elementary fair increments

[Proof](PROOF.md) shows that an explicitly listed law's fair elementary increments can be determined first, and pairwise grouping is then an ordinary matching problem. But asking to group every three steps as \(a,b,a+b\) is NP-complete, and exact counts are parsimoniously #P-complete, even for distinct steps and fully tabulated one-dimensional laws of polynomially bounded integer support. There is no list of permitted block types; the same additive rule is used on every instance.

Both replays use only Python 3 and its standard library.

~~~sh
sha256sum -c SHA256SUMS
python3 check_distinct_triple_map.py
python3 check_sparse_fair_atoms.py
~~~

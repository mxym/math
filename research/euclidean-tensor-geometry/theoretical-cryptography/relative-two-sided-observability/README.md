# Relative two-sided separation in ordered group series

A common-field tensor lemma gives the exact polynomial relations for two commuting lists acting on the two sides of an ordered double coset. In RAAG series, finite root-block masks classify the relations even for infinite support. The sharp prime-mask bound, exact sparse monomial-input bit algorithm, and independence of noncommuting sandwiches over an arbitrary common coefficient field are consequences.

This is a pure algebraic result. The bit algorithm starts with explicit block words and finite support, not a formal conjugator, and it does not solve general series equality.

- [Proof](PROOF.md)
- [Primary sources and exact scope](UPSTREAM.md)
- [Replay details](RESULTS.md)

Verification (Python 3, standard library only):

```sh
sha256sum -c SHA256SUMS
python3 check_group_masks.py
python3 check_relative_tensors.py
```

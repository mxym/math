# Compressed equivalence for sparse group-polynomial observations

Given two labelled sparse polynomial lists over a right-angled Artin group, assume the group terms across each list commute pairwise. The full ordered-series intertwining **decision** is deterministic polynomial bit time for grammar-compressed terms over a fixed graph, or for explicit terms and an input graph. No common coordinate chart, term matching, primitive roots or length factorization is supplied. The proof first classifies the formal support fibre over any biordered group with abelian support lists, then uses a greedily selected aggregate and signed cyclic lengths in the RAAG.

[PROOF.md](PROOF.md) is the theorem with hypotheses, construction and limits; [UPSTREAM.md](UPSTREAM.md) gives primary sources and priority distinctions. Only exact commutative support families are in the algorithmic scope. This is an abstract equivalence decision, not a procedure to construct a group conjugator, and does not apply to arbitrary infinite encoded series or noncommuting supports.

Replay the exact finite checks (Python 3, standard library only):

```sh
python3 check_trace_coordinates.py
python3 check_formal_blocks.py
sha256sum -c SHA256SUMS
```

Expected stdout is in [RESULTS.txt](RESULTS.txt). The checks cover explicit finite synthetic traces and an independent literal swap oracle, formal coefficient blocks in an ordered semidirect product, and symbolic bit lengths. They are not an implementation of the published general compressed trace subroutines.

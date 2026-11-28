# Exact replay

```sh
python3 -B verify_ambiguity_levels.py
python3 -B verify_slp_inverse.py
```

Expected outputs:
```
random polynomial / exponential fixtures / resolved accepted paths / max random degree / max finite slice / exact chain degrees: 56 164 611 1 8 4
small compressed suffix lists / exact candidates / giant expansions kept compressed / max SLP nodes: 6138 3106 65 2511
```

The first compares raw counts and level signatures against explicit small accepting traces, and witnesses exponential cases by equal-count loop-swaps. The second checks lexicographic path lists against expanded paths at small sizes and unexpanded exact path counts in periodic cases with lengths exponential in the input bit size. Neither script is used as the proof of the classical ambiguity criteria.

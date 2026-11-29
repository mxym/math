# Exact replay

All computations use synthetic finite matrix spaces. The first replay tests 13 whole-space counts and 9 strict-boundary scalar cases. The second tests 15 distinct center classes together with their saturated residue centralizers; each ordered triple gives the counts for residual ranks 0, 1, 2 in the layer immediately after the imposed depth.

## `verify_counts.py`

```text
Z2 split involution L=3: 176
Z2 split involution L=4: 608
Z2 split gap 2: 3584
Z3 split gap 1: 1782
Z2 ramified maximal: 192
Z2 unramified nonmaximal: 80
F2[[t]] split gap 1: 176
F2[[t]] ramified maximal: 48
F2[[t]] unramified nonmaximal: 80
Z2 good reduction, no 2D representation: 0
Z2 cubic, D=1: 561
Z2 cubic, E=4 below ordinary cutoff: 15873
Z2 fourth powers at improved cutoff: 3584
quadratic boundary strictness: 9 scalar cases
```

## `verify_centralizer_residuals.py`

```text
cubic: classes 7, shallow 7, bins 1/9/6 16/144/96 16/144/96 768/1536/768 768/1536/768 384/768/384 192/192/384
unramified nonmaximal quadratic: classes 2, shallow 2, bins 128/0/384 192/192/384
ramified quadratic at improved cutoff: classes 1, shallow 1, bins 768/768/1536
fourth powers at improved cutoff: classes 5, shallow 5, bins 256/2304/1536 256/2304/1536 6144/12288/6144 3072/3072/6144 3072/3072/6144
```

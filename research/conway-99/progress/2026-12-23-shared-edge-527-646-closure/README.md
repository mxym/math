# Two further shared-edge representative labels: 527 and 646

Zhang, Yongxian.

Scope: the existing rank-38 final-seven palette, particular same-host triangle absolute-angle-two pair with an actual shared dark edge. The numbering and its reduction to (2K2,2K2), |K|≤12, are unchanged. This is one complete equivalence domain, not two independent shapes and not all rank 38.

Run separately (NumPy; set OPENBLAS_NUM_THREADS=1):
1. `python hull.py 527 527.json` enumerates all and only 26 marked 26-site boards at this label, verifying the 23 immediate receipts with integer arithmetic (10 grouped Farkas, 7 empty compatible-half pairs, 2 grouped interval, 4 ordinary intervals); remaining board ids 0,1,24.
2. `python wings.py 527/0`, `python wings.py 527/1`, `python wings.py 527/24` (can also run all together), covering respectively 6,035, 11,586, 11,374 complete initial matching tickets. Rebuilt third-wing count triples (surviving 38-seeds, examined 44-label extensions, passing to last six) are (15,2903,9), (1,517,2), and (0,0,0). Every output is CLOSED. No surviving 50-site matrix in the stipulated rank. Pair class counts and exact triple-pattern Hall are necessary incidence conditions; see the [independent three-site Hall lemma](https://github.com/mxym/math/commit/1bcf4e26d5a6c05d4bacda74f5bb0b98ebe781a6). The selection uses an exact 256-subset Hall test for a fixed triple multiplicity; the implemented range 0,1,2 is a harmless superset. As elsewhere every numerical PSD rejection is supported by an explicit integral negative witness; lower bounds on GF7 rank are literal Gaussian elimination; partial candidates never count as solutions.
3. `python transfer.py` checks the old 24,797 labeled board census and complete physical isomorphism for labels 527 and 646. This transfers all 26 closures; no speculative symmetry or interpolation.

Other scopes and counts unchanged.

Independent replay regenerated all 26 boards, confirmed all three wing runs and the literal transfer of the complete labeled domains. Cumulative count for this scoped catalogue after this closure: 687 of 1,108 labels excluded, 421 labels in 321 equivalence domains remain.
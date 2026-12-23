# Rows 92 and 449: complete 26-site/wing-hull exclusion

Zhang, Yongxian.

In the existing same-host-triangle/shared-real-dark-edge final-palette catalog, row 92 has exactly 24 literal (2K2,2K2) boards with |K|≤12. None passes. Counts: 7 one-row intervals, 1 literal negative integral quadratic form at the 26-site projected Gram, 6 empty half-wing choices, 4 empty compatible half pairs, 2 empty full 24-wing pairings and 4 strictly separating integer grouped prices. No mod-7 rank hypothesis is used in any of these 24 board tests, though the enclosing catalog has its own hypotheses.
 
`OPENBLAS_NUM_THREADS=1 python hull.py 92 92.json` regenerates every board and verifies all terminal receipts (NumPy, SciPy.sparse for exact matrix bookkeeping, no numerical optimizer or full 50-wing calculation). `python transfer.py` independently binds all admissible 92 and 449 boards to equal sets of domains under the certified site permutations, so this is two original labels and **one** whole physical domain eliminated. These overlap no prior whole 91/450, 518/676 or 527/646 labels.

Independent replay: all 24 boards and terminal receipt counts were reproduced with the full 24-wing kernel, and full physical orbit sets of 92 and 449 match. This takes the 681-excluded checkpoint to 683 of 1,108 original labels, with 425 labels and 323 equivalence domains remaining; no other pending label is counted.

# Rank 38: the \(2\,1^2\) four-cover is also closed in clean/double-hat exchange sixteen

Zhang, Yongxian

Under the hypotheses and with the labels of the [published \(1^4\) certificate](2026-12-21-226-clean-double-r16-first-cover/README.md) (same nonadjacent positive pair, clean and double-negative 226, exchange sixteen, graph Seidel rank at most 38 modulo 7), the second possible permutation cycle type \(2\,1^2\) is impossible as well. No additional absent-shell or negative-triangle hypothesis is used. The exact same generator and search code already distributed for the first type implements this second type: use `python3 verify.py 1 1 1258`, with cycle selectors zero-based and projection core indices one-based and inclusive. No geometry, feature, relaxation, or new prune was added for this run. The authoritative certificate is the algorithm and full interval, not the timestamps or any floating computation.

There are 66 canonical 28-anchor representatives for this permutation type and 5,116 canonical 36-anchor extensions. The physical A-wing degree decks leave 1,389; exact 36-point positive semidefiniteness leaves 1,373; the initial projection matching test leaves 1,258. All 1,258 then fail the exact compressed Gram plus ten-point dark-negative projection test. The full replay terminates:
```text
STEP (2, 1, 1) 1180 1180 0
STEP (2, 1, 1) 1200 1200 0
STEP (2, 1, 1) 1220 1220 0
STEP (2, 1, 1) 1240 1240 0
END (2, 1, 1) (66, 5116, 1389, 1373, 1258) (1, 1258, 1258, 0)
```

As with the original type, each partial check uses only fixed physical scalar products. The exact failure means no valid graph can contain an input of this cycle type. This does not assert that the other three cycle types are closed.

The independent unified-verifier replay of cores 1,251–1,258 reproduced the generation totals and checked all eight of these cores with zero residuals. This is a suffix replay, not a claim of a second independent run of the full interval.

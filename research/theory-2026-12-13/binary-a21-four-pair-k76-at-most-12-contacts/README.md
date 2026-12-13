# Four distance-20 pairs at energy 76: at most twelve contacts

**Theorem.** Let a length-21 binary code of 44 even words have minimum distance at least ten and exactly four pairs at distance twenty. Form the sign matrix $U$ with a constant positive column adjoined, write $U^\top U=44I+2P$, and assume column energy $K=\sum_{i<j}P_{ij}^2=76$. After deleting the eight paired endpoints, the remaining 36 words have at most **12 unordered pairs at distance twelve** ($q\le24$ ordered).

This neither excludes energy 76 nor rules out a 44-word code. The statement in particular does not give a new overall upper bound for $A_2(21,10)$.

## Proof map

1. Use the preceding at-most-19 result (2bf1fae; SHA-256 of its archive b6e3629b20e116c962215357b28613dca63ba12863d9956a1c484a4c824ec131) and its preliminary facts.
2. **LOCAL.md** gives two new finite exclusions for any energy with exactly four distance-20 pairs and at most 19 remaining contacts. At a degree-two root, forbid exactly five marks with child degrees 2 and 3, and exactly six marks with child degrees both at least two. This strengthens the prior low tests from 15 to 19 for these patterns only. Mode 5 does not assert an exclusion for two cubic children. Neither mode handles a leaf child.
3. **ARITHMETIC.md** spells out the older inputs by contact range, combining the two local exclusions with mark and norm inequalities. A 54-row screen (TABLE.txt) and four integer cuts (CUTS.txt) dispose of the remaining seven contact counts 19 through 13. The prior arithmetic conclusion at energy 84 is not assumed here.

## Terminal evidence

The first two lines of each receipt bind the C++ file and input SHA-256. Next come the summary and nonempty size lines (clean size, tests, successes), then EXIT0 only upon successful return of that batch. Original batches.sh is included for provenance. The zero-based, half-open intervals partition the two input lists. LEDGER.txt verifies coverage and gives SHA-256 for each input slice and its complete receipt.

|Mode|Raw charts|Reduced charts|Batches|Clean-recursion nodes|Single-contact clique calls|Pair-filter entries|Completions|
|---|---:|---:|---:|---:|---:|---:|---:|
|5|23,498|10,240|20|10,534,821,517|572,441,332|1|0|
|6|2,940|1,175|10|2,830,580,881|163,988,536|0|0|

The one survivor, one-based chart 4,491 of mode 5, has 15 clean and one single-contact exterior word. It allows 4,821 distance-20 pairs on the anchors but zero after the clean words. An independent literal word check and a relaxed positive control for mode 6 are included. No completed 36-word example or 44-word example is asserted.

## Replay

Use Python 3.10+, GNU C++20, sha256sum and cmp with assertions enabled in a fresh directory. To rerun everything use **sh replay.sh** without arguments. Separate stages:

* **sh replay.sh short** verifies the arithmetic screen, the four integer certificates, literal controls and receipt ledger. This does not independently regenerate or search the charts.
* **sh replay.sh charts** regenerates both lists from scratch, compares bytes and checks CHARTS.
* **sh replay.sh range 5 4096 6 1125** reruns two example batches, including the one reaching the pair test. Use pairs of arguments (mode, first index), with first index a multiple of 512 in mode 5 or 125 in mode 6.
* **sh replay.sh full** reruns all 30 batch searches from the included representative lists.

Every stage verifies SHA256SUMS before beginning. Progress printed to standard error is not a terminal receipt. The archived terminal data and finite proof do not depend on local paths or on overriding an energy parameter in a previous program.

# B27 / f101: necessary integral six-plus-six shell closes a further mixed A4 chart

Research: Zhang, Yongxian.

This is one additional normalized mixed-loss direction in the rank-38, connected 24+12, A4 chart context, not an exclusion of the entire remaining family. Its orbit weight is 8. From the preceding 142/612 cumulative total with 5518 labelled directions open, this raises the excluded fraction to 143/612 and leaves 469 orbits / 5510 labelled directions. See [the predecessor](../2026-12-20-rank38-a4-mixed-141-142/README.md) for the Schur basis and the first-shore / opposite-shore tests.

weak4_27.in and the displayed lift in weighted-z.json reproduce the 8052 possible 6-contact words. The zero-sum lift gives an integral negative-four eigenfield; on the sixty far sites its entries are in {−1,0,1}, with six entries of each nonzero sign. The individual degree gate initially leaves 572 positive words. The two-word sum of triangular numbers gives 37471 conflicting edge-state witnesses, verified from scratch by Python integer arithmetic; among 98339 initially admissible word pairs, the surviving edge-state masks are (none, nonedge only, edge only, both) = (30409,50274,66,17590). Only the both-states-blocked bans need be imposed here. We do not assume a pair that has not been excluded is realizable.

For any three distinct near stations a,b,c, sort the rows of the two signs and of the zero field by the 8 three-bit patterns of their contacts. Each sign has total six. The differences of sign marginals at a,b,c are the three fixed signed station sums. Each individual station belongs to ten real far rows; the three pair marginals are the three corresponding Q entries. Enumerate both sign histograms, respecting the counts of still-admissible words in each sign/pattern, and try the remaining all-three coincidence from its known minimum to the minimum of the three pair marginals. These data force all eight neutral counts; require them to lie between zero and the current neutral candidate counts. For each pattern and sign that never occurs, every corresponding current word can be deleted. This is a relaxation because it forgets the identities of words outside the three-bit projection. Every real completion survives each deletion inductively. Here one sweep deletes 518 candidate labels, the next deletes none.

The final sweep identifies 357 triples of stations admitting just one positive histogram and 1774 admitting at most eight. From the exported coordinatewise bounds extract fixed counts on unions of cells (using the complementary sum bound as well); retain 27 distinct, nontrivial subsets with exact positive counts. Of the eligible positive words 484 remain, and one of the 25 labels in the narrowest required group must occur. The source DFS pivots on a required group, enumerates the minimum remaining label in that group, and decrements all its memberships; no true six-set is omitted. The unconstrained values of the labels are not guessed from rank alone.

This yields 53942269 source sets, 16759855 pass basic opposite-load tests, and 469350 physical first-shore graphs enter the opposite-shore search. None reaches a complete signed assignment on the 6+6=12 far sites, so none gives a physical survivor. All branches including lower-than-four current rank are kept. The test covers this field/orbit only. As a check, independently enumerating every allowed first-shore edge subset on the first 10000 source sets yields exactly the same 5964 admissible loads, 196 first-shore graphs, and 0 completed opposite shores. The 10000-set check is **not** a second full run.

## Reproduction

C++17, Python 3 with NumPy for initial table generation, and standard gzip. No SAT/LP solver is needed.

    export OPENBLAS_NUM_THREADS=1
    python3 mixedGram.py 27 101 mixed27-101.in
    python3 fields.py 27 101
    g++ -O3 -std=c++17 pair_floor.cpp -o pair_floor
    ./pair_floor msf27-101.in 6 1 cert > pairs.tsv
    gzip -cd cuts101.tsv.gz | cmp - pairs.tsv
    python3 verify_cuts.py msf27-101.in cuts101.tsv.gz
    g++ -O3 -std=c++17 triplesign.cpp -o triplesign
    ./triplesign msf27-101.in 6 10 profiles.tsv
    g++ -O3 -std=c++17 -DSIDE=6 exactsrc.cpp -o exact6
    ./exact6 mixed27-101.in msf27-101.in pairs.tsv 1 profiles.tsv 0

The last zero selects all exact count constraints; no terminal cutoff argument is given (the default is the maximum signed 64-bit integer). triplesign halts on a no-change round, which occurred in round 1, before its round cap of 10. exact27101.log, triple27-101.log and verified.log contain the numerical checks.

For the independent positive-edge control only:

    python3 control.py
    g++ -O3 -std=c++17 -DSIDE=6 control.cpp -o control
    ./control mixed27-101.in msf27-101.in pairs.tsv 1 profiles.tsv 0 10000 > first.tsv
    g++ -O3 -std=c++17 -DSIDE=6 brute_first.cpp -o brute
    ./brute mixed27-101.in msf27-101.in first.tsv 1

The control should read exactly 10000 rows and recover the counters in control.log.

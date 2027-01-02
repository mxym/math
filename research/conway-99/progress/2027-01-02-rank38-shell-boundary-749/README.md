# Two congruences force at least 749 genuine 018 axes on L+226

**Zhang, Yongxian.** At station rank 38 on L+226 (no ordinary 016 or genuine 024, 026, 121, 228, 230), let F and N count unoriented Fano and genuine 018 axes. We retain the [L+226 restriction F≤1](../2027-01-02-native042-two-integral-shells/) explicitly. We prove that F=1 implies N≥750 and F=0 implies N≥749, so N≥749 independent of the Fano count. At F=0,N=749 one integer count vector remains; it is not a realization. This note records all predicates in the audit, including the first unsuccessful test run. It does not claim that the old application verifier exited successfully.

**Assumptions and earlier range.** The [two-integral-shell check](../2027-01-02-native042-two-integral-shells/) excludes smaller F=0/1 cases down to (F,N)=(0,749),(1,748). Use its seven-coordinate bins and exact two-sided integer bounds on Z (all Hoffman sets) and L20 (unoriented true 020s). L+226 also lacks genuine 228. There are no raw counts on 016,024,026,121,228,230: a neutral double at 016 or 024 shifts below the signed charge-one minimum 21; at cost 026 the oriented shift has cost at most 21 and if attained is a true 121. A positive double of a charged 228/230 would shift to charge one at cost ≤17. A negative double shifts to charge three at cost ≤33, with a positive pivot at the equality cost, inconsistent with mass −33. A triple or higher in the latter equality case has strictly smaller cost. At charge-one 21 a double shifts to neutral cost at most 12 or to charge-two cost at most 20; a positive triple would give a nonpositive cost and the shift cannot be zero at cost 21. Thus 121 is unit. The [original Fano count vanishes at rank 38](../2026-12-20-rank38-original-fano/). Throughout these endpoints, T=H=0 by the [positive 123 window](../2027-01-02-native042-native123-slopes/) and the [native-Hoffman price](../2027-01-02-original137-all-mate-general/). Consequently E=P=0: the one-edge genuine native 339 count T+E−P is nonnegative.

**Full tests, stated in their actual order.** Apply the expressions for G333 and G339 in the [29-shell reconstruction](../2027-01-02-rank38-shell-congruences/) to *each* admissible nine-tuple x=(F,N,U,Delta,I,Q,K,Z,L20). A negative integral raw count is not a valid count. The exact 29-term original price in last.json imposes a·x≤b. The cumulative counts are:
~~~
 F,N       nine-tuples | integral G333 | also integral G339 | also G333≥0 | also a·x≤b
 0,749              1               1                    1             1           1
 1,748             43               0                    0             0           0
 1,749            480              23                    6             1           0
~~~
At (1,749) the six integral G333 values are −18, −23, 17, −28, −23, −23 (as a multiset). The single remaining nonnegative case is x=(1,749,304,96,32,0,418,2,5331); it violates the exact 29-term price by 146/68565. At (0,749) the unique x=(0,749,302,90,30,0,430,2,5320) lies on this price hyperplane. There G333=G335=0, G123=99 (just the literal station columns), G226=7644, G337=81844. No native identification of the two graph-wide Hoffman sets is made. The full unoriented 022 count is zero: insert these counts, signed G020=10640, and L26=D=0 in the [global 022 inventory](../2026-12-29-226-short-quartets/) to obtain 8·749−28294−7·10640/4+81844/2=0.

**Why the previous prospective verifier failed.** The version SHA256 b1595b6c5d6976761970868bf764458f725543cd992f48920d9b4c867a8f07a8 correctly checked the 29-term identity and exact candidate generation, but its assertion for F=1,N=749 compared two inequivalent stages: the expected count 3 already enforced G333≥0, while the executed test only required integrality. That test returned 23 and failed. This package uses a separate per-row accounting, not the unsuccessful draft. The old draft is not an input. For all-shell integrality the universal verifier has a separate, successful, from-source replay.

**Replay.** From this directory in the full checkout, run the standard-library checker with assertions enabled:

~~~sh
python3 -IBu allrows.py /path/to/rank38-four-families.zip \
  ../2027-01-02-native042-two-integral-shells \
  ../2027-01-02-rank38-shell-congruences last.json > audit.txt
grep -E '^(BEGIN|CUMULATIVE_TESTS)' audit.txt
~~~

The coefficient table, upstream verifier and 29-term price are fingerprinted. Compare the five cumulative counts of each section with the five columns above (the first is the unfiltered total). The output includes all 524 labelled rows with rational values and four separate predicate bits. For each row the program also compares the two integrality predicates with integrality on all 29 outputs, and the final acceptance predicate with the simultaneous full-table test. It checks the identity for the last inequality against every original coordinate. The unsigned nonzero neutral count convention applies to the table here; the signed 020 count is twice L20 when using the displayed 022 formula.

With the cited inputs and LF line endings, the complete audit.txt SHA-256 is a595b06eeb7895a1d8b69543c375fd180ac6dc940f3070aa8c7a3e1bdccbdf24.

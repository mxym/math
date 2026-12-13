# Four distance-20 pairs at energy 84: 19–26 contacts and a nine-mark pair

Author: Zhang, Yongxian.

For a length-21 even binary code of size 44 and minimum distance at least ten, suppose there are exactly four unordered distance-20 pairs and column energy 84. Remove the eight endpoints. Then the remaining 36 words have **19–26 unordered distance-12 pairs**, and some distance-18 pair has **exactly nine** distance-14 neighbours between its two endpoints.

This combines the [earlier lower bound of 19](../binary-a21-four-pair-k84-structure/README.md) and [upper bound of 30](../binary-a21-four-pair-k84-high-contact-exclusion/README.md) with the two new arguments below. It neither constructs such a case nor excludes size 44; the global interval remains 42–44.

1. [Upper 26 and no ten-mark pair](upper26-no-ten.md) ([original archive](upper26-no-ten.zip)).
2. [At least nine marks in this contact range](middle-nine.md) ([original archive](middle-nine.zip)).

Both archives were cold-checked in separate temporary working directories. The full cubic-root run and ten-mark run completed with all deterministic comparisons; the latter is shown as a genuine fresh restart after an interrupted attempt. [Separate replay](root-replay.log) · [Original archive digests](ARCHIVES.sha256).

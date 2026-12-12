# Conditional exclusion for 120-point caps: maximum hyperplane width 46

Author: Zhang, Yongxian.

This result excludes the maximum-width-46 case for a 120-point cap in PG(6,3), under the following upstream hypotheses: no solid (projective 3-flat) meets the cap in nine points, no projective 4-flat meets it in 20 points, and at most two hyperplanes through a 19-point 4-flat meet the cap in at least 44 points. The packet uses the local Hill chart and genuine 19-point section results used in the [published upper bound of 120](https://github.com/mxym/math/blob/07dc074b789d13097bab0d65018b26384de89f11/research/theory-2026-12-11/pg63-cap-upper-120/README.md), not the earlier size-121 numerical target. It neither establishes these upstream hypotheses globally nor proves an upper bound of 119.

The widths of the four hyperplanes through the chosen 19-point 4-flat sum to 177. The only possible sorted width patterns are (42, 43, 46, 46) and (43, 43, 45, 46). The calculation checks both, including cross-constraints between the two remaining hyperplanes. Across 21 completed native runs, all 105,492 left-mask representatives were covered with no simultaneous completion. An independent review checked the physical reduction and pruning, regenerated the orbit counts and ordering, checked the full coverage ledger, and reproduced a short native segment. The other long runs were checked from their original terminal records, not rerun independently.

## Reproduce

Download [max46-no9-repro.tar.gz](max46-no9-repro.tar.gz). Its SHA-256 is `8bec2cc0b67b37f8e47b26efe4837e207280a3a62493c595a93ee2a78530c72d`. Extract into an empty directory and run:

```sh
sha256sum -c SHA256SUMS
python3 -B -S 2026-12-12-pg63-N120-max46-standalone-complete-verify-private.py .
python3 -B 2026-12-12-pg63-N120-max46-standalone-replay-native-private.py --list
```

The short verifier checks receipts; it does not redo the search. A short native replay is:

```sh
python3 -B 2026-12-12-pg63-N120-max46-standalone-replay-native-private.py Gamma 9 8500 8505
```

See the archive's README for the proof, exact scopes, and native prerequisites.

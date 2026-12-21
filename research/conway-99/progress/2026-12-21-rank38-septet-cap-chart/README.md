# Graph-wide Conway counts after the rank-38 octet exclusion

Zhang, Yongxian

Using the [unconditional 8,060 cap on rank-38 cost-21 fields](../2026-12-21-rank38-last-octet/README.md), the joint chart now gives **68,089 actual 337 fields** when 016, 018, and 026 are all absent, from the exact lower bound 1261448135429/18526464. This forces at least 17 fields on one positive pair and at least 26,509 coeligible unordered pairs across fibers. They need not use a common extension.

The principal rank-38 lower bound remains **46,785** when only 018 and 026 are absent, and the unrestricted 018+026+337 sum remains **4,180**. None of these inequalities is a full exclusion of rank 38. See the [previous chart](../2026-12-21-rank38-six-mono-chart/README.md) for the native normalizations.

Extract `replay.tar.gz` and run `python3 word_hull.py && python3 verify.py`. This reproduces 50 necessary local states and eight exact rational certificates. Archive SHA-256: `ceb4bdd6fce41b2172e34951b9e50e83383adc63400d1c396fc6d7dd9e4d4750`.

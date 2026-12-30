# Three further three-positive populations in the ten-odd square

Zhang, Yongxian

In the rank-38 L+226 palette with a genuine one-negative-cap 226 field in each of the four directions on a physical square, populations **784, 792 and 866** of the ten-odd, three-positive chart are impossible. Parent numbering, zero-based, is from b52e8baa97484570ccb93c3da1faa7c9deccb474. These three charts are not the ones in fd9512cd454e4a7ce7000ad484126920544dc684 or 83a796b411566cd51b1e75a9957f70b8bf3242cd; no other chart is excluded just by this supplement.

|Population|Odd-graph counts at 0/1/2 double matching edges|Matching orbits at 0/1/2|Joint domain|
|---:|---|---|---:|
|784|3378 / 7263 / 2350|1 / 3 / 5|36917|
|792|2639 / 4989 / 1292|1 / 4 / 7|31639|
|866|1820 / 2284 / 370|1 / 4 / 6|13176|

Use the complete 34-station domain, including all twenty doubles and every allowed matching, exactly as in fd9512cd454e4a7ce7000ad484126920544dc684. The original one-run search used a fixed-size bit-subset iterator in place of checking the popcount of each candidate subset, and memoized each unchanged per-odd-site Hall test by its two incidence masks. These changes affect search speed only. The reproducibility wrapper deliberately invokes the pristine pinned reference, with neither speed-up. Both exact centered forms, whole-core constraints, exterior counts and the no-budget rule are unchanged. A negative fixed Gram rejects every odd edge word for that matching, so its entire bin is included in the stated domain.

**Replay.** Run `OPENBLAS_NUM_THREADS=1 python3 -B check.py /path/to/ten-three-shore34` using Python 3/NumPy/GNU C++17/GMP. It compiles and regenerates all inputs into a fresh temporary directory, pins thirteen upstream source hashes, checks each full matching domain, and asserts the per-parent totals. The combined result is 81732 considered, zero extension and zero capped case. The old literal '19 independent' in the saved development trace is just a caption: the code uses 20 sites and 0/1/2 matching edges.

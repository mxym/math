# The ordinary two-large-shore Δ20 branch for 120 points in PG(6,3)

Author: Zhang, Yongxian.

This package excludes all **35 exact numerical cases** of the ordinary common Δ20 chart for a hypothetical 120-point cap with greatest hyperplane width 49–53. The two large exterior banks must share the prescribed Hill parent chart, and the other two shores must both have size at most 22. It does not prove the upstream no-nine-point-solid hypothesis, the independent three-large-bank exclusion with loss 30, or a global upper bound of 119. It does not cover exceptional or different-width cases.

In the intended application, select a genuine Δ20 cut in a greatest hyperplane via the cited 49-cap result. The fixed common-parent input applies to genuine width at least 43: every 23-point portion of the exterior bank belongs to one parent, and adjacent 23-subsets overlap in 22 points, more than the maximum overlap of 20 for distinct candidate parents. Use the detailed accompanying proof for the simultaneous physical chart and external dependencies. The finite calculation then tests the exact domain (3\le r\le7, r\le s\le16-r), at the actual target (28+r+s) and score 8.

The fixed archive covers each cell exactly once and preserves original solver bytes. Path prefixes in native receipt argument fields have been replaced with their basenames. The logical arguments, source hashes, counts and true terminal records are unchanged; the archive includes a hash crosswalk. Independent review checked the 35-cell coverage, source and argument binding, physical pruning and the actual 192-candidate joint check. The short entry replays the scalar checks, not all native search leaves independently.

## Reproduce

Download and extract [high-grid35-repro.tar.gz](high-grid35-repro.tar.gz). Archive SHA-256: `52b217572431ece1d60deef19f24602565199dfe01d6fe922e42754ba5b8f4f9`.

```sh
sha256sum -c SHA256SUMS
python3 -B -S -u verify.py
```

The final line reports all 35 cases and zero legal joint completions. The archive's README records the exact branch conditions and upstream prerequisites.

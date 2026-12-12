# A rank-ten 76-point Sidon candidate needs 230 maximum hyperplanes

Let a 76-point Sidon set in binary twelve-space have nonzero point sum, affine hyperplane width at most 45, and polar rank ten for the weight-parity quadratic form on the annihilator of its point sum. Then it has **at least 230 affine hyperplanes with 45 points**. Each shares a 29-point affine ten-flat with at least 51 other maximum hyperplanes, giving **at least 5,865 distinct 29-point ten-flats**.

This is a necessary condition in that rank-and-width branch, not an improvement to the unrestricted interval 66–76.

Read the [endpoint proof](PROOF.md) alongside the [moment and incidence argument](count.md) and [rank preliminaries](rank-preliminaries.md). The derivations and the final incidence count were independently reviewed. The checks are exact arithmetic, not a classifier for all possible sets.

[Download the proof and replay archive](sidon12-rank-ten-230.zip), SHA-256 `1f87278a9e174e888c340e816fd1750e48bf7bb577b18aa5a3f750b23e1873b6`. Extract into an empty directory and run:

```sh
sha256sum -c SHA256SUMS
python3 -BS check.py | diff -u VERIFICATION.txt -
```

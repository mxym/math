# At most three genuine native 123 fields on both no-125 fourth supports

**Zhang, Yongxian.** In rank 38, suppose there is no genuine 018, 026 or 125. Then **N ≤ 3**, where N is the number of genuine native 123 fields (the 99 station fields are not included). This closes the entire N=4 layer on both the eight-type +230 and the nine-type +228,+230 support. It does not exclude N=0,1,2,3, a support with 125, or rank 38.

Suppose N=4. The [last-cell theorem](https://github.com/mxym/math/commit/ccb0645fbf6754c989388b66bca7abc6db11939d) leaves D=388 genuine unoriented 016 lines, L=3 ordinary unoriented Fanos, and each of the four Y pays **all three** Fanos. At D≥387 the [locked-edge argument](https://github.com/mxym/math/commit/d8af5c47af2f08891b078eee1e92353bba8c3058) gives zero positive-shore edges for each native Y, hence E=0 in the native-inventory tariff. The [unique-Hoffman exclusion](https://github.com/mxym/math/commit/ceae8f6324428911b5020e01a2813294abbaddca) gives H=0 in this scope.

Write U=G123−99−14L for **all genuine** 123 fields, native and nonnative. Each Y supplies three distinct paid targets and, by the [three-extra theorem](https://github.com/mxym/math/commit/98e586b64e8611308b263b22b1aa87aee20df0c9), at least three additional nonnative true 123s. Its two cited injections make these counts disjoint between sources and across different native Y. Including the four native Y themselves gives U ≥ 4 + 4·(3+3) = 28.

But the certified [six-layer global price](https://github.com/mxym/math/commit/8160929862ea9620b24093c2a871d794f6d3e4a3) for N=4 and E=0 is
```
82 U ≤ 1694 D + 700 L − 657641 = 1731 .
```
Therefore U ≤ 21. This is the desired contradiction. With the previously closed N≥5 layers, N≤3 follows.

The standard-library companion runs the published six-layer checker against all original 221 coordinates, confirms its 33 nonnegative and 58 signed multipliers, then verifies the terminal arithmetic. Usage: `python verify.py SIX_LAYER_VERIFY.py source.zip base.py replay.tar.gz joint.b64 H0_directory NINE_PARENT_VERIFY.py`. The six-layer script and its certificates.b64.json must be in the same directory, as in the published package.
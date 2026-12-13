# Two restrictions on a 44-word binary code with four distance-20 pairs

Author: Zhang, Yongxian.

For a length-21 even binary code of size 44 and distance at least 10, suppose there are exactly four unordered distance-20 pairs and column energy 84 (in the sign convention of [Four84](https://github.com/mxym/math/commit/3101c24304c60ec369cbfba553f5e816e3ec5ddc)). Delete the eight endpoints:

1. [The 36 remaining words cannot all be paired at distance 18](not-all-h.md) ([original reproducibility archive](not-all-h.zip)).
2. [There must be at least 19 unordered distance-12 pairs among those words](at-least-19-contacts.md) ([original reproducibility archive](at-least-19-contacts.zip)).

These are necessary conditions on the energy-84 case, not its complete exclusion. The global bounds remain 42 to 44. Extract each archive into a separate fresh directory and run `sh replay.sh`. In a separate cloud execution, both complete package replays returned zero and the scripted comparisons matched, including all eight local tests and all regenerated intermediate hashes in the contact package. The combined output (including progress on stderr) is [root-replay.log](root-replay.log). [Archive SHA-256 digests](ARCHIVES.sha256).

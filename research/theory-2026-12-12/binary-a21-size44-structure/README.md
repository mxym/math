# Two necessary conditions on a 44-word binary code

For a code of 44 **even-weight** binary words of length 21 and minimum distance at least 10:

- There are at most five unordered pairs at distance 20.
- With sign matrix $V$, put $W=[\mathbf{1},V]$ and $W^\top W=44I+2P$. The column energy $K=\sum_{a<b}P_{ab}^2$ is at least 60.

These conditions do not assume linearity or symmetry. Any length-21 binary code of minimum distance at least 10 can be put in the even-weight form by deleting one coordinate and adjoining the parity bit, preserving size and this distance threshold. The energy statement is about that even-weight form. This does not assert the existence or nonexistence of a size-44 code. The global interval remains **42–44**.

## Replay

Download [the integrated proof archive](binary-a21-size44-structure.zip), SHA-256 `f543149aede74e859c1b540d1a5af7293d6241f49a1fa06e5354b5a90d0a4040`. Extract into an empty writable directory, then read the five proofs in numerical order. With Python 3.10+, NumPy and GNU C++20, run:

```sh
sha256sum -c SHA256SUMS
sh replay.sh
```

The script checks the supplied integer certificates without an optimizer and replays the finite graph calculations. Assertions must remain enabled. See the [independent full replay transcript](REPLAY.txt). The later specialized cases with exactly five pairs are not needed for this package.

[Coverage addendum and corrected replay script](COVERAGE-ADDENDUM.md): an extra loop case is excluded by the existing full-root condition; the results are unchanged.

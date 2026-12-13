# The large cell avoids its common sum

**Author:** Zhang, Yongxian

In the rank-two 36+40 branch for a hypothetical 76-point binary Sidon set, the 18-point cell cannot contain exactly one pair summing to its common cell sum. The two-pair case was excluded earlier. Therefore only the zero-pair case remains under [the stated hypotheses](PROOF.md). The overall range is still 66–76.

The original `sidon12-size76-q0-36-no-single-large-pair.zip` has SHA-256 `3171cade12e27a584c4318fb4f7eeb4ddccb6b71636c538f6197ea16e9b77ecc`. Unzip it and run `sh replay.sh` in its directory. The independent full rerun and the separate direct 36-point audit of all 16 terminal candidates are included. To repeat the latter, run `python3 -B -S independent-terminal.py /path/to/unpacked/mixed.txt`.

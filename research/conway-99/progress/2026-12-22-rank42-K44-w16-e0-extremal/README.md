# Six extremal 16-edge grid cases excluded

Zhang, Yongxian.

In the rank-42, no-Fano, 52-coclique pure K₄,₄ subcase, assume the 123 marking's positive shore is independent. For the corresponding 16-edge cross-label grid W, all three degree matrices with maximum degree four and six degree-four sites are impossible. So are all three matrices with a degree-six site and three degree-four sites. If degree six occurs, it is unique and exactly two sites have degree four. Lower maximum-degree cases with at most five degree-four sites remain. This does not close the whole independent-positive 16-edge grid case.

The proof uses the [physical profiles and old-core quotas](../2026-12-22-rank42-K44-e16-axial/README.md), exact doubled common-neighbor rows, and the 36 genuine 028 balanced halves. In the angular row, count both endpoints of each positive edge; this makes the local coefficient invariant under the applicable label stabilizer. The appendix inside the archive gives the full degree-support reduction and how the exact cone is generated. Independent replay covered all six matrices (indices 0, 1, 2, 14, 15, 16), with strictly negative rational right sides after checking every column.

[Download replay.tar.gz](replay.tar.gz), 20,779 bytes, SHA-256 `3f78e15d6c58d10c9674473826a1b039fd8c32abd12cda5cb5a77389299ef338`.

```sh
tar -xzf replay.tar.gz
cd rank42-K44-w16-e0-extremal
python3 verify.py
```

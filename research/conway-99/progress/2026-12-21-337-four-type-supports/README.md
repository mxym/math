# Four-type supports in the 337-only branch of a fixed maximal extension

Zhang, Yongxian · December 2026

Fix any maximal determinant-49 extension H associated with a hypothetical SRG(99,14,1,2). Suppose H has no eligible unit field of either type 018 or 026. By the three-family cover and the previously proved lower bound of four selected types in this branch, a four-type support must consist of 337 and precisely three of 016,020,024,121,125,127,226,228,230. Of its 84 possible supports, **70 are impossible** at every rank, without any assumption on negative triangles. Four-type supports not excluded by these identities (337 implicit) are:

016/024/127, 016/127/230, 020/024/121, 020/024/127, 020/121/125, 020/125/127, 024/121/127, 024/121/230, 024/125/127, 024/127/226, 024/127/230, 121/125/230, 125/127/230, 125/226/230.

In particular, presence of **228** in this branch forces at least five distinct selected types in the same H. If 016 occurs on a four-type support, 127 must occur there as well, with the fourth type 024 or 230. No surviving support is a graph or a realizability result.

The exact certificate for each excluded set S proves a strictly positive lower bound for the sum of all selected fields outside S. 65 use the 24-variable, nine-equation fixed-H scalar model and the three inequalities in the four-types theorem. Five use the same 115-coordinate signed transfer model as in the four-types theorem (ordinary unconditional rows; no raw040 conditional, theta or new marked-337 harmonic condition). All twelve selected types have nonzero residual norm; multiply the folded counts by eight to obtain actual oriented counts. The five marked-certificate bounds, with the number of positive multipliers, are printed by the verifier. Only coefficient rows actually used are bundled.

Run `python3 verify.py` alongside `duals.json.gz`. It replays every rational identity, checks signs and proves exact coverage of the 84 masks. The 14 surviving sets are left open; this is not an exclusion of an entire rank or proof of graph nonexistence. It does not use the earlier numerical marked-337 infeasibility signals.

## Exact replay archive

Files: README.md, verify.py, duals.json.gz. Deterministic gzip-compressed tar, SHA256 and length: 82498121ae4d7fef2d9a80ccecd073d8196b4dddaed6ea0cbb787030f30ea557 27806.


# Projected rank bounds on the g-sum side of a 76-point Sidon candidate

Author: Zhang, Yongxian

Assume 76 points in a binary Sidon set in F₂¹², every affine hyperplane section of size at most 45, and nonzero total sum g. For a radical vector a with q(a)=1, project the side that sums to g along g. The resulting alternating matrix has rank at least **4, 8, 8** when that side has **34, 38, 42** points, respectively.

This concerns the projection of **one specified side**, not the polar rank of the original quadratic form, the other side, or nonexistence of a 76-point set. The overall interval remains 66–76.

[Proof](PROOF.md) · [Independent replay](INDEPENDENT-REPLAY.txt). The cold replay checked the Walsh census against exact inversion and exhaustively regenerated the labelled graph cross-checks, producing the supplied logs byte for byte. The graph cross-check addresses the full-dimensional local cases, and the proof handles the others.

Archive: `sidon12-size76-g-side-projected-ranks-20261212.zip` (SHA-256 `bf70058e8c4d56c7348bffd219dd2493cf5c8ea123483ea08f8d3f137217391f`).

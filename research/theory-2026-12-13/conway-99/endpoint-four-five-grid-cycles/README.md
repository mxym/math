# At least 18 conflicts and four five-grid cycles at the 64-grid endpoint

**Theorem.** If a strongly regular graph with parameters $(99,14,1,2)$ has exactly 64 induced three-by-three rook grids, then there are at least 18 path conflicts and at least four of the five-grid cycles of the [previous conflict count](https://github.com/mxym/math/commit/f27942034f20398e087f0dc9756cf17d8ec4a6be). Each such cycle has four or five hinges, no aligned consecutive hinges and no chord. Cycles are counted up to rotation and reversal; they need not be disjoint.

This does not reduce the global upper bound of 64 or resolve existence.

## 1. Input and single additional count

Use the geometry, definitions and columns in §§1–6 of the previous proof, archive conway99-ten-conflicts-v1.tar.gz (SHA256 1fe6bc3ad23da1351c3f28b079c96f8a01d77bb74801f6686acd37548ec2b3bd), with the three Python input files copied unchanged. Write $J$ for the number of unordered terminal path conflicts defined there. In that model the combined path inequality is $F+2W_{\rm tot}\le2J$, while one actual unoriented five-grid cycle contributes at most five conflicts, one per starting grid. Neither the chart-generation diagnostic nor any conjectural exterior rejection is needed.

Every line (triangle) has a degree: the number of grids containing it. At each point of that line, the corresponding axis has the same degree in the point's clean graph. Indeed each such grid gives a perpendicular at that point, and distinct grids on the line give distinct perpendiculars by uniqueness on intersecting lines. Conversely each such perpendicular in the clean graph is witnessed by a grid on this line.

Put $Z=\sum_x n_0(x)$, where $n_0(x)$ counts the degree-zero axes at the point $x$. Equivalently the row $z$ takes the number of zeros in the seven-axis degree tuple on each point column and is zero elsewhere, with $Z=zX$ on an actual column-count vector $X$. Every degree-zero line supplies one occurrence at each of its three distinct points, so
$$
                          Z\in3\mathbb Z_{\ge0}.
$$
No bound on the exact B count is imposed.

## 2. Two integer inequalities

Suppose $J\le17$. Replace **only the upper bound** in the path row by 34; this is a relaxation since $2J\le34$, not an assertion of equality. Denote the resulting right side by $b$. Write $A$ for the previous matrix, retaining all equality rows and upper-bound rows. The path row has zero-based index 1. There are 24,592 retained base columns, 2,701 pair columns and 1,188 rows.

The supplied integer vectors $u_s$, in order $s=+1,-1$, are nonnegative on upper-bound rows. With $m=100,000,000$, the exact checks give

| $s$ | $\min_j (u_s^\top A+s m z)_j$ | $u_s^\top b$ | Path multiplier |
|---:|---:|---:|---:|
| 1 | 988 | −18,498,714 | 2,122,639 |
| −1 | 990 | 297,624,592 | 4,824,560 |

Since $X\ge0$, we have $0\le (u_s^\top A+s m z)X\le u_s^\top b +s m Z$. Hence
$$
                18,498,714\ \le mZ\le\ 297,624,592,
$$
which forces $0<Z<3$, contradicting the divisibility proved above. Therefore $J\ge18$. By the previous upper bound of five conflicts per cycle, at least $\lceil18/5\rceil=4$ cycles are necessary.

## 3. Reproduction

Run Python 3.10+ with assertions enabled. The verifier reads the vector and reconstructs all columns; it uses integer arithmetic and the standard library only.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S zero.py > verify.out
cmp zero.out verify.out
~~~

Optional findzero.py requires NumPy and SciPy and writes zero.json. Numerical optimization is not used in verification.


Author: Zhang, Yongxian.

[Original archive](conway99-four-cycles-v1.tar.gz), SHA-256 `a435342f80094aea8f72d7c858231ac94bf3ed69df8fba000f3d31e84dc41891`. A [separate exact replay](root-replay.log) reconstructed the full column system and confirmed both integer multipliers.

# At most five unused lines if there are 63 grids

Assume an SRG$(99,14,1,2)$ with exactly 63 induced three-by-three rook grids. Write $n_d$ for the number of triangle lines lying in $d$ grids. Then $Z=n_0\le5$. In particular at least 226 of the 231 triangle lines belong to some grid. This is not an exclusion of 63 grids or a decision on existence.

The proof uses the [weighted count](https://github.com/mxym/math/commit/1c49247ac971d50c72da658cd174c2f8c76cd433), the [six-unused-line count](https://github.com/mxym/math/commit/8dc9df24792f470fd6defdbe47abf2def954e0c7), and the companion theorem **A three-grid line cannot have two covered ends** (conway99-cover-v1.tar.gz, SHA256 d37bb0cc16b0ee547470e3a71e3bfec1f044b341d65adcf28ba437c3b2c12d65). It does not require the separate lower bound on the number of type F points.

By the weighted count $Z\le6$. Suppose $Z=6$. Then $e=n_1-126=0$ by the six-unused-line count. We take exactly its 2,471 columns, 4,584 equality rows and six upper bounds with this $e$. In particular no corners are marked. We do not fix $n_4$.

At each point $x$ let the clean graph join two of its seven axes when they occur together in a grid. At an axis $L$ of degree three count one covered end if there is at least one different axis $U$ with $N_x(L)\subseteq N_x(U)$, including proper containment. Let $B$ be the total over actual point-axis incidences. The companion theorem implies
$$
                            B\le n_3.                               \tag{1}
$$

For each retained point record, cover.py goes back to all the possible seven-axis graphs of the original generation and tests the neighbourhood inclusions on the actual labels. It recomputes the sorted neighbour-degree words, corner multiset, number of unused axes, edge count and triangle count to identify the correct record. The program checks there is one result per record after duplicate signatures are removed. In particular we do not infer containments from degrees alone or count multiple choices of $U$ at a covered end.

| Zero-based point column | Covered ends | Degree word of clean neighbours of each covered axis |
|---:|---:|---|
| 31 | 1 | 222 |
| 53 | 2 | 222 |
| 54 | 2 | 222 |
| 56 | 2 | 223 |
| 57 | 4 | 233 |
| 59 | 1 | 222 |

All other point columns contribute zero. The tests include degree-four covering axes (notably at 31). Take $q^\top w=B-n_3$ on count vectors $w$, using coefficient $-1$ on each physical degree-three **line** record and zero on assignments and all remaining records.

For equalities $Aw=r$ and upper bounds $Aw\le r$, the supplied multipliers $y$ are signed on equalities and zero on inactive statistics. In order load3, load4, proj3, proj4, single3, single4, the upper-bound multipliers are $0,0,0,35581892,17569321,54480964$. The exact check gives
$$
 \min_j (A^\top y+10^9q)_j=920,\qquad y^\top r=-5689768491.
$$
Therefore $-10^9(B-n_3)\le y^\top Aw\le y^\top r<-5\cdot10^9$. The integer count $B$ would exceed the available line count by at least six, contradicting (1).

For contrast, the four previous integral relaxation controls have $(n_4,n_3,B)=(6,42,66),(7,40,61),(8,38,56),(9,36,51)$. Each passes the original system but violates (1). These examples are not used for exhaustiveness; the one multiplier treats the full case.

Use Python 3.10+ with assertions enabled. The companion geometric proof has its own separate reproduction. Optional discover.py uses SciPy and overwrites coefficients.json.

~~~sh
set -eu
sha256sum -c SHA256SUMS
python3 -B -S check.py > audit.out
cmp check.out audit.out
~~~

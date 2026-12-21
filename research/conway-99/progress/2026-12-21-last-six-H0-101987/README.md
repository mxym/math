# Rank 38, terminal six-type face: H=0 forces at most 101,987 actual 337s

Zhang, Yongxian

Assume the exact rank-38 support \(\{016,020,125,127,226,337\}\) and no actual native Hoffman 22-coclique, \(H=C_{222}=0\). Let \(G_{337}\) count actual graph-wide positive-charge genuine 337 fields. Let \(Q\) count **actual signed positive-charge native raw339s having exactly one negative double and two positive singles**. This counts the adjacent and nonadjacent positive-pair classes together, and excludes literal triangle stations, Hoffman lifts, and genuine native339s. In the public stationary normalization, \(Q=99C(-4,46,-1)\), the marked station-shift inverse at the unique double. In particular \(Q\) is a nonnegative integer, not a fixed-extension average.

| \(Q\) | Exact upper bound | Integer upper bound |
|---:|---:|---:|
| 0 | \(180802593988084857783922514622407428/1773496480879326415997122374681\) | 101,946 |
| 1 | \(1073364100032650890645106837224506/10524435647820634286117400985\) | 101,987 |
| 2 | \(3219162332408521757363766536235964/31573306943461902858352202955\) | 101,958 |
| 3 | \(22531184011413678961525320121776326/221013148604233320008465420685\) | 101,944 |
| 4 | \(473003087273186534648258499953348488/4640402397849933114215592057345\) | 101,931 |
| 5 | \(473014921791141109982080930930837826/4640402397849933114215592057345\) | 101,934 |
| 6 | \(972607365927539352941314094540956/9539837987461549383982528571\) | 101,952 |
| At least 7 | \(8410707517117284220352078881166/82535515872904766633171517\) | 101,904 |

Thus \(G_{337}\le101987\) in the \(H=0\) branch, a reduction of 496 from its earlier 102,483 ceiling. The published \(H=1\) ceiling of 100,298 is not changed here. No negative-triangle hypothesis on the 337 fields is imposed.

## Additional physical rows

All inherited rows use the published 102,483 normalization. The true123 positive-double edge rebate is improved from \(597T-107E\) to \(633T-127E\), without altering any population subtraction. In the third pool of the preceding proof, the old isolated positive is \(x\), another old positive is \(p\), and their shared old zero is \(z\). For the candidate old negative mark \(y\) to retain the positive/zero cross edge \(p z\), it must miss both \(p,z\). Those vertices see at least six and four old negatives respectively, sharing at most one because they are adjacent. Their combined old negative neighborhoods meet \(N(x)\) in at most two sites: \(p,x\) already share \(z\), and \(z,x\) are adjacent. Thus at least seven of the eleven candidate \(y\)'s are forbidden, allowing at most four instead of six per cross-edge flag. The previous at-most-18/8 flags in the \(e=0/1\) cases therefore rebate another \(36/16\), or \(36T-20E\).

We make explicit two true123 rows from the same shared-zero flag stock: \(F+2M\le9T-5E\), by the distinct single failed-path and double-zero pair witnesses of the previous proof; and \(2M\le7T-3E\), as follows. When the true123 positive shore is independent, its negative shore has one edge. Each of six positive sites has degree \(4-\eta\) in the common-zero witness multigraph, where \(\eta\) counts its contacts to the two negative-edge endpoints. The degree sequence is either \(3^6\) or \(4,3^4,2\) (depending on whether the unique edge cap is positive). Removing the paired parallel edges of every \(M\) leaves at least four odd degrees, hence at least two of the nine slots remain. When the true123 has one positive edge there are at most four common-zero slots, by the previous pair quota. Summing gives the second row.

The [companion saturated-236 proof](zeta-one-Q-pair-price.md) establishes an extra edge deficit on the disjoint isolate-output pool. It gives \(\tfrac{21}{2}S_g+\tfrac52 n-9Y+6V-48\lfloor Q^2/3\rfloor\) for \(1\le Q\le6\), and the stronger \(6S_g+4n-6Y+6V\) if \(Q=0\). In replay insert the identified lower substitutes for \(n,V\), without assuming these linear expressions are nonnegative. **The \(Q\ge7\) certificate uses only the universal stock rows, the whole-graph \(H=0\) equation and \(Q-7\ge0\); it does not use a fixed-Q, pair-price, or strengthened isolate-deficit row.**

## Exact replay

Use the same six publicly pinned source archives as the whole-graph 102,483 package. With its atlas members, put the supplied gzip JSON beside the checker as H0-Qsplit.json.gz and run:

    python3 verify.py reduced138.json.gz station-atlas.tar.gz unres-source convex-source stock-source joint-source

The file is 42,808 bytes with SHA-256 48e7f2c4c90edc072c969e2adacad917ac67f691048356394788444ad0ac8493. The standard-library checker verifies exact coefficients, signs, and all 143 coordinates. The positive/signed-zero row counts are 47/92 for Q=0, 46/93 for Q=1 through Q=6, and 48/91 for Q≥7; each also includes its normalization constant. There is no dependence on the optimization or rational-reconstruction environment.

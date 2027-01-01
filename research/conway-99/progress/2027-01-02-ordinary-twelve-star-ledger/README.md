# Collision counts for the entire star at an endpoint of a twelve-occupant edge

Zhang, Yongxian.

In the rank-38 ordinary-axis framework (with no ordinary light pairs), suppose pq is used by twelve ordinary axes. At p let m be the total number of ordinary axes through p, s the number of distinct *full* two-tip labels, and P the number of unordered pairs of those axes sharing two negative tips when all axes are positive at p. The same result holds at q. The intervals below are necessary; endpoints of different intervals are not asserted simultaneously realizable.

| m | s | P |
|---:|:---:|:---:|
| 12 | 36 | 36–40 |
| 13 | 36–41 | 36–45 |
| 14 | 36–46 | 36–51 |
| 15 | 37–51 | 36–55 |
| 16 | 39–52 | 40–59 |
| 17 | 42–50 | 47–61 |

In particular P≤4m−5. This is a local statement only for a star incident to a twelve-edge.

Orient at p and start with the complete 58-incidence, 165-Gram input of the [twelve-edge endpoint catalogue](../2027-01-02-ordinary-twelve-endpoint/README.md). By the [seventeen bound](../2027-01-02-ordinary-twelve-endpoint-seventeen/README.md) every full endpoint consists of these twelve plus at most five other axes. Enumerate every 0-, 1-, …, 5-subset of compatible tip-set/residue candidates, subject to the same physical mate and private-pair tests as the endpoint catalogue. The coloring in table.cpp merely orders the candidates; there is no incumbent or color pruning. Recursion considers each candidate and then all earlier candidates compatible with it. Consequently any selection appears, regardless of the order. The excluded private-pair or coverage deficiencies persist under extension.

For a list of four-tip sets, k is their union size. Each axis has exactly one private two-tip label, not used by any other selected axis. Every other used pair is full, possibly shared. Hence s equals the number of distinct pairs in the union of all six pairs per block, minus m. P is obtained by comparing every two four-sets directly. For each key (m,k,s,h), where h is the largest number on any ray other than pq, the program records both the minimum and maximum observed P. The 268 rows of cells.txt include h=8 as a relaxation check. Remove those by the [nonadjacency of twelve and eight](../2027-01-02-ordinary-twelve-seven-neighbors/README.md), then take minima and maxima over the remaining k,s,h. The resulting bounds refer to the full physical star, not an arbitrary partial list.

Run `python3 -IBu verify.py` (Python 3.10+, C++17); explicit `--base PATH --up PATH` are supported. The published checkpoints and generators are hash-checked, all 165 lifts are regenerated, the table is rebuilt in full, and its bytes and summary are checked. No numerical solver is used.

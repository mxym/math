# At most one common site in the two exceptional triples

Keep the notation of the [rank-free two-edge calculation](README.md).

**Corollary.** Suppose $e=2$. The two members $u,v$ of $B$ have at most one common neighbor in $Z$. If the two distinguished edges share an endpoint, the intersection consists of one member of $Z_1$.

Each member of $B$ has three contacts in $Z$. Their low contacts cover $Z_1$, so one of the exceptional sites has at least two low contacts. Their triples therefore cannot have two high contacts in common. Two common low contacts are [already excluded](star-five.md).

It remains to rule out one common low contact and one common high contact. In this case both sites have two low contacts and one high contact. The two shared sites exhaust the common-neighbor bound. In particular $u$ and $v$ are nonadjacent, their signed labels are distinct on each shore, and no member of $W$ sees both of them.

Apply the [same chart and label search](matching-five.md) to all 35 signatures with total low count four and common high count one. This includes signatures 46 and 197, so this calculation can be replayed independently of the [high-label test](high-labels.md). The single shared low site has one neighbor in $W$. The other two low sites have none. In the projection to $C\cup D$ exactly one $Z_2$ row contains both $B$ contacts. In passing to the 28-site chart, the checker restores the common high count in the $B,B$ entry before filling this row.

| Stage | Disjoint edges | Common endpoint |
|---|---:|---:|
| Signatures | 14 | 21 |
| Charts on $K$ | 1,445,066 | 440,504 |
| Projected covers | 12,915,390 | 23,489,995 |
| Passing the Hall tests | 6,342,807 | 19,811,492 |
| Reaching the label search | 3,209,510 | 17,049,223 |
| Complete label assignments | 0 | 0 |

This rules out the mixed intersection. In the common-endpoint case there is a [forced common low contact](README.md), giving the final assertion.

## Replay

Use the [existing generator](signatures.py) and [checker](extension.cpp) in this directory.

~~~sh
python3 signatures.py
c++ -std=c++17 -O3 extension.cpp -o extension
awk '$9+$10==4 && $11==1 {print $1}' signatures.txt |
while read -r i; do ./extension --range "$i" "$i" || exit 1; done
./extension --range 66 66 --reverse
./extension --range 217 217 --reverse
~~~

The [forward counts](shared-mixed.txt) collect the individual runs in increasing signature order. The [reversed spot checks](shared-mixed-check.txt) cover a signature in each orbit. They change the search order and agree through the survivor column.

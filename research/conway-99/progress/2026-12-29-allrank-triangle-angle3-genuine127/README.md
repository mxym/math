# Angle three on a physical 121 triangle always pays two genuine 127s

Zhang, Yongxian

In an SRG(99,14,1,2), let Q₃ count unordered pairs of projective centered 121 directions on two different sides of a graph triangle, with absolute ordinary product three. Write U for the number of genuine charge-one norm-27 fields and E for the sum of their actual positive-shore edge counts. At every rank and with arbitrary other fields present,
```
2Q₃ ≤ E ≤ 3U.
```
In particular no genuine 127 means that no such angle occurs, even if both genuine 018 and 226 occur. This removes both previous conditional alternatives for angle three; it is not an exclusion of double-centered triangles at other angles.

**The lower outputs.** Let i be the shared root, j,k the two other roots, with j,k ordered once. Orient the two directions W on ij and Z on ik so W·Z=3. The two simultaneous sign choices yield
```
h±=(d_j+d_k)/2 ± (Z−W),    h±²=9+12+12−6=27.
```
These are actual integral charge-one fields: the plus output is the difference of the corresponding two integral 121s plus d_j, and simultaneous reflection gives the other one. Both take +1 at j,k and −1 at i. By [triangle wedge unit payments, “Real wing matching and absence of a double” and “Other angles and the cost of a double”](../2026-12-26-all-rank-121-triangle-wedge-unit-payments/README.md), each direction vanishes on the triangle, has half-unit coordinates on its two twelve-point wings, and six signed dark coordinates blind to all three roots. The j- and k-exclusive wings have h-values zero or −1; the i-wing has values 0 or ±1. Elsewhere the midpoint vanishes, so a double can only occur on a common opposite-sign dark. At such a site h+ and h− have opposite values ±2. These cases exhaust all sites, including sites in neither support.

**An obstruction to the positive double.** In fact no integral charge-one norm-27 field h with h(j)=h(k)=+1 on an edge can have a positive double. If h(x)=2, then x is different from j,k and h−d_x is neutral with squared norm 27+23−2(7·2+2)=18. A double or larger coordinate of a neutral norm-18 vector could be corrected by a station column to give an integral charge ±1 vector with norm at most 18+23−28=13, below the charge-one minimum 21. The norm-18 output is thus a genuine unit field. As d_x equals −1 on neighbours and zero on other nonpivots, (h−d_x)(j),(h−d_x)(k) are both at least one, hence both one. But each shore of every true 018 is independent: see the [all-rank norm-18 bipartite theorem](../../short-support-packing/README.md) or its short proof in [the double-121 invoice, “Why at most two through splittings”](../2026-12-29-double121-018-invoice/README.md). This argument makes no assumption that 018 is absent. The mutually opposite doubles would give a positive one on one reflection, so both h± are units.

**Counting.** The two fields are distinct since (Z−W)²=18. Each is marked by jk. The [triangle inverse, “One marked inverse and a global count”](../2026-12-24-121-triangle-dark-nine/README.md) gives at most one oriented source per (h,jk): the cap i is determined by jk; on fixing the order of j,k, two distinct inverses would identify independent 024 companions on different physical edges (or would equate two sign reversals despite different wings). Consequently there are at least 2Q₃ distinct positive-edge marks among genuine 127s.

For a genuine 127 let P,N denote its eight positive and nineteen negative sites, with e positive and e' negative internal edges. The local field equation is d_N−d_P=2+4h. Thus the number of P-to-N incidences is 48+2e=38+2e', so e'=5+e. The total number of common-neighbour incidences over the unordered pairs in P is 2 binom(8,2)−e=56−e. The portion centered in N alone equals
```
Σ_{v∈N} binom(2+d_N(v),2)=19+4e'+Σ_{v∈N}binom(d_N(v),2).
```
The remaining centers contribute nonnegatively. Hence 5e+Σ binom(d_N(v),2)≤17, in particular e≤3. This counts actual positive-shore edges, with no replacement by raw station shells.

Run `python3 -IB verify.py` for the independent local coordinate and integer identities. The linked inverse theorem, 018 independence, SRG field identities and charge-one floor are mathematical inputs, not claims established by the short arithmetic replay.

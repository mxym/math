# Fivefold pencils both force and cap real double-half squares

Zhang, Yongxian. Same two rank-38 fourth supports with genuine 125 and no true 230, 018 or 026 as in the [reciprocal-square bound](https://github.com/mxym/math/commit/a243b31c8902ed4a75c29aa4a5e8e519c5330ebb). Write J≤K1s+K2≤U for the diagonal collision bill and T for the actual clean double-half count. The following strengthen the necessary count to **149 across the two supports, 161 if no 228**, and give an exact upper price on four-product contributions from any individual fivefold square. Neither support is eliminated.

## The two wings must meet

For this joint price choose a subfamily by deleting one endpoint of every exceptional K1s **or** K2 pair. Denote its size, occupied full squares and double-half squares by D0,Q0,T0. Deleting K2 alone was sufficient for the earlier edge-only price, but would not ensure unique opposite halves on an entire diagonal; here we explicitly delete both types. Then D0≥D−(K1s+K2)≥D−U, its double-half squares are all clean *within the subfamily*, and every retained pair satisfies the published no-exception conditions. This deletion changes no global graph or matrix.

At a physical edge of a retained field f that uses exactly two full squares there, write i,j for its two full labels. Its two private singleton labels on the opposite wings are different. If i is a fivefold full label then the five physical triples on either wing through i use every tip except i and its actual mate on that wing as their ten other tips. This follows from the independence and common-tip ⇔ full-square rule: the ten tips are all distinct and none is i's mate. If *both* i,j are fivefold then each singleton of f must be taken on the other wing by another source. Otherwise that missing label would equal both i's and j's mates in the other wing, impossible for a perfect matching. Its opposite-wing use is necessarily singleton, since no singleton can coexist with a full label on the same physical edge. Both labels are therefore double-half squares anchored at this edge. Each double-half has exactly one anchor and exactly two paying through-fields.

Let V1,V2 count (retained source, two-square edge) incidences with exactly one or two fivefold full labels, respectively. Then T0≥V2. For the V1 incidences there may be unmatched labels. In one pencil through one anchor edge, an unmatched p-wing singleton must be the unique omitted mate on the u-wing, and distinct sources cannot reuse that p-wing singleton. The same holds in reverse. Thus each physical fivefold square, across all four of its edges, can absorb at most eight unmatched V1 singleton endpoints. Every V1 or V2 has two endpoints, and each matched endpoint is accounted for by a real double-half anchored there, at most two per square. Writing Q5 for the subfamily's fivefold square count,
```
T0 ≥ V2,   T0 ≥ V1+V2−4Q5.
```

For a retained source let sc=300−3n+5|F| be its exact sixtyfold cost lower bound from the previous 20-square enumeration; n is its number of fivefold full squares and F the set forced to have ≤3 occupants. Let v,v1 be its own two-five and one-five two-square edges and y=5(v1+v)−4n. Over all 206,056 admissible masks the checker finds 316 different (v,y) cells; each satisfies 88sc+180v+24y≥25440. Since sum n=5Q5, summing and dividing by 60 gives
```
88Q0+5T0 ≥ 424 D0 .
```
Each subfamily double-half that is not clean in the original family has an extra half or a full on that same square, consuming at least one unit of its local j. Thus T0≤T+J; Q0≤Q. Using 16D+Q−2079−2J≤T from the [full diagonal bill](https://github.com/mxym/math/commit/06c1999bd54bcf92d8d2d48e6da603a34e83341f) yields
```
93T ≥ 1832D−182952−424(K1s+K2)−181J ≥ 1832D−182952−605U.
```
Intersecting this with the earlier 23/5 bound gives 149 for the two supports, and 161 on no-228. These numbers are lower bounds only. The same U is not being regarded as disjoint budgets: the subtraction is explicitly weighted.

## Exact four-product upper contribution at a fivefold square, without any deletion

Now take a fivefold square Q in the original ordinary family on either support, whether or not K2 exists. Every two originals containing Q have four agreements and no other common site; the five disjoint sets of eight singly attached wing vertices therefore fill the forty actual wing seats. This conclusion uses the two-support square-only and no-230 spectrum, not the no-K2 subfamily. Let H4(Q) count double-half *witnesses* whose chosen pair of originals has Q as its shared square. A witness determines a cross-edge between a private wing of one source and an opposite-sign private wing of the other. Conversely any such edge qv has q attached to one common root u, and v to a root p of the other sign. The roots are adjacent since the common square induces a complete bipartite K2,2. Then puqv, with cyclic order p,u,q,v, is precisely a double-half square for the two sources (its nonedges follow from singly attached wings). Such a witness is a marked source pair with its actual square; it need not be clean when 228 is present. For fixed Q no such private cross-edge is repeated, since each private seat has a unique pencil source.

For adjacent roots p,u of Q, the two adjacent wing classes have **9 or 10** physical edges between them: start from the perfect matching of the twelve exclusive tips relative to pu. One label is Q itself. On each side among the remaining eleven, one seat is not a singly attached Q-wing site, namely the triangle cap on the other Q edge at that root. If these two caps match, removing them leaves ten edges, and otherwise nine. A match is exactly an adjacency between the caps on opposite Q edges. Let p_Q∈{0,1,2} count the two opposite-cap pairs that are adjacent. Each such pair is tested on two different root edges. Thus the total opposite-root wing-to-wing stock is 36+2p_Q.

Every such edge is either within a single source or the double-half witness just counted. In a source f, along an edge e of Q, its private cross-edges number exactly s_e(f)−1, where s_e(f)=2 or 3 counts its full native squares through e (Q itself excluded). Write I for the sum over the five sources of the number of edges in their four private *dark* sites. The 20-square ordinary deck has twelve types with dark count 2 and two two-square edges along Q, and eight types with dark count 3 and one such edge. Thus the five sources account for 40−(20−I)=20+I native cross-edges in total. Subtracting gives the exact physical stock
```
H4(Q)=16−I+2p_Q,   in particular 1≤H4(Q)≤10.
```
Let t count the ten unordered source differences f−g at this Q whose two shores each have exactly one internal edge; each of the other genuine 024 differences at this pencil has two per shore. Denote by h3 the number of Q's four triangle caps of height three on the associated genuine 020. The published [020-blind-cap inverse](../2026-12-27-020-blind-caps-mixed-square-inverse/) proves C=I+2t+w and C≤2I, where C counts cap-to-dark incidences and w is exactly the opposite-sign private-wing cross-source edge count. Each hat has height 2 or 3 on that 020 and not all have height three, so C=16+2h3 with h3≤3. Here w=H4(Q), hence
```
t+p_Q=h3 ≤ min(3,I−8).
```
In particular every physical fivefold square spends at least **seven different two-edge 024 differences** (eight if I=10). Distinct full squares cannot reuse the same source pair, and the ordinary signed Sidon property prevents reuse of its difference axis. This does not authorize summing the resulting 024 reservations with other, possibly overlapping 024 bills.

Run `python3 -IB five_double_price.py` to check the integer 20-square price, 316 cell bounds, old and new inventory minima, the dark/edge census and the cap-matching arithmetic.
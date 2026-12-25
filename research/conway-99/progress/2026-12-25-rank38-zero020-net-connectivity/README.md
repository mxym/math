# Occupied 020 directions cost at most thirteen net connections, and the fixed balanced slice at most eight

Zhang, Yongxian

Assume the same four rank-38 absences (016,024,121,337) and normalized pure 026 directions as in [the physical forest](https://github.com/mxym/math/commit/e8a53e5888f42293b99db1af55f0da4c8eb3bce5). T is the number of true unoriented 026 axes, H the number of true unoriented 020 axes, C the total unoriented native norm-28 stock. Write b≤8,428 for the number of nonempty 026 bins. A bin is called **occupied by 020** if it has any genuine 020 q with original residue 2v after normalization, no link of q to a particular pair being required.

**Whole-bin receipt bound, including axes without a local witness.** First connect the r14/r21 components. Choose a representative in each of the m different components of any one bin. Every cross-pair has r≥28, hence dot product ≤−2. Their sum has square ≤2m(14−m), forcing m≤14. Thus at most 13 further forest edges can be needed in that entire bin, including every r42, r35 and r28. Distinct occupied bins require distinct physical 020s. All further connections from all 020-occupied bins together cost at most 13H; do not also charge an extra H for r42 here.

It follows for *any* such forest that, with Z its number of nonshort edges in bins **without** 020, f21 its count of short r21 edges, and n_d its retained r14 multiplicities per physical unoriented native d,
```
P_j := Z+f21+sum_d max(n_d−j,0) ≥ T−8428−13H−jC     (j≥0).
```
Z counts actual remaining r28/r35 connections, not all pairs in those bins. The lower bound is on the **sum including unpaid short edges**, not on Z alone. No upper bound on genuine short multiplicities has been assumed.

**A sharper receipt for the balanced 42-step.** Now contract all r14,r21 and r42 edges. For one physical q in its doubled residue, consider all remaining r35 edges whose two actual endpoints have x·q=y·q=3. This includes every [balanced 34→20 step by a native 042](https://github.com/mxym/math/commit/9c11110badcbedffb2192da4544703811455cbd3): q=x+y−d with x·d=y·d=14. There are **at most eight net forest edges of this kind per q**, with no requirement for a Hoffman, vertex, triangle or any other named station witness.

Indeed if there is any crossing edge, take its two endpoints as representatives and one q-dot-three representative of each other component touched by such edges. Distinct representatives have mutual products −2 or −9; r42 was already contracted. If 11 such components existed, 11 chosen representatives including an edge would have sum s of square ≤2·11·3−14=52, contradicting (s·q)²/q²=33²/20>52. For 10, s²≤80−14=66. But s−q has residue (10−2)v=v and square s²−60+20≤26, hence exactly 26. It is another genuine 026, since 121 is absent. Equality also implies that the selected edge is the only r35 pair among the ten representatives. For every one of the eight representatives z not on that edge, s·z=26−18=8, so (s−q)·z=5. All eight are joined to s−q by r21 and were in a single component, a contradiction. At most nine components can participate, giving the claimed at-most-eight **net** connections (not at-most-eight pairs). As a corollary balanced 034 receipts over all occupied bins cost at most 8H, also subject to the smaller 228 price on the Hoffmann-witnessed subclass.

**Exact joint prices.** The old unrestricted character and four-absence rows, separately replayed in 221 coordinates, give:
| True T range | P0 necessary | P1 necessary |
|---|---:|---:|
| T≤11,400 | ≥2,182 | ≥1,678 |
| T≤11,500 | ≥1,485 | ≥974 |

Moreover in **every** T range, if P0=0 then H≥258; if P1=0 then H≥210; if P5=0 then H≥16. The latter prices follow by imposing the *necessary* inequality T≤8428+13H+jC and minimizing H, not by pretending 13H contributions must really exist. Removing this row gives a strictly positive rational alpha_j such that H+alpha_j P_j is at least the displayed rational bound before integer rounding. The verifier prints all three slopes. The four capped witnesses also restore their linear T penalty, making the exact affine prices available outside the illustrated range. These are necessary bounds and resource alternatives, not an exclusion of the face.

**A structural property at the zero-020 end.** Suppose a bin without 020 has at least 12 short components. Then **at most one r35 net edge** can connect these components, and with ≥13 there is none. For 13 representatives including an r35 edge, s²≤26−14=12, impossible at nonzero residue 13v=−v. For 12, use one representative in each of any 12 such components. Two r35 pairs among these representatives give s²≤48−28=20 at residue 12v=−2v; no 020 is allowed in that bin, so this is impossible. Thus any two distinct edges of a simple graph of component connections must share a component and cannot use the very same representative there (two disjoint edges, or one shared representative, could be included simultaneously). Write their actual pairs c,y and c',y', with c,c' in the shared component and y,y' in different others. Include c,y,y' among 12 representatives; the sole r35 pair is c,y. Their sum gives q=−s of square 34 and residue 2v. The products of q with c,y are 3 and with the other ten are −4. Since c'·c≤12, c'·y'=−9 and its products with the other ten outside its component are at most −2, q·c'≥17. But q−c' has residue v and square 60−2q·c'≥26. Equality holds, all cross non-designated edges have product −2, and w=q−c' is a true 026. Then w·y=3−(−2)=5 and w·y'=−4−(−9)=5. Thus y and y' were in the same short component, again impossible. Parallel edges between the same two components add only one net connection. In particular if such a bin has exactly 12 components, at least ten of its eleven further connections must be r28.

**Replay:** `python3 -I verify.py ATLAS_DIR BASE_PY`. Uses the same pinned inputs as [the previous joint prices](https://github.com/mxym/math/commit/e8a53e5888f42293b99db1af55f0da4c8eb3bce5). No LP solver is needed.


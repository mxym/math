# The two exceptional ports cannot support the one-Fano, three-446 boundary

**Zhang, Yongxian.** Work in the original class of a putative SRG(99,14,1,2) at station 7-rank 38, with T=H=0 (no genuine native 123 or native Hoffman). In this note suppose **q=0, Δ=3(I+Q)+Q**: every genuine 446 has a common-zero pair and the strengthened loss bound is attained. Use the definitions and the ordinary/exceptional (O/X) path classification of the [exceptional-port ratio](../2027-01-02-native028-exceptional-path-ratio/). Then:

* If Q>0, in fact g₁<Q.
* If g₁=1, at least four true 446s are necessary.
* The L+226 cell F=1,N=752,U=303,Δ=93,I=27,Q=3,K=439 with G222=2, G020/2=5315 is impossible. There is no assertion against the whole N=752 layer.

### The two marks of a genuine one-missing parent

Each such G supplies two distinct ordinary paths, one for each mixed edge E,F of its central spoke Y=G−d_a, centered at the root a shared by the two nonmissing pairs. E,F are disjoint, with no edges between them. The axes z_E=D_E−Y and z_F=D_F−Y are distinct even without orientation: the squared difference is 36+36−2·8=56, neither 0 nor 112. Each true O path recovers G. On z_E the opposite (0,1) edge is F, and conversely. A **fault** means this opposite edge is on a three-point path, or isolated and paid (opposite-capped). Every G needs at least one fault: if both are isolated/unpaid, their caps are negative doubles in the same native 236 Y′=D_E+D_F−Y. Its unique negative double would have to cap both E and F, and hence would be the unique negative double a in Y as well. But a sees only one endpoint of each mixed edge. This is the [two-mixed-edge argument](../2027-01-02-rank38-no-749-two-mixed-edges/). Importantly, if either mark is isolated and **paid**, its inverse is unit, so the other mark must also be isolated and paid: both turn into the same Y′, while inversion on a path or an isolated unpaid edge gives a negative double. No fault is possible without an X path on that very axis, by the [saturated-port tests](../2027-01-02-native028-saturated-missing-ports/), whose inputs for an X-free axis were checked in the ratio theorem.

Each shore has at most two path components and e≤5 edges. Each O path has two path-edge hole degrees (1,2), each X (1,1); the complete opposite-vertex contact histograms appear in the ratio theorem. The two cap marks (1,1),(4,4) are vertex-disjoint and each is capped by its respective endpoint of the source path. Four cap marks supplied by two paths are four **distinct** edges: their respective caps are four distinct actual vertices and every edge has exactly one cap. An opposite-capped isolate uses a two-hole slot. The number d of one-hole edges is equal on both shores. Each O needs a third disjoint mark (0,1).

### One O, one X: even an isolated paid fault is impossible

If both paths are on the same shore opposite a matching, d≥3 but at least four opposing two-hole slots would be needed, impossible. With one on either shore the O needs three disjoint opposite edges, so e≥4. One of X's two disjoint cap edges on the O shore must be an isolated paid edge; the O itself uses an additional two-hole edge. Thus 2≤d≤e−2. Apply the complete two-path verifier below to the three resulting cases. Unlike the two-ordinary proof, the X shore has *two* one-hole path edges, the X mask populations are updated, and no presence of an all-miss opposite site is imposed on it. No global limit on cap reuse is taken. The verifier tests an actual fault of either kind, not just a path occurrence:
~~~
(e,d)   joined records   named cores   one half    both halves
(4,2)        96             1168         92             8
(5,2)       184             4768          0             0
(5,3)       914            14160        256             0
~~~
All eight survivors, in records 27 and 92, have an isolated paid opposite (0,1), not a path edge. For completeness we **exclude those eight**, rather than treat either half independently as an extension. Combine all 48 pairs of residual-shore multisets and fill the remaining residual-by-residual 0/1 matrix. A residual vertex has opposite degree four; after its named mask is used, exactly four minus the mask size remains. Impose the unused degree of every row and column and all named pairwise codegree upper bounds. This gives 3864 complete labeled necessary 28-site graphs, repetitions harmless.

For every opposite-capped isolated edge U in either sign of each 28-site graph, Y_U=D_U−z is a genuine native 236. Its seven positives P are known: the endpoints plus all opposite sites missing U. No exterior z-zero can be a Y_U positive. These seven must induce three matched edges and an isolate, by equality in the source deficit. Put V=D_P−2Y_U: charge 7−4=3, cost 203−4·77+4·36=39. It has a positive single at the isolate. This is a **native** 339, so its fully known 28 coordinates must be compatible with one of the following:
1. A literal triangle, all observed positives pairwise adjacent; or a genuine independent-positive 339, all observed positives pairwise nonadjacent. A genuine one-edge 339 is absent because J=T+E123−P446=0.
2. A negative-double 339 from a genuine 446. It has just one negative double and two nonadjacent positive singles, both adjacent to that double: adding its station column produces the unit 446 positive at the restored site. The two positive sites become zeros next to it, and cannot be adjacent since the paired subclass P446 vanishes.

The other possible positive-double 339 has no positive singles and is inapplicable; equivalently a positive double spends the whole 39−33 excess. A negative triple also spends it all. Once any −2 is present, shifting it gives charge four cost 46 with a positive there and therefore a unit field; no second negative double is possible. These facts also follow from the [original 236/339 census](../2027-01-01-native236-odd-stock/). This validation does **not** require that a different g₁ fold be unavailable. 1840 of the 3864 fail an observed sign/double/positive-count bound; the other 2024 fail the genuine/literal/negative-double alternatives. Thus there is no fault here, anywhere in the stated equality face.

### More paths and the global deductions

If g₁=Q>0, every exceptional-bearing axis must have as many O as X by the earlier ratio: a choice of one faulty O per owner uses the entire capacity. Each g₁ owner has exactly one O on such an axis, hence this mark **must be on a path**, not isolated paid (which would require both distinct axes to be faulty). With one X on the axis this configuration was already excluded above. With two O and two X, OO/XX is impossible because XX gives d≥4 whereas the two O already require two two-hole slots. The OX/OX alternative needs e=5, since the opposite O needs three disjoint marks. Its two O paths must each have their (0,1) on the respective opposite path components. The finite check in the table below excludes the full domain. No other equal-size nonzero occupancy exists. Thus g₁<Q.

If g₁=1 and Q≤3, its two O paths are on different axes, so each such axis contains just one O. Consider whether this (0,1) could lie on a path at all.
* With one O and exactly one X this was excluded.
* With one O and two X, XX/O is impossible: d≥4 from XX, but at least two of XX's four cap marks on the O shore are isolated paid (and the O already needs a two-hole slot). In OX/X, d≥3 while at least two distinct cap marks from OX must be isolated paid on the opposing X shore, so e≥5. Our complete e=5 replay excludes the path fault.
* With one O and three X only OX/XX is possible. Again e≥5 because O needs a matching of size three on the XX shore. The full test excludes that path fault as well.

Thus a fault must be isolated paid and be paired with another isolated paid fault on the owner's other, distinct axis. Both axes would need at least **two** X (the one-X case above has no fault of either kind). Each physical X recovers its distinct 446, one such path per 446. This contradicts Q≤3.

The extra finite checks, in all cases requiring the designated (0,1) edge to be a member of an opposing path, are:
~~~
(e,shores)    joined partials   required hits   tested completions   old cuts   first residual
5 OX/OX           7656              4368             69888             224          0
5 OX/X           21368              7056             41728               0          0
5 OX/XX           9632              6144             98304            2688          0
~~~
In the middle line the 41728 are the output of the exhaustive compiled fill plus old two-step filter (7056 seeds, before the two-step filter 137888 with d=3 and 665600 with d=4; all 41728 surviving that stage have d=4). Other lines first list all 16 completions of the last crossing block and need no prior compiled fill. Use the upstream ratios' same labeled path strips, ordering of isolated edges, complete crossing bits, pairwise bounds, and residual mask multiset tests. The OX/OX row requires both O marks on opposing paths. In each other row only the single O has that requirement. No exchange of unequal path types is made.

Finally, g₃ is even under the specified hypotheses. Each g₃ has three two-edge spokes Y with both wing edges E,F capped by its pivot a. The [antipodal reflection](../2027-01-02-native236-antipodal-edge-parity/) Y′=D_E+D_F−Y has value −2 at a, with both E,F still positive and capped by a. This excludes the genuine 236s, the adjacent-double literals, and every g₁ or nonmissing 446 shift: even a full g₁ central shift has only one edge with both endpoints adjacent to its pivot. Thus the reflection pairs these very g₃ spokes, recovering their mother by adding d_a; it is fixed-point-free even on the marked edge pair, as in that parity theorem. Hence 3g₃ is even. In the specified F=1,N=752,Q=3 cell, the [446 link ledger](../2027-01-02-native446-missing-spoke-cycles/) forces q=0; Δ=93=3(27+3)+3. With g₁+g₃=27, g₁ is odd. The strict inequality leaves only g₁=1, just excluded for Q≤3.

**Replay:** Python ≥3.10 and a C++17 compiler; no solver or stored graph list. Run `python3 -IB verify.py` beside the published exceptional-path-ratio directory, or give that directory as the first argument. Two-path signed/unsigned crossing totals and the integer residual-deck generation follow the [saturated ports](../2027-01-02-native028-saturated-missing-ports/) replay; here each two-path core has an O on one sign and X on the other. More-path joins call the preceding ratio's already published complete generators; the new port restrictions, counts, joint 28-point graphs, and 339 tests all have their own replay above.

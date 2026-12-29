# Dense zero caps force completely occupied five-root configurations around a genuine 226

Zhang, Yongxian

All ranks and all field palettes. In an actual SRG(99,14,1,2), retain at most one genuine one-negative-cap 226 field per direction (z,e), where z is its zero common neighbor and e its unordered positive pair. Let g be the retained population and H=8316−g. This makes no claim that directions are independent, that repeated fields can be counted twice in g, or that a full configuration is impossible.

The physical 14 neighbors of z fall into seven mate pairs. There are 84 possible directions e through z: two sites in distinct cells. Every such e has a second common neighbor h_e besides z, outside its closed neighborhood. The hats h_e run through all 84 external sites bijectively. For an occupied e, the [all-rank signed deck](https://github.com/mxym/math/commit/366ba298d06bf49d1ee17243a10a9973776aab1e) gives four distinct negative near roots X_e, one in each of four of the five cells disjoint from the cells of e. Each is an isolated negative: all of its fourteen actual neighbors are zero in this field.

Take j=2,3,4 and a subset Y of X_e of size j. The j+2 roots of e union Y lie in distinct mate cells. Call this marked configuration full if every pair in those roots has a retained actual mother at z (including e itself); call it near-full if at most one direction is missing. The mark is the original pair e; reusing a physical mother at another center is impossible when retained as e because its zero cap is unique. Different marks or root sets are still counted separately, not as disjoint families.

Let h be the number of missing directions at z. The following are simultaneous lower bounds on the respective **numbers** of marked configurations at this z. No claim is made that the minima in different columns occur on the same family.

| h | 2 beside e, full | 3 beside e, full | 4 beside e, full | 4 beside e, near-full |
|---:|---:|---:|---:|---:|
|0|504|336|84|84|
|1|398|192|23|83|
|2|298|84|2|33|
|3|216|24|0|12|

Consequently, writing M5 for all full five-root configurations and M6' for all near-full six-root configurations, both with their mark, one has

    M5 >= 9504 - 24 H,       M6' >= 4752 - 12 H.

Indeed each row bounds these below by 96−24h and 48−12h; for h≥4 the right sides are nonpositive. Thus g≥7944 requires **at least 576 full marked five-root configurations**, and separately at least 288 marked six-root configurations with fourteen or fifteen actual 226 directions. The ten mothers of each full five-root set are distinct. In the marked field their five root signs are (+,+,−,−,−) in that order. Nine of their ten negative caps are zero in the marked field, since every pair except e contains an isolated negative. The remaining cap h_e is a genuine negative in the marked field. In particular, forbidding this single complete ten-mother shape throughout one graph would give g≤7920; we do not assume or prove that its exclusion has been achieved.

There is a second, less-demanding witness: each occupied e has six distinct candidate target directions f entirely in X_e. A fixed missing f can spoil at most forty source marks at its z, since e has two roots in distinct cells among the other five. Hence at least 6g−40H directed (e,f) targets are actually occupied, and at least g−20H distinct source marks have five or six occupied targets (each remaining source costs at least two missing incidences). This gives 32784 directed pairs and 504 source marks at g≥7944. The targets' positive roots all belong to the same four independent sites X_e. Their neighborhood union has size 47: z, four near mates, and 42 distinct hats incident to X_e (four times twelve minus six). All 47 are zero in the marked field. In each target the fifteen distinct negatives touching its positive pair are in this very same zero set: there are eight at each positive, with the negative cap counted twice. Thus the targets share a real graph restriction; they are not five unrelated pair tests. These figures are not to be added to M5 or M6'.

**Exact check.** Run `python3 -IB verify.py` (standard library only). For 0 to 3 holes, the actual set H_z of missing *unordered* near pairs has respectively 1,1,5,19 types. To regenerate without assuming a geometric automorphism of the graph, extend every canonical set of h−1 holes by all 84 possible new pairs. Canonical coding permutes the holes and independently flips their endpoint order, normalizing the first occurrence of each mate cell and its sign. Two codes agree exactly when the configurations on the bare seven mate cells are isomorphic. This renaming is only bookkeeping: no two distinct actual graphs are identified as possible extensions. For pricing a retained e it is a distinguished first pair in the code. For each such rooted pattern try every one of the 80 choices for X_e (choose four of five cells and one end each), then literally test the pairs of all 2-, 3- and 4-subsets. Minimize each local count over X_e separately, sum across the retained e, then minimize over the hole patterns. Allowing these independent minima enlarges the domain, so the result is a lower bound on all actual common graphs. Additional checker columns distinguish complete Y alone from complete e union Y. No prospective matter such as realizability of a candidate, primal numerical feasibility, or an as-yet-unverified field lookup enters.

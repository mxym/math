# The retained one-edge-341 debit is at most two, and only an edgeless, path-free 125 can need two

Zhang, Yongxian. Scope: the two rank-38, fourth-branch genuine-125, no-230 supports for the retained ledger. Individual physical marked-key observations in §1 do not require the rank or the palette. This does not close either support.

Use the signed unit 125 notation and the refund definition of `2026-12-27-full-path-refund` (22d3cbc1d06f913acaa873ad3d3c5768c3d7f70a). The positive shore has seven vertices and induces a matching of size a; the negative shore has eighteen vertices and is a union of isolated vertices, edges and h disjoint three-vertex paths. Write M_ah for the population with this a,h; allowed (a,h) are 00,10,20,01,11,21,12,22. B counts clean square keys (nonadjacent positive pair with two negative common neighbours, at least one isolated in the negative shore); rho is the sum of numbers of gates at such a key supplied by a negative-negative edge whose common cap is one of its two positives. The existing checker counts these via `parseK` in the retained-net341 package. For each field remove the entire allowed joint family of its incoming tight-Fano keys, leaving b',rho', and write j=max(0,theta_ah−2b'+rho'). Theta is 4 for h=0 and is respectively 6,5,5,8,6 for 01,11,21,12,22. In every case b'≥2; the published complete replays also prove j≤c where c counts negative isolated edges with positive cap and two nonadjacent blind positives.

## 1. Clean negative witnesses

Counting the edges between the two shores by the two ends gives 42+2a=36+2e_N. Thus e_N=3+a, the number of isolated edges is 3+a−2h, and the number of negative singletons is 12−2a+h. Of the 42−a common-neighbour slots for the 21 unordered positive pairs (one for adjacent pairs, two for nonadjacent pairs), the negative vertices occupy
sum_{v in N} binom(2+deg_N v,2)=30+4a+h. This follows from the degree histogram (n0,2(e_N−2h)+2h,h), not an independence argument. At most a negative singletons see an adjacent positive pair; a singleton on a nonadjacent pair that is not fully witnessed consumes a distinct one of the 12−5a−h missing slots. Therefore at least 2a+2h singletons witness completely filled, nonadjacent positive pairs, and each creates a clean key.

For a clean key Q let s_Q be the number of singleton witnesses (one or two). If two, rho_Q=0. If one, the other witness can normally contribute at most one cap. The only possible failure of 2−rho_Q≥s_Q is a three-path center whose two negative edges both pay caps. Each edge has just one triangular cap by lambda=1; the two positive caps must differ, since otherwise their center and that positive would have two common neighbors. This single pair of caps fixes Q, so there are at most h exceptional Q. In particular 2B−rho≥2a+h, and for **any** subset of retained keys rho'≤b'+h. The h is an upper allowance, not an assumed payment.

## 2. Pointwise retained debit

When h=0, j≤max(0,4−b')≤2, with equality requiring both b'=2 and rho'=2. For types 01,12,22 the c bound gives respectively 1,0,1, since c≤3+a−2h. For 11 use b'≥5 from the full-path refund proof and rho'≤b'+1 to obtain j≤1. For all a=2 recipients without any deletion, §1 directly gives j=0 since theta=4+h. For actual Fano-contact recipients with a>0, use the exact old-theta classification `net.cjs:coarse` at 0265d15fb4c0ef988e2324fd77984a84bcdf193d. Among all 18,672 receptor signatures precisely nine with a>0 or h>0 can have old theta above the conservative retained charge; all nine are a=1, either h=0 with retained charge ≥3, or h=1 with charge ≥4. No a=2 occurs. The only old theta changed since this check is at a=0,h=1, for which the c bound above is independent of theta and is at most one. Thus a=2 pays zero also after deleting. Likewise all h=2 pay zero (a=1 has c=0). Tight B=2 sources never lose a shared key by the tight-tight Fano exclusion.

The accompanying checker recomputes all 371 canonical B=2 cores from the pinned published generator. Exactly indices 353,358,363,365 have two caps (all a=h=0). For B>2, j=2 necessitates h=0,b'=2 and a donor deletion, hence the 507-source coarse roster, derived from all 18,672 incoming canonical signatures. We recompute the upper debit min(c,max(0,4−minNet)) for all these. Only 202 canonical geometries survive, all a=h=0; by B=3,4,5,6 their counts are 9,153,37,3. These are *possible orbits*, not 202 actual fields and not feasible completions. In particular no 10 source can attain two. Default replay regenerates the whole receiver catalogue, rechecks the nine exceptions and proves the counts. Optional atlas replay may reuse the already regenerated 507 roster; it omits the independent nine-case recomputation.

## 3. Actual global reverse price

Let P2 count physical fields with j=2, not signed orbit representatives. Put A=sum M_ah, E=sum a M_ah, A2=sum_h M_2h, J=sum j. For any known family of I00 distinct actual type-00 fields having b'≥3,
```
J ≤ A−A2−M12+P2,     P2 ≤ M00−I00,
J ≤ 2A−E−M01−M12−I00.
```
Indeed a=2 and h=2 give zero, all others pay at most one except the extra coin at P2; E=A_1+2A_2. This holds with I00=0 unconditionally. If an independently proved retained angle-one invoice family is available, take I00 to count its distinct 00 fields (not all angle-one marks). A raw B≥3 theorem alone does not warrant such a subtraction. There is no double charging of the Delta refund.

The published lower ledger in the full-path refund proof therefore forces the sum of actual retained close-pair cover numbers to satisfy
```
2 sum_Q tau'_Q ≥ 2A+E−49896+3M01+M11+M21+5M12+2M22+6 prism+I00.
```
This is a **necessary** demand, not a numerical contradiction. E is the genuine positive-edge stock, 344·693·atom772, on these supports; see d0025f380a48ca4588ce92fcee54ee2ab9e19374. An upper bound on tau' and/or more physical stock is still necessary.

## Reproduction

Run `node verify.cjs /path/to/research/conway-99/progress` (Node standard library; serial, default full). It pins both historical executables by Git blob id. A fast second-stage replay is `node verify.cjs /path/to/progress --atlas /path/to/refund-angle-one-atlas.b64`. Use `--atlas` only with the exact cached canonical 507 roster; its SHA and size are checked via Git blob id. The complete 18,672-recipient default does not require the cache.

# A two-ended 016/Hoffman collision costs one oriented, specially marked genuine 028

Zhang, Yongxian

Let b be a genuine 337. At its two positive roots p,q suppose the selected neutral anchors u,v are true 016s and both mixed fields are Hoffman endpoints:
[
 u+b-d_p=-1_C,\qquad v+b-d_q=-1_D.
]
Here C,D are actual 22-cocliques, not restricted to native classes. Nothing is assumed absent. Use the already established two-ended lemma at 8ae8e07: C∩D has size eleven; u and v have opposite signs at p,q, u(p)=v(q)=1 and u(q)=v(p)=−1, there are no other opposite overlaps, and at r=11 the number of same-sign sites is zero. In particular their whole support intersection is precisely {p,q}.

**Uniqueness of the short summands.** Any fixed actual vector e of square 28, including a nonnative one, has at most one unordered decomposition into two ordinary 016s. The proof in research/conway-99/progress/2026-12-21-norm16-long-sum-and-unit028-marks.md shows that two decompositions at square 28 would force all four cross products to be 7. For completeness each cross product is ≤8 by the 016 difference bound; if f·h=8 for different decompositions f+g=h+k=e, the 016 f−h would have three distinct dot-eight partners f,−h,k because (f−h)·e=0. This is impossible on the surviving C8 deck. All cross products are therefore ≤7, and the two involving each summand add to 14, forcing equality. But the unconditional theorem “A bound on the overlap of two norm-sixteen vectors” in research/conway-99/unpublished-neighbor-sieve/norm16-packing.md specifically excludes product 7 at every rank, even when 018 is admitted. This strengthens the conditional reading of the boundary case in the former paper. The two sign orientations of the fixed *target* are not being identified at this step.

**Reconstruction.** Map b to the signed e=u+v. The two cancellations and no others give a true unit 028 with seven private positive sites from each summand and seven private negative sites from each. The unordered signed summands are recovered by uniqueness. Their two overlap sites are the roots, and their signs recover the root assignment: the summand positive at a given cancellation is that root's anchor. Interchanging the names u,v simply swaps p,q. The signed true 022 vector
[
 1_C-1_D=d_p-d_q-u+v
]
is now determined, including sign after naming the two summands. The unconditional coclique-difference Sidon theorem (research/conway-99/unpublished-neighbor-sieve/shared-norm-18/global-coclique-sidon.md) recovers the ordered physical C,D from its nonzero signed difference; finally b=d_p−u−1_C. Thus each *oriented* e accounts for at most one b. With all orientations forgotten it accounts for at most two, not one. The reverse target −e is the companion switched field when both reconstructions count. This is a price for the selected sources before any further degree weighting; it does not exclude an unrelated carrier of the same e and does not count general non-Hoffman hits.

**Cheap physical eligibility.** The roots p,q are nonadjacent. At each cancellation its four opposite-shore neighbors from each summand survive in e with opposite output signs. None was the other cancellation by nonadjacency, and there are no common support sites other than these two. Hence p,q are two distinct exterior sites of e, both of height 4. Each 14-shore of e has a bipartition into seven and seven independent sites inherited from the two 016s. Let E be the number of internal edges on each shore, W the sum of the two shore wedge counts, and h(x) the number of neighbors in either shore at a zero x. The unrestricted counts in research/conway-99/progress/2026-12-21-last-six-native28-edge/README.md give sum over the 71 zeros of (h−1)(h−2)/2 = 29−5E−W (sum h=140−4E; sum binom(h,2)=98−9E−W). Each height-four root contributes three; every other summand is nonnegative even at h=0. Therefore 5E+W≤23 and E≤4. The two roots and the two summand signs are actual sites, not labels on a quotient.

If M counts these two-ended true 337s, then
[
 M\le \min\{154J_{11},\ 77 N_{022,\mathrm{ind}},\ N_{028,\mathrm{eligible}}\}.
]
J_11 counts unordered actual 22-coclique pairs meeting in eleven; N022,ind is the directed independent-shore 022 stock; N028,eligible counts *directed physical* true 028s satisfying the above (or stronger) eligibility. The terms are alternative upper bounds on the same quantity, not additive. No assumption on rank or missing families is used here.
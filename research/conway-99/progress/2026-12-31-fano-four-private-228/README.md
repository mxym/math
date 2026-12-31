# The four private roots of a cheap Fano square form a path

Zhang, Yongxian

This is a rank-free physical statement for every SRG(99,14,1,2). A pair of unoriented Fano axes of absolute product four shares a unique alternating square. Following the [two-bank classification](https://github.com/mxym/math/commit/2c9a1a4a8ecf9faa51cebcf322c382a3a8694e58), call a pair cheap when its blind sets are disjoint, heavy when they meet in five. On each axis there is a unique private root of each sign that touches none of the square. For a cheap pair the four private roots induce **exactly P4**; for a heavy pair they induce no edges.

Write m4 for the total number of pairs, d for the heavy count. Let G228,1 count genuine 228 labels with an isolated edge plus an isolated vertex among their three positive sites, and let G230,0 and G230,1 count genuine 230 labels whose four positives have exactly zero or one internal edge. Then
~~~
2(m4−d) ≤ G228,1,       m4+d ≤ G230,0,       m4−d ≤ G230,1.
~~~
In particular if 228 is absent every absolute-four pair is heavy. Combined with the separate three-heavy-square exclusion this gives at most two axes through any square at rank 38 without 228.

**The four privates.** Write the aligned Fanos as f,g, let a,b denote the private positive and negative roots of f, and c,d' the corresponding roots of g. The same-arm pairs ab and cd' are nonedges, by binary Fano incidence. For a heavy pair every private root is blind for the other arm. For a cheap pair a is adjacent to d' and b to c: these are the respective unique internal edges on the two ten-shores of z=f−g, by the two-bank theorem. The only undecided edges are ac and bd'.

Set E={a,d'}, D_E=d_a+d_d', Y=D_E−z, where d_v=3e_v−Ae_v. As E is a positive edge of z, D_E²=36 and D_E·z=14, so Y is an integer charge-two field of norm 28. It is unit: a positive double would give after subtraction of its station a charge-one field of norm at most 28+23−2(14+4)=15; a negative double would give after adding its station a charge-three field of norm at most 28+23+2(−14+4)=31, below the charge-three minimum 33. Its sum is −22, so its positive shore has exactly three sites. Both a and d' have value 2−1=1.

Every further positive must be a negative site of z avoiding both endpoints of E. On z's negative shore are the five residual negatives of f and the five residual positives of g. Four ordinary f-negatives all touch a, and four ordinary g-positives all touch d': each private root has four opposite neighbors in its own Fano, none central and none private. Thus the third positive is precisely one of b,c. The other must touch E. As b avoids a and c avoids d', exactly one of bd',ac is present. Together with ad' and bc these edges give P4. The third positive of Y avoids E, so Y's entire positive graph is precisely E plus an isolated site.

**Inverse and the two 230 shores.** The sign of the charge-two field Y is fixed by its charge. Its unique positive edge recovers E and then the oriented difference z=D_E−Y. The two original Fano axes are precisely the lines having absolute product 10 with z (each other line has absolute product at most 8). Repeating from −z gives a different Y, since the oriented difference is recovered exactly; two different original unordered pairs can never share a receipt. This proves the 228 bound.

The two [unmarked 230 receipts](../2026-12-31-fano-230-unique/README.md) for this same pair have four positives: the selected diagonal of the central square and the two equal-sign privates of the opposite sign to that diagonal. The diagonal has no edge to those privates, and is itself independent. A cheap pair has exactly one of its equal-sign private edges, so one of its receipts is edgeless on the positive shore and the other has one edge. Both receipts of a heavy pair are edgeless. The global uniqueness of those 230 receipts proves the other two bounds without sums over a fixed square.

**Replay:** `python3 -IBu verify.py` checks all completions on the four named sites, both signed 228 receipts, the two 230 positive shores, and the integer costs.

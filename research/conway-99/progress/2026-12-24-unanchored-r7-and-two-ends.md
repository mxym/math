# Mixed-face improvements to the cross-root baseline ledger

Zhang, Yongxian.

## No radius-seven debit at an unanchored baseline

This applies in the full four-family ledger or in either of the 026-trimmed ledgers of 1f342b86 and 98ba1d11, but not for arbitrary deletions that remove the last neutral at a slot. If two true 337s b,c share an actual slot (p,Q) and have r=7, their Fano difference is zero on the closed star of p. If the positive pairs coincide this is impossible by the same-positive real-slot obstruction (the Fano 121-switch has neither positive root blind; see the historical midpoint proof restated in 3dec5e69). Otherwise let I be the Fano blind 15-set (which contains p), D its difference shore on which c−b is positive, E the other shore, and C=I∪D its Hoffman 22-set. As in f004aefd/fcb4caa3, z=b+1_C=c+1_{I∪E} is charge one of cost 35. It has its unique double +2 at p. Since C is independent and contains p, on N(p) we have z=b. Put u=d_p−z. This is the opposite of the genuine neutral 026 from the blind-root lift, in the convention with u_p=+1. On Q it equals −1 and on all ten other neighbors it equals zero. Thus p has no positive neighbor in u and its four negative neighbors are the prescribed independent Q: u actually anchors the very same slot. The two existing trims only remove an affected 026 record where a retained 016 or 018 already exists at that slot, so the anchor is still present. Consequently every unanchored short receipt in the cross-root basis has r≥8 even on mixed faces; no separate 135, 026 or Fano-direction allowance for r=7 may be charged there.

## Two-ended actual comparisons throughout the mixed faces

For this purpose choose a second, different cross-root basis: reserve the 337 baselines at ALL 337-occupied slots by the unanchored component construction, ignoring any neutral record in this baselining step without deleting it from the original slot ledger. If a component is a tree there is no leftover field. This yields a set C_0 with at least b_2−55,440 fields, all with two nonidentical true 337 baselines, and globally distinct physical unordered comparisons. Do not add this comparison set numerically to that of the earlier separately chosen mixed/337 basis. The short-turn supply below concerns this one independent selection. It applies without assuming any of 016,018,026 absent.

The shortage B−b_2=b_1+b_0 is at most the number b_1+2b_0 of bad positive endpoints. Per the 026/bad-337 triangle transport, this is no larger than Σ_u c(u), where u runs over oriented genuine 026 fields and c(u) counts their negative-shore edges with zero triangle cap. Write I_-(u) for the number of isolated vertices on that same 13-vertex negative shore, e(u)≤4 its edge count. Each actual r=7 chosen comparison is between different positive pairs and maps injectively to (u,p), with p one of those isolated negative sites of u, by the blind-case fcb4caa3 inverse (its sign u=z−d_p, opposite to the positive anchor used in the paragraph above). Thus the bad-end shortage AND the number of eligible r7 comparison invoices jointly are at most
```
  Σ_u [c(u)+I_-(u)] ≤ 13N026 .
```
Indeed c(u)≤e(u), and any simple graph with at most four edges uses at least e(u) incident vertices. Each short unordered source pair is used at just one slot by this basis, so no extra occurrence multiplier appears. More sharply, every oriented u with e(u)>0 saves at least one. For e≤4 equality c+I_-=13 with e>0 would force c=e and every nontrivial negative component unicyclic (or an excess component cancelling a tree, impossible for a simple graph of this size). A triangle would have its own negative cap rather than zero. A remaining cycle must therefore be a 4-cycle, with no other edges. But its four negative vertices each have positive degree six by the field equation and their internal degree two. Their opposite pairs already share both negative common neighbors, and adjacent pairs have at most one common positive; thus four six-sets of positive neighbors would have union at least 24−4>13. This excludes that cycle. Consequently one may use 13N026−N026[e>0] as the combined upper cost, or the literal physical sum if known. Across both orientations the e is the same.

Treat also every endpoint of an actual comparison with r>k as bad, paid by its rooted H; each such key is used at most once independently of the number of other decompositions. If M_[8,k] denotes the number of b in C_0 with BOTH actual comparisons in the indicated interval, then
```
  M_[8,k] ≥ B−55,440−13N026+N026[e>0]−J_>k .
```
Here low r=7 is explicitly removed even at naturally anchored slots; the two genuine comparator baselines at the different ends are distinct. C_0, M_[8,k] are physical populations in the one selected basis, not a sum of endpoints or an estimate of R−B.

At rank 38 and k=27, J_>27≤1782. The old rank-38 demand plane 1d267624 gives, without palette restriction,
```
  M_[8,27] ≥ ceil(32457.5−15N016−(65/4)N018−(111/8)N026) ,
```
even before including the e>0 saving. On the newly nonempty-neutral territory N016+N018+N026=44 this is at least **31,743 distinct central fields**, each using two genuine physical comparisons. Its coarsening by total oriented neutral population stays strictly positive up through 1,997. The lower endpoint 44 is a proven necessary count, not a claim that such a graph or a mark population of exactly 44 exists. For k=25 the exact 138-coordinate certificate f5bc9596 additionally gives
```
  4 M_[8,25] ≥ 26,884,488−299B−4576N016−4944N018−318N026
                 +1421(2772−G121)+2998(G222−G014)
                 +4N026[e>0]+8H11+24H12 .
```
Negative numerical estimates are simply vacuous. The displayed Hoffman terms use the actual H11/H12 inventories from the joint r27/r26 reserve; they may be omitted. These are remaining-face necessary conditions, not a numerical exclusion.
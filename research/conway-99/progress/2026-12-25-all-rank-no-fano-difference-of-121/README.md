# At every rank, the difference of two true 121 fields is never a Fano

Zhang, Yongxian

**Theorem.** Let c,c' be two true 121 fields on a hypothetical SRG(99,14,1,2), both oriented to have sixteen positive and five negative sites. Their ordinary squared distance is not 14. This holds at every rank, with no palette hypothesis and no assumption about whether their unique negative edges coincide.

In particular the terminal 028 fiber used for co-positive 337 exchanges on the rank-38 seven-family face has **no radius-seven pair of records**, since differences of its associated true 121s equal those of the records. This removes every genuine five-record distance table containing 7, including the two additional native matching-shore possibilities with upper triangles (8,11,8,10,8,10,11,10,7,10) and (10,8,11,8,8,8,11,10,11,7). It does **not** prohibit radius-seven exchanges of 337s in general and does not close the branch.

## Two 121 shapes on a Fano support

A true 121 c has (A+4)c=2·1, sixteen independent positives, and five negatives spanning one edge. A positive site sees two negatives. A negative sees six positives if free and seven if it is an endpoint. These follow from the [unit-field structure](../2026-12-20-unit-26-37-transport.md). In particular an endpoint sees **one positive in common** with its edge mate and **two in common** with each of the three free negatives: its seven positive neighbors each meet just one further negative, and the four available codegree capacities are 1+2+2+2=7.

If F=c−c' has square fourteen it is a signed unit Fano with seven-point independent shores X,Y. Outside K=X∪Y, fifteen blind sites W miss K and form an independent set; each of the seventy remaining sites H has exactly one parent in X and one in Y and has three W neighbors. Both W∪X and W∪Y are 22-cocliques. These standard Fano identities and the rank-free Hoffman inequality c·1_I≤10 for a genuine 121 and 22-coclique I are recorded together in the [physical Fano and 121 lemma](https://github.com/mxym/math/commit/cb2e4e76d926dd084e4f999a42700c6e382b9fd2). No nonnative-axis hypothesis is needed for either identity. For completeness, summing Ac=2−4c over W gives 3 sum_H c=30−4 sum_W c; with sum c=11 this is sum_W c=3 sum_K c−3.

On X, the only possible ordered station pairs (c,c') are (+1,0) and (0,−1). On Y the two pairs are interchanged between records. The records agree outside K, so their equal positive populations imply the same number k of private positive sites on each of their respective shores X,Y. Thus each has k private positives, 7−k private negatives on the other shore, and k−2 **common negatives** outside K. Its sum on K is 2k−7, and its sum on W is 6k−24. In particular
```
6k−24 ≥ −(k−2),      (6k−24)+k ≤ 10.
```
The second inequality uses the appropriate Hoffman coclique, e.g. W∪X for c positive on X. Therefore **k=4**. Exactly two common negatives u,v and twelve common positives are outside K; the sum on W is zero.

## No common positive can see both common negatives

If any common negative is in W, net zero there implies a common positive w also lies in W. The two negative neighbors required by w cannot be private sites of K because w is blind. Both u,v must then neighbor w. But the W negative cannot neighbor the W positive, since W is independent. This is impossible. Consequently **both negatives and all twelve common positives lie in H**, not W.

Every common positive h in H sees one X and one Y parent. They cannot be private positives in either record, by the independence of each positive shore. Hence the X parent is one of the three private negatives of c', and the Y parent one of the three private negatives of c. In each record h therefore sees exactly one private negative in K; it must see exactly one of u,v as its other negative. **None of the common positives outside K sees both u and v.**

If u,v are nonadjacent, all three remaining negatives of c lie in the independent shore Y. The unique negative edge of c therefore has exactly one endpoint among u,v; the other member of U={u,v} is free. They must have two distinct common positive neighbors of c by the exact endpoint/free count above. Neither can be outside K; both must be private positives on X. This is impossible because each of u,v belongs to H and has just one X parent.

If u,v are adjacent, their unique edge is the negative edge in both c and c'. Its endpoints have a common positive in each field. With none outside K, the c-positive must belong to X and the c'-positive to Y, giving two distinct common neighbors of adjacent graph sites, contrary to λ=1. This exhausts the two possibilities.

Run `python3 -B verify.py` for a small exact check of the one-variable field arithmetic, endpoint budgets and both terminal codegree cases. The proof is theoretical; no feasible graph or large enumeration is assumed.

# Exact cost of the bad six-positive 234 fields when 337 is absent

Zhang, Yongxian

Let A be the adjacency matrix of a hypothetical SRG(99,14,1,2). A charge-a field satisfies Ax=−4x−2a·1, has sum −11a, and its cost is its squared norm. All fields called "unit" here have values only −1,0,1. Assume **there is no true 337**. Count G121, G234, U234 at one positive charge orientation. Count unit neutral 026 fields with both orientations; write e_−(u) for the number of edges in the negative shore of u.

Let W* be the set of true 234 fields whose six positive sites induce just a matching and isolated vertices and whose every positive edge has a negative triangle mate. Let W_i count members of W* with precisely i positive edges, 0≤i≤3. Then, at every rank,
```
W_0+W_1+W_2+W_3 = U234−6G121 = G234−22G121;
W_1+2W_2+3W_3 = sum over oriented true 026 u of e_−(u).
```
Of the six excluded fields per 121, three have a positive three-site path plus three isolated positives; three have just one positive edge, whose triangle mate is zero. These are exact counts, not bounds from a raw shell. At rank 38 every Fano switch of 026 lines pays this same W* stock, so in the notation of [the physical inverse bound](https://github.com/mxym/math/commit/f2c29a0cb8a81e8795d18002eee0a9de44ef2ea6), E7 ≤ 9(W_0+W_1+W_2+W_3). The weighted row accounts for the same fields and should not be added as a second independent stock.

The standard site columns are d_i=(3I−A)e_i, of charge 1, and D_T=Σ_{i∈T}d_i; for any charge-a field w, w·D_T=7Σ_T w+2a|T| and D_T²=21|T|+2|T|²−14e(T). We use the [all-rank short-charge and 026 local facts](./2026-12-20-unit-26-37-transport.md): raw charge 1 cost 21 and charge 3 cost 37 are unit; in the absence of 337 every sign of a true 026 is a matching plus isolated vertices, with each edge's triangle mate in the opposite sign. Every 121 has five positives inducing one edge and three isolated points, and sixteen independent negatives.

## All failures of W* are classified

A true 234 w has six positives, 28 negatives. For any triple T the charge-one field g=D_T−w has
```
g²=91−14(e(T)+Σ_T w).
```
A triangle of three positives would give cost 7, impossible even by |Σg|=11. Thus every failure is witnessed either by three positive sites forming a length-two path, or by a triangle of values (+,+,0). In either case g has cost 21, so it is a true 121.

For a three-positive path, g has values (1,0,1) on its path ends, middle and end; for the (++0) triangle it is (0,0,1) in the order indicated. At every outside station y one has g_y=−w_y−|N(y)∩T|. Hence each other positive of w is disjoint from the entire neighborhood of T (or g_y≤−2), and it belongs to the independent negative shore of g. In the path case those are the only two positive edges; neither mate can be zero, because applying the triangle argument to such an edge would require the third positive of the path not to touch the triangle. In the (++0) case it is the only positive edge. Thus a bad w has a unique marked, unordered T.

Conversely the two positive ends in a 121 marking (1,0,1) at a path must be isolated *in its whole positive shore* in the image, or one of their positive partners would be outside T yet would force w to have a negative double. Equivalently this follows directly from the complete common-neighbor count below. A positive 121 endpoint of its unique edge sees seven negatives; a positive isolated site sees six. Each negative sees exactly two positives. The pair of positive endpoints shares one negative neighbor and each endpoint shares two negatives with each of the three isolated positives, saturating 1+2+2+2=7. Each pair of the three isolated positive sites shares precisely one negative neighbor (the residual three pair multiplicities have all degrees two). Its other common neighbor is zero, since no positive sees two isolated positives. Thus there are exactly binom(3,2)=3 triples which can reverse the three-positive path, one for each pair of isolated positives. For triangles (1,0,0) of a 121, the neighborhood of a positive site splits into seven disjoint edges. The negatives are independent. At an isolated positive, six negative neighbors use six of the eight zero neighbors as partners, leaving one zero-zero pair. At an endpoint the seven negative neighbors exhaust all seven partners, leaving none. There are exactly three triangles, one based at each isolated positive.

For either of the six marked 121 triples define w=D_T−g. Its charge is 2, and direct substitution gives cost 34. On T the values are the advertised (1,1,1) or (1,1,0); at an outside site w_y=−g_y−|N(y)∩T|≤1. Any coordinate ≤−2 would yield w+d_y of charge 3 and cost at most 37; if the coordinate is −2 the 37 field is a true 337, excluded here, and if it is ≤−3 its cost is at most 23, below |Σ|=33. So w is a true 234. This proves the six-to-one census in the sense of three distinct fields of each kind per 121. Distinct marked triples cannot produce the same w, since the bad witness is unique and then recovers the full 121. The raw-to-unit correction U234=G234−16G121 here is [the exact station inventory](https://github.com/mxym/math/commit/6341de19b9701d0b7975eb8bfef389bcd428c185).

## All positive edges of the good fields use the one actual 026 inventory

If w∈W* and p,q form a positive edge, set u=w−d_p−d_q. It is neutral of cost 34+36−44=26. At p,q it is −1. The unique common neighbor, originally negative, becomes +1; other old positives have no edge to p,q, and all remaining exterior sites increase by at most one. Thus u is true 026 with a marked negative edge.

Given any oriented true 026 u with negative edge p,q, set w=u+d_p+d_q. Its charge is 2 and its cost is 26+36−28=34. The endpoints become positive and the unique positive mate becomes negative. Other old negatives avoid p,q by the matching property. Every other surviving positive is an old positive nonneighbor of both endpoints. They still induce a matching. The original negative triangle mate of each edge among these survivors is distinct from p,q and touches neither of them, again by the old negative matching, so remains negative. Thus w∈W*. The two maps are inverse. In particular this gives the second row without a factor for ordering the marked edge.

Finally, in the 026 Fano switch giving the field w of the cited multiplicity-nine theorem, every positive of w is simultaneously negative in the two 026 sources and lies in the Fano's visible layer. For a positive edge its unique triangle mate must be positive in *both* original 026s. It cannot lie on the Fano support (where the sources differ) or the blind set (where neither is positive). It is therefore also visible and is negative in w. Every such receipt indeed lies in W*.

**Two additional local facts.** At a zero site x of a W* field the number of positive neighbors is at most three: four such leaves are independent (a positive edge already has a negative mate), so with center x they induce K1,4. For its five sites T, D_T−w has charge 3 and cost 105+50−56+34−2(28+20)=37, a forbidden true 337. Also the sum of *all* positive-edge flags of true 234 fields equals the weighted W* sum plus 9G121; the bad paths and bad isolated edges account for that nine. The corresponding equality on raw +1 edges and raw 026 −1 edges is just the direct marked-edge translation and is not an independent native constraint.

No entire rank, and no full 026 distance layer, is excluded by these equations.
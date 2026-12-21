# In the triangle-free \(337\) population, PNZ prism reversals form rooted matchings

Zhang, Yongxian

Work in a hypothetical SRG\((99,14,1,2)\), graph-wide or in one fixed marked extension with its eligible fields. Assume no true \(026\), no true \(121\), and that the negative shore of every eligible \(337\) is triangle-free. Count oriented raw fields. In the notation of the [PNZ halo inventory](2026-12-21-337-040-pnz-halo-inventory.md), we prove
\[
G040-156\,U121\ \ge\ T_-+\frac{55}{2}B-\ell\ \ge\ T_-+\frac{53}{2}B
\ \ge\ \frac{115}{2}B .
\]
Here \(U121=0\) by the hypothesis; it is retained to identify the same normalization and prior budget. This is a necessary inventory bound, not a contradiction. The \(109B/2\) bound from the earlier note remains valid without the no-\(121\) hypothesis.

Use \(D=3I-A\). Fix an eligible \(337\) field \(b\) with positives \(p,q\), and the four old exclusive zero neighbors \(Z_p\) of \(p\). They are independent, and for each \(z\in Z_p\) the unique mate \(n_z\) of \(z\) in the link matching \(N(p)\) is negative in \(b\). The two old roots have two common negatives and no common zeros. Write \(T_z=\{p,z,n_z\}\), and \(f_z=b-D1_{T_z}\). These are the old PNZ halos. We only consider the halos with \(n_z\not\sim q\), equivalently with no positive double.

## Arrows from the two triangle reversals

Suppose \(f_z\) has a positive-single triangle \(S\). The other old root \(q\) cannot be in \(S\), because its \(f_z\)-positive-single neighbors belong to the independent old \(Z_q\). In fact every vertex of \(S\) is an old zero outside the old \(T_z\) and contacts \(T_z\) once. An exterior vertex meets a triangle at most once, so these three contacts are a perfect matching between the triangles. Write \(a\in Z_p\) for the contact of \(p\) in \(S\) and write the other two vertices as \(\beta_{za},\gamma_{za}\) with exactly the following two parents each in \(N(p)\):
\[
\beta_{za}:\{z,a\},\qquad \gamma_{za}:\{n_z,a\}.
\]
Indeed both are outside \(N[p]\) (they already meet \(z\) or \(n_z\) in the old triangle), so have exactly two neighbors in \(N(p)\). These labels uniquely identify the far sites when they exist: each indicated pair already has common neighbor \(p\), and is nonadjacent since its members are in different \(p\)-link axes. The new true \(337\)
\[
b_{za}=D1_{Q_{za}}-b,\qquad Q_{za}=T_z\sqcup S,
\]
is obtained by reversing \(f_z\) and shifting on \(S\). Since \(q\) misses \(T_z\) and has value \(+1\) in \(f_z\), it must also miss \(S\), else \(b_{za}(q)\le-2\). The induced \(Q_{za}\) is a six-vertex prism with nine edges. The old \(b\)-sum on it is zero, so \(b\cdot b_{za}=36-37=-1\).

There is at most one such \(S\) for each halo. Two negative-single triangles in \(-f_z\) are disjoint (an edge has a unique cap; if they met only at one vertex then adding the station of one would change that common vertex to zero, but its paired other two negative neighbors become \(-2\), contrary to unit \(337\)). If disjoint, shift on one; adjacency to the second would create a double, while nonadjacency leaves the second negative triangle in the new \(337\), impossible. Thus put a single arrow \(z\to a\) whenever \(S\) exists. There are no loops. Each arrow has an old independent zero \(z\) as source and exactly the labeled far pair written above.

## No two arrows meet

Suppose first that two arrows have the same target \(a\), but different sources. Remove the common two vertices \(p,a\) from their two prisms. Each moving four-set is a square on its two source-axis vertices and its far pair, and the sets are disjoint. The two moving sets are anticomplete: a near–near edge across different \(p\)-axes is impossible, a cross near–far edge is excluded by the parent labels, and the two far pairs are distinct link axes at \(a\) and hence have no edges across them. The same-source case is already impossible.

For two successive arrows \(z\to a\to w\) with all three seats different, again remove \(p,a\). The first moving four-set is a square; the second is a triangle with one pendant vertex (its near \(n_a\)). They are disjoint by the parent labels and each has four edges. There are no cross near–near or near–far edges, by the \(p\)-link matching and the parent labels. In the first far pair both sites are \(a\)-neighbors and are paired at \(a\), so neither can meet the second \(\beta_{aw}\) which is also in \(N(a)\). The second \(\gamma_{aw}\), outside \(N(a)\), can meet at most one of the first far pair because their edge already has cap \(a\). Thus the number \(\epsilon\) of cross edges is zero or one.

Both cases give squared difference \(56+14\epsilon\) of the two new \(337\)s: use \(D^2=21I-7A+2J\) on the signed difference of the moving four-sets. Their dot product is \(9-7\epsilon\). The neutral field \(c=b+b_{za}+b_{a'w'}+\mathbf1\), where these denote the fields of the two arrows under comparison, has squared norm \(8+2(9-7\epsilon)=26-14\epsilon\), since both new fields have dot product \(-1\) with \(b\). Norm \(12\) is impossible even without invoking a classification. A magnitude at least two would shift to charge one up to sign and cost at most 7, below the absolute-sum bound 11. Otherwise the neutral vector has two six-point shores. Each positive meets at least four negative points by its eigenrow and they would witness at least \(6\binom42=36\) pairs in the negative shore, more than the \(2\binom62=30\) permitted by codegrees. A raw norm \(26\) with a coordinate of magnitude \(d\ge2\) shifts by the appropriately signed station to charge \(\pm1\) and norm \(49-14d\). If \(d=2\), the shifted cost-21 field is unit: in charge +1, a positive double could shift to neutral cost at most 12, and a negative double to charge two cost at most 20; charge −1 follows by negation. It is therefore the excluded true \(121\) (up to sign); if \(d\ge3\) it lies below the charge-one floor. Thus the norm-\(26\) vector is a true \(026\), also excluded.

Finally consider a reciprocal pair \(z\to a\) and \(a\to z\). The prisms share \(p,z,a,\beta_{za}=\beta_{az}\), the last equality by the parent label. The moving sets are the two disjoint edges \(\{n_z,\gamma_{za}\}\) and \(\{n_a,\gamma_{az}\}\). There is no cross near–near or near–far edge by their parent labels. The two \(\gamma\) sites cannot be adjacent either: they both neighbor the common \(\beta\), but the edge from \(\beta\) to \(\gamma_{za}\) already has its unique cap \(a\). The signed station difference at \(\gamma_{za}\) is then \(+2\). Yet in its own switched field \(b_{za}\) this site has value zero (it lies in the prism on an old zero, where the prism station sum is zero). This forces value \(-2\) there in the reversed-arrow switched field, impossible.

The arrows are consequently a matching on the four vertices \(Z_p\). Over all \(b\) and both roots, the number \(A\) of these arrows is at most \(4B\). This counts all halos with exactly one negative double and no positive double which possess a positive-single triangle.

## Additional, disjoint halo reversals

Retain the same old union of size at least \(T_-+(31/2)B\) from the earlier PNZ note, taking the \(156U121\) allowance on the left. Use its complete overlap ledger: adjoining all \(8B\) halos loses at most \(\ell\); adjoining their reversals in the two-double profile adds at least \(\sum_b e_{HZ}(b)-\ell-2J_4\) distinct vectors. Here \(e_{HZ}\) is the number of companion edges between a common negative and an exclusive zero, \(\ell\) counts old productive companion leaves, and \(J_4\) counts old companion four-paths with common negatives at both ends.

Adjoin now the reverses of the one-negative-double, no-positive-double halos **without** a positive-single triangle. Their number is
\[
8B-\sum_b e_{HZ}(b)-A .
\]
They have no negative double and exactly one positive double; this separates them from the forward halos and the two-double reverses. They have no negative-single triangle, by choice. They are disjoint from the old forward companion lifts, which all have a negative double, and from old reverse companion lifts, since the forward PNZ halos and forward companion lifts are disjoint. As in the prior PNZ proof all other old reversals here are reversals of companion lifts.

In total the extra over the old union is at least
\[
16B-A-2\ell-2J_4\ \ge\ 10B .
\]
For the final inequality use \(A\le4B\) and \(\ell+J_4\le B\): a productive old leaf is unique per \(b\) by the earlier productive-leaf bound, and a two-common-ended four-path uses both common negatives in its component and leaves neither available for a productive leaf in that same \(b\). The earlier \(T_-\ge31B\) in the globally triangle-free case completes the count.


## Two already-accounted templates delete extra target seats

A productive companion leaf \(h-z-w\), with \(z\in Z_p,w\in Z_q\), and far-zero cap \(s\) of \(zw\), gives the [old leaf reflection](2026-12-21-337-productive-leaf/README.md) \(b_L=D1_{Q_L}-b\) with
\[
Q_L=\{p,q,h,z,w,s\},\qquad b\cdot b_L=6.
\]
There are eight edges: the triangle \(pzh\), the edges \(qh,qw\), and the triangle \(zws\). The seat \(z\) already cannot be an ordinary source as its link mate is the common negative \(h\). Suppose it were the target of an ordinary arrow \(t\to z\). Its prism shares \(p,z\) with \(Q_L\), and the only other possible shared site is \(s\): \(q\) misses the ordinary prism, \(h\) cannot be its private negative source mate, and \(w\) belongs to \(Z_q\) whereas the remaining ordinary sites are private \(p\)-near or miss both roots. If \(s\) is not shared, the moving sets have four vertices each and respectively three and four edges (the leaf side is \(h-q-w-s\)). If \(s\) is shared, the moving sets have three vertices each and two edges each (on the ordinary side remove either far corner of its moving square). With \(k\ge0\) the cross-edge count, in both cases
\[
\|b_L-b_{tz}\|^2=70+14k .
\]
Their dot product is \(2-7k\). Thus \(b+b_L+b_{tz}+\mathbf1\) has charge zero and norm \(26-14k\), excluded by the same \(026/121\) proof (cost \(12\) is below the neutral floor and larger \(k\) gives negative cost). This deletes \(z\) also as a target. Since ordinary arrows are a matching, the root with this productive leaf now has at most one arrow.

Likewise a two-common-ended companion four-path \(h_1-z-w-h_2\) with \(z\in Z_p,w\in Z_q\) gives the old double-profile reverse halo, and hence a true \(337\) reflection \(b_J=D1_{Q_J}-b\), on the prism
\[
Q_J=\{p,z,h_1\}\sqcup\{q,w,h_2\}.
\]
The two old \(PNZ\) triangles have the three cross edges \(p h_2,zw,h_1q\), so \(b\cdot b_J=-1\). A hypothetical ordinary \(t\to z\) shares precisely \(p,z\) with this prism, by the same near/far distinction and because both \(h_i\) are common negatives. The moving sets each have four vertices and four edges: on the \(J\) side it is the triangle \(qwh_2\) with pendant \(h_1\) at \(q\); the ordinary side is a square. There is at most one cross edge. Indeed \(q\) misses the ordinary prism, neither common negative on the \(J\) side can meet ordinary near seats on other \(p\)-axes or far sites with different parent labels, and \(w\) already meets the ordinary triangle at \(z\), so cannot meet its far pair. Finally \(w\) meets at most one of \(t,n_t\), whose edge has its unique cap \(p\). The two switched fields have dot product \(9-7k\) with \(k\le1\); the same neutral \(26-14k\) obstruction excludes the arrow. By interchanging roots, no ordinary arrow targets \(w\), either. Both root matchings now have at most one arrow. These refinements give
\[
A\le 4B-\ell-2J_4 .
\]
The old productive-leaf and two-common-ended cases cannot occur in the same field, and each is unique when present, as before. Substituting this inequality into the disjoint reversal count gives at least \(12B-\ell\) additional vectors over the old union. Thus \(G040-156U121\ge T_-+(55/2)B-\ell\ge T_-+(53/2)B\), as claimed.


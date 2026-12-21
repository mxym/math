# Triangular prisms sharpen the 016 root budget and exclude one more rank-38 seven-type support

Zhang, Yongxian

Let \(N_{16}\) count oriented actual norm-16 fields, and \(P\) count induced triangular prisms, without orientation. In a Conway parameter graph without genuine \(020\),
\[
N_{16}\le1536.
\]
More generally at rank \(r\in\{38,40,42\}\), with no type absence, the rooted collision bound strengthens to
\[
52N_{16}+12H_2+84N_{14}
 \le 74844+6P+k_rN_{20}+N_{18}
 \le 79878+k_rN_{20}+N_{18},\qquad k_r=9,5,1 .
\]
Here \(H_2\) counts oriented two-cube shadows, and the counts are actual graph-wide counts, not extension averages. The Fano terms can be omitted on both sides using the pure \(016\) charge.

## The local slot correction

A rooted slot uses an independent triple \(a,b,c\) in the seven-edge link of \(o\). For its three pairs, the second common neighbors beyond \(o\) are distinct. Let \(k(o;a,b,c)\) count edges among those three second centers. If such an edge occurs, the slot cannot be good for a signed norm-16 marking, because all three centers would then have to be positive, in an independent shore. For a bad marking, two centers are positive and must be nonadjacent. There are exactly \(3-k(o;a,b,c)\) possible missed-center bins. Keep one bad flag in each allowed bin and pay only its excess using the rooted-pair rule. When a good slot exists, \(k=0\) and the earlier good/bad charges apply unchanged. A Fano-occupied slot also has \(k=0\): each pair of the three negative vertices has both common neighbors in the independent Fano positive shore, one of them \(o\).

The [rooted collision proof](../2026-12-21-rank38-unconditional-016-collision/README.md) gives the number of good-occupied flags \(F=12N_{16}+4H_2\), exactly \(16N_{16}\) bad incidences, and at most \(k_rN_{20}\) charged norm-16 pairs. Each excess pair here is the same physical charge as there, not an additional debit. In the absence of 020 that pair stock is zero without even fixing a rank, since such a pair has dot product six and its difference is a norm-20 unit (dot seven is [unconditionally impossible](../../unpublished-neighbor-sieve/norm16-packing.md)). Fano flags may either be ignored, or charged using the [mixed-root injection into actual oriented \(018\)](../2026-12-21-mixed-fano016-injects-018/README.md). Thus the pure base budget \(83160\), or its Fano version, loses an additional \(\sum k(o;a,b,c)\) units without changing the other prices.

## Exactly \(8316-6P\) fewer free bins

Fix an ordered edge \(o,a\) and remove its unique triangle cap. The twelve private neighbors of \(o\) are perfectly matched across to the twelve private neighbors of \(a\): a private neighbor of \(o\) is nonadjacent to \(a\), with \(o\) as one common neighbor and exactly one additional common neighbor in the private link of \(a\); the construction is symmetric. For the six edges of the residual matching in \(N(a)\), pull their endpoints back across this bijection to \(b,c\) in the private link of \(o\). If \(b,c\) are nonadjacent, the rooted independent triple \(\{a,b,c\}\) has an edge between the second centers of \(\{a,b\}\) and \(\{a,c\}\). Every second-center edge is counted exactly once, using the common entry of its two underlying pairs as \(a\). If \(b,c\) are adjacent, the six vertices form two triangles and precisely the three cross matching edges, an induced triangular prism. Every such prism removes six choices (three rungs, each in two orientations). There are \(1386\) directed edges initially, so \(\sum k=6\cdot1386-6P\). The [public prism bound](../2026-12-20-crossing-bound-1641/README.md) gives \(P\le839\).

Applying this correction to \(3F+16N_{16}\) gives the displayed formula. Without 020 the pure inequality is \(52N_{16}+12H_2\le79878\), proving the stated integer upper bound.

## The exact-seven consequence at rank 38

Assume no actual 018 or 026. The earlier [census at exactly seven types](../2026-12-21-rank38-seven-types-force-226/README.md) left eight palettes. In the one omitting \(020,024,228\) as well, the included exact affine identity gives \(N_{16}\ge1858180/1181>1573\), contradicting the cap above. It is an implication of those five absences alone, without a requirement that the other marked types occur.

Thus **113 of 120 exactly-seven palettes are excluded**, leaving at most seven. This does not mean any of the seven is realized, nor does it exclude that entire rank. The no-020 upper uses no assumption about the presence of 024 or 228.

For the exact dual, run `python3 verify.py atlas.json.gz unres.json.gz convex.json.gz duals.json.gz`, using the three public hash-pinned inputs of the preceding sieve. The standard-library checker matches the objective over all 138 coordinates, with 51 positive multipliers and 60 signed equalities and no rank-specific six-palette rows. The compressed dual SHA-256 is `0b0f04e87f66b3787f7242012f1e6d38b2ab7fed897df2f5ec276a17b51d54b2`.

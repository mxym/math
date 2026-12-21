# Actual low-angle partners at a native 339

Zhang, Yongxian

Use an SRG\((99,14,1,2)\) and the original-seven zero class. For an actual native raw \(339\) field \(h\) and a true \(337\) \(b\), the centered angle \(-14\) means the ordinary scalar product \(b\cdot h=-3\) (both charges are three). This note describes actual angle partners. It does not assert that any angle partner exists, or any numerical lower bound on the angle census.

## The exact partner and its types

The field
\[
 c=-b-h-1
\]
has charge three and norm \(37+39+99-6-132=37\), hence is true \(337\). The same construction sends \(c\) back to \(b\); in particular \(c\cdot h=-3\). The identity \(b+c=-h-1\) gives the coordinate types directly:
* A \(+2\) in \(h\) makes the partner impossible, since it would require \(b+c=-3\).
* A \(+1\) of \(h\) is negative in both \(b,c\); these sites exhaust \(N_b\cap N_c\).
* A zero of \(h\) is negative in exactly one of \(b,c\), and zero in the other.
* A \(-1\) of \(h\) has \((b,c)\) equal to \((0,0),(1,-1),(-1,1)\).
* A \(-2\) of \(h\) has \((b,c)\) equal to \((1,0)\) or \((0,1)\).

The pair has no fixed point, because a true \(337\) has positive sites and the two positive shores must be disjoint. In the unit \(h\) case there are three common negative sites, and each positive pair lies entirely in the other field's negative shore. In the single-negative-double case there are two common negative sites; exactly one of the four positive slots is opposite a zero, at the double \(z\), and the other three are opposite negatives. Thus the 60 zeros of a unit \(h\) split \(30+30\) between the two negative shores, and the 63 zeros of the single-double \(h\) split \(31+32\), respectively orienting the two fields by whether they are positive or zero at \(z\). These are the two non-Hoffman cases of native \(339\) in the [native Hoffman-stock classification](../2026-12-21-native339-empty-Hoffman-four-six/README.md).

For later use, when \(h\) has a single double \(z\), \(u=h+d_z\) has charge four and norm 46. Its positive \(+1\) at \(z\) exhausts its defect \(\|u\|^2-44=2\); all other values are \(0,-1\). Thus the two positives \(x,y\) of \(h\) both see \(z\), all 12 of its other neighbors are \(h\)-zero, and no negative singleton of \(h\) sees \(z\).

If every true \(337\) has triangle-free negative shore, a literal triangle \(h=D_T\) has no angle partner. An edge \(xy\) in the positive set of a true unit \(h\) must have its cap \(z\) zero in **both** partners. Indeed the [native no-\(014\) hypothesis](../2026-12-21-native339-empty-Hoffman-four-six/README.md) rules out a positive induced \(P_3\) (reflect its three stations to get native norm 14) and a zero cap on a positive edge (reflect the capped triangle to get the same norm). If the positive triple itself is a triangle then \(h=D_T\); otherwise a positive edge has a negative cap in \(h\). The cap cannot be negative in either partner by triangle freedom. If it were positive in one it would be negative in the other by the coordinate rules. Also, on the same hypotheses, a positive edge \(xy\) of a nonliteral unit \(h\) gives the true native \(123\) field \(h-D_{\{x,y\}}\), with old edge \(xy\) negative and its cap positive. Unitarity follows because the third old positive misses both endpoints, and the station values at the endpoints are 2.

## An inverse price at specified positive pairs

Now suppose \(121,228,230\) are absent, as on the last-six support. Fix \(h\) and the two actual physical positive pairs \(A,B\) of its two partners. In the single-double case orient so the source pair \(A\) omits \(z\) (so the opposite pair \(B\) contains it); in the unit case either orienting convention works. For two distinct sources \(b_i,b_j\) with positive pair \(A\), let \(c_i,c_j\) be their partners and let \(d\) be the Hamming distance between the two sign assignments on the zero set \(Z\) of \(h\). The actual unit neutral difference \(b_i-b_j\) has squared norm \(d\): outside \(Z\) all their coordinates agree. The **crossed** difference \(f=b_i-c_j\) is neutral of norm \(76-d\). Outside \(Z\), its square contributions total 16 in the unit case and 13 in the single-double case; the zeros have complementary assignments for the crossed pair. On both sites of \(A\), \(f=+2\).

In particular \(d=56\) is impossible, because a norm-20 neutral double would shift to charge magnitude one and norm 15, below the short-shell floor. For \(d=42\), the field \(f-D_A\) is charge \(-2\) and norm 28. Either sign of a double in it would shift to charge \(-1\) norm 15 or charge \(-3\) norm 31; both are below the corresponding floors. Larger magnitudes are even more immediately excluded. Hence this case produces a genuine \(228\), impossible on the stated face.

If we additionally fix the source's **signed original-seven class**, then \(b_i-b_j\) really is native neutral, so \(d\in\{28,42,56\}\) given native norm 14 is absent. Consequently \(d=28\) is the sole distance in that specified class. Its size is at most 20 for unit \(h\) and 22 for single-double \(h\). To see this, a difference of color vectors is supported on \(Z\) and lies in the kernel of the positive semidefinite matrix \(A_Z+4I\). In the unit case \(|Z|=60\) and \(\sum_{x\in Z}d_Z(x)=456+8e(P_h)\le464\) by the \(h\) row; hence
\[
 \operatorname{rank}(A_Z+4I)\ \ge\ \left\lceil \frac{240^2}{16\cdot60+464}\right\rceil=41.
\]
In the single-double case \(|Z|=63\) and \(\sum d_Z=496+8[x\sim y]\le504\), giving rank at least \(42\) by \(252^2/(16\cdot63+504)\). The two affine dimensions are at most 19 and 21 respectively, and a nontrivial equidistant set in dimension \(j\) has at most \(j+1\) members. This cap is **not** claimed across different source residues.

## Anticomplete unit station pairs: a five-distance restriction independent of residue

For unit \(h\) only, if in addition \(A,B\) have no edge between them, the field
\[
 w=f-D_A+D_B
\]
is neutral of norm \(48-d\), takes \(-1\) on \(A\) and \(+1\) on \(B\). Indeed \(\|D_A-D_B\|^2=84\) and \(f\cdot(D_A-D_B)=56\). Suppose the absent true shells include \(018,024,026,121\). The neutral floor gives \(d\le34\). Absences \(018,024,026\) apply to \(b_i-b_j\), and they also exclude the possibilities \(48-d=18,24,26\): a double in those raw neutral shells shifts to charge magnitude one with norms \(13,19,21\), impossible respectively by the low floor or the absence of true \(121\). Finally \(d=34\) would make \(w\) a true Fano \(014\), but in that field two points in one shore have exactly one common nonneighbor in the other shore (the opposite nonneighbor incidence is the Fano plane). The anticomplete \(A,B\) contradict this. Thus, with no source-residue assumption,
\[
 d\in\{14,16,20,28,32\}.
\]
If \(d=28\), the output \(w\) is genuine \(020\); if \(d=32\), it is genuine \(016\). For \(d=28\), a prescribed \(w\) and fixed \(h,A,B\) recover the unordered two-source pair: they recover the sum \(b_i+b_j\), and its odd coordinates are the common difference mask. Two different decompositions with the same sum and mask would give, by taking the half-sum and half-difference of the two oriented unit norm-28 differences, two nonzero, disjoint signed-unit neutral fields of total squared norm 28. They would both be true \(014\), contrary to the [disjoint-Fano obstruction](../../unpublished-neighbor-sieve/two-fano-core.md). This is an inverse price at the fixed physical marks, not an unrestricted upper bound for the all-graph census.


### Sharper packing for the anticomplete unit case

The fixed-positive-pair price is at most **two** whenever the relevant source set has pairwise distance 28, in particular when the signed original-seven class is fixed. This requires no condition on the number of negative triangles.

On the zero pool \(Z\) put \(s=d_A-d_B\), \(T=P_h\), \(S_A=\sum_{a\in A}d_T(a)\), \(S_B=\sum_{b\in B}d_T(b)\). For any source \(b_i\), let \(\sigma_i=+1\) on \(Z\cap N_{b_i}\) and \(-1\) on the other zeros of \(h\). The charge-three row gives 10 negative neighbors at each site of \(A\) and 2 at each site of \(B\), since the two pairs are anticomplete and each pair itself independent. The part of the old negative shore outside \(Z\) is \(B\cup T\). Thus \(\sum_{Z\cap N_{b_i}}s=16-S_A+S_B\). By the \(h\) row, for every station \(v\in A\cup B\) (negative in \(h\)), \(d_Z(v)=12-2d_T(v)\), so \(\sum_Zs=2(S_B-S_A)\). Therefore \(\sigma_i\cdot s=32\) exactly.

Extend \(s\) to the whole graph as \(A_{\mathrm{graph}}(1_A-1_B)\). Since the four stations are independent, the identity \(A_{\mathrm{graph}}^2=12I-A_{\mathrm{graph}}+2J\) gives whole-graph squared norm \(12\cdot4=48\). In particular \(\|s\|_Z^2\le48\). For any three sources, take \(x=\sigma_1+\sigma_2+\sigma_3\). Its entries are \(\pm1,\pm3\), and
\[
  \|x\|^2=9\cdot60-4\sum_{i<j}d_{ij}.
\]
Thus exactly \(60-\tfrac12\sum d_{ij}\) positions have \(|x|=3\). At each position \(x s\le s^2+2[|x|=3]\), since \(|s|\le2\). Summing yields
\[
  96=x\cdot s\le48+120-\sum d_{ij},
  \qquad\boxed{\ \sum_{i<j}d_{ij}\le72\ }.
\]
In particular three equal distances 28 are impossible. A distance-32 edge cannot share an endpoint with an edge of distance 28 or 32 inside this box, since the third distance is at least 14. Any two distance-28 neighbors of one source have mutual distance only 14 or 16.

### Four distance-28 neighbors cannot be mutually at distance 16

Continue in the same anticomplete unit setting and fix a reference source \(b_0\). Call \(b_i\) a distance-28 neighbor if \(d_{0i}=28\). Suppose \(k\ge3\) such neighbors are pairwise at distance 16. Each pair \((b_0,b_i)\) produces the genuine \(020\)
\[
 w_i=b_i-c_0-D_A+D_B .
\]
All the \(020\)'s have independent signed shores on no-\(228\): reflecting any same-shore edge of a true \(020\) gives charge two and norm 28; any double in that raw norm would shift below the mass floor, so it would be genuine \(228\).

For each two neighbors \(i,j\) the triple \((b_0,b_i,b_j)\) has distance sum 72. Hence every inequality in the previous argument is an equality, and \(\|s\|^2_Z=48\). Write \(a=\#\{|s|=1\}\), \(b=\#\{|s|=2\}\), so \(a+4b=48\). Coordinatewise equality gives the following:
* If \(s=0\), the three signs are not all the same. Thus among all neighbors \(i\), at most one sign agrees with \(\sigma_0\).
* If \(|s|=1\), the three-sign sum has the sign of \(s\). If \(\sigma_0\) has sign \(s\), at most one neighbor has the opposite sign; if \(\sigma_0\) has sign opposite \(s\), every neighbor has sign \(s\).
* If \(|s|=2\), all signs including \(\sigma_0\) are the sign of \(s\).

On \(Z\) the output equals \(w_i=1+b_i+b_0+s\) coordinatewise. Hence all nonzero output positions at \(|s|=2\) are shared, as are the positions at \(|s|=1\) where \(\sigma_0\) opposes \(s\). There are \((a+2b-32)/2=8-b\) latter positions by \(\sigma_0\cdot s=32\). Together with the four stations \(A\cup B\), this gives 12 shared signed positions. Any remaining nonzero output in \(Z\) occurs at just one neighbor by the sign constraints. There are no nonshared outputs off \(Z\): at a positive site of \(h\), both sources and \(c_0\) are negative; at a negative site of \(h\) outside \(A\cup B\) they are all zero. In both forms the only possible contribution there is \(s\), which is zero off \(Z\) by equality of the clipped norm with the full 48. Thus these \(020\)'s share precisely 12 signed core sites, and each has eight private signed sites, pairwise disjoint.

Here is the count excluding four such fields. It uses the earlier exact exclusion of three independent \(020\)'s with the same closed-star seed and with all three scalar products 12 ([proof of the rooted product-twelve exclusion](2026-12-21-020-rooted-product-twelve-triples-excluded/README.md)). Indeed all mutual products here are 12, and if any signed core vertex has four opposite-sign core neighbors, the four neighbors constitute precisely that closed-star seed (negate all fields if the center is negative). So every core vertex has opposite-core degree \(c\le3\). For four fields, its degree to the union of supports is \(c+4(4-c)\), and its \(c\) fixed opposite neighbors have distinct link mates outside the union (the same-sign side is independent in each field, and every opposite private neighbor occurs together with every fixed opposite neighbor in some field). Thus \(2c+4(4-c)\le14\), giving \(c\ge1\).

Let \(p\le n=12-p\) be the positive and negative core sizes (swap signs when necessary), and let \(e\) be the number of core edges. Every field has 40 signed edges and its private-private opposite edges number \(e-8\), hence \(\max(8,n)\le e\le3p\) and \(p\ge3\). Put \(\mu(C,j)=j\binom{\lfloor C/j\rfloor}2+(C\bmod j)\lfloor C/j\rfloor\). By convexity the number of not-yet-used same-sign common-neighbor slots of the respective \(p\) and \(n\) fixed points is at most
\[
 U=p(p-1)-\mu(e,n)-4\mu(4p-e,10-n),\quad
 V=n(n-1)-\mu(e,p)-4\mu(4n-e,10-p).
\]
Here the second term is forced by the opposite core, and the third by the four separate opposite private sets; \(\mu\) counts the minimum number of repeated contacts of \(C\) incidences on \(j\) points. Both bounds increase with \(e\) through the stated range: raising \(e\) adds at most 2 to the core penalty and removes at least 4 from the private penalty. For \(p=3,4,5\), the values of \(V\) at \(e=3p\) are respectively \(-93,-52,-17\); all are impossible. For \(p=n=6\), the only nonnegative cases are \(e=16,17,18\), with \(U=V=0,2,4\).

There are \(2pn-e=72-e\) opposite-core common-neighbor events. None can have a witness in the union of supports: such a witness belongs to one sign shore of at least one field and cannot meet its fixed same-sign core points. In the exterior to the union a core vertex has degree \(3c-2\) to that exterior, for a total of \(6e-24\) core contacts. At any exterior site seeing \(a_0,b_0\) core points of the two signs, \(a_0b_0\le\binom{a_0}{2}+\binom{b_0}{2}+(a_0+b_0)/2\), the square-difference inequality. The exterior can thus support at most \(U+V+3e-12\) cross events. For \(e=16,17,18\) these fall short of \(72-e\) by 20,12,4, respectively. This excludes four neighbors in the stated mutual-distance-16 geometry; it does not exclude other neighbor sets or force a distance-28 neighbor to exist.

### High-angle comparison

With a single negative double \(z\), put \(u=h+d_z\) as above. On the last-six support, \(u\cdot b\in\{3,10,17,24\}\): the pairing is \(3\bmod 7\), the charge-seven sum gives the lower mass floor, and \(31\) gives the absent true \(121\) from \(u-b\). Higher choices violate the charge-one floor. The maximum \(24\) is exactly the case \(w=u-b\) raw \(135\). If \(b(z)=-1\) then this maximum would give \(h\cdot b=25\), and the neutral norm-26 difference \(h-b\) is impossible: a double would shift to the absent true \(121\), and otherwise it is the absent true \(026\). If \(b(z)=0\) then \(w(z)=+1\) and its only possible positive neighbors are the old \(h\)-positive sites \(x,y\) which are negative in \(b\). If \(x,y\) are adjacent, both cannot be negative in \(b\) in this maximum-angle case, since the resulting positive triangle in \(w\) would reflect to charge two and norm 20. This contrasts with the low-angle condition that both lie in \(N_b\).

For unit \(h\), the higher endpoint \(h\cdot b=18\) gives raw \(040\) in \(f=h-b\). At most two positive sites of \(h\) can be negative in \(b\), and any two such sites must be nonadjacent. Two adjacent positive doubles would shift \(f\) to charge \(-2\) at norm 20, whereas three independent ones would shift to charge \(-3\) norm 37 with three negative sites, impossible in a genuine \(-337\). If there are two nonadjacent sites \(S\) so captured, then \(b-h+D_S\) is raw \(234\). On the last-six support it cannot have a positive double, because subtracting the corresponding station would give the absent true \(121\). Consequently every \(b\)-positive old \(h\)-negative site meets \(S\); otherwise its positive double would survive uncorrected in \(b-h+D_S\).


### Stronger corollary on the actual last-six face

All the sources in the fixed-\((h,A,B)\) unit anticomplete box share the same physical positive pair \(A\). The [same-positive-pair midpoint theorem](2026-12-20-conway-337-common-pair-midpoint/README.md) shows that \(d=14\) would produce a genuine \(121\) and \(d=16\) a genuine \(230\), since these distances correspond to exchanges of seven and eight respectively. Both families are absent here. Thus the only possible source distances are \(20,28,32\); the three-distance bound \(D\le72\) implies that **all edges of distance at least 28 form a matching** (two such edges sharing an endpoint would make \(D\ge28+28+20=76\)). This corollary does not require the more detailed sunflower description above.

In addition, the entire box has at most 30 sources. For \(k\) sources, the pairwise distance lower bound 20 gives
\(\|\sum_i\sigma_i\|^2\le60k^2-4\cdot20\binom{k}{2}=20k^2+40k\).
The projection onto \(s\), with \(\sigma_i\cdot s=32\) and \(\|s\|^2\le48\), gives the reverse bound \(1024k^2/48\), implying \(k\le30\). Neither bound presumes a nonempty box.

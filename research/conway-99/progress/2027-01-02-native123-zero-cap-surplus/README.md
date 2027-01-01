# Zero-cap triangles and positive paths from one native 123 spend distinct surplus fields

**Zhang, Yongxian.** Let T count genuine original (zero-residue) 123 fields in rank 38, E their total positive edges, W=9T−5E their raw positive-path sources. Use the actual [original 137 surplus Δ](../2027-01-01-native137-mass/README.md) and the [236 edge deficit h and isolated-positive budget L=2h+2W](../2027-01-02-native123-path-surplus/README.md). If T=1, let b be 1 if the unique negative edge has its triangle cap on the positive shore, and 0 otherwise. Then
```
      Δ ≥ 51+2b,       h ≥ 21+b,       L ≥ 60+2b.
```
More generally any one 123 with edgeless positive shore gives Δ≥51 and h≥W+12, while a 123 with a positive edge gives Δ≥24 and h≥W+6. These are statements about physical original inventories; H=0 is not assumed. Over **all** original 123s, the additional matching-triangle stock also gives the simultaneous bounds
```
  2Δ ≥ 3W + 24(T−E)+10E,       h ≥ W + 12(T−E)+5E.
```
Do not add the fixed-source bound on Δ to the all-source bound.

For rank 38 without ordinary 016 or genuine 026,121,230, if T>0, the nine lower bounds on the unoriented genuine 018 count are now:
```
F        0    1    2    3    4    5    6    7    8
N ≥    714  712  710  708  705  703  700  698  696
```
In particular for L+226, F≤1, so N≤711 forces **no genuine original 123**, not the absence of every genuine 123. No six-mate assumption enters this row.

## Mark the matching triangles, including nonunit images

Write D=3I−A, and d_i=De_i. Let S be a genuine original 123: six positives, seventeen negatives, and at most one positive edge; the negatives induce a matching of size 1+e(S⁺). These are the [all-rank negative matching and 236 path theorems](../2027-01-01-236-137-halfedge-ledger/README.md). Every endpoint of a negative edge sees exactly three positives by AS=−4S−2. The two triples have at most one point in common by λ=1. Thus the negative edge misses at most one of the six positives. The [one-edge 236 inverse](../2027-01-01-236-one-edge-inverse/README.md) used a restricted set of triangles for genuine 236; here we keep **every** S-zero mating edge at an isolated positive, and retain raw images as required.

An isolated positive r sees six negatives and eight zeros. Its neighborhood is seven disjoint edges. Hence the number of its zero–zero edges is one plus the number of its negative–negative edges. For each such edge uv put J={r,u,v}, a physical triangle, and Y=D1_J−S. This is original, charge two and squared norm 39+23−2(7+6)=36. On J it is zero at r and positive at u,v. Outside J, Y(x)=−deg_J(x)−S(x); deg_J(x)≤1. Hence it has no positive double, every other positive is an S-negative missing J, and uv is isolated. Every further positive edge must be an S-negative matching edge missing J (in particular missing r). Thus all positives of Y induce a matching. The [raw 236 census](../2027-01-01-native236-odd-stock/README.md) gives seven positives when genuine and six when a negative double occurs. Distinct marked triangles of a fixed S yield distinct Y: D1_J has its only positives precisely on the three vertices of J.

If the positives of S are independent there is only one negative edge pq. There are 6+b matching triangles in total. Precisely six are based at a root r seeing p or q: if b=0 the triples at p,q partition the six positives, and if b=1 the common root supplies two triangles and four more roots one each. All six Y have exactly one positive edge. The remaining b triangle has at most two edges. If S has one positive edge, select one triangle at each of its four isolated positives. Each of the two negative matching edges misses at most one of these four roots. With e_j the number of positive edges on the j-th selected image, this gives 0≤e_j−1≤2 and Σ(e_j−1)≤2.

## Pay into the actual unused 137 bank

For every original genuine 236 reserve one isolated positive once and for all, as in the original K predebit (on the fields at issue here the reserved point always exists). On a nonunit image there is no reserve. With s positive edges in a matching image, we may select **6−2s** other isolated positives t: either seven minus two per edge minus the reserve, or six minus two per edge. Each t here is exterior to J, since u and v form an edge, and is S-negative. The field X=Y−d_t has charge one and cost 36+23−2(7+4)=37. It has a negative double at t, possibly one more at the old negative double, and no positive doubles or triples. Thus it is not in the positive-double, negative-triple or signed-unit Hoffman triangle predebits. If X were a reserved genuine-236 predebit, its unique negative double t would force its very same genuine source Y and reserved site, impossible. This justifies spending X in Δ even for an original Hoffman present. Each one-edge image also contributes 2 to h, and each two-edge image 1, independently of genuineness.

Add the old path images from this one S. A path J has S-signs +,0,+ and each selected pivot is again S-negative; the path bank gives three surplus pivots on every path. It has exactly two positive edges, forming a path, so cannot be any matching image. The resulting X are jointly different for a fixed S. If two agree with pivots t,u and sets J,K, equality says D(1_J+e_u−1_K−e_t)=0. No pivot belongs to J or K, since neither has an S-negative vertex. At u≠t the vector has value one and its adjacency sum must be three. The only possible positive neighbors lie in the three vertices of J, so u would meet all three. For a triangle this violates λ=1; for a path the middle and u would have both endpoints as common neighbors. If u=t, Y is recovered; its path, if present, is unique, and D1_J=Y+S recovers the triangle otherwise. Therefore no factor two divides a fixed-S count.

An edgeless S gives 9·3+6·4+2b marks, and h≥W+6·2+b. An edged S gives 4·3+4·4−2·2 marks, and h≥W+4·2−2. For T=1, E=0 by the [fixed-point-free positive-edge involution](../2026-12-22-123-ordinary-edge-stock/README.md). Its stronger stated costs follow.

For the all-S inequalities, a fixed matching Y with s marked or unmarked positive edges has at most s inverse marked triangles over all 123s: the marked edge determines its unique cap and then S. Weight each selected image by 1/s. For an edgeless S count just its six single-edge images. For an edged S, the weighted 137 marks across its four chosen triangles number at least 10, and its weighted h at least 5. Indeed if two different images have s=2 the contributions are 4+4+1+1 and 2+2+1/2+1/2; if one has s=3 they are 4+4+4+0 and 2+2+2+0, with smaller deficits improving these numbers. All possible markings of the same Y may use the same surplus pivots, but their total weight is at most one for each (Y,t). The path images are disjoint, each has a unique marked path and one inverse S. Finally each actual surplus X has at most two negative-double inverse pivots. This establishes the two aggregate inequalities.

**Reproduction.** Run `python3 -IB verify.py`, optionally passing the exact `census.py` from [the original two signed U price planes](../2027-01-02-native339-gram-interval/README.md). The numerical part checks each possible T,H,E, both signed bounds and their integer U intersection, with H nonnegative, E even and E≤T. Only the weaker separate fixed-S estimates are needed for the displayed numerical row. The additional 44-term [original joint price](../2027-01-01-original-native-joint/README.md) drops only nonnegative terms. The returned endpoint tuples are not constructed configurations.


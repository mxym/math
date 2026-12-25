# Two-step traffic of cheap physical exchanges and a nonlinear bad-fiber price

Zhang, Yongxian

At any co-positive rank-38 fiber of m genuine 337s (b bad, g=m−b good), let E_r count physical unordered pairs of exchange radius r, and N=Σ_(r≤18)E_r. Put L(m,b) for the [whole-domain four-zone upper bound](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) on L_actual=Σ(r−19), including both short and long pairs. Then, with no missing-color assumption,

    E7+E8 ≤ E9+⋯+E16 + m/2,       E7 ≤ E10(gg)+E12(gg)+E13(gg)+g/2,
    42N+4E7+m ≥ −4L(m,b),          42N+3m−2b ≥ −4L(m,b).

On the selected subfiber of b bads, Nbb is its own actual short-edge count and E7=0, so 42Nbb+b≥−4L(b,b); **without true 018**, 20Nbb+b≥−2L(b,b). For example b=18 requires 27 genuine bad–bad shorts (28 without 018); b=30 requires 91 (95 without 018). These statements apply to actual root sizes and do not say any such size occurs. Summing over roots after integer convexification also gives

    3Nbb_global ≥ 5H26−137214,       Nbb_global ≥ 3H26−116424.

Here H26 is the actual marked bad-source count, not all 026s. At a hypothetical H26=42106 the first line would force 24,439; this is a conditional illustration, not a lower bound on H26.

## The 7/8 exchange graph has no triangles

Rooted sources agree on both positives; off them they take only 0 or −1. Two incident exchanges starting at the same source give differences f,g with nonnegative coordinatewise products. Their remote endpoints have radius r_f+r_g−(f,g). Two distinct 7-switches are different unoriented true Fano lines (the differences cannot be opposite, and equality would give the same other endpoint). Their product is necessarily 1,2 or 4 by the [physical Fano angle theorem and orthogonal ban](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415). Thus those remote radii are 13,12,10, and all involved endpoints are good by the whole-rank seven-switch geometry. For two 8-switches the same argument gives distinct true 016 lines; the [all-rank physical angle-eight exclusion](https://github.com/mxym/math/commit/4bb935c3e54cd4da7ce2c55e4407d96ceafb1f89), together with the existing at-most-eight angle bound, gives 0≤(f,g)≤7. The remote radius is therefore 9,…,16.

Any triangle with all three edges of radius 7 or 8 would have two of the same radius meeting at a vertex, and is impossible. Every non-returning two-step path in this cheap graph has distinct nonadjacent endpoints at physical radius at most 16 by the Hamming triangle inequality, and at least 9 (no 7/8 triangle and no positive radius below seven). This includes mixed 7/8 paths without needing a Fano/016 cross-angle bound.

For a finite triangle-free simple graph of e edges and v nonisolated vertices, let D count unordered distance-two pairs. Each vertex x with degree d(x)>0 has at least the mean over y in its neighborhood of d(y)−1 distinct distance-two neighbors, since the other neighbors of every y are all at distance two from x. Summing gives 2D≥Σ_{edges xy}(d(x)/d(y)+d(y)/d(x))−v≥2e−v. Apply this both to the cheap graph and to its 7-edge subgraph on good vertices. The left two displayed traffic bounds follow. No multiple counting of paths as separate long/short pairs is used.

## Transfer to actual distance budget

Negative long-pair contributions can be dropped in −L_actual. With F=E7+E8 and Z=Σ_(r=10..18)(r−9)E_r one obtains

    −L(m,b) ≤ −L_actual ≤ 10N+F+E7−Z.

Here F≤N/2+m/4, and E7≤Z+g/2 by its own two-step price. Dropping Z or making the latter substitution gives the two unconditional rows. On the bad-only subfiber E7=0. If true 018 is absent then E9=0, so F−m/2≤E10+⋯+E16≤Z; substitution now gives −L(b,b)≤10Nbb+b/2. These are lower bounds on true short edges, not inventory upper bounds.

## Integral high-H26 supports

The bound on L(b,b) uses T(n,k), the minimum sum of binom(part,2) over k balanced integer parts. With x the incidence count on four caps, its four arguments and denominators are (x,4),(18b−x,20),(12b−x,20),(4b+x,51). Replacing each T by (n²/k−n)/2, including T(b,2) for the hats, and minimizing the resulting quadratic in real x at 50b/13 gives

    −L(b,b) ≥ (357/260)b²−(19/2)b,
    910Nbb ≥ 119b²−845b.

For any b also retain the [b−5 price with its two small exceptions](https://github.com/mxym/math/commit/3a9a6452f4e007e6775826844dd73f02b8fb854f) and, for b≥10, the [ten-subset bound](https://github.com/mxym/math/commit/6b70da609a490a363bafccf9ec98bf0fa9c12728). Integer evaluation for b<100 gives 3Nbb≥5b−33 and Nbb≥3b−28. For b≥100 the displayed quadratic already implies Nbb≥3b, so these supports hold for all b. Summing them over all 4158 root pairs gives the stated global bounds. They may be compared to other short-exchange demands, not added as though their physical sources were separate.

Run `python3 -I -B verify.py` (standard library only).

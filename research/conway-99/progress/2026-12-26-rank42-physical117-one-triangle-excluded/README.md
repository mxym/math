# The selected physical 212 frame excludes 117 edges with one internal triangle

Zhang, Yongxian

On the rank-42 determinant-49 no-Fano N333=412, (M,S)=(0,1) face, let the physical and radial prices both be 212. Assume u=34 nonzero plane sites, m=1 additional actual zero site and rank_R K=7. In this sector the induced exceptional 35-site graph B cannot have 117 edges and one triangle. This eliminates one entire physical (e,T) sector across **all four radial families**, not only its zero-defect part. It is not exclusion of physical price 212 or of rank 42. Together with the [118/0 exclusion](https://github.com/mxym/math/commit/41a4c48ee9c0b0b29e74e6c795041d2f182ca334), [116/0 exclusion](https://github.com/mxym/math/commit/77d4aee372d110fcc670a82874fde6be17ef8bf5), and [119 endpoint](https://github.com/mxym/math/commit/ba1f5fa53ad3bf0352445398a46024ca8ae4c11f), this leaves three presently unrejected (e,T) pairs in the specified sector: (117,0),(118,1),(118,2).

## Physical parity of a station

Use the [primitive real frame factorization](https://github.com/mxym/math/commit/587a3c7630e0891268ab0cbca1b90d3e18138ab1). Concretely, take a Z-basis H of the saturation of im K in Z^99, and an integral left inverse J of H. Then K=HLHᵀ with L=JKJᵀ a symmetric integral matrix. Since each diagonal of K is even, the integer quadratic form of K is even-valued; so is L. Thus if the row H_i vanishes modulo two, K_ii is divisible by eight: write H_i=2z and K_ii=4zLzᵀ. Call such a zero row modulo two *silent*. Its opposite is a station at which at least one vector of this exact rank-seven binary reduction is nonzero; this is not a statement about parity of an arbitrarily chosen nonprimitive basis.

At E=C, every nonzero plane station attains the cost of its norm class, and all zero residues have diagonal cost zero. The six costs are 8,16,10,18,12,6 for norm residues 1,…,6 respectively, as in the [radial model](https://github.com/mxym/math/commit/2da9b9047b2864545748a0919a253a5f143d1225). Only 8 excess units over 34×6 are available. The four nonnegative radial populations in this order and the maximum number of silent sites in the 35-site container (allowing the additional site with zero residue to be silent) are:
```
(0,0,2,0,0,32)   1
(1,0,0,0,1,32)   2
(2,0,1,0,0,31)   3
(4,0,0,0,0,30)   5
```
A cost-12 site is **not** allowed to be silent.

## An odd-degree constraint which counts actual colours, not samples

For B let R be the graph of nonadjacent pairs with one common B-neighbour, Θ the edges of its internal triangles, D its degree-parity diagonal; B²=D+R+Θ modulo two. All columns of H on B satisfy BH=−4H. Hence any odd-degree point isolated in both R and Θ must be silent. Write h(vw) for the nonnegative square defect, H_tot its sum, as in the [unrestricted 117/1 proof](https://github.com/mxym/math/commit/ccd97a8b13eb6a6b072505f51163c85b6ddcb155). For every vertex,
```
deg_R(v) = Σ_{w~v}(d_w−d_v)_+ + Σ_{w~v} h(vw).
```
Take an actual degree-mixing board; n_d is the population of degree d and G_dd' the number of unordered edges between its degree classes. Define b_d=Σ_{d'>d}(d'−d)G_dd'. At most b_d plus the total incident defect on this class can be touched by R. Therefore among odd classes the sum Σ_{d odd}max(0,n_d−b_d) is covered by at most 2H_tot more R endpoints, silent vertices, and triangle incidences at odd vertices. The latter count is at most 3T−Σ_{d even}n_d(d−7)_+, since a d-vertex has at least (d−7)_+ marked pairs among its neighbours (the entire neighbourhood consists of seven independent edges). Thus every physical board must satisfy
```
Σ_{d odd} max(0,n_d−b_d)
 ≤ 2H_tot + silent_budget + 3T − Σ_{d even}n_d(d−7)_+ .
```
This does not require knowing where the silent vertices are.

As in the unrestricted study, the verifier reconstructs 173 two-shore moment rows →168 degree histograms with moments →125 after the walk bounds →508 degree-mixing arrays →350 odd-cut survivors, **before imposing any zero-defect assumption**. The doubled total defect is 2r−Σ_edges|d_v−d_w|, where r=(Σd²−2e−6T)/2−4c and c is the square count. The minimum left-minus-right excess over all 350 boards is respectively 8,7,6,4 for the four budgets: every one is a strict violation. All arithmetic is integral except the inherited exact walk tests. No floating optimization/search/pricing is needed. Run `python3 -I -B verify.py PATH_TO_FOUR_WALK PATH_TO_35SITE_115_FIBER` as in the linked 117/1 proof.

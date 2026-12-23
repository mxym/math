# Repeated 040 differences in a minimum 337 matching consume true 333 or 335 rectangles

Zhang, Yongxian

For the combined 17/2 rectangle bound assume rank 38; the r=20/21 multiplicity bounds and the 333 bound are rank-free. Begin with any matching of actual 337 fields with half-distance r=37−b·c at most 21 (in particular the common positive/common remote-zero-triangle matching). Keep its endpoints, discard marks, and minimize the total half-distance among all perfect pairings of these same endpoints with r≤21. The new edges need not keep any marks. Write n_i for their distance counts and D040,D042 for the number of **unoriented actual difference directions used** at radii 20,21, not native-center counts. Then
```
n21 = D042;   n20 ≤ min(3D040, D040+17G333+2G335).
```

Orient repeated differences δ=b_i−c_i consistently. The horizontal distances t=r(b_i,b_j)=r(c_i,c_j) must be at least r, by otherwise swapping the two edges. Equal norms give δ·(b_i−b_j)=0, so the crossed product is 37−r−t≥−4, since each endpoint has only two positive sites. Thus t≤41−r. At r=21 two occurrences are impossible, and at r=20 t∈{20,21}. At most three occurrences exist: insert r=20 and n=4 in the purely integral midpoint balance at 97d17168, in its double-split order 00,10,11,20,21,22. The exact excesses in ordinary units are 6,8,10,10,12,14, all positive. This copy of the twelve-line arithmetic is independent of rooting:
```
def bal(k,s,n):
    if k==0:
        assert s==0
        return 0
    j,v=divmod(s,k)
    return (k-v)*(2*j-n)**2+v*(2*j+2-n)**2
def excess(a,c):
    r,n=20,4
    m=r-a-c
    return min(bal(m-2*a,H-a*n,n)+bal(m-2*c,H-c*n,n)
               +bal(99-2*r+3*(a+c),(r-a-c-33)*n-2*H,0)
               -(148-6*r)*n*n-4*r*n for H in range(n*max(a,c),2*n+1))
assert [excess(a,c)for a,c in [(0,0),(1,0),(1,1),(2,0),(2,1),(2,2)]]==[24,32,40,40,48,56]
```

Each unordered choice of two occurrences of the same 040 line yields the one field h=−1−b_i−c_j=−1−b_j−c_i. Reversing both source orientations preserves h. This has charge three and squared norm 41+2(37−20−t), hence 35 for t=20 and 33 for t=21. It is an actual unit: in any charge-three cost33 the minimum ℓ1 mass 33 forces only zeros and negative singles; at 35 a positive double would already exceed the defect 2, and a negative double at a station would yield charge-four cost 35+23+2(7·(−2)+6)=42 below 44. Thus the only shapes are respectively 1+/34− (335) or 33− (333).

**Fix h.** Its involution b↦−1−h−b uniquely recovers the cross partner, whenever it is a 337. Distinct rectangles for that same h are endpoint-disjoint: starting with any endpoint, alternate its unique matched partner and h-involute. They recover the same four-point alternating cycle. With m=−(1+h)/2 the rectangle points are m±x,m±y, and its two current edges pair equal chosen signs. All deviations are neutral −4 vectors with 2x,2y integral. They are orthogonal to the all-one vector and to m by the two norm-37 endpoints. Their squared length is R=(115−h²)/4, and x·y=R−20. Between two rectangles the signs can be chosen **independently** when replacing all four original edges: pair ±x with ±u and ±y with ±v using the signs realizing |x·u|, |y·v|. Every new radius is R−|dot|≤21. Minimality gives |x·u|+|y·v|≤2(R−20), and we can swap u,v.

For a 335 field R=20, so every pair of the 2k axes is orthogonal, within a rectangle and between rectangles. In rank 38 their mod-7 model has dimension six, but all axes lie perpendicular to h+1/3, a neutral vector of squared norm 24 nonzero mod7. It leaves dimension at most five in the nondegenerate quotient. Each axis has nonzero norm 20 mod7, so the 2k reductions are independent: **k≤2**. Without the rank assumption this finite-field step is not asserted.

For 333, R=41/2 and every cross product is half-integral and not integral, since m²=33/2 and the corresponding actual 337 product is integral. Thus their absolute values are exactly 1/2. Let H be the 33 negatives of h; these induce a 2-regular graph by the 333 eigenrow. Each complementary source pair underlying one axis x sums to zero on H, with each of its four distinct positive endpoints situated there and opposite the other's negative. Thus x has four entries ±1 in H, and all its remaining coordinates there are zero; off H all entries are ±1/2. Put z=h+1/3, ||z||²=22, and P=E−zzᵀ/22, where E=(3I−A)/7+J/63 is the −4 projector. This is the rank-43 orthoprojector onto the space of the axes. On H, the matrix P is (3I−A_H)/7−J/231. With T=P diag(1_H)P we have tr(T)=14 and tr(T²)=362/49 (33 diagonal, 66 ordered adjacent, 990 other entries). Every x satisfies xᵀT x=4.

For n=2k axes form F=Σ xxᵀ. Its squared Frobenius norm is nR²+n(n−1)/4. Projecting onto the Frobenius-orthogonal pair P, T−14P/43 gives
```
nR²+n(n−1)/4 ≥ n² [R²/43+(4−14R/43)²/(362/49−196/43)].
```
Hence n≤44715/1283<35 and **k≤17**, without a modular rank restriction.

If one unoriented 040 line occurs d≥1 times it creates C(d,2) rectangles and d−1≤C(d,2). Summing over the actual used lines proves the claimed second bound. Consequently the count of edges of a *single* repacked matching is at most n_{≤19}+min(3D040,D040+17G333+2G335)+D042. This applies to the M21 required in the 14-field bin bound and the remote-zero inventory, with no addition of two unrelated matchings. E.g. in the absence of 026 and negative 337 triangles, actual ordinary unit 040 lines already paid by the remote-triangle pool must be subtracted from the directions available here, not from G333 or G335. No complete graph exclusion is asserted.
Independent arithmetic check: gap table reproduced with a separate integer implementation. The restricted projector on H has diagonal 14/33, adjacent −34/231 and nonadjacent −1/231; the stated trace and exact relative bound were independently computed. All matching cardinalities are preserved while repacking, never its old slot marks.

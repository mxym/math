# A 117-edge triangle-free 35-site seven-direction support must spend two square defects

Zhang, Yongxian

Let B be induced on 35 vertices of an SRG(99,14,1,2), supporting seven independent real −4 fields. Assume B is triangle-free and has exactly 117 edges. Then Σ h(vw)≥2, over its edges, where h(vw)=min(d_v,d_w)−1−ℓ(vw) and ℓ counts squares through the edge. This necessary condition does not exclude the full (117,0) layer.

Use the [unrestricted missing-pair graph and degree-mixing identities](https://github.com/mxym/math/commit/77d4aee372d110fcc670a82874fde6be17ef8bf5) and the [one-triangle true-twin quotient method](https://github.com/mxym/math/commit/ccd97a8b13eb6a6b072505f51163c85b6ddcb155). We detail the triangle-free specialization and a general one-defect obstruction below. Define R to join nonedges with exactly one common B-neighbour, h_v=Σ_{w~v}h(vw), s_v the number of pairs in N_B(v) having no common B-neighbour beyond v, and D the diagonal odd degree indicator. The neighbourhood missing-pair graph at v has degree (d_v−d_w)_++h(vw) at w. Thus
```
deg_R(v) = Σ_{w~v}(d_w−d_v)_+ + h_v;
2s_v     = Σ_{w~v}(d_v−d_w)_+ + h_v;
B²       = D+R  (mod 2).
```
Each full neighbourhood is seven disjoint edges, so d≤7. Average degree >6 forces a degree-seven vertex. The two-sided four-walk/degree-mixing mother also has minimum degree at least one (checked). Call the degree-seven vertices high and all other vertices low. Write δ_v=(6−d_v)_+, D₀=Σδ_v. The number of low vertices is 11−D₀. Let v have minimum degree d and let q_v count its R-neighbours that are high. Its R-neighbours and B-neighbours among other low vertices are disjoint, hence
```
q_v ≥ d(6−d)−4 + h_v + Σ_{z≠v,z not B-adjacent to v} δ_z.
```
Indeed deg_R(v)+#(low B-neighbours)=d(7−d)−Σ_{w~v}δ_w+h_v, while there are 10−D₀ other lows. A high vertex x has R-degree h_x.

## Zero total defect

If all h vanish, the inequality excludes 1≤d≤5. All degrees are therefore six (eleven points) or seven (24 points). R is supported on the eleven lows and its degrees there are their high-neighbour counts r_i. At each high vertex x its a_x low B-neighbours form an induced perfect matching in R: its missing-pair graph has degree one at each low and zero at each high; an R-edge cannot occur within its neighbourhood unless it was a missing pair there. Thus a_x is 0,2,4 or 6. Every R-edge is covered exactly once by these matchings, because its one common B-neighbour is high (low vertices have empty missing-pair graph). By commutation with B², the indicator y of the low neighbour set of a high satisfies (R+I)y=0, since R has no high row. Therefore every two-low high pays a distinct edge of a true-twin class (identical closed R-neighbourhoods).

In a true-twin class of size m and R-degree 6−s, the low B-neighbour sets, each of size s, lie outside the common closed class neighbourhood and are disjoint (an R-edge cannot have a common low B-neighbour). Consequently m≤7−s and ms≤4+s. Sum m=11 and Σms=66−X, where X is the number of low/high edges. The high population n_j of j-low highs obeys Σn_j=24, Σjn_j=X and n₂≤Σchoose(m,2). Impose the four-walk interval for ΣF², using F_i=36+r_i and F_x=49−a_x. Enumerate sorted class parameters then all weighted simple quotient graphs with target closed-row weight 7−s and distinct quotient closed rows. Try all low subsets of size 2,4,6 with induced R-perfect matching and (R+I)y=0. Use exact cover: all edges of R must be covered once, with exactly n_j columns of each cardinality. At each step choose an unpaid edge and test all still eligible masks containing it, dropping all masks sharing any paid edge. These necessary covers all fail.

The mother is regenerated from the same previously published endpoints, not re-used as counts. From 233 moment rows, 220 degree histograms (with their moments), 140 walk survivors, 2,031 mixing arrays and 1,905 after odd-cut, the four remaining zero-defect two-degree boards give:
```
 X    allowable class parameters   quotient graphs  each edge payable  jointly coverable
66               37                     0                  0                0
58              383                    93                  0                0
50              223                    24                  4                0
42                0                     0                  0                0
```

## One total defect: degree-unrestricted physical contradiction

There is exactly one defective edge, with h=1 at that edge. The incident defect sum of a minimum-degree vertex is even (2s_v=h_v), so no minimum-degree vertex is its endpoint. The total R-degree at high vertices is ≤2. The displayed minimum-degree bound rules out d=2,3,4 immediately; degree one is absent in the exact 117-edge moment population (checker tests this). If d=5, each 5-vertex needs at least one high R-neighbour. Hence there are one or two degree-five vertices, all remaining degrees six/seven. If there are two, each has exactly one high R-neighbour and the two must be B-adjacent (otherwise their positive mutual δ would each require a second high R-neighbour).

For a clean high w (h_w=0), its R-row is zero. For any bad high x (endpoint of the unique defective edge) its R-row is the singleton p. Commutation evaluated between the two high vertices gives B_wp=0. Thus no clean high is B-adjacent to such a flag p. We now split exhaustively.

* **All lows have degree six.** Both bad endpoints x,y are high, since a low cannot carry the one incident defect. At y the neighbour x has missing degree one, all other high neighbours have missing degree zero; hence its mate in the missing-pair graph is a low p, the unique R-neighbour of x. This p is B-adjacent to y but not x; it sees no clean high. It has exactly one high B-neighbour and therefore R-degree one, with R-neighbour x. Commutation between p and any clean high w forbids B_wx. The high x consequently sees just y among highs and six lows, contradicting 2s_x=6+1.

* **Two degree-five vertices.** Both dirty endpoints x,y must be high to pay two high R-incidences. As in the preceding paragraph x's unique R-neighbour p is B-adjacent to y, and y's unique R-neighbour q is B-adjacent to x. The two flags are distinct (p is B-nonadjacent to x whereas q is adjacent), and must be exactly the degree-five vertices. As proved above, p and q are B-adjacent. But the R-edge xp now has two common B-neighbours y,q, impossible.

* **A unique degree-five vertex p.** This vertex's lower bound gives at least one high R-neighbour. With two bad highs their flags are distinct as just proved; with one bad high it has only one R-neighbour. Hence p has exactly one high R-neighbour x in both cases. All other lows not adjacent to p are its R-neighbours, because the minimum-degree inequality was derived by capacity of low nonneighbours and equality holds (d=5, no other δ, h_p=0). A clean high w cannot B-neighbour p and has an even number of low B-neighbours, all degree six (use the 2s_w formula). For each such w, high/low commutation at (w,p) equates B_wx with the parity of B-neighbours of w among the low R-neighbours of p, hence with the parity among the low B-neighbours of p (p itself is not B-adjacent to w). Also w,p are nonadjacent with no R-edge, so their total common B-neighbour count is even. This gives
```
B_wx ≡ Σ_{j high, j~p} B_wj  (mod 2).
```
If there is only one bad high x, p has no high B-neighbours: x is its R-neighbour and all clean highs avoid p. Then B_wx=0, so x has seven B-neighbours of degree six while p has five there. Among the nine six-degree vertices these sets intersect in at least three, contradicting R_xp. If there are two bad highs x,y, the above x-flag p is in N(y) and y is its only high B-neighbour. Hence B_wx=B_wy for every clean high. An unmarked common B-neighbour of these adjacent endpoints would be an internal triangle, so neither has any clean high neighbour. Now x has exactly six low B-neighbours, all of degree six (it does not neighbour p), so 2s_x=6+1 is impossible. This completes the proof.

Run `python verify.py PATH_TO_FOUR_WALK PATH_TO_35SITE_115_FIBER`, using the directories from the [four-walk](https://github.com/mxym/math/commit/c0fe6fcebbdf39e748ff21b2f5270a08248b6055) and [degree-mixing](https://github.com/mxym/math/commit/8267d12a57c72d8e3e551a1b1da9f563be211a97) results. NumPy is used by the older exact checks; no numerical optimization is involved.

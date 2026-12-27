# E212 double anchors: an internal common site has extreme transferred value, and at most two exceptional values off both shores

Zhang, Yongxian

Work solely under the [E212 three-row ledger](https://github.com/mxym/math/commit/45754170ab3b6d29705801187c6351dd48d832dc), row (u,m,n,r)=(35,2,37,6). Use the [cold-replayed 37-site two-anchor theorem](https://github.com/mxym/math/commit/da00fe62f18fcaf253c8a9bc940b95fd3af2610d). The two repeated stations p,q with identical true transfer column s are nonadjacent, and l=1 or 2 of their common neighbors are ordinary (outside the 37). There are 24 exceptional exclusive neighbors and h=2-l common exceptional neighbors. The remaining exceptional sites R have size r0=11-h. This note does not exclude all configurations of these anchors or the physical E212 row.

**Claim.** Define the charge-one integer field v=(Delta s-2·1)/7. If l=1 the unique exceptional common neighbor C necessarily has **v(C)=-2**. In either case (l=1 or 2), v on R consists of +1 everywhere except for exactly one of these three lists of entries:
`(0,0)`, `(-1)`, `(-2,+2)`.
In the last possibility the +2 site is the unique tariff-eight site. Its only neighbor within R is the -2 site, and it has four distinct neighbors on the exclusive shores, all of transferred value -2. None of these necessary patterns is asserted to occur.

### A physical transferred integer field

The [native scalar pairing and norm formulas](../2026-12-25-rank42-unique123-high-footprints/) give s dot d_x=7s_x+2. More generally s has zero discriminant residue: its charge is one and its squared norm 23 is 2 modulo seven on the anisotropic residual plane. Hence s·Delta_x is 2 modulo seven for every charge-one station column. Delta is symmetric, all columns have sum -11 and satisfy A Delta_x=-4Delta_x-2·1. Direct multiplication, using A·1=14·1, proves v integral, sum(v)=-11, and Av=-4v-2·1. At p,q its value is (23-2)/7=3. At an ordinary x the column is d_f(x) for the mutual-copy involution f, so v_x=s_f(x)=-A_(p,x)=-A_(q,x) by symmetry and f²=1. Thus v=-1 at the l ordinary common sites and zero at all other ordinary sites.

At each other exceptional x, Delta_x has squared norm d=29 except for exactly one site with d=31. Its products with s equal 2+7v_x. The difference Delta_x-s, of charge zero, is either zero or has squared norm at least 22; its sum with s, of charge two, has squared norm at least 28. Applying these to d+23±2(2+7v_x) gives -2≤v_x≤1 for d=29 and -2≤v_x≤2 for d=31.

Let g=v-d_p-d_q. It satisfies Ag=-4g+2·1. Its values are zero on the anchors, +1 at every ordinary common site, zero on the other ordinary sites, v_x+1 on the exclusive shores, v_C+2 at the exceptional common site when present, and v_x on R. Any x in R has exactly two neighbors in N(p) and exactly two in N(q), since x is nonadjacent to both anchors. Thus at most four exclusive neighbors contribute to Ag(x), each worth at least -1; common neighbors contribute nonnegatively. We obtain
```
sum_{y in N(x) intersect R} v_y ≤ 6-4v_x.
```
Writing b_i,b_o for the numbers of its common inner/outer neighbors, the sharpened right-hand side is 6-4v_x-(v_C+4)b_i-3b_o (drop the inner term for l=2). Indeed there are exactly 4-2b_i-2b_o exclusive neighbors.

### Sums and the extreme common value

The total v on the 35 non-anchor exceptional sites is -17+l. At each anchor the total over neighbors is -14, so the 14-l exceptional neighbors contribute -14+l. Subtracting both neighborhood sums and restoring their intersection gives sum_R v=11-l+sum_C v. For l=1 write c=v_C; R has ten sites summing to 10+c. For l=2, R has eleven sites summing to nine. If R contains a +2 site, the previous neighbor inequality forces at least two units of negative value in R in total. These elementary constraints give:
- l=1, c>0: no distribution. c=0: all ten entries must be 1, forcing maximum R-degree two and at most ten edges. The native shore bound requires at least 14, impossible.
- l=1, c=-1: exactly nine entries 1 and one entry 0.
- l=1, c=-2 or l=2: exactly the three lists in the claim, by signed mass (or the short multiset checker below).

It remains to exclude c=-1. Let Z be the zero site, d0 its degree within R, a the number of R-edges, and j_i,j_o the total incidences from R to inside/outside common sites. The nine unit sites span at most nine edges by the neighbor inequality. At Z that inequality gives d0≤6. On summing it over R the left hand side is 2a-d0. Since c=-1, each common incidence costs three, giving 2a-d0≤24-3(j_i+j_o). But the [native edge formula and ten possible (e,T) pairs](https://github.com/mxym/math/commit/da00fe62f18fcaf253c8a9bc940b95fd3af2610d) require a=e-100+j_i+2j_o and e≥114. These force j_i=j_o=0 and e≤115. The only possibilities are (e,T)=(114,12),(115,12),(115,13). Now d0≥a-9≥5. Z has four additional exclusive neighbors, so its internal degree in the 37-site set is at least nine. Its fourteen actual neighbors form seven disjoint edges; any selection of at least nine contains at least two edges and yields two internal triangles at Z. There are already exactly six internal triangles at each anchor (one of its fourteen neighbors is ordinary), all twelve distinct and none containing Z. Hence T≥14, contradiction.

Finally, if the residual list is (-2,+2), the +2 site needs a neighbor sum in R ≤-2. Only the unique -2 can supply that, and no other site in R can be adjacent to +2 since every other site there has value 1. The equality forces all four exterior neighbor slots to be distinct exclusive sites with g=-1, i.e. v=-2, as claimed.

`python3 -I -B verify.py` checks the finite multisets, edge accounting and final triangle obstruction with integers. It uses the published native shore table, not a new exhaustive search of graphs.

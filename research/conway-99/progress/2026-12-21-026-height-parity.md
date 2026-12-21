# A parity constraint on the exterior heights of a 026

Zhang, Yongxian

Let u be a signed-unit neutral norm-26 field on a hypothetical SRG(99,14,1,2). Its shores P,N have size 13. Write T=P∪N, e for the number of internal edges in either shore and s for the total count of three-site path components across both shores. Let η=A1_P−4·1_N. On a signed site η is its internal sign degree d, and at an exterior site η is its common height h. Write H_j for the number of exterior sites of each height; no height above five is possible by the established height theorem. No rank or absence assumptions are needed.

The exact identity Aη=26·1−4·1_T−5η gives A1_O≡1_O mod 2 for O={v:η_v is odd}. This means all vertices outside O have an even number of its neighbors, and all vertices inside it have odd induced degree. If O is nonempty and size m, then, writing h_x=|N(x)∩O| outside O,
```
 7m−e(O) = (1/2)Σ_ext h_x ≤ Σ_ext binom(h_x,2) ≤ m(m−1)−e(O).
```
The first inequality holds for nonnegative even h_x and the last is the pair-codegree supply. Thus m≥8.

For a signed vertex of internal degree d, its exterior degree is 10−2d. Its exterior-height sum, subtracting the signed neighbor contributions from the exact identity, is 22−5d−Σ_{w∈N(v)∩T}d(w). Subtracting twice the exterior degree and summing over all 26 signed sites gives
```
 52−20e−2 Σ_T d² = 52−28e−4s.
```
Here Σ_T d=4e, the signed neighbors of a vertex of internal degree d number 4+2d, and Σ_T d²=4e+2s by the edge/path shape theorem. Counting these surpluses from the exterior gives −2H_1+6H_3+16H_4+30H_5, since a height-j exterior site sees 2j signed sites. Consequently
```
 H_1 = 3H_3+8H_4+15H_5−26+14e+2s,
 m   = H_1+H_3+H_5+4e−2s
     = 4H_3+8H_4+16H_5−26+18e.
```
The 4e−2s signed sites in O are the degree-one endpoints of the sign paths and edges. If e=0 then m≡2 mod4, so m is nonzero and must satisfy m≥10. In particular
```
                    H_3+2H_4+4H_5 ≥ 9               (independent shores).
```

## Exact profiles removed beyond the first moments

For e=0, put (r,k,l)=(H_3,H_4,H_5). The exterior budget and the other moment determine
```
 H_0=21−r−3k−6l, H_1=3r+8k+15l−26, H_2=78−3r−6k−10l.
```
Among nonnegative integer triples giving all three displayed counts nonnegative, the parity cut removes exactly the following ten triples (height-five count already bounded by two):
```
 (6,1,0), (4,2,0), (1,3,0), (2,3,0), (0,4,0),
 (4,0,1), (1,1,1), (2,1,1), (0,2,1), (0,0,2).
```
This count is directly checkable by iterating 0≤r≤21, 0≤k≤7 and 0≤l≤2, retaining H_0,H_1,H_2≥0 and r+2k+4l<9. These are removed from the elementary moment feasible list; for example (0,0,2) was already forbidden by the exact two-height-five theorem.

## First surviving pure height-three boundary

When e=0,H_4=H_5=0,H_3=9 the exterior sizes are (H_0,H_1,H_2,H_3)=(12,1,51,9). Then O is the nine height-three sites and the unique height-one site w. The two signed neighbors r,s of w both have exactly four O-contacts (three high contacts plus w), and all other signed sites have exactly two.

For m=10, the equality-compatible second moment is
```
 Σ_O binom(d_O,2) + 4 n_4 + 12 n_6 = 20,
```
where n_j counts exterior vertices with j O-contacts, and contacts above six are impossible from this budget. Odd degrees in O are 1,3,5 only. Since n_4≥2, solving the small nonnegative integer equation leaves two alternatives: 
* O induces five disjoint edges, with n_4=5,n_6=0.
* O has four vertices of degree three and six of degree one, with n_4=2,n_6=0.

For the first degree pattern the numerical alternative n_4=2,n_6=1 is impossible: every O vertex must have d_(exterior-4)+2d_(exterior-6)=2, by the common-neighbor pair sum at it. Thus both 4-contact sites would meet exactly the four O vertices missed by the unique 6-contact site, contrary to μ=2. In the remaining first case every O vertex has precisely two neighbors among the five 4-contact sites, giving a degree-four multigraph on the five 4-contact sites. In the second case the same row equation at each O vertex says that the number of internal degree-three O-neighbors plus the number of contacts to the signed exceptional sites r,s equals two. These are necessary reductions only.
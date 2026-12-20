# A strict root–line incidence bound: n≥1617, prism count ≤847

Research progress, 2026-12-20. Zhang, Yongxian.

In a putative strongly regular graph with parameters (99,14,1,2), write n for unordered pairs of vertex-disjoint triangles joined by exactly two edges. The [covered-root packing theorem](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-covered-root-packing/README.md) gives n≥1614. We exclude equality using a short new support estimate. This is a bound on finite graph counts, not a nonexistence proof, and makes no hypothesis about graph automorphisms.

Let g be the rook-grid count; U the number of uncovered squares; V the number of twice-covered squares not in a grid. Put δ=U−V=n+9g−2079. At vertex x let u_x,v_x count the incident marked squares, with r_x=u_x−v_x nonnegative even. Their sums are 4U,4V,4δ. The count y of vertices in the U support includes every vertex on a V. Let w=#sites with v_x>0; t=#sites with v_x≥2; ℓ=#sites with v_x=0,u_x=2; D_V=sum r_x over sites having v_x>0. Then
    4(y−w)−2ℓ ≤ 4δ−D_V.
Indeed every non-V site counted by y has at least four unmatched U corners, except lows which have two. These statements concern actual incidences, not a disjointness assumption.

Let a V-line be a graph triangle with a side of some V square. Write k for its number of V-side occurrences and S for the number of V-lines having k=1. The [local line accounting](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-endpoint-v6-lines.md) applies at any n. Every line uses a total number of U-side occurrences at least k by switching at the ends of its V sides. When k=1 it needs at least four U sides and at least two unmatched corner-axis incidences on its V cores. To recall the stronger singleton step, let pq be the unique V side and r its triangle cap. The U switched at p and q use pr and qr and meet just at r. Neither is active at r as a switch there would require the absent V side rq or rp. If each of pr,qr belonged to only one U, the two would have to pair at r and share another site, impossible. The two multiplicities have equal parity by the local sign-pairing argument; their sum is at least four. Subtracting the two claims already matched at p,q gives at least two unmatched U corner-axis incidences at the V cores. Each actual unmatched corner can be charged on at most its two axes. Thus D_V≥S. The [low-site lemma](https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-20-endpoint-extra8/README.md) puts at least 7ℓ U-side incidences wholly on V-free lines, each U has at most one low site, and ℓ≤2δ/3. There are 4U sides total, 4V V-side occurrences and ≥3 extra singleton-line charges per singleton, hence
    7ℓ+3S≤4δ,      ℓ≤min(floor(2δ/3),floor(U/2),floor(4δ/7)).

**New strict term.** Let B count distinct incidences (V-core site, V-axis through it). The 4V selected side occurrences have 8V endpoints when counted on their graph lines, so the total number of repetitions on individual lines is R=8V−B. Each V core uses at least two axes; a site on two or more V cores needs at least three, since one two-axis cell has at most one nongrid degree-two site. Thus B≥2w+t. A line with k≥2 uses at most three distinct sites, so its individual repetitions are at least 2k−3≥k−1. Such a line also has k≤2(k−1). Therefore
    4V−S ≤ 2R ≤16V−4w−2t,
    w ≤ 3V + S/4 − t/2.
Using the preceding bound on y and D_V≥S cancels S and yields the unconditional inequality
    y ≤ 3V + δ + (ℓ−t)/2.                         (*)
If t=0, all V cores are disjoint. Two V squares on the same graph triangle would have sides meeting at some site, impossible; a single square cannot contribute two sides of a triangle. Therefore S=4V and 12V≤4δ. In particular 3V>δ forces t≥1. No assumption is made that equality in any relaxation is realizable.

**Comparison with the reference.** Let X=99−y, b(g)=max{i≥0 : 3i−2floor(i/2)≤g}. Equations (1)–(3) of covered-root packing require
    h+12V≤9(2n−2772−8g),
    h≥2X+5 max(0,X−b(g))+6 max(0,X−floor(2g/3)).
One also retains y≤min(99,2δ+4V,floor((14δ+4V)/3)). The upper bounds on y only decrease the lower bound on h, so using their minimum is conservative. For integer-domain completeness, use 0≤g≤floor(2079/9), δ≥0, and 0≤V≤floor(9(2n−2772−8g)/12). No numerical solver is involved.

At n=1614, dropping t from (*) leaves only (g,V,δ)=(53,19,12) and (53,20,12). For these the low cap is 6, and the weak upper y is respectively 72,75. Both require t≥1, reducing these upper values to 71,74. In the first case (1) permits h≤60 but (3) requires h≥66; in the second it permits h≤48 but requires h≥50. Thus neither is possible. Since n+3P=4158, where P is the prism count, this gives n≥1617 and P≤847. The induced hexagon count is at least 210,903 by the identity 209286+n as cited in the [crossing-bound proof](2026-12-20-crossing-bound/README.md). This strengthens the linked repository result; no broader priority claim is made.

At n=1617 the same current relaxation (not realizability) leaves g=53,V=14..28; g=54,V=11..22; g=55,V=8..13; g=56,V=6. Run python3 check_strict_root_lines.py (standard library). SHA-256 2d7d9d97b587b11d1d7c7c45278997ad0fcc1efe7ae5a51f91b3ebccf1a392d9.


## `check_strict_root_lines.py`

```python
"""Replay the universal lines/roots inequalities at the n=1614 crossing endpoint.
No third-party dependency. Integers only. No symmetry assumption.
"""
def b(g):
    return max(i for i in range(100) if 3*i-2*(i//2)<=g)
def check(n,strict):
    out=[]
    for g in range(2079//9+1):
        d=n+9*g-2079
        cap=9*(2*n-2772-8*g)
        if d<0 or cap<0:continue
        for v in range(cap//12+1):
            u=v+d
            ell=min(2*d//3,u//2,4*d//7)
            # Disjoint cores would imply every V-line is a singleton, hence 12V<=4delta.
            repeat=int(3*v>d) if strict else 0
            y=min(99,2*d+4*v,(14*d+4*v)//3,
                  3*v+d+(ell-repeat)//2)
            X=99-y
            h=2*X+5*max(0,X-b(g))+6*max(0,X-2*g//3)
            if h+12*v<=cap:out.append((g,v,ell,y,X,h,cap-12*v-h))
    return out
if __name__=='__main__':
    r=check(1614,False)
    print('without strict multiple-axis term',r)
    assert r==[(53,19,6,72,27,59,1),(53,20,6,75,24,48,0)]
    assert not check(1614,True)
    print('with strict multiple-axis term: no survivors')
    r=check(1617,True)
    for g in sorted({p[0]for p in r}):
        print('n=1617 outer V, g=',g,':',[p[1]for p in r if p[0]==g])
```

# Small whole components of a 337: the eight- and nine-site boundaries

Zhang, Yongxian

Assume a putative SRG(99,14,1,2) has a 337 and no signed-unit 026. Write P={p,q} for the positive pair, N for its 35 negatives, Z for its 62 zeros, S for a whole component of the induced graph on N, r=|S|, and x,y,c for the contact counts at p, at q and at both. The [component-height identities](COMPONENT-HEIGHTS.md) and [density bounds](DENSITY.md) give x,y≥2, 2e=2r+x+y, e≤10,11 respectively for r=8,9; hence x=y=2 in both cases. The common contacts of p,q are negative and have no other common neighbors, and are nonadjacent. If c=2, each has four neighbors in S, all outside this pair, and these two sets are disjoint. This requires r≥10. In particular c=2 is impossible for r=8 or 9.

For r=9,c=0 the heights h(z)=|S∩N(z)| have *no distributional freedom*. On the separate four-element sets of zero neighbors of p and q the sums are 10 each; on the remaining 54 zeros the sum is 80. The sum of the 62 squared heights is 184. The integer lower bounds on these three square sums are 26,26,132 respectively, attaining 184. Consequently each near group has heights (2,2,3,3); the far group has 28 ones and 26 twos. At each of the four height-three near zeros z, let d be its count of contacts to the four near negatives of S. The sum of h on its six zero neighbors is exactly 7−d by the component-height identity. Hence d≤1, no such z has a height-three zero neighbor, and at most one zero neighbor of z can have height two. If d=1 all six have height one. No negative triangle or rank hypothesis enters.

At r=8 the only remaining contact possibility is c=0 and all four far S-sites are isolated *in the far negative forest*, not necessarily in S. Each of these four sites is therefore joined to two near S-sites, and the four near sites induce exactly two edges. This is not an exclusion of r=8. The proof and residual cases are recorded below.

**Size eight: height dichotomy.** Write L,R,F for the sums of h over the two disjoint size-four near decks and the 54 far zeros. They are 8−c,8−c,72+2c respectively, and the square sum is 144−2c. Relative to the three groupwise integer square minima the surplus is 4 when c=0 and 2 when c=1. (In particular the far sum is 74, not 66, at c=1.) With δ=1 for a near zero and 0 otherwise and d counting adjacent S-contacts with multiplicity to the two roots, the exact local equation is
```
sum_{w in Z adjacent to z} h(w)=16−3h(z)−d−2δ.
```
A zero with h≥3 needs a zero-height neighbor: its right side is at most 7−2δ, whereas it has 8−2δ zero neighbors. For each far site the excess over the affine lower bound h²≥3h−2 is (h−1)(h−2), costing two for h=0 or 3. At c=1 a near zero height zero costs at least four above the (1,2,2,2) minimum; a near height three costs at least two. Thus a height three and height zero cannot coexist there. At c=0 a near zero at height zero would itself overspend the surplus (squares ≥22 instead of 16). Hence either every zero has h≤2, or there is precisely one h=3 and one h=0, the latter far. All other heights are 1 or 2. The old height-three zero must see the old height-zero zero; all of its other zero neighbors have h=1, and d=0, by the displayed local equation. In particular its three S-contacts are far negatives.

Let D=3I−A. The integral field f=b+1+D1_S has charge two and norm squared 34 (the multiple-mark formula). It equals 1−η on S, where η is the number of root contacts, 0 at p,q and all outside negatives, and 1−h on Z. Its only possible doubled entry is the single old high zero. Let U be a two-vertex component ab of the far negative forest contained in S. Then f−D1_U is neutral of cost 26. Its coordinates at a,b are −1. No other old far negative in S touches either a or b, and a height-zero zero cannot touch S. The cap of the edge has f≤−1: if it is inside S it must be the common root-contact of their negative triangle, and if outside it is necessarily an old zero with h≥2. Thus there is no positive double. Its only possible negative double would be the old h=3 site not touching a or b. Such a site occurs only when c=0, and sees three of the four far S-vertices, so cannot miss both. This contradicts absence of signed-unit 026. A far component of size four is impossible as well: for a consecutive triple U in that path, f−D1_U has charge −1 and squared cost 21, so is signed unit, but the fourth far site would have value two.

The far forest has components of sizes ≤4 by the [short-path result](../2026-12-20-337-short-paths.md). At c=1 there are five far sites and three near sites a,b,d, with a common and b,d exclusive. Five far isolates would require five near pairs, but ab,ad have capacity at most one each (a root common neighbor) and bd at most two. Otherwise a three-path and two isolates would force exactly two near-near edges by the negative degrees, hence a path on a,b,d. Only one further common-neighbor slot across all three pairs remains: if its center is a, both edge slots were spent on their common roots and bd already shares a; if its center is b, ab already shares a root, bd has at most one, and ad already shares b and a root. This is insufficient for the two isolates. At c=0 a far three-path and one isolate force four near-near edges. There is no near triangle since an all-negative triangle has exactly one contact to each root. Thus the four near sites form a 4-cycle. The isolate cannot join opposite corners, whose two common neighbors are used. It forms a negative triangle with adjacent corners; their other two near corners are then both the exterior negative neighbors of this triangle and are adjacent, contradicting the [triangle reflection](../2026-12-20-337-negative-triangles.md). This leaves four far isolates and two near-near edges.

**Nine remaining marked shapes.** Number the p-only near sites 0,1 and the q-only ones 2,3. A row lists the two near-near edges, then the multiset of four near pairs reached by the unlabeled far sites. The last columns are the number of choices of the *omitted* far vertex allowed by the elementary high-site tests below, not numbers of completions.

```
near edges | far pairs     | high | near high
01 02      | 02 13 13 23   |  2   |  2
01 02      | 03 12 13 23   |  4   |  1
01 23      | 02 02 13 13   |  0   |  0
01 23      | 02 03 12 13   |  4   |  0
02 03      | 02 12 13 13   |  2   |  0
02 13      | 01 02 13 23   |  4   |  2
02 13      | 01 03 12 23   |  4   |  2
02 13      | 02 03 12 13   |  4   |  0
02 13      | 03 03 12 12   |  0   |  0
```
A height-three site sees three of the four far vertices. The three pairs must be distinct, otherwise two far sites already share both near endpoints and also the high zero. If the high zero is near, its five height-one zero neighbors other than the unique height-zero neighbor are all used as common neighbors with the four far sites: one for each of its three far neighbors and two for the omitted far site. No negative or positive intermediate can contribute to these pairs. Thus the three far pairs have near-vertex degrees (1,1,2,2) or its root-swapped version: for each near S-vertex i, its two common neighbors with the high zero are accounted for by the shared positive root, if any, and the far vertices of the selected triple adjacent to i. Consequently only seven shapes can have a high zero, and only four a near high zero.

In the complementary branch h≤2 and c=0, both near groups have height 2 everywhere. The far sum and the square surplus force precisely two far zeros of height zero. The field f is an actual signed-unit 234 with six independent positive sites: the four far negatives in S and the two height-zero zeros. The latter are nonadjacent since each of their eight zero neighbors has h=2 (the local equation gives sum 16), and both miss S. At each such zero u, the eight 2-subsets of S belonging to its eight zero neighbors form a simple spanning 2-factor. Every S-vertex has two common neighbors with u, necessarily zeros. If two of these masks coincided, the two corresponding zeros would share both S-vertices and u. Neither this factor nor any shape above supplies a graph completion.

All statements are necessary, and neither the entire size-eight case nor the size-nine case is excluded.

## Reproduction (Python 3 standard library)
```python
from itertools import combinations, combinations_with_replacement, permutations, product
from collections import Counter
def run():
    V=range(4)
    edges=list(combinations(V,2))
    same={0,1}
    maps=[u+v for u,v in product(permutations((0,1)),permutations((2,3)))]
    def norm(A,L,m):
        def image(pair): return tuple(sorted(m[v] for v in pair))
        return tuple(sorted(map(image,A))),tuple(sorted(map(image,L)))
    ans=set(); ordered=set()
    for A in combinations(edges,2):
        for L in combinations_with_replacement(edges,4):
            if any(sum(v in edge for edge in A+L)!=3 for v in V):continue
            nb=[set() for _ in range(10)]
            def link(i,j):nb[i].add(j);nb[j].add(i)
            for edge in A:link(*edge)
            for j,edge in enumerate(L,4):
                for v in edge:link(v,j)
            for v in V:link(v,8 if v in same else 9)
            seen={0}
            for _ in range(8):seen|=set.union(*(nb[v]&set(range(8)) for v in list(seen)))
            if len(seen)!=8:continue
            if any(len(nb[i]&nb[j])>2-int(j in nb[i]) for i,j in combinations(range(10),2)):continue
            tris=[set(t) for t in combinations(range(8),3)
                  if all(j in nb[i] for i,j in combinations(t,2))]
            if any(len(T&{0,1})!=1 or len(T&{2,3})!=1 for T in tris):continue
            if any(T&U or any(nb[v]&U for v in T) for T,U in combinations(tris,2)):continue
            ordered.add(min(norm(A,L,m) for m in maps))
            both=maps+[m[2:]+m[:2] for m in maps]
            ans.add(min(norm(A,L,m) for m in both))
    print('ordered',len(ordered),'unordered',len(ans))
    for A,L in sorted(ans):
        print(' '.join(''.join(map(str,e)) for e in A),'|',
              ' '.join(''.join(map(str,e)) for e in L))
    for A,L in sorted(ans):
        counts=[0,0]
        for j in range(4):
            T=L[:j]+L[j+1:]
            if len(set(T))!=3:continue
            counts[0]+=1
            ds=tuple(sum(i in e for e in T) for i in V)
            counts[1]+=ds in [(1,1,2,2),(2,2,1,1)]
        print('high / near high',*counts)
    assert len(ordered)==12 and len(ans)==9
if __name__=='__main__':run()
```

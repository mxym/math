# An entire 72-site anchor inventory from two complementary real grids, and triple-full deficit 60

Zhang, Yongxian

For an SRG(99,14,1,2), a balanced triple of actual prism components around a central grid forces the **entire graph** to have one of six normalized 27-site geometries. In each geometry the complete set of anchor triples of the other 72 actual sites has at most 4,36,36,324,56,64 possibilities in the canonical labeling; this is a necessary condition, not a construction. Independently, around a grid with all three parallel rows full the number of balanced triples is at most **five** (previously six). Its thirty ordinary triangle deficits consequently sum to at least **60**. Neither statement settles existence. All ranks are included.

## Complete 27-site core

Use the [physical balanced-triple theorem and notation](https://github.com/mxym/math/commit/5f8ddafd2006cca1305d3c04151e1768c33d8e14). A balanced triple consists of one six-site prism component from each of three row colours, such that their first rows form one actual 9-grid and their second rows another one. Denote these grids by layers 1 and 2, and the central grid by layer 0. Each fixed row colour also gives an actual 9-grid transverse to those three layers, namely its core triangle and the two complementary rows of that component. Each of the six 9-grids is equitable: adjacent sites already have their unique common neighbour inside the grid, nonadjacent sites have two there, and the 90 edges leaving it exhaust its 90 exterior sites.

Index the 27 sites by (s,r,t), where s is the layer, r the core row colour, and t the column of the original core anchor. Two sites in different layers are adjacent precisely when they have the same (r,t). This holds between the outer layers as the three points in fixed (r,t) are the corresponding column of the transverse 9-grid; no other cross edges can occur by equitability. Within layer s its three rows are triangles, and between rows adjacency means equality of column labels c[s,r](t). We can choose all three permutations c[0,r] and the three c[s,0] to be identity, leaving four permutations of three entries (1296 possibilities). This normalization keeps all assignments, even if equivalent after a further relabeling.

An exterior site touches every layer and every transverse grid once. Its (three) anchors therefore occupy a transversal of the 3 by 3 array of cells (s,r); each anchor picks one t. No two exterior sites share the same anchor triple (the remainder of their neighbourhoods need not agree): any two distinct sites have at most two common neighbours. For sites i≠j in the 27-core Y the number of exterior anchors simultaneously hitting them is exactly
```
R[i,j] = 2 − 1(i~j) − |N_Y(i) ∩ N_Y(j)|.
```
A negative R forbids the core. We permit each transversal triple S only if its three pairs have R>0 and, for every y in Y, |N_Y(y)∩S| ≤ 2−1(y∈S). The latter is the common-neighbour budget between y and the exterior site itself. For pairs from two distinct rows and layers their transversal permutation is unique. Therefore inside each of the six transversal permutations we enumerate the complete binary 3×3×3 table of present triples with its three known pair margins R, choosing the demanded number of third entries at each of the nine positions for the first two cells and checking the other two pair margins. Every exterior site occurs exactly once. The six independent choices give a complete necessary list of 72-anchor inventories; no selection assigns the as yet unknown exterior edges or proves existence.

Here is the isomorphism reduction used *only* for these 27-site diagrams (no global graph automorphism is assumed). Permute the three layers and the three row colours. If the new first layer/colour are s0,r0, the normalized new map in cell (s,r) is
```
inv(c[s,r0]) ◦ c[s,r] ◦ inv(c[s0,r]) ◦ c[s0,r0].
```
Indeed the last two factors choose the within-row t labeling to normalize the first layer, and the first factor normalizes the first row. A simultaneous conjugation by any permutation still preserves this normalization. Thus each orbit preserves both geometry and anchor counts. The orbit representatives having nonzero table counts are below; the four cell permutations are written as their zero-based lexicographic indices in S3:
```
tuple       orbit size   inventory choices
0 1 2 4         108             4
0 1 3 4         108            36
0 3 1 2         108            36
1 2 2 1          54           324
1 2 4 5          36            56
3 4 4 3           2            64
```
These are 520 anchor inventories across six orbit representatives, or 27,848 allowing all 1296 normal labelings. Within a representative some choices may be equivalent under its stabilizer. The other three preliminary orbits fail a pair margin; all 1296 are tested.

## A genuine shared center cannot exhaust its own group

We retain the notation of the cited paper: h=x_U−x_V for paired triangles U,V, with x_T=Σ_{i∈T}√7 Πe_i and Π the −4 orthogonal projector. Different h's in a colour are perpendicular. Use station value h(y)=h·(√7 Πe_y); the tight frame identity gives Σ_y h(y)k(y)=7 h·k. Explicitly 7Π=3I−A+J/9, so h(y)=3(1_U−1_V)(y)−|N(y)∩U|+|N(y)∩V|. On its own paired six sites h(y)=±2, and it vanishes on the other components of that colour and on the central grid. On each foreign six-site component it is ±1 with three signs each (the six sites are perfectly matched).

Suppose two balanced triples share component a in colour A. Orient them as a+b+c=a+b′+c′=0 in colours A,B,C. Distinct b,b′ are perpendicular. On the 18 sites in the three C-components other than c,c′ we have b=b′=−a (here and below equalities are pointwise), so positive product contributes 18. On c, b′=−a and b=−a−c; since a,b,b′ take unit values, b and b′ are opposite at all six sites, and similarly on c′. Thus colour C contributes 6. On the six sites of a, b=b′=−a/2, contributing another 6. On colour B and central grid the product is zero.

For any other A-component d participating in a balanced triple outside these two, if its partners are different from b,b′,c,c′, then d·(b−b′)=0: the B partner is perpendicular to b,b′ and the C partner is perpendicular to c,c′ with c−c′=−b+b′. Thus on d's two 3-site rows the sign patterns of b,b′ have equal row sums (d=x_{d+}−x_{d−}, and each pattern has total zero on the six). On three sites, two unit patterns with equal sum have scalar product at least −1. Hence each such d contributes at least −2.

In the all-full case the published switching-block decomposition says: either there is a unique block and only four balanced triples, or the entire incidence hypergraph decomposes into isolated singles (three components) and isolated doubles (five). In the latter case if six balanced triples existed among 15 components, 3s+5t≤15 and s+2t=6 force s=0,t=3. They use every component. The four A-components outside the chosen center then have partners disjoint from this double. But then Σ_y b(y)b′(y) ≥ 6+6−8=4>0, contradicting b⊥b′. This rules out six. The previous exact price 90−6b on the thirty outside row triangles is consequently at least 60.

Reproduce with `python3 -I -B verify.py` (Python standard library only).

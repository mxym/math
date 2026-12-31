# A full-label graph obstruction: 364 without 018

Zhang, Yongxian

For a hypothetical SRG(99,14,1,2) of station rank 38 over F7, let T,N be the numbers of genuine unoriented 026 and 018 axes. For every palette,
~~~
T + 12N ≥ 364,   T + 11N ≥ 350,   T + 10N ≥ 332,   T + 9N ≥ 306.
~~~
In particular without 018 at least **364** genuine 026 axes are necessary. These are lower bounds, not branch exclusions. The new local result is that **23 ordinary 016 axes through a station using exactly twelve active tips force at least 125 square pairs there**. Multiplicity totals alone gave only 123.

## A graph on twelve tips

Fix such a station x and orient the 23 axes positively at x. Recall the [ordinary-star rules](../2026-12-28-rank38-ordinary-016-cap142/) and the [square count](../2026-12-31-rank38-ordinary-square-stars-313/). Each axis chooses a block of four negative neighbors (tips) among the fourteen. The tips in a block lie in different mate pairs of the neighborhood matching. Each nonmate pair labels a remote station via its other common neighbor. Five pairs of the block are full: their labels are positive on that axis. The sixth pair is private, never used by another block, even as a full pair. No triple occurs in two blocks.

Join two of the twelve used tips if their pair is ever full. Each block therefore induces a diamond, with the two peripheral tips on its missing edge and the other two called central. Let s be the number of edges. For j=5 or 6 fully active mate pairs, the two square-count bounds give
~~~
s ≤ min{66−j−23, 84−46−1+(7−12+j)} = 37.
~~~
Write v for the number of blocks on an edge. Then 1≤v≤5 (the pair and its two mates leave ten fresh tips), and Σv=115. The square-pair count is
~~~
P = Σ binom(v,2) = 345−6s + Σ (v−3)(v−4)/2.
~~~
Suppose P≤124. Necessarily s=37. There are no edges of weight one, and the counts of edges of weights (2,4,5) are (0,4,0), (0,2,1), or (1,5,0), with all remaining edges of weight three. Thus at most one edge is exceptional (weight two or five).

## Necessary incidence profiles

For each tip i record (d,r,u,a,b,c): degree, block occurrences, peripheral occurrences and numbers of incident edges of weights 2,4,5. There are r−u central occurrences. Totals of d,r,u are 74,92,46, and the last three columns sum to twice the respective edge counts. In particular a,b,c individually cannot exceed the corresponding global edge counts. Use
~~~
0≤u≤r,     3r−u = 3d−a+b+2c,     d+u≤11,
3r−2u ≤ binom(d,2)−max(0,d−6),    Σ max(0,d+2u−12) ≤ 23.
~~~
The equality counts incident edges with multiplicity. The u private partners are distinct nonneighbors in the full graph. Equality d+u=11 requires an inactive mate, possible at most twice. Since Σ(d+u)=120, the sum of deficits below ten is at most two, so d+u≥8. The next inequality counts pairs of full partners used with i (three for a central use, one for a peripheral use). There is no repeated triple, and the d partners lie in at most six mate groups. The last bound is the shared-label count: among twelve remote labels involving i, the u private tip pairs and the u private extra positive sites supported via i are disjoint from all d full labels. A shared label costs one private tip pair and can be charged only at its unique supporting endpoint. See the [shared-label proof](../2026-12-28-rank38-ordinary-016-cap142/#three-further-necessary-tests).

For an edge ij of weight v with C common neighbors in the full graph,
~~~
v ≤ C ≤ d_i+d_j−2−2v,     v ≤ (r_i−u_i)+(r_j−u_j).
~~~
Indeed at least one of the other two tips in each block is central and hence common to i and j. The two other tips per block are all distinct across the v blocks and belong to the union of the neighborhoods with i,j removed. Also at least one of i,j is central in each block. This proves both bounds and implies d_i,d_j≥v+1 and d_i+d_j≥3v+2.

In particular d≥4: every tip occurs in a block, has at least two full partners and is incident with at least one weight ≥3. For d=4 the incidence tests above give only (4,6,6,0,0,0). Each such low tip has a four-clique of neighbors: the six peripheral occurrences use all six pairs, which are central pairs. No two low tips are adjacent by the edge bounds.

## Finite graph check

Enumerate unordered multisets of twelve types by their column totals and budgets. At both ends of the single exceptional edge the corresponding tag is present, so insist on that edge with its correct weight. Everywhere else use the lower weight three; this relaxes both bounds on C. First check that every vertex has enough potential neighbors using the degree and central-use inequalities, including enough possible partners tagged for its weight-four edges.

For a higher-degree tip j write λ for its number of low neighbors, M=r−u for its number of central occurrences, and l for the total number of low tips. Necessarily
~~~
max(0,d−(11−l)) ≤ λ ≤ min(l,d−3,d−a−b−c),
3λ ≤ 2M,      3λ−binom(λ,2) ≤ M.
~~~
For λ>0 also d≥7 by the edge bound. Indeed a low neighbor forces three other high neighbors by its clique, and all edges to low tips have weight three. Each low neighbor requires three uses of j as a center; at most two low tips share any use, and a given pair of low tips can share only one use (they would be the private pair). These facts give the last two inequalities. The checker decreases an upper limit while that value violates the last inequality; a value passed over in this way is itself impossible.

Choose the low neighborhoods in nondecreasing mask order, valid since all low rows have the same type and no edges to one another. Force the resulting cliques. Complete the remaining upper triangle one row at a time, meeting degrees and required edges. If the remaining degree at a later vertex needs all available slots, its current edge is compulsory. Check the common-neighbor bounds on an edge when both rows are complete.

Finally count e, the number of edges induced by the d neighbors of each vertex. Necessarily
~~~
e ≥ 2r−u,      binom(d,2)−e ≥ r−u.
~~~
Each central occurrence has two full pairs and one private pair among its three other tips. Each peripheral occurrence supplies one full pair between its two central partners. All these neighbor pairs are distinct by triple uniqueness. Even without a complete weight assignment the following counts result:
~~~
(2,4,5) counts   profiles   enough partners   low rows   graphs   after e test
(0,4,0)             150           63            2712         0         0
(0,2,1)             122           45             437         0         0
(1,5,0)            5198         1862           84766       315         0
~~~
Thus P≥125. These are search counts with only the stated ordering reductions, not counts up to graph isomorphism.

## Transfer to the whole graph

Repeat the [station-saturation argument](../2026-12-31-rank38-station-saturation-360/) with exactly one change. At (m,k)=(23,12) take the maximum of the old square lower bound and 125. For local cost 19012k+292P−13133m, the minimum is now −37415; with two remote empty stars it is −36247. For zero, one, or at least two empty stars, respectively, the global lower bounds are −3567932, −3572744, and −3548663. For the last case use 69 stations at the two-hole price, 28 at the unrestricted price and two at zero. With F the Fano population, p=binom(F,2), h the number of Fano pairs of absolute product four, this yields
~~~
2399T + 18600F + 30223N ≥ 1460913 + 292(p−h).
~~~
Use precisely the Fano support and projection tests of the linked argument, including the discrete saturation gap. For N=0,…,43 the first T allowed by these necessary inequalities is
~~~
364 352 341 329 317 305 293 281 269 258
246 234 222 210 198 186 175 163 153 142
132 122 112 102  92  82  73  64  54  45
 39  33  28  24  21  18  14  10   8   6
  5   3   1   0
~~~
Feasibility of the relaxed counts is monotone in T for fixed N. Checking each value and its predecessor suffices, and N≥44 is immediate. No lower-bound endpoint is asserted to occur.

Run `python3 -IBu verify.py` in this directory. The checker rebuilds the profiles, compiles `full.cpp` in a temporary directory (GCC or Clang with C++17 as `c++`), checks the census, and recomputes the integer frontier. No solver, precomputed charts or nonstandard Python modules are required.

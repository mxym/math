# An all-double-mixed low triple is impossible at an independent 020 seed

Zhang, Yongxian

Fix independent-shore signed-unit neutral norm-20 fields at the same positive closed-star seed x,T as in the rooted triple-020 result (ten positive and ten negative sites per field). Suppose f_1,f_2,f_3 are distinct and all three products equal 6. **At least one pair difference has at most one doubled coordinate in total.** Thus not all three raw norm-28 differences can have both a positive and a negative double. This result does not eliminate such a low triple or the remaining six-type rank-38 face. The geometric theorem itself is independent of rank and does not require a shared maximal extension.

The [preceding low-difference reconstruction note](../2026-12-21-same020-low-doubles-reconstruction.md) (also included in the archive) proves that each sign can have at most one double and that q−5 equals the sum of three nonnegative integral defects. Here we need one additional exclusion.

## The nonadjacent mixed-pair exclusion

Let f,g have product 6 and have both double sites u=(+1,−1), v=(−1,+1) in (f,g) evaluations, with u,v nonadjacent. If f and g share five negative sites (the four of T and one farther common negative), then their common positive sites number three, since q = c+l−2. This configuration is impossible.

Write d=f−g. The field L=d−D_u+D_v is a genuine neutral Fano 014: its norm is 28+46+2(−2)−56=14 with D=3I−A. Its two independent seven-site shores induce a 4-regular bipartite graph, consuming all 2 binom(7,2) common-neighbor slots on each sign. Thus an external Fano zero has either no signed neighbors or exactly one on each shore. The two far parent labels of u,v at x share exactly one node in N(x): L has one positive or fewer there, while the far sites have distinct two-element labels. Call their unshared parents a (of u) and b (of v), and their shared parent c0. Then L(a)=+1, L(b)=−1, L(c0)=0; these are all outside T. The point c0 is one of the two common neighbors of u,v; the other lies outside the closed star of x. As u is Fano-negative and v positive, only the four Fano-positive neighbors of u, the four Fano-negative neighbors of v, and the two common exterior neighbors can have (f,g)=(0,0) while adjacent to a mixed station. Every other neighbor of u (respectively v) is of difference −1 (respectively +1): four are f-negative, four g-positive at u; four f-positive, four g-negative at v. These counts follow from the independent 020 shores and the preceding Fano identity.

The checker uses 22 colors. The first six are x; T; a; b; c0; other link vertices (sizes 1,4,1,1,1,7). Next are u,v, the remaining common-positive sites, and remaining common-negative sites (1,1,2,1). The single-difference classes, in order, are (f+,g0) adjacent to v / not adjacent to v; (f0,g−) adjacent to v / not; (f−,g0) adjacent to u / not; (f0,g+) adjacent to u / not. Sizes are respectively (4,2),(4,0),(4,0),(4,2). Finally the remaining (0,0) classes are u-only, v-only, both, neither (3,3,1,remainder). These data also determine L at every station by L=d−D_u+D_v. For example the u-only zero class is Fano-positive and the v-only zero class Fano-negative.

Exhaustively generate all multiplicity vectors for the fourteen neighbors of a station of each color. The total counts for the f/g positive/negative classes are (0,4) or (4,0) at a nonzero, and (h,h) with 0≤h≤4 at zero; for L the zero bound is one. For neutral independent 020 the zero-height bound follows from 20−h two-walks to the ten positives, of which the h negative neighbors already account for 4h. A far point has two link neighbors, a link point one, and x fourteen. Neighbor counts to x,u,v are fixed by their roles, and no class can supply more than its size minus the center itself. This yields 10,862 signatures. In the c=3,l=5 case the extra common far negative exhausts q−5=1; all six pair centers are covered, both fields have h=4, both common far positives are centers and no other far positive outside the mixed sites can have zero T parents. Filter by these facts, and by the specified neighbor counts of the singleton stations u and v themselves. This retains 10,436 columns.

For each central color i and its neighbor signature z, use its class-count row; edge balances between distinct colors; and for each j≤k the two-walk identity with column value z_j(z_k−[j=k])+[i=j]z_k and demand 2C_j(C_k−[j=k]), where C is the color population vector. Also require four positive centers in each field and two common positive centers. Each graph would give a nonnegative count of these 10,436 column types matching all demands. The attached integer coefficient vector evaluates nonnegatively on every column and to −605,579,515 on the demand, a contradiction. No exhaustive graph sampler, floating-point test or LP solver is used in replay.

## Three pair differences

Suppose all three products are six and every pair has both doubles. Let k_i=h_i−3, the number of zero-T far positives of f_i. Each pair needs one opposite occurrence from each source, so each k_i≥1; the defect-one identity bounds them by two and at most one can equal two. If k_i=2 while the other two are one, the unique zero-T positive of one of those others must be negative in both its partners. Thus the pair consisting of source i and the remaining source has an extra common far negative. Yet its two-versus-one zero-T counts already use its only defect on one unopposed occurrence, a contradiction.

So all k_i=1. Let u_i be the unique zero-T positive of source i; both other sources must be negative there. The three u_i are distinct. For each pair of sources its two opposite double sites u_i,u_j are nonadjacent since they lie on the negative shore of the third source. That pair also shares the remaining u_k as a common far negative. Its sole possible extra negative beyond T is precisely this one (q−5=1); hence it has c=3,l=5, which has just been excluded. This proves the claim. On a seed where all pair products are at most six, the existing triple-444 inequality forces all three to equal six; the conclusion therefore applies to every such triple.

## Verify

Build and run with standard C++17 and Python 3+NumPy:
```sh
c++ -O3 -std=c++17 signatures.cpp -o sig
python3 verify.py ./sig
```
The signature bytes are generated from scratch; the checker recomputes all integer column products. Runtime ordinarily a few seconds.
**Independent replay.** Regenerated the 10,862 signatures, filtered to all 10,436 certificate columns, and checked the strict integer margin 605,579,515 with C++17 and NumPy. Archive SHA-256: `d3c092d49571288669c6eef750f537007ca592874ac2d2f5353e7c79f047548f`.

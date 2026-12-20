# Four more A₂ support cores are impossible

Research: Zhang, Yongxian.

Use the 19 signed 21-site A₂ representatives of [471fa642](https://github.com/mxym/math/commit/471fa642352db6c8db1956ea5f60eb87b80247ad). The optional old marginal test there excludes IDs 7,28,29,30,31,43. We additionally exclude **2, 4, 6, 11** using all shared double sites but without prescribing the unknown edges between new sites. Thus at most nine of the 19 coarse A₂ support patterns remain (IDs 0, 1, 3, 10, 13, 19, 38, 39, 40); an unexcluded pattern is not a graph.

### The original single-root bound

For any standard signed 14-support R, there are 7 doubles D with four R neighbors, 61 singles S with two, and 17 zero sites Z. In either shore the seven uncovered same-sign pairs, each of residual common-neighbor capacity one, are 14,15,23,26,35,46,56; each double witnesses one pair per shore. If d has a neighbors in D, it has 6−2a in S and 4+a in Z. Indeed A²1_R=12·1_R−A1_R+28 and the four neighbors in R of d each have three contacts in R. At a zero vertex the Z-degree equals its number c of D neighbors by the same identity. Let e denote edges within D. Then Σ_Z c=28+2e. Counting common neighbors of D-pairs gives ≤42−e, of which 20 occur on R because each shore has four sites on two uncovered pairs and two on three. Therefore 22−e≥Σ_Z binom(c,2)≥Σ_Z(c−1)=11+2e, proving e≤3 without invoking any numerical optimization.

### Exact shared-double enumeration

Every outside site double for at least one of the three 14-root supports must fill an unfilled same-sign pair in that support, since each such pair has capacity one. Every such unfilled pair must be filled by a double. Generate all admissible new 21-neighbor masks as in 471fa642; choose an exact cover of these required pairs. Reject two different new vertices already sharing three old sites, depleted physical old-pair capacity, or more than three known double–double edges for one root. For each selected cover, subtract all its known incidences and check that the unselected non-double masks can still cover the old 21-site degree and pair demands (optional upper bound). No adjacency between two selected double sites is assigned or silently filled in. Search statistics:

|ID|required pairs|exact covers before last supply test|left|exact certificates|
|--:|--:|--:|--:|--:|
|2|24|692|198|198|
|4|24|464|7|7|
|6|24|1,196|30|30|
|11|24|116|56|56|

Rows describe complete necessary cases; no symmetry compression and no search cutoff occurs for these IDs.

### Unknown edges retained, not treated as absent

For a cover enlarge the initial 21 vertices by all its named double sites. Let G₀ record the known contacts, with zero *placeholders* among new–new pairs. For exterior word generation all zero placeholders are used only for upper bounds: adding true edges cannot increase an available degree/pair capacity or reduce a witnessed common-neighbor count. In particular the auxiliary demand-coverage precheck requires the full residual *only on pairs of the original 21*: residuals for an appended vertex can still decrease. Exterior masks touching four sites of any one root are excluded because all such vertices are now named. Every actual remaining word is retained. Its multiplicity bound U is 1 for at least three contacts and otherwise 99 minus the current core size.

For an old pair (a,b) write q⁰_ab=2−A⁰_ab−(A⁰²)_ab, or 14−deg⁰(a) on the diagonal. Unknown edges e_uv between new sites are variables in [0,1]; an edge is impossible if the two sites already have two common neighbors, or if it would exceed an old–new pair's limit. Introduce a variable t_uvw for e_uw·e_vw whenever both edges remain possible. Enforce 0≤t≤1, t≤e_uw,t≤e_vw,e_uw+e_vw−t≤1. A true graph gives a feasible assignment; fractional points are only a relaxation.

The exterior word counts sum to 99−n. For each current vertex i, its incident exterior count plus unknown incident edges is q⁰_ii. For each distinct pair i,j, its exterior common-neighbor count plus its unknown adjacency, plus all additional interior common neighbors, is q⁰_ij. A common neighbor through one known and one unknown edge contributes e, and through two unknown edges contributes t. The e≤3 bound for each root is imposed on the *total* of already known and variable edges between its seven double sites.

In matrix form let A x=b be the counts above, B x≤c the product and double-edge bounds, and 0≤x≤U the simple variable boxes. For each integer vector y and integer z≥0 any feasible assignment satisfies b·y−c·z≤ΣUᵢ max(0,(Aᵀy−Bᵀz)ᵢ). The 291 sparse integer certificates all violate this, with positive integer slack at least one. The independent pure-Python verifier reconstructs individual row coefficients, does not import a numerical library, and does not trust optimizer status.

### Replay

Work in a directory with the regenerated double14-A2forms.tsv and double14_A2pool.cpp from 471fa642 (forms SHA-256 e4e3323ad4aeb2c0ebaf18c69e44365fa02c0a0cfd56283f0df0b551a5e46b30). The temporary .bin files are local native-endian CPU intermediates generated afresh; they are not trust inputs.

```sh
c++ -O3 -std=c++17 double14_A2pool.cpp -o pool && ./pool
c++ -O3 -std=c++17 double14_A2cover.cpp -o cover
c++ -O3 -std=c++17 double14_A2Dwide.cpp -o wide
for i in 2 4 6 11; do ./cover "$i" "$((i+1))" 3000000; ./wide "$i" "$((i+1))"; done
python3 -c 'from double14_A2wide_verify import run; targets={2:198,4:7,6:30,11:56}; assert all(run(i)==(s,s,1) for i,s in targets.items()); print("291/291 certified")'
```

These results do not exclude every A₂ or settle existence of SRG(99,14,1,2). The joint rational proof does not need the separate optional searches of individual fully specified graphs.

[Class 1](TYPE1.md) is additionally excluded by 223 wide certificates and two complete branch trees. Together with the first six exclusions, the surviving coarse IDs are at most 0, 3, 10, 13, 19, 38, 39, 40.

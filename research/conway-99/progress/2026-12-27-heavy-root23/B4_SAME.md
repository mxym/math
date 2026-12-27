# A product-four 016 pair supplies at most one double-half square

Zhang, Yongxian. Work on both rank-38 fourth supports with a true 125, no true 018, 026 or 230, and unrestricted true 228. Any two distinct ordinary physical 016s at absolute product four can witness **at most one** physical double-half square, even allowing marked pairs on nonclean squares. This removes the second unit in the angular-four term of the upper price. It does not remove the supporting cases or prove nonexistence of the Conway graph.

Write a(P,Q) for the number of edges of the common square that are two-square edges in both cores, and e(P−Q) for the same-shore edge count of the acute difference 024. Combining the [original marked charging argument](https://github.com/mxym/math/commit/efd514774e12647e3c0ee7e3e81d1b9197515e23) with the present result gives
```
T_any ≤ 2Z + 2K1e + 2B2e + 6K2 + Σ_{product-four pairs} min(1, a(P,Q), e(P−Q)).
```
This may be intersected with the [single cross-angle budget](https://github.com/mxym/math/commit/22ea13d28bfa3bf11b519d0372b1938d8158fa93). No shared stock is added twice, and the multiplicity of a zero-product pair has not been changed by this theorem.

## What is eliminated

Orient both sources positively at p and negatively at u. In this support a product-four pair has one common full square. If two witnesses are rooted at different edges, the [opposite-anchor theorem](https://github.com/mxym/math/commit/e695b9e462f336d11713640da097eb150897fc8a) already excludes them. On one edge they would require both native singleton arrows: X_P~Y_Q and Y_P~X_Q. Each X is the unique positive neighbour of u sharing only u with p in the native core; each Y is defined with the signs interchanged. Their existence means both sources have a two-square edge at the chosen anchor. The following enumeration eliminates this precise same-anchor situation. The local result uses real SRG identities and native C8 cores, not the finite-field rank-38 cut.

## 1. Complete two-core enumeration, 719 to 114

The pinned native generator is [double3_price.py](https://github.com/mxym/math/commit/82f45f3eb74a57e734115d0a5ea38a8d302809f8) (SHA-256 acc3f07e59c7ede1ecd7ec2d60078612cef8e4361bdb044d817fb91066c9447d); the four-product gluing and outer equations are from b4_opposite.py (a40c6f32c1cb1d3114199acda8ca34763230921f74c8a7ceda132aff99040d39). The four rooted full-square orbits give ten unordered pairs: interchanging the two cores preserves both prescribed arrows and the vertex correspondence of the shared square. Five template pairs give nonempty lists, of sizes 78, 162, 395, 42, 42. Exact replay of the gluing, the outer degree/common-neighbour equations and the two-signed-shell restrictions yields
```
719 = 164 with an impossible nonzero row + 418 ordinary strict integer prices
      + 23 strict triple-augmented integer prices + 114 remaining.
```
The 114 survivors by template are 11,29,70,2,2. The first-stage checker compares an actual multiset of the surviving named adjacency lists with b4same-residual-114.json; a coincident count alone is not used to link the stages.

## 2. All physical high-neighbour assignments

An ordinary 016 has 83 external sites. A high site meets exactly two vertices on each shore. The eight deficient same-shore pairs (one common neighbour inside the core) on each side each have exactly one further real common neighbour. Thus the eight high sites biject those pairs on the two shores. For each of the 8! bijections, form the four-site masks. A valid mask must respect the local degree/codegree capacities, and a native adjacent cross pair cannot occur in two high masks (λ=1). The generator keeps 1,820 necessary full profiles; it does not claim these profiles are realizable. Once the high masks are chosen, their counts are 1, the zero mask count is 11, and the two-site mask {i+,j−} is required exactly 2−Aij minus the number of chosen high masks covering this pair. These equations account for all 83 outside sites. Subtract the other 12 named core sites, and reject negative or required-but-unavailable masks. The 114 paired boards give **142,589** ordered full profile pairs in total.

## 3. Certified grouping and a true full link

For a group of compatible profiles, the masks found in its members form a union. For counts that vary we use the componentwise maximum only to retain possible columns or cap use; an equality for a marginal is imposed **only when every member has the same required count**. Splits use the entire profile-index sets: each possible real pair appears in exactly one child. First attempt a strict integer price on the 28 known sites: one total row, degree rows, all pair codegree rows, and the constant marginals from each side. Each price has nonnegative weight on every permitted prospective outside-site column, but negative weight on the forced right-hand side.

When a class fixes the complete residual multiset incident to a common vertex p, enumerate all matches of those two multisets into actual new neighbours of p. Their number is 14 minus the old degree at p. Add all possible pairings in the 7K2 link N(p), using already named neighbours and mates; indistinguishable identical masks are ordered only to avoid duplicates. Test every remaining unknown vertex by extending its old adjacency with exactly enough neighbours in the new part of N(p) to obtain two common neighbours with p (all remaining vertices are nonadjacent to p). Enforce degree/codegree upper limits and the independence of high vertices of each original field. The two real PSD matrices 44I+11A−2J and 27I+J−9A follow directly from the SRG eigenvalues 14,3,−4. Exact integer Schur complements retain zero pivots only with their null constraints satisfied. No numerical eigenvalue acceptance or modular rank assumption is used.

The pure checker reconstructs every column on every split, rereads every integer multiplier and strictly separates the forced counts. In the discovery pass there were 5,136 strict 28-site group leaves and 120 full-link subtrees. Only **one** ordered pair passed all four single-root tests: both template IDs are (0,12,2,8), both full-profile indices are 21. This is explicitly linked to the last evidence, not called a construction.

## 4. The one remaining profile: name the forced high site

Use shared root 2. Nine complete link configurations survive native compatibility and the two real PSD checks. One has a direct exact price. In each of the other eight, the first field requires its unique remaining high site of native mask 960 (bits 6,7,8,9). There are exactly **two** possible full adjacency columns for this site against the currently named vertices. Branch on each, actually name the vertex, extend each subsequent outside column by either adjacency to that vertex, and update all degree/codegree balances and the two exact high profiles. Every one of the 16 branches has a strict integer separating price. Thus there are 9 full stars, 8 binary splits, 17 strict final prices, zero unresolved. The supplied independent final tape is 33,072 gzip bytes, SHA-256 f44dc919da156a6e0962969b8d6e6130366898d64db6ba2261a4dcd548c391a7.

## Reproduction

Keep the indicated pair of pinned dependencies alongside the checkers. The first pass and the entire replay use standard Python only:
```sh
python3 -IB b4same_first.py
python3 -IB b4same_unpack.py out
python3 -IB b4same_finish.py out
```
The second command reads the numbered frozen archive parts, verifies the compressed digest and rebuilds the trees. The last command explicitly matches the single residual board/profile to the stored final 9-star proof, with zero unresolved. Independent price discovery is optional: set OPENBLAS_NUM_THREADS=1 and use SciPy/HiGHS only for searching, not verification; run `python3 b4same_complete_discover.py b4same-residual-114.json out --workers 4`. A different optimizer version may choose a different valid dual; only exact per-column prices are accepted. No software implementing a mathematical oracle is required by the frozen replay.

Independent cold replay: the initial 719-board enumeration, all 114 residual boards and 142,589 ordered profile pairs (5,136 strict 28-site leaves, 120 full-link subtrees, one remaining ordered pair), and the terminal nine-star proof with eight binary splits and 17 strict integer prices all passed; zero unresolved. For publication the original 48 archive fragments were concatenated into eight contiguous parts, with identical decoded archive length and SHA-256; the nine first-layer fragments were likewise concatenated without changing any bytes. The same checkers need no modification.

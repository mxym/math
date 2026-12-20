# Rank 38 excludes the complete nonsaturated endpoint 33_7

Research: Zhang, Yongxian.

Use the [double-aligned chart orientation](../2026-12-20-rank38-double-aligned-endpoint-30-21/README.md). Here the final matching is R_i P_{pi(i)}, with

    pi=(2,5,0,7,6,8,4,10,1,11,3,9).

The following excludes this particular full 39-point input, not all triangle shells or the entire rank-38 case.

## Forced kernel type and 11 orbit coverage

The old regular rank is 33, with nonsquare determinant (the checker chooses a principal block of determinant 3). As in the [true-35 proof](../2026-12-20-rank38-double-aligned-r33-true35/README.md), normalize an ordinary global relation on the 39 by the three root relations. The unknown relation is then a harmonic vector h on the 36 old near sites, with all shore sums zero and zero sum on each actual six-contact far word. The harmonic coefficient space has dimension 3. In the nondegenerate ambient 38-space, the complement of a regular 33-dimensional old block has dimension 5 and hence Witt index 2. Thus at least one of the 57 projective directions must be a true physical relation.

The connected old cubic has exactly one neighbor of each color at every site. An isomorphism respecting a permutation of the three shores is determined by that permutation and the image of the first site: propagate all neighbors, checking compatibility/injectivity. There are 12 such allowed old relabelings, giving 11 orbits on the 57 directions. Their use does not require an automorphism of any completed 99-point graph. Six ray orbits fail a negative integer quadratic budget and a seventh fails a matched-pair budget. The checker verifies that every projective line of eight rays hits one of these seven rejected orbits (or use the companion result). Thus precisely one ordinary physical ray can be lost if the input exists, and the other two independent old harmonic labels are **actual independent** totally isotropic marks. The remaining ray-orbit representatives are 0,3,12,19, with all orderings specified by the JSON.

## Five-dimensional test

Write the residual form as

    q(u,t,v)=2u·v + d t²,    u,v∈F7², t∈F7, d=3.

Its two isotropic marks are the ordered v-coordinate basis. Such coordinates always exist: split off their ordered hyperbolic partners; the last line has square class d by the full determinant. For each far contact w, the first two coordinates u are fixed as the negatives of the two unlost old harmonic charge sums. Its norm and the pairings with all other far labels are the exact Schur values from the old regular block, as in the [single-mark four-dimensional replay](../2026-12-20-rank38-double-aligned-endpoint-26-28/README.md). The code never identifies graph labels under this coordinate normalization.

To enumerate the residual vectors of two required cap words X,Z, use the following explicitly verified isometries fixing both marks. With a sign e=±1, vector l∈F7², scalar b∈F7 and J(u1,u2)=(u2,−u1),

    (u,t,v) ↦ (u, et+l·u, v−de t l−(d/2)(l·u)l+bJu).

The compensation in v cancels the two extra terms in d(et+l·u)². These 686 transformations include the identity, are closed under composition, and fix the two labels. For each requested norm, pair of first coordinates and X,Z inner product, enumerate all vectors X modulo this group; then all Z modulo the stabilizer of the chosen X. This includes degenerate and zero caps, and does not divide by any norm. For each cap pair, every tail vector with its fixed u, required norm, and both cap pairings is tested. Tail-tail pairings must give exactly the four disjoint edges among the eight noncap neighbors; the old quotas must all be filled. The physical and outward-rounded real Gram gates, and why this old-site test is necessary, are the same as in the single-mark replay.

| ray | center | first/second caps | all ordered cap pairs | possible ten-neighbor star |
|---:|---:|:--|---:|---:|
|0|4|147 × 179|26,313|0|
|3|3|102 × 173|17,646|0|
|12|15|179 × 193|34,547|0|
|19|5|147 × 191|28,077|0|

Together the four tests exhaust 106,583 physical ordered cap pairs. No loss of true old labels, norm error or time cutoff is assumed. No full graph can extend this fixed endpoint under rank 38.

## Run

    python3 check.py certificate.json
    python3 receipt.py .
    set -o pipefail
    for i in 0 3 12 19; do
      echo RAY "$i"
      python3 generate.py certificate.json "$i" | node --expose-gc star.js
    done > live.txt
    python3 receipt.py . live.txt

Python 3.9+ and NumPy are needed only for generation; the receipt and ray/old-isomorphism checks use the standard library. Each compressed receipt contains every raw first cap with all its second choices. A loose star or interrupted search never counts as rejection: the receipt requires exactly all physical rows and zero in the completion and cutoff columns.

Independent of the 99-graph hypothesis, a constructed ten-word positive control exercises the entire five-dimensional procedure: `node --expose-gc star.js < positive.json` must find a complete four-pair matching (it prints LOOSE49). The test fixes each word's two independent old mark pairings and signed norm; its synthetic old pairings encode a known subproblem, not a claim that this subproblem extends to a graph.

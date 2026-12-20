# Rank 38 excludes endpoint 23_12 in the connected nonsaturated double-aligned chart

Research: Zhang, Yongxian.

The final matching is `R_i--P_{pi(i)}`, with zero-based `pi=(2,5,0,4,7,9,8,10,6,11,1,3)`. Use the [39-site chart and five-dimensional star theorem](../2026-12-20-rank38-double-aligned-endpoint-33-7/README.md). The regular old principal block has rank 33 and determinant **1** mod 7. This proof excludes every completion of that one physical 39-site input under total rank 38; it does not assume a completed graph shares any symmetry with the old shell.

First apply the [six-endpoint true-rank theorem](../2026-12-20-rank38-double-aligned-r33-true35/README.md), specifically the file `input-23_12.json`: the old labels have true span 35 and exactly one projective harmonic direction is lost. This dependency is necessary: the elementary single-direction prices in the present checker hit 56, **not all 57**, two-dimensional planes of directions; the other plane is excluded by the independent two-direction certificate there. The five-space complementary to the old regular block contains two actual independent, mutually orthogonal isotropic marked labels. Choose their ordered hyperbolic partners; the remaining one-dimensional form has square class 1, so use `2u·v+t²` over F7. The unchanged generator computes the square class from the actual input, not from the previous case.

The old shell has 8 color-permuting relabelings and 13 orbits covering all 57 projective directions. Rays 6,7,10,11,34 fail exact integer budgets. The others are fixed in turn as the lost ray; the other two independent marks are specified in `basis`. Every far word carries two prescribed mark pairings, an old-block residual norm, and old residual pairings with all other far labels. At the reported old site the two uncovered transverse edges need distinct caps; eight additional far neighbors form four disjoint adjacent pairs. Enumerate both cap vectors up to the coordinate isometries fixing the two ordered marks, including degenerate pairings; then exhaust the eight-tail matching, enforcing old common-neighbor quotas, Gram pairings and both exact outward-rounded real bounds. Details and positive control are in the linked five-dimensional replay. No full-graph symmetry, time cutoff, or unproved charge prohibition is used.

|Lost direction|Old site|First caps|Second caps|Ordered pairs|Completions|
|---:|---:|---:|---:|---:|---:|
|0|7|130|159|20,670|0|
|1|6|131|153|20,043|0|
|2|36|128|156|19,968|0|
|3|14|125|169|21,125|0|
|5|4|121|162|19,602|0|
|12|3|131|157|20,567|0|
|16|13|103|169|17,407|0|
|44|4|126|162|20,412|0|

Total: **159,794**. Files contain the full raw first-cap receipts. To check from this directory:

```sh
p=../2026-12-20-rank38-double-aligned-r33-true35
python3 "$p/check.py" "$p/input-23_12.json"
python3 check.py input-23_12.json
python3 receipt.py input-23_12.json
set -o pipefail
s=../2026-12-20-rank38-double-aligned-endpoint-33-7
for i in 0 1 2 3 5 12 16 44; do
  echo RAY "$i"
  python3 "$s/generate.py" input-23_12.json "$i" | node --expose-gc "$s/star.js"
done > live.txt
python3 receipt.py input-23_12.json live.txt
```

The fixed finite data, ray checks and receipt checks use only the Python standard library; full regeneration uses Python, NumPy and Node. The sibling positive-control input checks for a recovered, not rejected, synthetic star.

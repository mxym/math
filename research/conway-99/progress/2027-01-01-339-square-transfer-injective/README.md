# Unmarked 236 receipts uniquely recover their high-split 339 source

**Zhang, Yongxian.** In every SRG(99,14,1,2), the three square transfers from a genuine independent-positive high-split 339 are globally injective **even after forgetting the marked square**. In particular, if H denotes the distinct original-native high fields and K₀,K₁ the true original-native 236 stocks with zero or one positive edge as in the [preceding tariff](../2027-01-01-339-square-hardpair-tariff/README.md), then
```
  3H ≤ K₀+K₁.
```
The independent-positive contribution to the physical hexagon-pair ledger therefore becomes at most 2I′+2min(I′,⌊(K₀+K₁)/3⌋). The earlier one-edge and literal terms are unchanged. No palette closure or existence of a high field is asserted.

## From the 50 allowable double projections to the physical graph

Use the [forward three-square proof](../2027-01-01-339-three-square-236-bank/README.md) and the [hard-pair theorem](../2027-01-01-339-square-hardpair-tariff/README.md). The only remaining case for a double receipt Z has **seven independent positives**. For each mark E=(v₀,v₁,v₂,v₃) ordered around its square, the coordinate labels a,b,c,d,e,f,g of the seven positive sites give the respective complete positive neighborhoods of the four negative corners:
```
 {a,g}, {b,e}, {c,e,f}, {d,f,g}.
```
The degree of a negative vertex to negatives equals its positive degree. The earlier inverse proves that different marked squares would be vertex-disjoint. The two hard pairs B={a,c}, C={b,d} each have two common zero witnesses. Each such witness has as its *entire* positive neighborhood just that hard pair, so different pairs' witnesses are disjoint. Physically Q_B is B and its two witnesses, and similarly Q_C; between the witness pairs is a perfect matching. E+Q_B+Q_C is an induced twelve-component of the source. Its cycle edges, the matching v₀a,v₁b,v₂c,v₃d and the edges inside/between the hard squares specify the entire induced graph.

One additional named Z-zero is r, the repeated positive color of the source 339. It sees v₀,v₁ and c,d, misses v₂,v₃ and the four hard witnesses (the source color has only four neighbors in the whole component). Its **entire positive neighborhood is {c,d}**. The forward table already gives this among the four private positives. To check the other three: r cannot see either cap on a low-high edge since r and that low corner already have the other low corner as their unique common neighbor. It cannot see the cap f of the high-high edge either: r and v₂ are nonadjacent and already share the distinct vertices v₁ and c. Thus no adjacency to a cap has been omitted.

Starting from all 7! label permutations, equal projected signatures (the 8 corner-wedge pairs, two hard pairs and one soft pair) have the same full labeled roles up to the square reflection (v₀,v₁,v₂,v₃) ↦ (v₁,v₀,v₃,v₂), which simultaneously swaps a with b, c with d and e with g. Normalize the first mark and apply the preceding pair budget, simplicity, exact zero-pair table and hard-vertex inequality. The independent-positive census is regenerated as **412→412→388→86→50** and every one of the 50 cases is checked, without a further symmetry quotient.

For every distinct hard or soft positive pair, allocate two formal slots for common zeros. The vertices of a pair have codegree at most two. A hard pair occupies both slots. For each of the two soft colors r choose **either** slot of its pair. Thus a soft witness may be shared between the marks, or may equal a hard witness of the other mark if it has that label. Only used slots participate in adjacency constraints; no second soft witness is required to exist. Slots belonging to different pairs cannot coincide because their exact positive neighborhoods differ. Independently choose either of the two bijections between the two hard-witness pairs of **each** mark. This gives 2²·2²=16 tests for each double label and does not fix an order of the actual witness pairs.

## Exact necessary constraints

For a mark, write Y={a,b,c,d} and J for its four hard zeros. Since 2Z=D_(Y∪J)−D_E for D=3I−Adj, every named vertex x, including any member of either marked square, obeys
```
 d_E(x)−d_J(x) = 2 Z(x)−3(1_{Y∪J}(x)−1_E(x))+d_Y(x).
```
The right side is known. On the left, distinct unknown adjacencies have signs +1 or −1. If the required value is outside the attainable interval, reject; if it equals an endpoint, force all contributing unknown bits. Any vertex outside E other than its four distinct edge caps r,e,f,g has at most one neighbor in E: opposite corners already have both common neighbors inside E, and adjacent corners have their listed unique cap. Use this, the degree 14, the exact upper limit on named negative neighbors (positive degree plus respectively 8,0,4 on a positive, negative, zero site), and the upper limit 2−[adjacent] for pairwise common neighbors. A saturated common-neighbor count forbids adding another known common neighbor. All updates monotonically fix previously unknown bits or reject a board; there is no exploration budget, candidate choice by floating point, or assumption that an open partial graph extends.

**Independent replay:** `python3 -IB verify.py`; standard library only. For each sign of the single possible positive edge (absent/present), all four one-mark labelings pass as positive controls for this necessary test. For two marks, all **50×16=800** labelings fail; in the stored deterministic order 344 fail at a common-neighbor test and 456 at a station equation. The program asserts every individual signature's complete coverage, final zero passes, and its single-mark controls. Consequently every genuine 236 in question has at most one physical marked square, and then the inverse G=−1−Z−D_E fixes its original field and component. Together with the prior one-edge case this proves the claim.

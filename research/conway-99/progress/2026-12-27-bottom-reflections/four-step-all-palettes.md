# Four-step anticompleteness has no palette assumption

Zhang, Yongxian

Let Y₀,Y₁,Y₂,Y₃,Y₄ be **any** nonbacktracking four-step walk in the native positive-edge reflection graph of genuine 125 fields, on consecutive physical pivots a,b,c,d. No rank or shell-absence hypothesis is needed. The [three-step theorem](reflection-walks.md) has **two** conclusions: consecutive triples of pivots span a square on the outer pair, anticomplete to the middle edge; and the endpoint fields of each length-three subwalk have no oppositely signed site, since their difference is signed unit.

Fix an endpoint x of a. Its values in Y₀,Y₁ are both +1. Since b is blind to x and c sees x once, its next two values are −1 and 0. In particular x cannot be an endpoint of d, since a pivot is positive in its starting field. Hence
```
Y₄(x) = −|N(x) ∩ d|.
```
But Y₁ and Y₄ are endpoints of the **other** three-step subwalk, on b,c,d. Since Y₁(x)=+1 they cannot have Y₄(x)<0. Thus N(x)∩d is empty at both endpoints x of a. All remaining possible contacts between the squares a∪c and b∪d were already excluded by their individual three-step rules. So the two physical squares are disjoint and anticomplete, unconditionally; every four-step endpoint pairing has Y₀·Y₄=−3. The formerly considered one-cross-edge case would formally have paid a true 230 but in fact never occurs, even when the graph contains true 230 elsewhere.

**Scope uplift.** The no-230 assumption in [the four/five-step and eight-cycle geometry](walk-extensions.md) was used only to exclude that one-cross-edge case. Its conclusions therefore apply at **all ranks and in all palettes**. In particular [the eight-ladder stock](eight-ladder-stock.md) and [the ten-ladder stock](ten-ladder-stock.md) are both unconditional restrictions on genuine-125 reflection cycles, including C₈≤P₈ and C₁₀≤P₁₀ with their per-signature/per-physical-pair inverse bounds. This does not establish absence of true 230, of either cycle length, or of the Conway graph. The all-rank conclusions do not change any separately scoped 125 population lower bound. Run `python3 -IB four-step-all-palettes.py` for the endpoint sign calculation.
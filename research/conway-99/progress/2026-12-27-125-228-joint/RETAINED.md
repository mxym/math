## Retained 016, 022, 121 and Hoffman inventories in the *same* prices

Zhang, Yongxian

On the same two no-230 fourth supports let D count unoriented true 016 axes, L count **unoriented true 022** axes (not the 222 Hoffman sets), and g count true 121s in the charge-one orientation. Put `h=G222−G014`. The actual Hoffman 22-cocliques are counted once, whereas G014 counts both orientations of the Fano lines: the [global matching](https://github.com/mxym/math/commit/0db6414d) pairs two different cocliques with each unoriented Fano without using any coclique twice. Thus h is exactly the count of unmatched cocliques, not a formal difference of unrelated banks.

Two single certificates, retaining all the indicated terms **simultaneously**, prove
```
A ≥ 15029 + 4U + 4L + 24(259−D) + 4(2772−g) + 3h,
A ≥ 14894 + 5U + 4L + 26(259−D) + 4(2772−g) + 3h.
```
Do not add these two inequalities as disjoint populations. In particular 022 contributes 4 per physical axis in either price, independently of the charge-two 228 count U. The marked (+1,0,−1) ordered-nonedge chart recovers the unsigned count exactly: for the entire signed 022 shell its nine W indices form rows `[139,46,416],[46,398,46],[416,46,139]`; the native C entries are zero (nonisotropic level), so `2L=344(2a139+4a46+2a416+a398)`. Nonunit 022 fields do not exist: a coordinate ±2 would translate to charge ±1 of norm≤17, below its minimum 21. The script checks the identity against the five-source 221 chart it actually uses.

**Why the retained terms add, without double charging.** For k=4 and 5 the new dual certifies `A−kU−4L−c` by exact physical rows, with the *same* c as the earlier joint slopes. Among these rows are `uniform/D259=259−D`, `121all=2772−g`, and `FanoCoc=h`. They are all nonnegative by the earlier geometry, independently of how many 228s occur. Their exact rational multipliers respectively exceed (24,4,3) or (26,4,3), as the program verifies by rational comparison; subtracting those three integer multiples leaves every coefficient nonnegative. Approximate original multipliers are (24.273476,4.398401,3.765137) and (26.09691,4.59671,3.85251). All quantities in the inequalities are integers, allowing the final ceiling. No convex combination of separately optimized prices is used; the 44+47 and 82+54 receipts each replay all 221 coordinates on their own.

For the retained-key inequality in this directory, the two right-hand terms simply multiply by four before subtracting 49,896. For instance the first demands `10220+16U+16L+96(259−D)+16(2772−g)+12h+T` from `2Στ′+J†`; T is the same nonnegative path and prism term, not charged again. A positive demand of this kind is not yet a contradiction.

Replay `python3 -IB retained.py` with the same five arguments already documented for the main joint prices.
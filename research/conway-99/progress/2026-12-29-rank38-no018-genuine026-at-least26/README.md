# Fano triple trades in genuine 026s: at least 26 axes in the second entry

Zhang, Yongxian

**In rank 38, no genuine 018 and a positive genuine 026 population imply at least 26 genuine unoriented 026s.** This is not the assertion that 26 suffices or that rank 38 is impossible. The main counting mechanism below concerns actual Fano and 026 fields and applies independently of this numerical application.

Write F for the number of unoriented Fanos and T for genuine unoriented 026s. Use the [physical pair table](../2026-12-28-rank38-fano55-and-no018-337/): types a,b,c,d count unordered Fano pairs with respective absolute products 1,2,4,4; c and d have blind/support intersection 0 and 2. Call b,c clean. The a- and d-pair injections have disjoint images of sizes a and 2d, respectively, in genuine 026s; put **R=T−a−2d**. Write τ(n,k)=k·binom(q,2)+rq for n=kq+r, 0≤r<k. This is the minimum edge count of an n-vertex graph with independence number ≤k.

**Global price.** If R≤15, then
```
τ(F,10) ≤ a+d+R−3Q = T−d−3Q,
```
where Q counts the distinct six-line packets defined below (Q need not be known to use the price). For every R, without the cutoff, one has τ(F,10)≤a+d+R·k(R), where k(0)=0, and for R≥1 the largest permissible k is bounded by k=1 or 1+ceil(5 binom(k,2)/floor(k/2))≤R. The rank-38 ten-line bound enters only when inferring τ; the receipt identities and packet structure themselves have no rank or palette restriction.

### Disjoint receipt classes

Take a clean triple of Fanos with absolute products 2,2,4 and negative product of the three pairings. Orient them so all three pair products are negative. For each pair, every common support site has opposite signs (the absolute pairing equals the support overlap). There is no site common to all three. Thus their sum Y is signed-unit of norm 26. Its three pairings with its displayed constituents are 10,8,8. This is the [negative one-heavy triangle construction](https://github.com/mxym/math/commit/9d02c84c56f0b55fabde690c186d2289bd8c14ae). We may enlarge the set of paid triples by allowing the product-four pair to be of type d as well.

These Y axes use **none** of the a+2d targets. A type-a target is the difference of its two aligned Fanos; its absolute product with either parent is 13, with any third Fano at most 4+4=8. No possible product is 10. A d target is the difference of actual 22-coclique indicators on its two Fano parents. For a parent f, its coclique indicator is z_f+(s_f±f)/2, with s_f its support, z_f=1+s_f−A s_f/2 its blind-set indicator. For any neutral Fano h, therefore, its product with this indicator is (7 s_f·h ± f·h)/2. For a different line h, s_f·h=0 for even pairing and is ±1 for an absolute-one pairing: for even pairs the common sites divide equally between both sign shores (one of each at angle two; two of each on a shared square). Thus the product has magnitude at most 4 for a different line, exactly 7 in absolute value on its own parent, and exactly 2 on the other parent of a d pair. The d target's own parents have absolute product 5 or 9; every other Fano has product of magnitude at most 8. Again 10 is impossible. This uses the actual [endpoint differences](../2026-12-21-fano-endpoint-injections/), not a generic raw norm-26 label.

Fix the sign of Y. Every Fano that appears in one of its triples has a unique orientation, since Y pairs positively with every signed constituent of its sum. Two distinct triples in Y are disjoint as sets of Fano lines. Otherwise subtract the common signed parent; the two remaining signed Fano pairs have the same sum. Such sums determine the two summands: pairing with the first one gives ≥14−4=10, whereas a pair containing neither orientation of that line gives at most 8 (and the opposite representative could not attain 10). Recover one constituent and subtract it to recover the other. Thus each used Y is a matching of triples, not permission to charge several overlapping triples to one axis.

### A repeat forces an entire six-line packet

Let two disjoint triples on the same oriented Y be (f0,f1,f2) and (h0,h1,h2), ordering each so its products with Y are 10,8,8. Each internal signed pair product is negative; the 1,2 pair has magnitude four. The 3×3 matrix f_i·h_j has row/column sums 10,8,8. Its entries are in ±1,±2,±4. The only three-entry decompositions of 10 and 8 are, up to permutation, (4,4,2) and (4,2,2), respectively. Consequently all cross pairs have positive signs and there are exactly five labelled patterns of the four entries equal to 4 (row and column sums of their indicators are 2,1,1).

Whenever a mixed choice f_i,f_j,h_l has exactly one heavy pair, the signs f_i,f_j,−h_l form another negative one-heavy triple. If k is the remaining f-index and m,n the remaining h-indices, its sum is
```
Y−f_k−h_l = h_m+h_n−f_k.
```
The complementary triple is also one-heavy (or directly read the five 0–1 matrices). Include the two original triples. Four matrices give twelve triples on six Fanos, forming six complementary pairs; the fifth gives eighteen, forming nine pairs. Each complementary pair determines one new or original unoriented axis, and no two pairs share an axis: noncomplementary triples on six points intersect, forbidden by the just-proved matching property. Thus a packet uses six or nine **different axes**, not merely six or nine sums counted with repetition. Every member of the six Fano set is in exactly one triple of each of the packet axes.

Suppose some Y has k≥2 representations. For each pair of them the corresponding packet contains at least five axes other than Y. A particular other axis Z can be produced only by disjoint pairs of the k representations. Indeed, if both packets (A,B) and (A,C) produced Z, the two complementary representations of Z from the first packet cover all three Fanos of A. Either mixed representation of Z from the second packet uses a Fano of A. It must equal the corresponding first-packet representation by uniqueness on sharing a Fano, yet it includes a Fano of C rather than B. This is impossible. Hence Z can recur at most floor(k/2) times among these binom(k,2) packets. This proves the asserted bound on k(R). In particular k=3 already requires sixteen free axes; any k≥3 includes three representations, so R≤15 rules them all out.

If R≤15, every repeated axis occurs exactly twice. Those two triples determine its six actual Fanos uniquely. Every other axis of its packet already has its own two triples on exactly those six lines and can have no further representation. Packets sharing an axis are identical: the six Fanos are recovered, and all their negative one-heavy triples are the literal triples just listed, independent of the first generating axis. Distinct packet axis sets are disjoint; we do not need their Fano sets to be disjoint.

### Convert the triple cost to a graph

For each six-axis packet choose three graph edges on its six Fano lines hitting every one of its twelve triples. For a nine-axis packet choose six edges hitting all eighteen. The five tiny 0–1 matrices and these bounded hitting sets are checked directly by the provided standard-library script. A weaker six-edge cover for either type is immediate by putting a clique on each of two triples of points; the exact six-axis saving follows from the literal check. For every remaining used axis choose one pair of lines in its sole triple. Start also with all a,d conflict pairs. This produces at most a+d+R−3Q graph edges. Any independent set is clean and contains no negative one-heavy triple. The [rank-38 ten-line certificate](../2026-12-26-rank38-fano-ten/) applies to that subset: its physical conditions are signed and unsigned Grams for b,c, the six-dimensional finite embedding and the absence of a negative one-heavy triple **within the selected family**. No asserted global 026 absence is transferred. Thus the new graph has independence number at most ten. At general R, one may instead pay a single ordinary edge per actual triangle, at most R·k(R) such edges. Turán gives the two prices.

### Application

Use the [previous affine and clean-fourteen certificates](https://github.com/mxym/math/commit/9d1f5238ae211875b21d18b49daa07a57a9be7f4). If T≤25 then 1801T+13104F≥399873 gives F≥28. A clean fourteen would force T≥2(F−14)≥28. Hence the conflict graph has independence number at most thirteen: a+d≥τ(F,13)≥τ(28,13)=17. Therefore R≤25−17=8. The new price gives T≥τ(F,10)≥τ(28,10)=26, a contradiction.

Run `python3 -IBu verify.py` (standard library). It regenerates the five matrices, complementary triples, the three/six hitting counts, packing thresholds and all 56 allowed F strata. None of the formal matrices is an example of a Conway graph.

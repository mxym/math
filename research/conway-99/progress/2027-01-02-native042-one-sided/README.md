# Count native 042 fields missing a positive double, with a nine-window consequence

**Zhang, Yongxian.** In station rank 38 let \(N,F\) count the graph-wide unoriented genuine 018 and Fano axes. If ordinary 016 and genuine 026, 121, 230 are absent, then
```
175083 N >= 130482065 - 328377 (F-1).
F                   0    1    2    3    4    5    6    7    8
integer lower N   748  746  744  742  740  738  736  735  733 .
```
In particular **L+226 requires N≥746** since F≤1. Neither the original genuine 123 count T nor the original Hoffman 22-count H is assumed zero. No 024 or 228 assumption occurs in the price. The new census is valid before any of these four absences. This is not an exclusion of the spectrum or a claim that its endpoints are attainable.

## Exact one-sign count

Here all fields are in the original seven-residue-zero class, except for the explicitly graph-wide N and F. A native charge-q field has coordinate sum −11q and satisfies Af=−4f−2q·1. Write d_i=(3Id−A)e_i and D_S=Σd_i, with norm and pairing as in [the 137 ledger](../2027-01-02-original137-all-mate-general/). Let Y be a **signed** native neutral field of squared norm 42. Let p count its entries equal to +2 (not +3). If two positive doubles form an edge A, then D_A−Y has charge 2, norm 36+42−56=22, and vanishes at both ends. It must be −1_C for a native Hoffman independent set C missing both endpoints. Conversely Y=D_A+1_C has exactly the two positive doubles A; away from its two endpoints, D_A is nonpositive. Each C contributes 693−22·14=385 choices of A. This accounts once for every adjacent positive-double pair.

If a positive-double pair is nonadjacent, D_A−Y has charge 2, norm 50+42−56=36, and equals +1 at both sites. This is a two-way bijection with every raw native 236 marked at any nonadjacent pair of **positive singles** (others may be nonunit). Its total is 4158a111, with the nonedge unordered. The two original atlas labels (native 042;2,2) and (native 236;1,1) agree under translation and sign. One can check this directly in the published [station atlas](../2026-12-21-rank38-five-support-54/): atom 111 is the canonical nonedge label. No division by two is applied to signed fields.

Three positive doubles must be independent by the first paragraph. Their sum of stations minus Y has charge 3, norm 81+42−84=39, with three positive singles at the marked sites. They spend the entire six-unit defect above mass 33, so this is a genuine 339 positive on just that independent triple. In particular there cannot be a fourth positive double: at an additional independent positive double the shifted field would equal −2. Conversely every genuine original 339 with independent positive triple S gives Y=D_S−G with these three positive doubles. Let I be their number. The census even allows triple coordinates elsewhere: it does not assume a 042 is unit.

Finally each positive double i lifts to the native 137 field d_i−Y with positive single i, and conversely. Writing L₁ for the total number of native raw 137 positive-single flags (99 times the single-site original value), the number of signed native 042 fields **with** a positive double is exactly
```
L₁ − 4158a111 − 385H + I .
```
Indeed the three terms with alternating signs are Σp, Σ binom(p,2), Σ binom(p,3); no p exceeds three.

## Disjoint supply in the complementary sign

Every literal triangle-difference 042 line contributes both signs with no positive double, at least 2ℓ signed fields. The unrestricted real incidence theorem [whole-026-fano-ordinary, slack c6](../2026-12-31-whole-026-fano-ordinary/) gives ℓ≥2866−4I−J, where J=T+E−P is the genuine native 339 stock with precisely one positive edge (never the Hoffman stock). Here E is the positive-edge total over native genuine 123s, and P is their zero-capped negative-edge count. Add 8316 distinct d_i−d_j on ordered nonedges i,j; they have both triple signs and no doubles. Every native genuine 123 b has 76 zero sites i. The 76T fields d_i−b have their unique +3 at i, no −3, and no +2: off i the value is −A_ij−b(j)≤1. The unique positive triple recovers i and b. These three supplies are disjoint. In particular
```
C042 − L₁ + 4158a111 +385H − I ≥ 2ℓ+8316+76T.
```

There is a further optional, disjoint improvement of the right side by **924H+34T+ceil(2E/3)**. The [two Hoffman constructions](../2026-12-21-native042-Hoffman-disjoint-stocks.md) give 154H opposites of adjacent-double fields with cap in C and 770H fields with one isolated negative double from a missed triangle. All have no +2 and at least one −2; the two shapes are distinct. For b as above and a zero site i with k positive neighbors in b, b−d_i has a unique −3 and exactly k positive doubles. Therefore k≤3. Summed over the 76T choices, Σk=48T−4E. Also Σbinom(k,2)=9T−5E: the six positives induce at most one edge; the negative edges of a true 123 form a matching of size 1+e; a negative vertex meets two positives plus its negative degree. Subtracting their 21+4e common-neighbor incidences from 30−e gives the stated zero intermediates. These are the same true-123 facts as the [general 137 ledger](../2027-01-02-original137-all-mate-general/). Since (k−1)≥(2/3)binom(k,2) for k=1,2,3, the number of zeros with k=0 is ≥28T+4E+ceil(2(9T−5E)/3)=34T+ceil(2E/3). Each yields a field lacking +2 with unique −3 and no +3, again recovered by its triple. The certificate below only needs the conservative displayed price, not these extras.

## Double graphs when T=H=0

Remove the 4158 unsigned literal station differences; these are all original 042s with a triple on this subface (shift a triple toward zero: the native 123 must be a station). The two signs of doubles of every other 042 then form independent sets of sizes p,q≤3. Their cross graph is K_{p,q} minus a matching. Indeed any nonedge (+2 at i,−2 at j) recovers f=Y−d_i+d_j of cost 28, necessarily unit since T=0 ([native 028 census](../2026-12-21-last-six-native28-edge/)). At i,j it takes −1,+1. Any other positive double of Y was an f-positive neighbor of j missing i; any other negative double was an f-negative neighbor of i missing j. Thus missing cross edges cannot share an endpoint. Imposing common-neighbor capacity two leaves exactly 17 necessary (p,q,m) signatures, with p≥q and m missing cross edges. No realization is claimed. For a fixed signed three-double side, G=D_S−Y is the unique independent-positive 339. Its zero common neighbors of pairs of S are exactly those opposite doubles seeing two sites of S (G is zero there). Any such pair has at most one zero common neighbor by the [two-negative-double census](../2027-01-01-native137-double-defect/). Opposite doubles seeing all three give a negative in G instead; the matching property ensures each remaining opposite double sees a different pair of S. Thus the number of missing positive pairs of G is exactly 3−m. This supplemental classification is not an assumption of the price.

## Exact replay

Run `python3 -IB verify.py /path/to/rank38-four-families.zip` in the complete progress checkout; the optional second argument overrides the signed-double-137 verifier directory. This uses the pinned original row builder, not a numerical optimizer. The physical inequalities are the one-sign 042 row above, the published [general 137 ledger](../2027-01-02-original137-all-mate-general/), the [global Hoffman endpoints and three vanishing atoms](../2026-12-31-whole-026-fano-ordinary/) and the unconditional original color and atom rows. The program removes the signed F fixing multiplier to get one affine plane, checks all 221 coordinates, and computes the integer ceilings. `price.json` stores its signed weights (77 including the removed fixing row).


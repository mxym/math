# One source star pays both ends of the cost range: only specified middle switches can escape

Zhang, Yongxian

In a single admissible all-rank neutral ledger, every mixed extra and most pure extras are charged once to true source records, with an additional unit of charge on a selected shortest pure class. This is **one weight function**, not a convex dilution of separate high- and low-window prices. For example for pure size 26 choose 014 as the heavy step. The *only* possible unpaid pure-026 costs are
```
          63, 67, 69, 71, 73, 75, 79.
```
Every c≤61 and likewise 65,77,81,83,85 are covered at full weight (c=85 at double weight). Choosing 016 instead gives a different ledger which pays simultaneously **all c≤57 and all c≥77**, c=83 twice. These prices are upper restrictions and do not yet exclude all possibilities at the remaining actual expenses.

## Sparse exceptions are two-step paths at the actual slot

Choose the smallest source-size block at each physical slot p,Q, and select one founder in that block as below; every larger physical record there is a mixed ticket payable just once by its actual size. Fix a heavy step length d0=14 or 16 for the block. In its complete graph of sources call a pair heavy when their squared Euclidean difference equals d0. Give this pair weight two. Give a nonheavy pair weight zero only when it has a **common heavy neighbor in this very block**; all other nonheavy pairs have weight one. A triangle of heavy edges is impossible, by the physical 014/016 product bound in the [diameter proof](https://github.com/mxym/math/commit/fd056a72957b77cdf3b15518c2a810e286b259c0). In any positive-weight clique the heavy edges form a matching, precisely because two of them meeting at x force the edge between their other endpoints to have weight zero. For arbitrary vertex probabilities, merge any pair of zero-weight positive masses into the better endpoint, never decreasing the quadratic edge expectation. On a positive clique it equals 1−Σp_x²+2Σ_heavy p_xp_y≤1. Thus the uniform expected degree is at most the block size and a minimum-weighted-degree member is a valid founder. The [full receipt injection](https://github.com/mxym/math/commit/ce8589beecf2e4d816bfc4150ca7871c668fc5ef) holds and every qualifying short heavy ticket is absolutely private (difference less than 30). Nothing requires unrelated physical source records to have distinct graph sites.

For size i let E_i denote **all rooted pure i,i receipts**, H_i the selected heavy receipts (also first uses), Z_i the selected zero-weight pure edges witnessed by a real common heavy neighbor in the source block, and M_i all rooted mixed tickets whose larger source has size i. Then, simultaneously across sizes,
```
                     M_i+E_i+H_i−Z_i ≤ P_i.
```
Every selected Z_i pays a genuine two-step path in the actual neutral sources of that size, not merely some unrelated pair of markers. One may weaken Z_i to the actual number of selected pure receipts in the explicit cost list below; one need not assume such edges are common. Different heavy choices may be made for different minimum sizes in the **same** ledger.

## Exhaustive gaps and full price table

Around a common source the outgoing heavy steps are signed short fields u,v. Opposite steps on one line are impossible: if x,x+u,x−u are all signed unit, x vanishes on the support of u and ||x±u||²=||x||²+||u||²≥30, above the largest physical source size. Equal steps give the same endpoint. In the Fano version, the [true Fano intersection table](../2026-12-20-norm14-all-intersect-orthogonal-ten.md) gives u·v in {0,±1,±2,±4}; hence ||u−v||² belongs to F={20,24,26,28,30,32,36}. In the 016 version absolute products are at most four, so the only possible gaps are V={24,26,28,30,32,34,36,38,40}. This uses the rank-free high-angle exclusions, not a bound from just a chosen maximal extension.

At a pure i,i receipt the squared difference is d=4i−5−c. Here is the full list of **potentially** unpaid odd costs (every other physical receipt of that size pays ≥1):
```
 i   candidate c     014-heavy: possible gaps      016-heavy: possible gaps
16   45 only          none                         none
18   45..53           47                           none
20   45..61           45,47,49,51,55               45,47,49,51
22   45..69           47,51,53,55,57,59,63         45,47,49,51,53,55,57,59
24   45..77           55,59,61,63,65,67,71         51,53,55,57,59,61,63,65,67
26   45..85           63,67,69,71,73,75,79         59,61,63,65,67,69,71,73,75
```
In the 014-heavy column c=4i−19 pays two; in the 016-heavy column c=4i−21 pays two when in the physical range. An interval lists only the envelope, not existence: for example the physical 016/016 rooted repeat is already absent. In a rank-38 application the full nonlinear bank P26 has the [source calibration](https://github.com/mxym/math/commit/4eaf12f9afc1d4d69b0f5907372c8deeea91748c), and the unchanged total satisfies RN≥15304−B (or ≥79877−B without 018).

There are useful absence refinements. If actual unit 026 is absent, then the [true 016 angle-three theorem](https://github.com/mxym/math/commit/e5b92805bc52b78263ce8f3e16c44b8ec04d13d7) removes 26 and 38 from V; e.g. for i=24 the additional c=65 and 53 now pay. Also the [true Fano angle-one transfer](https://github.com/mxym/math/commit/97043280) removes 26 and 30 from F, since distinct angle-one Fanos share one aligned vertex and produce a true signed-unit 026 in one orientation. If 024 is absent, angle two of two Fanos is impossible (one difference has norm 24), removing 24 and 32 from F, and angle four of two 016s is impossible, removing 24 and 40 from V. If 020 is absent, Fano angle four is impossible, removing 20 and 36 from F. The norm-20 and norm-24 implications concern genuine fields since all neutral fields at those norms are unit. Under simultaneous no026/no024 the Fano gap set is contained in {20,28,36}; if in addition no020 then only the orthogonal gap 28 remains. This is not an exhaustion proof of those subfaces.

Finally, with O the number of neutral-occupied slots and P_all=ΣP_i, the identity RN=P_all−O=Σ_i(M_i+E_i) gives **Σ_i H_i≤O+Σ_i Z_i**. For a group of source sizes, corresponding low and high selected receipts can instead be bounded by the appropriate subset of P_i with the displayed finite exceptions. These inequalities do not bound the remaining actual Z_i by a small enough number for a general contradiction. A source lottery or LP can use convex combinations with the [centroid and 444 prices](https://github.com/mxym/math/commit/800300b344fafa6faee896c0e96697d1cd99d865) if it fixes the weights *before* choosing founders; there is no right to add costs from different assignments.
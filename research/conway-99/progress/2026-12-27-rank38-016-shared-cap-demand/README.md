# Shared-cap demand for 016 lines and an exact upper bound D ≤ 408 on both fourth no-125 supports

Zhang, Yongxian

In the rank-38 fourth entry suppose that true 125s are absent (true 018 and 026 are absent by definition). For either of the two resulting supports let D count all unoriented physical 016s, b4 count their unordered pairs of absolute ordinary inner product four, and O2 count the opposing shared sites of all their acutely oriented angle-two pairs. Then the following are simultaneous, actual graph-wide demands:
```
  2 b4 + O2 ≥ max(0, 48D−4158, 76D−8316, 100D−12474,
                    152D−24948, (608/3)D−41580, 224D−49896, 304D−83160).
```
Ceil a fractional right side. The complete original 221-coordinate phase system with the penultimate inequality already gives **D ≤ 408** everywhere on the E=0 faces of these supports, including Fano-free graphs. Previously the N=0 face allowed D up to 432. The previously unexcluded 016 counts D=409,…,432 are now excluded on that face; this is not the exclusion of N=0, either no-125 support, nor of all rank 38. The pure geometric demand holds without E=0 or any assumption on the ordinary 123 stock, whenever the cited angle restrictions apply.

**Count a station pair and a shared cap, but never count the same payer twice.** A graph nonedge P={p,q} has two common-neighbor stations. Every 016 containing p,q in the same shore uses one or both common neighbors on its opposite shore (see the explicit ordinary eight-row deck in the verifier). Let a,b,s count physical lines through P using *only* the first, *only* the second, or both caps. Both a+s and b+s are at most 5: orient with positive p,q. On any given cap each field uses two more positive neighbours, disjoint between fields by the established no-common-same-shore-triple theorem. They must be among the ten tips not in p,q or their matched neighbors in the fourteen-neighbor matching (see the [fivefold wedge proof](../2026-12-27-rank38-fivefold-wedge-demand/)). The sixteen-site deck supplies 16 single and 40 double unordered same-shore pairs per field, so
```
              Σ_P (a+b)=16D,       Σ_P s=40D,         #P=4158 .
```
Count unordered pairs of lines through P with at least one cap in common, **once even if both caps are common**. At P their number is
```
     H(a,b,s) = C(a,2)+C(b,2)+s(a+b)+C(s,2).
```
For any two lines f,h orient acutely (arbitrarily if orthogonal). Split their support intersection into the four sign cells ++,+−,−+,−−. Every eligible P is a full two-site sign cell (three same-shore coincidences are impossible), and its shared cap belongs to the *opposite* cell, which must therefore be nonempty. For zero angle no cell has size two by the [orthogonal 016 lemma](../2026-12-26-zero-016-no-copositive/). A one-angle pair has one common site by the [no-125 pure tricolour result](https://github.com/mxym/math/commit/91da80ad627e1830916fd73d316167417da93b15). At angle four the near difference is unit, so at most the two like-sign cells qualify. At angle two, k opposing sites mean 2+k agreeing sites. Since each cell has size ≤2, k≤2. For k=0 no double cell can have an occupied opposite cell. For k=1 at most one does (the three agreeing sites split 2+1, and just one disagreement). For k=2 the agreeing sites split 2+2; two disagreements occupy either 1+1 or 2+0, and neither layout contributes a third eligible cell. This proves ΣH ≤ 2b4+O2. Distinct angles outside 0,1,2,4 do not occur in the [fourth-entry spectrum](../2026-12-26-rank38-fourth-six-remaining-supports/).

At each nonedge, every plane A(a+b)+Bs+C≤T·H in the following table holds by direct inspection of the **91** possible integer triples 0≤a,b≤5−s:
```
 (A,B,C,T) = (0,0,0,1), (1,2,−2,2), (2,3,−4,2), (5,8,−12,4),
             (2,3,−6,1), (8,12,−30,3), (15,22,−60,5), (4,6,−20,1).
```
Summing using the two deck counts proves the displayed lower envelope. This concerns an actual angular contact demand, not a count of formal candidate solutions.

**Closing the high-D interval.** Write U for all naturally oriented genuine 123 fields, not just the native subset of size N, and E_ord for the sum of edges on their positive shores. Then O2≤U+E_ord≤2U by the [all-rank nonunit-angle-two invoice](https://github.com/mxym/math/commit/6c3acdd270da6ef10f8a7e4524b25a3791544b80). These ordinary edges are not set to zero when the native-edge parameter E is zero. Also b4+g≤L024+1386 by the [disjoint actual companion bank](https://github.com/mxym/math/commit/fdfe30a85882f4523e520a0872d57d1c3a3dd17e), with g the full genuine121 count and L024=G024/2. Thus the following row is nonnegative:
```
    G024 + 2772 − 2g + 2U − 224D + 49896 ≥ 0 .
```
The original-coordinate certificate combines that row (coefficient 13/2824), the [native bounds](../2026-12-27-rank38-e0-phase-ranges/) 3−N≥0 and 8−2N−L≥0 (coefficients 45/19768 and 66/353), and valid rows of the two no-125 supports including the signed equality E=0. Precisely 38 nonnegative inequalities and 54 signed equalities sum to 8071313/19768−D in **all 221 original coordinates**. Since the fraction is between 408 and 409, integer D≤408.

Run `python3 -IB verify.py` for the standing geometry alone. For the original-coordinate check, use the already-pinned physical-022-stock loader from the preceding [024 ceiling](../2026-12-27-rank38-fourth-E0-024-cap/): its `run(paths,encoded)` returns (R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q). Call `check(*run(paths,encoded))` from verify.py. No optimizer or floating-point output is needed.
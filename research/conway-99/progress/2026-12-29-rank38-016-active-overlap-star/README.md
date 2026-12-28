# Joint vertex and edge overlap prices for ordinary 016s

Zhang, Yongxian. For one rank-38 graph with no genuine 026 (018 is allowed), let D count actual unoriented ordinary 016 axes, g the positive-charge 121 inventory, b_j the unordered pairs of those distinct axes of absolute product j. Define E=693(344a769−343a770), the genuine 123 positive-edge count, and F=G014/2, actual Fano axes. If m_p axes contain site p, r_e axes run through edge e, set V=Σ_p binom(m_p,2), P=Σ_e binom(r_e,2). These count physical pairs with a marked site or edge, not a second set of pairs in a formal shell. Then
```
V ≤ min(4b0+3b1+6b2+4b4, 4b0+3b1+2b2+4b4+2E+12F);
P ≤ min(2b0+b1+5b2+4b4, 2b0+b1+b2+4b4+2E+9F).
```
Here the edge incidence estimate is [the earlier physical edge collision proof](https://github.com/mxym/math/commit/4af2a9c3e2551d3e2bae83aa6dcdb8d619b88e53). For the site estimate, orient each pair acute (either choice at zero). If j=0 then each of the four sign cells has size at most one by the zero-angle no-copositive theorem applied in each orientation. For positive j the opposing cells each have at most one by the negative-product test. If j=1 with two oppositions, then three agreements contain two of the same sign. The two common-cap shift really is unit 228 by the [no026 pencil theorem, including 018](https://github.com/mxym/math/commit/2e8bc2cf316767a2278493cbd16e06a319577b24); the two oppositions are adjacent, so the blue double-opposition exclusion applies. Thus union of sign cells has size at most 3. For j=2 and one opposition, three agreements contain a same-shore pair, giving a real unit 230 shift; the [single-opposition exclusion](https://github.com/mxym/math/commit/787c117fe4a8d8b24ad9db36c73544a5ed844ba0) applies by the same pencil theorem. Two oppositions give the special Be or Bn pattern: one whole agreement square and two opposite sites. All others at j=2 have just two agreements. For j=4 the two agreement cells have size at most two each, so there are exactly four agreements and no oppositions. The only possible absolute products are 0,1,2,4 on this scope. Consequently V≤4b0+3b1+2b2+4b4+4(Be+Bn); also Be+Bn≤b2, 2Be≤E and Bn≤3F by the cited edge-collision proof. The grouped E,F are upper bounds on actual events, not identical receipts. Both V and P can be replaced in nonnegative linear combinations by these upper bounds without asserting the receipts are disjoint.

At a site let k count active ports (incident edges used by some 016) and m=m_p. The [physical port theorem](https://github.com/mxym/math/commit/2e8bc2cf316767a2278493cbd16e06a319577b24) gives either k=m=0 or k=4,...,14 and the corresponding upper bounds 1,1,3,6,8,11,15,19,24,24,24 on m. Each of the m mothers uses four of the k ports, so k≤4m, Σr=4m there. Set q,r=divmod(4m,k), and f=k binom(q,2)+qr. Integer balancing gives Σ binom(r_e,2)≥f on the k ports. For any row h,α,β,γ in forms.txt, D≤h or h=24 is required. The elementary inequality
```
k ≥ α m − β binom(m,2) − γ f
```
is tested on *every* integer pair in the specified range. Inactive sites also satisfy it; β,γ are nonnegative. Summing over all sites counts every used edge twice, every 016 sixteen times, and every marked edge collision twice. Since each active edge admits at most one 121 direction, g≤2772−2n for n total active edges. Thus
```
g + 16αD ≤ 2772 + βV + 2γP.
```
The two cap choices for V and P can be made independently. This couples station and edge incidences on the very same port degrees.

**Additional whole-graph check.** If s sites are active, the characteristic vector of those sites projected off the constants gives, using nontrivial top adjacency eigenvalue three, 2n≤3s+s²/9: the induced subgraph may have *more* edges than just the active edges. Also (16D)²≤s(16D+2V) by Cauchy and V≤6 binom(D,2). For each supporting line m≤ak+b of the upper hull of (k,min(D,M_k)), summing gives 16D≤2an+bs. Together with 16≤s≤99, 4s≤2n≤14s, 16D≤min(D,24)s, and n≥4D (m≤2k), starspec.py returns the least integer n not eliminated by these necessary tests. In particular n≥219 for D=45, n≥381 for D=90. This check does not assert the minima are attained. The simple universal line 8m≤23k−84 at active sites is checked too.

Run python3 -IB verify.py and separately python3 -IB starspec.py (standard library only). No assertion of nonexistence of the entire rank-38 entry.

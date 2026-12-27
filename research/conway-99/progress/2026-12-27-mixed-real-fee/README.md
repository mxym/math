# Cross-shore nonedge multiplicity forces actual retained 125 or isolated-edge 127 payments

Zhang, Yongxian. Both rank-38 fourth supports with genuine 125 and without 230, i.e. also without genuine 018 or 026. Let U denote the actual positive-charge 228 inventory (0 on the exact-eight support, at most 483 on the other). The following is a necessary demand, **not a closure**. It is stronger at the high-D end but does not assume a saturated endpoint.

Write Z for zero-product pairs of distinct actual unoriented 016s which share a physical edge; K1,K2 for acute product-one pairs with respectively one or two opposed sites; C is the edge-quartet count. The published exact, unmarked inverse counts are
```
I = K1+2K2−4C distinct genuine 125s with at least three retained keys;
P = 4Z−2C distinct genuine 127s of the isolated-positive-edge kind.
```
The retained bound for **all** K1 was independently replayed at 64c921a9a48aebb7641936340db0a89d39710c1f; for all K2 at 5cf883481b0f7874acc11b0ccfd1d38f32fdf466. The 127 inverse is 05b7925bb1efa55bb584b18e505032b843d14462. P is this specified invertible population, not the number of all 127s or the number of flagged edges on unrelated fields. In particular I,P refer to different actual shells.

## The three pair counts

For a nonedge ij let n_ij and t_ij count actual 016 lines that contain it respectively on equal and on opposite shores. For an edge e let r_e count the 016s using it. For a vertex p let s_p count all through p. Define
```
O=sum_nonedge binom(t,2);  X=sum_nonedge n t;
E=sum_edge binom(r,2);     V=sum_p binom(s_p,2).
```
The two-by-two signed intersection cells of a physical 016 pair have sizes i,j on alike signs (the two different signs in the first source) and k,l on unlike signs. Use an acute orientation, with arbitrary consistent orientation for zero. Cross pairs counted in X consist of one aligned and one opposed site; they cannot be adjacent, since one of the two sources places the two on the same independent shore. Regardless of edge layout, this source pair contributes (i+j)(k+l) to X and ij+kl to O+E: the latter counts all site pairs that have opposite signs in both fields, split into true edges (E) and nonedges (O). It contributes i+j+k+l to V.

The repository zero-cell theorem bounds every cell by one at angle zero. A four-site zero pair consists of one from each cell; its two potentially common edges **must both exist**, because two opposite nonedge agreements at zero would yield a genuine 018 by the elementary station shift in the 127 inverse. Its other cross pairs are independent. Thus these are exactly the Z pairs. Denote the numbers of zero pairs with two sites and zero sites by O2 and O0. At angle one, the agreement count is 1,2,3, and the opposed count is respectively 0,1,2. The two-opp case has one opposed of either sign, and its three agreements split 2+1: otherwise subtracting the two same-sign station charges produces a forbidden coordinate in a 228 (or in the norm-30 difference for two equal-sign opposed doubles). At angle two, no 230 forces precisely two agreements, one of each sign, with no opposition: two same-signed agreements would supply a genuine 230. At angle four, the near-difference is unit and there are two agreements of each sign and no opposition. Products of magnitude three or greater than four are absent here by the published rank-free angle-three-to-026 and angle-five exclusions. See the earlier [no-230 cap-two theorem](https://github.com/mxym/math/commit/45acf65a21103cce468b31d2e2a4758f2f6f47eb) for these palette details.

In particular X=O2+4Z+2K1+6K2. Evaluating the independent other counts on the same cells gives the stronger **exact conservation law**
```
6Z+2K1+10K2 = O+2X+E−V + K0 + B2 + K1s ,
```
where K0 counts single-site one-pairs, B2 all absolute-two pairs, and K1s denotes the one-opposition pairs with two same-sign agreements. For instance O+2X+E−V contributes 6 on Z, 2 on opposite-sign-agreement K1, 1 on same-sign-agreement K1, 10 on K2, −1 on K0 or B2 and zero on everything else. These terms come from the whole same/opp pair inventories: no favourable individual physical square is presumed. The same-sign 228 invoice is injective on K1s and K2 together: K1s+K2≤U, and 4C≤K2 (93aaccdd86bb0b1eb705932c91d7e4bb995c30e6).

## Explicit all-D lower bound

Put d=8316−32D, the total weight of missing twice-occupied opposite-shore nonedges. On each nonedge t≤2 and n≤10: at either of its two common neighbors, the rooted path can be used by at most five 016s by the no-three-common-tips rule; every same-shore source uses at least one common cap. A sharper physical statement is
```
sum_nonedge max(n−6,0) ≤ K1s+K2 ≤ U .
```
In fact, orient all n sources positively on the two roots. Every pair then has product four unless it is a one-pair with two like-signed agreements. Neither product zero nor negative can contain the two common positive sites, by the zero-cell and same-shore theorems; product two pays the absent 230. A pure four-clique uses at most six sources: any seven would have the nonsingular seven-by-seven Gram matrix 4J−2I modulo 7 (eigenvalue −2 on the sum-zero space; determinant (−2)^6·26 nonzero), impossible in the rank-38 six-dimensional station-quotient pairing. Erase one endpoint of each exceptional pair to obtain a pure clique. Each paid exceptional pair occurs for only one such unordered nonedge: at angle one only one of its sign cells can contain two. This proves the claimed sum, without assuming 228 is absent.

Since sum n=56D and sum t=32D by the ordinary physical C8 deck, this proves
```
X ≥ max(0,112D−6d−min(4d,2U)),
O ≥ max(0,32D−4158).
```
Also E≥Phi(693,32D), where Phi(t,v) is the minimum sum of binomial coefficients binom(x,2) over t nonnegative integers of sum v (the balanced distribution). For V, since 0≤s_p≤42 and sum s_p=16D, use Vmax=floor(16D/42)·861+binom((16D mod 42),2). When D=259 the published complete [thirteen deficit partitions](https://github.com/mxym/math/commit/5dfeaa9cc4db264e285b35330dcfe8bed2cf6592) sharpen Vmax to 99·861−41·14+9=84674, by their largest sum binom(t_p,2), namely nine. Set
```
F(D,U)=max(0,ceil((max(0,32D−4158)+2max(0,112D−6d−min(4d,2U))
                     +Phi(693,32D)−Vmax)/2)).
3Z+K1+5K2 ≥ F(D,U).
4I+3P ≥ 4F(D,U)−12U−22 floor(U/4).
```
One can retain the exact −12K2−22C debit instead. The formulas apply to the same graph and same populations simultaneously. The sharper additive K0+B2+K1s term from the exact law may be retained if independently bounded. Do not add I to another stock already containing these same fields.

| D | F(D,0) | F(D,483) |
|---:|---:|---:|
|225|158|0|
|230|1752|786|
|240|4944|3978|
|250|8236|7270|
|255|9870|9246|
|258|10902|10662|
|259|11283|11171|

At D=259 specifically, d=28, E≥45430 and O≥4130. On the no-228 support 4I+3P≥45,132. On the +228 support 4I+3P≥36,248 even at U=483. Weighted demand is not an upper bound on a population, nor does this show the existence of any hypothetical graph. Further physical pricing of the actual 127 subset or the retained 125s is needed.

Replay `python3 -IB verify.py`, no optimizer and no external packages.

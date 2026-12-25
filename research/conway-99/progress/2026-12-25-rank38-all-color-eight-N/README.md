# An unconditional eight-for-eleven short-exchange inequality in rank 38

Zhang, Yongxian

For **any** m distinct genuine 337 sources with the same positive nonedge P in a hypothetical rank-38 Conway graph, let N_m count physical unordered pairs at exchange radius r≤18. Then
~~~
               8 N_m ≥ 11m − 201.
               8 N   ≥ 11B − 835,758.
~~~
The second line sums over the 4,158 possible physical roots; N is total actual short pairs and B total genuine 337s. There is no Fano correction, exceptional fiber correction, raw/true 026 absence, zero-hat assumption or other missing-color hypothesis. In particular the independent seven-color lower bound B≥96,443 gives N≥28,140 and B≥97,054 gives N≥28,980: the numerical values were previously known there, but the inequality now applies in **all four large entries**, not just to that special palette. It does not itself prove nonexistence, since it is a lower demand, not an available-supply upper bound.

## The two remaining actual equality shapes disappear

Write t for the number of mutually cross-long groups; any group with at least two members can provide a switch by selecting two physical endpoints in it. The [previous whole-rank result](https://github.com/mxym/math/commit/dbe37a1b7d045b25f5b4ee7fc1f2dfb888dea301) and [sixteen-group cap](https://github.com/mxym/math/commit/38fcc51728a04860c038d44675dd428e15ed2b17) left at most 13/9/4/1 switches for t=15/16/17/18, respectively. For thirteen switches at t=15 they already force at least seven true radius-seven Fano switches. We prove the first two caps are actually **12 and 8** with no color hypotheses.

For a uniform choice of independent switch endpoints, W is the sum of r−19 over the resulting long transversal. On any fixed k-coordinate face, 4 mean W is an integer: each term depends on at most two coordinates. Bounds on it remain valid after averaging the untouched switches. Recall the actual physical inequality v=4 mean W+Σr_j≤212 at t=16, ≤226 at t=15, including with genuine 026 and zero hats.

We use these new physical face lower bounds (specified radii are actual, not unlifted guesses):

| t | Specified radii | Lower bound on 4 mean W |
|---|---|---:|
| 16 | 7,7 | 150 |
| 15 | 7,7 | 136 |
| 16 | 8,10 | 125 |
| 16 | any three of 10,11 | 123 |
| 16 | 8,8,8 / 8,8,9 / 8,9,9 / 9,9,9 | 142 / 140 / 142 / 143 |

### Sixteen groups

If there were nine switches, each internal pair would be short. Otherwise split one long internal pair into two singleton groups, leaving 17 mutually cross-long groups with eight switches, contrary to the [full seventeen-group theorem](https://github.com/mxym/math/commit/8ced405a16f4e97e47d51b5e2bec3d50a3cad8d6).

* Two sevens already cost v≥150+9·7=213. With just one seven, if there is another 8/9, the previously proved 7+8/9 face price 143 gives v≥143+7+8·8=214. If not, the previous single-seven price 136 gives v≥136+7+8·10=223.
* Without sevens, any three 8/9s exceed budget: the respective actual spans are at least 72/73/74/75; add the four triple-face prices. With exactly two 8/9s the earlier two-face price is at least 133 and the full span at least 86. If the unique cheap switch is nine, 126+9+8·10=215. If it is eight, the old single-face price 124 and minimum span 8+8·10 force equality and **all other eight radii ten**; then the 8+10 face already costs ≥125, impossible.
* If all radii are 10..18, the full 25-source family has a separate physical constraint that cannot be read off a single transversal. Let L=Σ(r−19) and W_all sum the least residues of r−19 modulo seven over all unordered pairs. The [whole-rank four-block estimate](https://github.com/mxym/math/commit/90192cc1292fc874d2fc74e13051d9da7da40d02) gives L≤−8 at m=25 even with bads. The native certificate independently proves W_all>76: the k≤3, k=4 and k=6 anchor lower prices are 92, 83 and 78, and at k=5 the exact predecessor filter has **zero boxes at ceiling 76**. Therefore Q=(W_all−L)/7≥13. Every cross pair is long and contributes zero; each internal r=10/11 contributes two, and each r=12..18 contributes one. There must be at least four of radius 10/11. Already three have normalized face cost ≥123, so v≥123+9·10=213. This neither imports a seven-color Q price nor assumes a native 024/026 is absent.

### Fifteen groups

Thirteen switches would require at least seven distinct Fano switches, by the [preceding all-color fifteen-group price](https://github.com/mxym/math/commit/dbe37a1b7d045b25f5b4ee7fc1f2dfb888dea301). Taking any two now gives v≥136+13·7=227>226. No such group family exists, not only no such matching in a selected palette.

## Exhaustion of the higher native strata

To check the two Fano prices test normalized budgets 149 at t=16 and 135 at t=15, respectively. A smallest corner of W≤37 or ≤33 must exist. On an actual 7+7 square the mixed difference of the four inter-group weights is minus the real inner product of the signed switch fields. The four weights lie in 0..6, so the absolute difference is at most 12 and the norm-14 lines cannot coincide. By the [unrestricted orthogonal pair exclusion](https://github.com/mxym/math/commit/0cf4967f4a3d44bd4e749cb6d6ade0d9d06f6394) and [Fano angle restrictions](https://github.com/mxym/math/commit/a00dc81a96d0fcedc78604fb3ce306c58bd49415), the absolute value belongs to {1,2,4}. No such rule is applied to other radii.

For the native orthogonal number k≤3 the weight-zero graph is K4-free and has at least 83/72 edges at t=16/15. Theorem 1 of [Kang & Pikhurko, *Maximum K_(r+1)-free graphs which are not r-partite*, Mat. Stud. 24 (2005), 12–20](https://matstud.org.ua/texts/2005/24_1/24_1_012_020.pdf) gives at most 81/71 edges for a nontripartite such graph; here r=3 and n≥2r+1. Thus it is tripartite. If the class sizes are a,b,c, each within-class pair costs at least one. The Gram differs from the three blocks I+J in at most the available excess pairs. Each changed unordered pair reduces rank by at most two; a nonempty n-by-n block loses one rank only if n≡6 mod 7. For every class-size triple fitting the weight budget this gives rank >6. The exact integer check includes empty parts.

For k=4 enumerate the cost-one/cost-two/heavy comparison boxes using the [earlier full-rank four-row method](https://github.com/mxym/math/commit/8ced405a16f4e97e47d51b5e2bec3d50a3cad8d6). All close (93,333 nodes at 16, 107,116 at 15). For k=5 retain **all** completed lists and identify only by permutations preserving the five duplication counts and by reflection of their single residual coordinate: 13 charts at t=16, 35 at t=15. For k=6 do not assume at most one outsider. Starting from the independently anchored digit lower sieve, enumerate each signed multiplicity pattern and every nondecreasing list of compatible off-axis native digits, charging its actual within-list weights as well as its weighted interactions with the axes. In the list recurrence remaining pair costs are at least T_6(n) and each later static cost is no smaller than the chosen one. Quotient only by simultaneous axis permutations preserving the two oriented counts and sign changes on exactly balanced axes. There are 67/87 canonical charts, respectively. This yields all 80/122 charts, including the multiple-outsider possibilities, not just the wholly on-axis cases.

Take every choice of the moving original positions, respecting multiplicity, and every alternate label of norm four matching the specified radius mask. Because these masks use only 7..11, there is at most one width per residue in a mask. A radius-seven move cannot keep its identical oriented residue by the [rank-38 native-014 exclusion](https://github.com/mxym/math/commit/bbf62ce31e254c7a861359fcfc2df1e815011962). Any single replacement must have cost at least the chosen minimum and at most the plain physical L(16)=46 or L(15)=51. The search may relax tests on the other corners, never discard an untested physical lift. As in the [normalized face ledger](https://github.com/mxym/math/commit/38fcc51728a04860c038d44675dd428e15ed2b17), fixed-fixed, fixed-moving and moving-moving pairs receive the exact 4/2/1 multiplicities. No switch radius is charged inside the face cost. The two pure-Fano masks return zero feasible squares at the stated budgets. The verifier also reruns the three mixed subtests used for the no-seven case, including the radius-eleven triples. A finite lower price is not an assertion that a graph realizes equality.

## Global counting

Remove degree-at-least-two vertices from the short graph until the remaining graph is a disjoint matching plus isolates. In that graph let t count components, k ordinary edges; m=t+k and N_m=k. Now t≤18, with k≤1/4/8/12 for t=18/17/16/15 respectively; otherwise k≤t. Directly 11t+3k≤201. Reintroducing a vertex restores at least two edges, increasing 8N_m−11m by at least five. This proves the displayed result, with no adjustment for intermediate or original isolated edges.

Slack 8N_m−11m+201 equal to 0,1,2,3,4 is possible only for a graph which was itself a matching and isolates. The respective (t,k) lists are (15,12) or (18,1); (16,8); (17,4); (15,11) or (18,0); (16,7). Equality thus requires m=27 or 19; these are necessary shapes only. In the previously published 3N_m≥4m−73 inequality, equality cases at m=25 and 28 specifically are now eliminated, leaving only m=19. Summing any of these additional integer slack restrictions requires an actual fiber-size histogram, not an assumption that a particular size occurs.

### Replay

Run with Python 3, a C++17 compiler and the original three pinned helper paths:
~~~
python3 -I -B verify.py PATH_TO_fourth-short-circle/verify.py PATH_TO_full-fiber-price/verify.py PATH_TO_broad-component-prices
~~~
The standard-library checker builds both higher chart families anew, checks the Turán/rank condition for all part sizes, enumerates the requisite physical faces and checks every relevant spectrum and matching endpoint. No graph/cached enumeration or external solver is required.

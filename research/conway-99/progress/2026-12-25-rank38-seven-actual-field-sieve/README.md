# Seven-family rank 38: true whole-field occupancy, native 123 at most two and at least 66,241 weighted middle-angle flags

Zhang, Yongxian

On the residual exactly-seven support {016,020,121,125,127,226,337} in rank 38, the [preceding inventory certificate](https://github.com/mxym/math/commit/55ba05fff7c18ce7806f524a77c922557d2cf0f4) gives no **native** Hoffman and a 96,152–98,903 interval for the ordinary 337 count. Here we combine exact physical triangle and integer station counts within a *single* field and obtain:
* 96,155 ≤ B337 ≤ 98,903; 366 ≤ G016/2 ≤ 500.
* U, the number of genuine unoriented **native 028** lines, is at most 470; S=C123−99, the number of actual nonliteral **native 123** fields, is at most two.
* The number of ordinary Hoffman 22-cocliques G222 is at most 165, not necessarily zero. Only its original/native part J=C222 is known to vanish.

The most substantial scalar sharpening concerns the previous [physical middle-angle five-site demand](../2026-12-23-last-seven-direct-middle-fivenode-demand.md). H_mid is its count of actual flags (a pair of 020 lines, an aligned common square, a corner, and an extra shared occupied neighbor at that corner), with the previously defined integer weights at products 7,9,10,12. It does **not** count distinct five-vertex sets or distinct pairs. For ordinary Fano-line counts d=G014/2, the three cases are exhaustive:
  
| d | older lower bound | new lower bound on H_mid |
|---:|---:|---:|
| 0 | 56,444 | **364,184** |
| 1 | 4,763 | **69,465** |
| 2 | 1,438 | **66,241** |

In particular the uniform actual demand is 66,241. These restrictions do not exclude this support, the full genuine-018/026-absent entry, or any entire rank.

## Whole-field, not separately sampled sites

Fix the ordinary value histogram x of a field. At every site of value i let u_j count neighbors of value j. Let n_(i,u) be the nonnegative **integer** number of sites of that kind in the field. Near counts and matching far counts are inherited from the preceding physical domain. Put
```
E_ij = sum n_(i,u) u_j,
W_ijk = sum n_(i,u) u_j (u_k−[j=k]).
```
The mass of color i is x_i, E_ij=E_ji, and the genuine SRG identity A²=12I−A+2J implies
```
sum_i W_ijk + E_jk = 2 x_j (x_k−[j=k]).
```
Use a nonnegative count of *unordered actual triangles* for each color multiset {i,j,k}. Its ordered value t_ijk multiplies this count by the product of factorials of color multiplicities, also for equal colors. Summing t_ijk over k gives E_ij: every edge has one cap. For three distinct ordered sites with colors i,j,k, all eight edge-pattern counts are nonnegative. For example t_ijk≤W_ijk (wedge at the i site); t_ijk≥W_ijk+W_jik−(x_k−[k=i]−[k=j])E_ij. The independent pattern gives the final inclusion–exclusion inequality. This is valid for repeated colors because the sites, not the colors, must be distinct. Each n_(i,u)≤x_i and each unordered-color triangle count is ≤231.

The checker reconstructs these integer coefficient rows on the previous public candidate domain; no LP solution or infeasibility status is trusted. Each supplied nonnegative combination of signed equality rows and one-way inequality rows is multiplied exactly. If a coefficient is negative, its possible contribution is bounded with the direct upper bound of its individual variable. A negative constant contradicts existence of the whole field. If instead this combination bounds one designated n_(i,u) strictly below one, that site pattern is empty in that physical histogram even when a fractional population model would use it.

The original 466 possible histograms contain 27,584 ordinary shell/site signatures (this count does not duplicate the native-sector copy). 93 direct rational contradictions for full histograms, along with transport at a distinguished vertex, reduce this to 373 histograms / 18,067 signatures. The transport is the exact addition of n times its station field, translation by the all-ones vector to normalize charge, and change of global sign; when a transformed signature is impossible, its preimage is impossible. Within each round a histogram is lost if any occupied color has no possible vertex. Three rounds of integer site certificates and transport pass through 372/13,859 and 371/13,805, ending at **371 histograms / 13,799 signatures**. The checker verifies 4,132 additional records, including a record that certifies an entire already restricted histogram when applicable. It rebuilds the subsequent fan certificates from the conservative pre-final-transport set of 13,800. The counts are outer domains, not constructions. The angular inventory and numerical objective certificates are checked separately; we do not attribute every numerical improvement to the histogram sieve alone.

## How the scalar prices are obtained

All prices are nine exact 221-coordinate identities. The J=0 input is from the preceding paper. S≤2 uses integrality and removes the 99 known native station fields; G222≤165 is for ordinary fields. The bound d≤2 on this particular palette and the previous H_mid inequality are as in the cited five-site paper; d=0,1,2 are not three new alternatives for the overall rank. The two station-sector moment domains are handled separately when recomputing nonnegative polynomial receipts: W−C requires subtraction, not a second copy of W.

For the three new H_mid bounds put F=G014=2d, G=G020, Uo=G123−99−7F, Eo=693(344 atom769−343 atom770), and En=693 atom770. In the earlier paper's equation (1), discard its nonnegative 22·sum b(f) term to get
```
(14+56 [d>0]) H_mid / 9 ≥
 408240 − (21+d)(54 Uo + 10 Eo) − 151(54 S+10 En)
 + 540(G−11844) − 30576 d.
```
The three exact right-hand-side lower prices are respectively greater than 566508, 540276 and 515205. Rounding the corresponding fractions after the scale factor gives the displayed numbers. No assumption that all angles are small, that the old low-angle complement is absent, or that different counted flags are disjoint is made.

## Reproduction

Use the [preceding verifier](https://github.com/mxym/math/commit/55ba05fff7c18ce7806f524a77c922557d2cf0f4) and its three pinned atlas inputs. Python and python-flint suffice; no optimizer, network, or machine-specific paths are required. With an offline dependency tree, an optional final argument gives its import path.

```
python -I verify.py ATLAS_DIR BASE_PY SIX_TYPE_SCALAR_ARCHIVE PRECEDING_VERIFY_PY
```

The checker validates both physical domains and the original coefficient identities, with positive multipliers on one-sided inequalities. Unlike a numerical MILP feasibility report, these artifacts give a finite mathematical reason for every deletion.

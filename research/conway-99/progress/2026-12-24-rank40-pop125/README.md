# Rank 40 without raw 016 or 026: a population cut with a negative 020 term

Zhang, Yongxian

Let B be the actual positive-charge 337 population and N125 the **genuine signed-unit** 125 population (not the raw shell). At original Seidel rank 40, assume only raw G016=G026=0. Then, with the other types unrestricted,
```
N125 + B + 3G024 >= 503 + 3G020.
```
In the additional subcase G020=0, regardless of G024, one also has
```
(6313067/3174535080) N125 + (1213445/634907016) B >= 1 .
```
In particular N125+B>=503 there; if N125=0 then B>=524. If B=0, this excludes the entire six-type face {018,024,127,226,228,230}. In the alternative subcase G024=0 the first bound applies without discarding the positive G020 charge. These results are not a rank exclusion.

All pair counts and rank-40 scalar coordinates are defined in [the 018-palette lemma](../2026-12-24-rank40-018-palettes/README.md). For both raw absences, N121=N026=0. Let T0,T1 (sum T) denote mixed 020/024/028 boxes and J the actual 020/022/030 boxes. Each J is counted on *one* 020 and one 022 axis.

**Repairing the 020 absence.** Fix a true 020 q and orient it once. Write each splitting as q/2±w, with w²=13, and connect two splittings if their box is mixed, i.e. |w·w'|=1. On an independent set the only possible real products are ±2,±3: zero would give an 018 endpoint product 5, hence raw 026; magnitude 4 gives the forbidden 9; magnitude 5 gives a 10, hence raw 016; larger magnitudes give globally forbidden 11 or higher. The projected centers on an independent set are then on distinct norm-13 projective rays in q-perp, since projected repeats would give ±13 ≡ ±1 mod 7. Enumerate the 28 rays of that norm in q-perp in the original minus four-space and join the absolute products 2,3. Its maximal cliques are exactly 28 triples and 56 quadruples (standard-library check), so independence number on actual splittings is at most four. This statement uses no 024 or 337 absence. Without 024, every splitting is in the independent set and there are at most four.

For any such q let n be its number of splittings and t its number of mixed edges. Deleting one endpoint per mixed edge leaves an independent family: n<=4+t. Turán's inequality on the complement gives C(n,2)<=3n/2+4t (also when n=0). All J pairs on q are nonmixed distinct splittings. Summing over the unoriented q therefore gives
```
E8 <=4L020+T,       J <=3E8/2+3T.
```
No independent second copy of T or J has been counted. On a 022 the [published finite signed multiplicity table](../2026-12-24-rank40-split824/README.md) has exact max (n−10)/j=1/4 over n>10, with j its number of J boxes. On a 024 the same replay gives at most eight splittings and fifteen mixed boxes. Thus
```
E7−10L022<=J/4,       E6−2L024<=6L024,       T<=15L024 .
```

**Freeing B.** The zero-B expression for L022 in the 018-palette lemma must be increased by B/2, not left unchanged. Before specializing B the fixed-extension row is 2(L022,H+G333,H)=16L018,H+W_H−1316−56F_H−7L020,H−(L024,H+G335,H) with W_H counting raw 026/2 plus actual positive-charge 337. This is the scalar fixed-extension row of 7dca05b6, not its rank-38 finite-space transfer; the 50 rank-40 extensions see each of these nonsingular directions eight times. In particular the same original rank-40 three-station chart is used throughout.

**Exact certificate.** The included 33 nonnegative and 78 signed rational prices sum to minus one in all 153 affine coordinates on the initial six-type support, by the same physical kernels and accounting as the 018-palette lemma. Inspect those prices before relaxing: the only possibly released equality terms are T0,T1,E8, u020=G020, u125=N125 and G337=B. The other charged-deletion rows are genuine consequences of the two raw absences; the certificate uses no 337-dependent atom-3703 equality or Fano special cap. The only inequality terms using the former no020 bound are the two local 024/022 caps, and the only other terms involving the L022 expression are its two unconditional finite-table rows with baseline coefficients 29 and 40.

Write e(k),p(k) for signed and positive prices and set c=p(24no20), j=p(22no20)/4, v=−e(E8), u_i=−e(Ti), theta=29p(stock22/4)+40p(stock22/6)+10p(22no20). Subtracting the released rows from the same exact identity and applying the physical corrections above shows
```
1 <= alpha N125 + beta B − e(u020) G020
     + v E8 + u0 T0 + u1 T1 + c(E6−2L024) + j J,
alpha=−e(u125),     beta=theta/2−e(G337).
```
Here 0<beta<alpha, u0>=u1>=0, and c,j,v>0. At G020=0 the T and J counts vanish and E6<=2L024; this proves the second asserted row. For arbitrary G020 the right side is at most alpha N125+beta B+C20 G020+C24 G024, with
```
C20=2v+3j−e(u020)=−3645985/564361792 < −3 alpha,
C24=[6c+15(u0+v+(9/2)j)]/2=61323339/11287235840 < 3 alpha.
```
Thus the asserted integer expression is >=ceil(1/alpha)=503. All rounding is performed only after establishing the rational inequality. Neither bound counts a projected line as a physical occurrence.

**Replay.** Run python3 -I cap-check.py, then python3 -I verify.py RANK40.json.gz UNRESTRICTED.tar.gz from this directory (same two hash-pinned public inputs as the 018-palette lemma). The verifier reconstructs the finite probe rows from scratch, audits the actual positive/equality support before releasing absences, and verifies every coefficient and rounding with Fraction.

Independent cold replay: both pinned input hashes, all 33+78 original price rows, all rational coefficients and relaxations, 28 triple/56 quadruple finite maximal cliques and capacity table checks PASS.

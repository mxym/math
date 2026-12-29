# Fano/018 angle-three triples on a genuine 026 owner, at every rank

Zhang, Yongxian.

In a prospective SRG(99,14,1,2), let A3 be the number of unordered mixed pairs of genuine antipodal Fano and 018 lines with absolute product three, T the number of genuine unoriented 026 lines and a8 the number of unordered pairs of distinct genuine 018 lines with absolute product eight. **At every rank and for every palette**
```
A3 = sum_Y t(Y),    t(Y) <= 3,    sum_Y binom(t(Y),2) <= a8.
```
Here each genuine line Y appears just once. If 020 is absent, then t(Y) ≤ 1; **separately**, if 230 is absent then t(Y) ≤ 1. Owners carrying three payments come in two-element pairs, with precisely the same three signed Fano parents upon compatible choice of orientation. These are physical inequalities, not closure of a whole rank-38 entrance. On all six minimum four-marker supports of the mixed entrance at least one of 020 and 230 is missing, so A3 ≤ T there. The mixed count is zero if 018 is absent.

**One owner.** By the [all-rank genuine short-difference theorem](https://github.com/mxym/math/commit/cceb0dca083ccdadda2c688b01f7349d1bb50ab7), exactly one short line is assigned to each pair. Orient Y arbitrarily. There is exactly one simultaneous choice of oriented parents for which Y=f−h, with f²=14, h²=18, f·h=3 and f·Y=11. The Fano line fixes f by the sign of its Y product and then fixes h. Because Y is unit, f,h have no opposite common coordinates. They share three sites U with equal signs outside Y; the other eleven sites of f form S inside supp(Y), with the same signs as Y. The remaining fifteen Y-sites belong to −h.

**Every pair on Y has Fano product +4.** Write c=f_i·f_j and k=f_i+f_j−Y. On two different Fano lines the possible absolute products are 1,2,4: [zero is excluded](../2026-12-24-no-orthogonal-fano/README.md); the [three-point and difference proof rules out 3 and values above 4](../../unpublished-neighbor-sieve/shared-norm-18/fano-difference-packing.md). In fact the argument below would also discard zero. The neutral integral vector k satisfies
```
k² = 10+2c,     f_i·k = 3+c.
```
For c≤1 its norm lies strictly between zero and the neutral minimum fourteen. For c=2 it is a Fano and has product five with f_i, impossible also on the same line. Hence c=4. Then k has norm 18 and is a genuine 018: an exceptional double would allow a unit station translation to charge-one cost at most 18+23−28=13<21. The two Fanos agree in precisely two positives and two negatives and have no opposite common site. These four sites form a physical square: either same-sign pair has the two other sites as its two common neighbors by the Fano design. The [original-site inequalities](../../unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md) bound the total number of such +4 Fano pairs both by the supply of genuine 020 and by three times the genuine 230 count. Thus either missing family separately implies the one-payment cap.

**Reflection of three.** Fix three payments, with distinct signed parents f_i. Write k_jl=f_j+f_l−Y. Since f_i·(−k_jl)=11−4−4=3, the very same all-rank short-difference theorem applied to the genuine 018 −k_jl shows that
```
Y' = f_1+f_2+f_3−Y = f_i−(−k_jl)
```
is a genuine unit 026. Its product with Y is 7, so the two owner lines are distinct. Outside supp(Y) any two common Fano sites would give a double in Y', since no two of these Fanos have opposite signs. Inside supp(Y) any site on all three Fanos would likewise give a double in Y'. Therefore every pair intersects on four sites *inside* Y, and the three pairwise intersections are disjoint. If four payments existed, fix i and apply this argument to every triple containing i: the three other Fanos would require twelve different sites of f_i in its eleven-element S_i. This proves t≤3. Conversely, when t=3 the three fields displayed above pay Y' and exhaust it. Reflection at Y' returns Y, also after reversing all signs, hence the number of three-payment owners is even.

**Global counting, including the antipodal inverse.** For two payments, f_i−f_j=h_i−h_j and h_i·h_j=4+26−22=8. Fix an unordered pair of 018 lines at absolute product eight, fix their order, and orient them to positive product. Put H=(h_i+h_j)/2. The [oriented Fano difference uniqueness theorem](../../unpublished-neighbor-sieve/shared-norm-18/fano-difference-packing.md#uniqueness-of-oriented-differences-with-the-antipodal-symmetry-accounted-for) leaves only the two parent choices (f_i,f_j) and (−f_j,−f_i). Their midpoints are F and −F with F²=9, H²=13. The candidate owner norms (F−H)² and (−F−H)² sum to 44, so at most one equals 26. Relabeling or reversing the pair changes no unoriented owner. Within that owner h fixes f=h+Y. This proves global injectivity into the actual a8 pairs, not just a per-owner table.

**Edge-type refund.** Let e be the internal edge count on one thirteen-shore of Y; opposite-shore degrees are 4+d in terms of the internal degree d, so e agrees on both shores. Let W denote the sum of binom(d,2) over *both* shores. At each exterior x put H_x=|N(x)∩Y+|=|N(x)∩Y−| by the field equation. Summing incidences and then pairs on one shore gives
```
sum H_x=130−4e,   sum binom(H_x,2)=78−9e−W,
D=sum (H_x−1)(H_x−2)/2 = 21−5e−W.
```
Indeed each of the binom(13,2) internal pairs has 2 common neighbors, less 1 on each physical edge. Subtract the wedges within the chosen shore and those centered on the opposite shore: the latter sum is 78+8e plus its internal wedges. The graph has 73 exterior sites, and D≥0 implies e≤4.

Both Fano and [true 018 shores](../../short-support-packing/README.md) are independent and each site sees four opposite neighbors. For x∈U of common positive sign, all its Y-minus neighbors belong to f-minus (none can belong to h-plus); its other f-minus neighbors are exactly its neighbors in U. Thus H_x=4−deg_U(x), also for common negative x by reversal. Let n_0,n_1,n_2 count payments to this owner whose three-site U is independent, has one edge, or forms a two-edge path. These exhaust the possibilities since each common sign shore is independent. The height multisets are respectively (4,4,4), (3,3,4), (3,3,2). No exterior site with H_x≥3 can be used twice: same common sign fixes at least three Fano sites of the opposite sign and determines its whole Fano; opposite signs in two Fanos are impossible by their product +4. Therefore
```
9 n_0+5 n_1+2 n_2 ≤ D,    t(Y) ≤ min(3, floor((21−5e−W)/2)).
```
In particular a four-edge owner pays nothing, and a three-edge owner with W≥1 pays at most two. A three-payment three-edge owner must have W=0 and use three disjoint exterior paths (disjointness also follows directly from reflection). Writing T4 for the number of four-edge owners, A3≤min(3(T−T4), T−T4+a8); under either missing family A3≤T−T4.

Run `python3 -IBu verify.py` with Python's standard library. The proof needs no finite-field or rank-specific computation.

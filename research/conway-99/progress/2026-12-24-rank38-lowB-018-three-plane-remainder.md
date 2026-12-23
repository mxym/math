# Retaining the 020 coefficient in the four-family price, and physical j9 plane demand

Let N16,N18,N20,N22,N26 denote **oriented** genuine neutral counts on the whole graph, B the 337 count, V the genuine121 count, and S=8N16+9N18+N26+B. At rank38 the previously certified original 138-coordinate inequality, keeping two of its actual nonnegative summands rather than dropping them, gives the simultaneous necessary bound
```
16 S ≥ 934812 + 20N16+10N26+B +21(2772−V)+12N20.
```
The Farkas multipliers have not been changed; in particular these are not inequalities for separately optimized objectives being added together. In the 56-row `D` or `OLD` certificate in the joint 2987 checker (cbe37c955e9ddc618338093b13042fa17f078f5e; also embedded in 82038d65df706e9c69de99fd145f33202e87e610), the objective before rescaling is 36N16+48N18+2N26+5B−311604. The two nonnegative rows in question have multipliers 7 on the actual 2772−V and 68112/5 on the station average `nonneg('W', (0, 20, -1))`. The latter equals 10N20/(99·344), since each oriented 020 has ten negative sites. Multiplying the original objective by 3/16 and retaining these two contributions gives the claimed inequality after rearranging. The following short exact arithmetic checks can be appended without changing any other line to the released joint 2987 verifier, using the **same** original source files:
```python
key20 = "nonneg('W', (0, 20, -1))"
assert at['native'][key20] == dict(at['ie'])[key20]
row20 = list(map(Q, at['native'][key20]))
G20 = list(map(Q, at['native']['G020']))
assert [99*344*x for x in row20] == [10*x for x in G20]
assert Q(D['i']["nonneg('W', (0, 20, -1))"]) == Q(68112,5)
assert Q(D['i']['G121cap']) == 7
assert Q(3,16)*Q(68112,5)*Q(10,99*344) == Q(3,4)
```
Uses the name `Q=fractions.Fraction` in these scripts. The published original inequality with no retained 020 term and the 2988 integer lower are not superseded by incorrectly adding both margins.

**Complete integer window function.** Suppose there is no 016 and no 026, but do not assume 020 or 022 absent. For any actual B,N=N18,V (N even), the number L20=N20/2 of 020 lines satisfies
```
L20 ≤ floor((144N +15B−934812−21(2772−V))/24) =: L.
```
A negative RHS rules out the selected integer inventory. Even without knowing V one may use V=2772 on the RHS. Independently of B the genuine neutral records alone have excess at least max(0,9N−55440), since there are at most 55,440 occupied slots and each of N oriented fields has nine positive roots. Each unit of excess is witnessed by an unordered pair (counting multiplicity at each slot), so their total is at least this excess. Only j=7,8,9 can occur as j=10 would give a 016. Write Tj for these three rooted pair counts. The unconditional j=7 fixed-line price (691af1e9945d94f3ea36e01139db2223c2463fce) gives T7≤11N22 (at most 22 tickets on each actual 022 line). The fixed-center price f787c61e gives T8≤333L20, or if the 020 line shore types e=0,1 are known, at most 333 L20,0+128 L20,1. Therefore on this entire inventory class
```
T7+T9 ≥ max(0,9N−55440−333 L20)
T9 ≥ max(0,9N−55440−333 L20−11N22).
```
One can substitute any proved upper bound for L20, including L, never a lower bound.

**Actual A2 planes.** A j9 pair (f,g) gives the three physical unoriented 018 lines f,g,f−g in their real two-dimensional span. No fourth unoriented 018 line lies in this span: choose independent oriented f,g at angle 60 degrees. The existing all-rank angular cap 10 for signed 018s implies any two distinct nonopposite signed lines have angular separation at least arccos(10/18)>30 degrees, while the six existing oriented directions partition the circle into 60-degree sectors. A nonexisting orientation in such a sector is within at most 30 degrees of one of the known six. Thus the plane and the three-line configuration are equivalent objects. (One may alternatively use the ordinary real polarization and integrality to fix the hexagon.)

For a given pair of these lines, there are exactly two opposite choices of simultaneous signs giving dot+9. The nine common signed sites make its common panel; the [public six-shape theorem](https://github.com/mxym/math/blob/9f9132db5b9b66960ab7e454562da1a9de362627/research/conway-99/unpublished-neighbor-sieve/shared-norm-18/panel-heights.md) says the only possible common positive root has four internal negative neighbors and lies on the panel side of size four (not the side of five). Thus at most one of those two sign choices yields a ticket: two roots on the side of size four would need two 4-subsets of its five opposite vertices, sharing at least three neighbors against μ=2. Only three line pairs belong to a plane. In particular, writing Α for the number of distinct real A2 planes with at least one actual j9 root, we have 3Α≥T9. These are genuine geometric planes; angles or abstract counts alone are not asserted to realize one.

For illustration, **conditional on** B=0,N=6492, the formula gives L20≤1 and T7+T9≥2655; if also N22=0 then at least 885 distinct A2 planes are required. At B=1000,N=6388, L20≤2 and T7+T9≥1386; N22=0 then forces at least 462 distinct A2 planes. If L20=N22=0 at these same respective integer inventories the stronger demands are 996 and 684 planes. The zero-020/022 cases arise as continuous scout directions; none of these examples asserts existence or that the stated N is forced at an arbitrary given B.


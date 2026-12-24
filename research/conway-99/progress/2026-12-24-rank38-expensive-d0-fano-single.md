# The true single endpoints of Fano-matched expensive 018 hits inject into native 232 and 335 fields

Zhang, Yongxian

We continue the Fano–Hoffman matching and its three single-hit profiles (1900ec3624ee11aea5582602286122d416f90320, verifier 0d89518e5e4e1e85c1854666fc4d4b56a59323fb). Keep its actual oriented 018 population N018, U=N018/2, true Hoffman count H, unoriented Fano count F and unoriented 020 counts W_e. Write S for actual positively charged unit 335 fields (one positive, 34 negatives), and A for actual unit 232 fields with five **independent** positives and 27 negatives. These are native physical fields, counted once per field; A is not the raw charge-two shell. Set
```
 M=min(U F,12 W_0+13 W_1+12 sum_{e>=2} W_e).
 L0 <= min(270 N018, U(H-2F)+min(2UF, UF+M, 2M+A+S)).
```
If a smaller valid bound on the same true double count becomes available, use it for M. No edge from a 337 collision inventory is spent. The new fact is a **single physical inverse per field** even across all different rooted 018s and Fanos, and not one charge for each of the two 335 profiles. This remains a price, not a complete exclusion.

For clarity, bound first the full pool of possible hits, including both geometrically existing ends of every genuine double, then restrict to any original selected pool. Every Fano-matched pair is H_X=I union X and H_Y=I union Y, with R=Y union X its 14-point Fano support and I its 15 blind stations. For a genuine single choose the orientation of the 018 field f for which the paying endpoint H_X contains one positive and four negatives. In the full pool the nonpaying mate H'=H_Y has mass -4 against f. The three possible (positive,negative) incidence rows from the preceding paper are
```
    I       X       Y     positive and negative in H'
  (1,4)   (0,0)   (0,1)               1,5
  (0,3)   (1,1)   (0,1)               0,4
  (0,3)   (1,1)   (1,2)               1,5
```
In the middle case g=-1_{H'}-f is unit, of positive charge two, squared norm 22+18-8=32. Its five positive sites are the five negatives of f outside H', hence independent. Of its 27 negatives exactly 18 lie in H'; their complement is the nine positives of f. In the other two cases denote by z the unique f-positive in H'. All four f-negative neighbors of z are outside this coclique; the five other negatives are all in H'. Then c=-1_{H'}-f+d_z is the unit 335 field with z its unique positive. Among its 34 negatives ten are neighbors of z; precisely sixteen of the other twenty-four lie in H'. The remaining eight far negatives coincide with the eight other positives of f. The unit assertion also follows directly: near z its four f-negatives cancel their station shift, the other ten neighbors become negative; at z the coefficient is +1; all far entries are 0 or -1.

In both cases the marked field determines f upon being given H' (the unique positive of c determines z if needed). The true matching then determines the other endpoint, hence its unique paying primary root, skipped far negative and source 337. This inverse uses no choice of endpoint orientation tied to a second source.

**Key physical overlap bound.** Two distinct candidate mates H',H'' for one of these inverse fields cannot be the endpoints of one Fano (as distinct occurrences they would require opposite paying endpoints, so it is important to check this as well). For any charge-q field u, center by adding (q/9) times the constant vector to use the neutral Fano identity. For the two endpoints of any Fano,
```
 u(H1)+u(H2)=7u(R)+6q.
```
For q=2 each inverse H' has g(H')=-18, and for q=3 each has c(H')=-15. Either simultaneous choice requires 7u(R)=-48, impossible. For any third Hoffman, the established complete unordered-pair list against a Fano's two endpoints is {(1,1),(0,2),(3,6),(6,10),(9,14),(4,5),(7,9)} (marked-coset-shells, “Roots and pairs of independent sets”). Intersections 12,13,14 have already been excluded for distinct true Hoffman sets by the universal short-shell gap (their difference would have neutral squared norm <=20; at 14 specifically it would be a genuine 016 with shores of size eight inside two Hoffmans sharing 14, excluded by the established Hoffman overlap gap). In particular **the two distinct inverse mates meet in at most ten**, not eleven. No restriction on arbitrary unmatched pairs meeting in eleven is asserted.

For a fixed g, look at its 27 negative sites. The 18 of H' and the other nine are both independent. Thus the nine-set is a vertex cover of the induced graph. For a fixed c, do the same on its 24 far negative sites relative to z: the sixteen in H' and the eight others are both independent. These eight form a vertex cover as well. Two candidate inverse sets would produce covers meeting in at most one site: for 232 their overlap is 27-36 plus the number of shared interior negatives, at most ten; for 335 it is 24-32 plus shared interior negatives, at most nine because the two H also share z outside these 24. This is just inclusion–exclusion on genuine sites.

**232 inverse is unique.** At a g-negative site let d be its degree within the induced negative graph. The charged eigen-equation (A_graph+4I)g=-4 times the constant vector shows that d is also its number of positive neighbors. Each positive has eight negative neighbors, hence sum d=40. The five positives are independent, so each pair has at most two common negatives, and sum binomial(d,2)<=20. The number t of nonisolated negative sites therefore satisfies
```
 t=40+sum_{d>0} binomial(d-1,2) - sum binomial(d,2)
  >=20+sum_{d>0} binomial(d-1,2).
```
If the two nine-covers were disjoint, their union would contain every nonisolated vertex (an outside vertex has to meet both covers with the same incident edge); t<=18 is impossible. If they meet just at a, any nonisolated vertex outside the 17-site union must be adjacent to a. Thus t<=17+d(a). For d in {0,...,5}, d-binomial(d-1,2)<=2 with the subtracted term omitted at d=0. This contradicts the displayed bound, even discarding all other nonnegative correction terms.

**335 inverse is unique jointly across both profiles.** At z the 14 neighbors contain ten negatives and four zeros. On a negative site its total negative degree is two plus the indicator of adjacency to z, so the 34 negatives have (10x3+24x2)/2=39 internal edges. Put j for the number of internal matched edges among the ten near negatives in the seven-edge link at z. At most four of these ten sites have a mate among the four zero sites, hence j>=3 (and j<=5); the four zero sites contain exactly j-3 matched edges. The induced graph of 24 far negatives has edge count 39-(30-2j)-j=9+j and maximum degree two. Its degree-two sites see no near negative, so their two common-neighbor parents with z both belong to the four zeros. An unordered nonmate pair of parents supports only one far site by the graph's codegree two (and a mate pair supports none by codegree one). There are at most 6-(j-3)=9-j such pairs. Since for a graph of maximum degree two its nonisolated population equals its degree sum minus its number of degree-two sites, this far graph has at least 2(9+j)-(9-j)=9+3j>=18 nonisolated sites. Two disjoint eight-covers would allow at most sixteen. If they meet once, all nonisolated sites outside their 15-site union must be adjacent to that shared site, of degree at most two. Even seventeen is too few.

Thus all actual full-pool single ends inject into A and S as claimed. Doubles contribute two occurrences, not one, and unmatched Hoffmans are charged at most U(H-2F) as before. The three alternative matched ledgers are the trivial 2UF bound, UF plus double bonuses, and two double bonuses plus the two now single-inverse unit inventories. They cannot be added. These calculations neither require nor imply a positive lower bound on any particular matched population.


The accompanying [standard-library arithmetic replay](2026-12-24-rank38-expensive-d0-fano-single.py) verifies the overlap and capacity constants.

# Four positive pins have at most eleven genuine 018 completions

Zhang, Yongxian

In any SRG(99,14,1,2), at most **eleven** distinct genuine neutral 018 lines may be oriented to be positive on the same four specified sites U. No rank, palette or Fano assumption is used. This rules out twelve; it does not assert that eleven are possible. We use the [four-pin local bounds and matching of tens](../2027-01-01-four-positive-pins/) and [three-triple exclusion](../2027-01-01-four-pins-three-triples/). Here are the remaining cases, including the two-triple obstruction.

Fix twelve lines. The four positive pins are independent. For each site let q be its number of neighbours in U. Call the q=2/3/4 sites doubles/triples/quadruples. Their numbers c,b,a satisfy c+3b+6a=12; a is at most one and if a=1 then b=0. E is the q=0 set outside U. Let r_x count the lines negative at x. No double or triple can be positive. A quadruple is negative on all lines. Each line omits at most one triple. A positive site in E is used by at most two lines ([five pins](../2027-01-01-signed-independent-quintets/)). Two lines have angle at most ten; if their supports share nine or more sites they share exactly five positives and five negatives, at angle ten. Within a four-pin family the angle-ten pairs form a matching.

Let X,Y be sums of r over triples and doubles respectively; W counts negative q=0 occurrences, with multiplicity. Counting the 16 pin-to-negative incidences per line gives
~~~
  36a+2X+Y=84+W.
~~~
The weighted edge argument in the four-pin lemma at m=12 bounds Y+2X by a sum of at most 20/3 per double and 24 per triple, **minus four per triple–double edge**. Specifically if s is the double's number of double neighbours plus twice its number of triple neighbours, its debit is 6+s−s²/3, s=0,1,2,3. For a triple with v adjacent doubles the debit is 24−4v. The slot bounds are r≤6+s on doubles and r≤12 on triples. Triple–triple adjacency is impossible. An edge has r_x+r_y≤12. In the weighted bound the unused coefficients multiplying the vertex bounds are 1−s/3 and 2−2v/3, respectively, and v≤2.

For a=1 the double side gives at most 40<48. For a=b=0 it gives 80<84. For b=1 it gives at most 84: equality requires no triple–double edge, each double has s=1 or 2 and attains r=6+s. So a double–double edge exists, but both ends have r≥7. For b=4 every line selects all four triples and they are independent, with six E neighbours each. At every triple its twelve occurrences need one further positive apiece from these six neighbours: all six are used twice. Such a pair shares five positives and four negatives, hence is a ten. The four triples have pairwise disjoint sets of E neighbours (already two common pins); one line would be in four different tens. The case b=3 is ruled out by the three-triple lemma cited above.

It remains that a=0, b=2, c=6. A single triple–double edge already reduces the weighted upper bound from 88 to 84. Equality would require every double to have s=1 or 2 and r=6+s, and every triple to have r=12 (each unused coefficient strictly positive). This contradicts the edge bound. Thus there are no triple–double edges.

If some line omits a triple, let L=24−X≥1. That line needs at least five doubles (2×1+5=7); no two of its chosen negatives are adjacent. All edges between doubles are consequently incident to the sixth double. Their graph is a star of degree t≤3 with isolated vertices, allowing the empty graph. If the centre has frequency R, its t leaves have r≤min(7,12−R) and its 5−t isolated companions have r≤6. Consequently
~~~
  36+2L+W = Y ≤ R+t min(7,12−R)+6(5−t),   0≤R≤6+t.
~~~
The maxima for t=0,1,2,3 are 36,36,37,38. Equality is necessary: t=3,R=5,L=1,W=0. No centre-using line can omit a triple (it cannot take any leaf, so it uses at most three doubles). Each of the five centre-using lines must therefore take the two triples, the centre and both isolated doubles. Any two would share at least five negatives and the four common positives, hence be a ten, violating the matching. Both triples h and h' are therefore selected on every line.

**The obstructing fifth pin.** Fix h and write u for the unique pin missed by h. Its fourteen neighbours consist of three pins, five q=1 sites and six E sites (there are no high neighbours; also Aq(h)=8−q(h)=5). Its neighbourhood induces seven disjoint edges. The three pins are paired with three of the q=1 sites. The other two q=1 sites both see u: the three paired sites account for the unique common neighbour of h and each of its three adjacent pins. Those remaining two sites cannot be paired together, for then their edge would have both h and u as common neighbours. Take one such y and its mate v in E.

All twelve lines are negative at h, so each uses one of the six E neighbours as a fourth positive neighbour; every one, in particular v, is used twice. Take its two lines f,g, with common five positives P=U∪{v}. They coincide negatively on h,h' and vanish on y: a negative at y would be adjacent to h and a positive there would be adjacent to u. Write j=f·g. To determine it, put D=3I−A, Z=D1_P−f−g. Since D²=21I−7A+2J, Df=7f, the independence of P gives
~~~
 Σ_x Z_x(Z_x+1)=2j−4.
~~~
The five pins all give +1. At h and y the values are −2 (four P neighbours, both negative at h; two P neighbours and both zero at y). These seven sites alone charge 14. Thus j≥9; the [actual angle theorem](../2026-12-25-all-rank-018-slot-and-support/) excludes nine and caps j at ten, so j=10.

The five common positives P and five common negatives Q have at least 15 edges between them. Indeed, on either original 4-regular 9-by-9 support, the private four positives and private four negatives have at least 11 crossing edges by the [actual angle-ten crossing theorem](../2026-12-24-018-angle10-low-crossing-excluded/). The common five-by-five then has exactly four more edges. The common negatives h,h' see respectively four and three points of P; h' cannot see v because it already shares two U pins with h. Of the remaining three points of Q each sees at most three pins of P: there is no further original triple or quadruple. Their sum must be at least 15−4−3=8. At least two of them therefore see three of P; each is an original double seeing v. Either of these doubles must see u. Otherwise it would share two pins with h and also share v. But then u and v have the two distinct doubles and y as common neighbours, contradicting the common-neighbour bound of two.

    python3 -IB verify.py

The verifier checks the scalar bounds and equality cases; the last contradiction is a local incidence proof.

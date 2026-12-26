# The absent charge-two shell couples the 121 main edges: six or four fields per star word

Zhang, Yongxian.

Assume a rank-38 fourth-face graph with one of the two exact-eight supports, and use its true absences: no 018, no 026, no 228, and on the +125 option also no 230. Bounds below in fact only require these true absences. At any one physical isolated-positive star, with omitted axis and six-bit word both fixed, at most six real 121 fields occur in +230 and at most four in +125. No bound per whole vertex or elimination of either option is claimed.

**A reflection test, even across different words.** Use the orientation in which a genuine 121 f has five positives, sixteen negatives, and (A+4I)f=−2. Write d_p=(3I−A)e_p, e={p,q} the unique positive edge. The published edge-reflection theorem makes f*=d_p+d_q−f another true charge-one field of norm 21. For another true 121 h set s=(f−h)^2 and t=h(p)+h(q). Since h dot d_p=7h(p)+2,
    (f*+h)^2 = s+8+14t.
The left side is the norm of a charge-two integral field. Its sum of entries is −22, hence its norm is at least 22. At charge two, every field of norm 28 or 30 is in fact signed-unit: if z(V)≥2 then subtract d_V, giving charge one of norm at most 30+23−2(14+4)=17<21. If z(V)≤−2, add d_V, giving charge three of norm at most 30+23+2(−14+4)=33. At 28 it is strictly below the absolute minimum 33 from sum −33; at 30 equality demands all entries 0 or −1, but at V the previous −2 becomes +1. A value ≤−3 would give a strict smaller bound. So the absence of genuine 228 excludes the output of norm 28, not merely a subtype; similarly for norm 30 and absent genuine 230.

In particular at ordinary squared distance 20, or at distance 22 if 230 is absent as well, t has to be positive. Indeed t<0 would give norm at most 16, t=0 would give the missing true class. This applies to both main edges by symmetry and does not require any common star: each field must take a net positive value on the main edge of the other.

**Same-star-word consequence.** In the exact star [published star template](../2026-12-26-121-positive-star-code/README.md), every field has two YY positive labels for its main endpoints, two YM positives and ten exterior negatives. The latter use three uM, three vM and four MM labels. Here all choices of signs on the six active axes are fixed. Each actual main edge occurs for at most one of these fields, by the same-edge dark-cycle disjointness (reflected orientations on one ray have opposite dark triples). Thus the distinct main edges form a simple graph on the fifteen YY labels. Two YY labels of one physical main edge use disjoint pairs of Y. Define I_fh=1 if their two physical main edges meet and zero otherwise. The YY intersection count is exactly I_fh, and t=I_fh because a YY label cannot be a negative or an isolated positive of h. Let K_fh count common labels in the other four boxes: uM,vM,MM,YM. Their squared distance is s=28−2(K_fh+I_fh). By the published [rank-free exclusions at squared distances 14 and 16](../2026-12-25-all-rank-no-016-difference-of-121/README.md), the lower neutral minimum, and no 018 or 026, total intersection is one of 0,2,3,4. The reflection test rules out 4 when I=0; on +125 it also rules out 3 when I=0. Therefore K<=3 on either option and K<=2+I on +125.

For m different fields, write b(t,n)=n binom(floor(t/n),2)+(t mod n)floor(t/n), and
 L(m)=2b(3m,6)+b(4m,15)+b(2m,30).
Then sum K>=L(m) by distributing each of the four box loads across its physical labels. L(7)=67>3*21=63. Larger families would contain seven, proving six.

At a YY label p with parents a,b in Y, any adjacent candidate main endpoint q uses a pair of the other four Y tips. Each such tip is nonadjacent to p (a,b are its only parents), so it has exactly two common neighbors with p. Every q spends two of the resulting eight allowances. Thus the simple physical main-edge graph has maximum degree four. On +125, L(5)=29 forces sum I>=9 of the ten pairs among five edges. It is impossible for all ten to intersect: any pairwise intersecting family of at least four distinct simple edges is a star, exceeding degree four. If exactly one pair is disjoint, the remaining three would have to be three pairwise-intersecting edges between the two endpoints of each of those two disjoint edges, i.e. within K2,2, where even three pairwise-intersecting edges do not exist. This proves four.

**What equality in +230 actually buys.** L(6)=45=3*15. All pairs have K=3. In all four boxes the loads differ by at most one: every uM or vM label occurs three times; the fifteen MM labels have nine doubletons and six singletons; each of the twelve occupied YM labels is used only once. In any disjoint-main-edge pair s=22, and the two reflected sums (f*+h),(h*+f) are true 230s. No multiplicity assumption is needed for the ceiling. A complete fourth-face or Conway-99 exclusion is still not known.

Reproduce the integer loads:
```python
from math import comb
def b(t,n):
    q,r=divmod(t,n)
    return n*comb(q,2)+r*q
def L(m):return 2*b(3*m,6)+b(4*m,15)+b(2*m,30)
assert [L(n) for n in [5,6,7]]==[29,45,67]
```

# Four shared positives force a third occupied edge

Zhang, Yongxian

Let Y and Z be two genuine charge-one cost-21 fields of a hypothetical SRG(99,14,1,2), with **different positive edges**. If their positive shores share four stations, their two private positives u (of Y) and v (of Z) are adjacent, are negative in the opposite fields, and their edge itself carries a reflected pair of genuine 121s. Their common negative shore then has exactly six stations. This result has **no palette, Hoffman or rank hypothesis**.

Write P for the four shared positives. A genuine 121 has five positive sites, comprising a unique edge and three isolates, sixteen independent negatives with two positive neighbors each, and its zero sites see at most two positives, with any two necessarily isolates. For the latter claim, put k=A 1_+ and r=A 1_root. The SRG square identity and the known negative and positive k-values give
  Σ_{y∼x, Y(y)=0} k(y) = 6+12·1_{Y(x)=1}−8Y(x)−3k(x)−r(x).
In particular a zero with k=2 has r=0. A primary positive sees seven negatives, an isolated positive six. The primary pair shares its one possible negative neighbor, and each primary/isolate pair both of its possible negative neighbors, since the maximum 1+3·2=7 is needed at the primary. The three pairs of isolates each share exactly one negative (the residual three multiplicities have degrees 2,2,2).

P is independent, since otherwise its internal edge would be the positive edge of both fields. Each private positive therefore connects to precisely one site of P, call them c and d. For every pair from P, its shared negative witnesses for Y and Z are chosen from two common neighbors. If c=d, the three pairs through c share both in both fields. If c≠d, the pair cd supplies two joint negatives, and the four pairs meeting exactly one of c,d supply at least one each. No negative is counted twice, since it sees just two positives. Write n for the total common negative population; always n≥6.

## The nonedge alternative is impossible

If u and v are not adjacent, each sees just one of the other field's positives, and so takes value zero there. Thus F=Y−Z is a true neutral unit field with equal shores of size m=17−n≤11. On each shore a single private positive is accompanied by m−1 negatives of the opposite parent. The internal edges all touch that one private positive by independence of negatives, so form a star. The two shores have the same internal edge count e (because the opposite-shore degree is 4 plus the internal degree for every support site). There is no edge uv.

Every zero site of F has the same number h of neighbors on each shore. The positive set of Y supplies 2(m−1) neighbors counted with multiplicity to the m−1 Y-negatives on the minus shore. Its private positive u contributes 4+e (none of them is v), and its four common positives contribute Σ_{P} h−1 (the one lost incidence is dv). Hence Σ_{P} h=2m−5−e.

On all 99−2m zero sites, direct counting gives
~~~
Σ h = 10m−4e,
Σ binom(h,2) = m(m−7)−9e−2binom(e,2),
Σ (h−1)(h−2)/2 = m²−19m+99−5e−2binom(e,2).
~~~
For the second line count common neighbors of two plus sites, subtract their same-shore count binom(e,2) and the minus-shore count 6m+8e+binom(e,2), using that the internal graphs are stars. Both second and third summands are nonnegative, including h=0. For fixed sum on four stations their minima occur for equal-as-possible integers. The complete short integer check in verify.py shows that the whole opposite-shore and convexity budgets cannot accommodate the four required heights for any m≤11 and e≥0, except the arithmetic possibility m=9,e=0. In that case F is a true 018: the [complete height-three theorem](../2026-12-24-018-angle10-low-crossing-excluded/README.md) bounds every height by three and at most one site attains three. Thus the four heights sum at most 3+2+2+2=9, less than 13.

## The edge alternative

If u∼v, then u sees both c and v among the positives of Z, including its main endpoint v. It cannot be a neutral with two positive neighbors by the identity above, so Z(u)=−1. Symmetrically Y(v)=−1. Thus Y·Z=4+n−2 and ||F||²=38−2n≤26, with F(u)=2,F(v)=−2. For d_x=(3I−A)e_x we have ||d_x||²=23 and d_x·F=7F(x). The charge-one fields d_u−F and d_v+F both have cost ||F||²−5≤21 and are positive at u and v. By the charge-one minimum 21 they both have exactly that cost (all charge-one cost-21 fields are genuine). This gives n=6, cost 26 for F, and the two required distinct 121s with common positive edge uv, reflected by sum d_u+d_v. They are distinct, for their difference at any common zero of the two station shifts would otherwise force identification; more directly, equality would give d_u−d_v=2F, whose squared norms differ (56 and 104). No prohibition on nonunit norm 26 was used. Five shared positives cannot have different root edges.

In the [native high crossing family](../2026-12-30-hoffman-high-121-triple/README.md), the three marked C-positives already distinguish different owners. If any four positives were common, the triples would overlap in exactly two and the entire pair of exterior positives would coincide. The two private positives would lie in the independent C, impossible by the theorem. Thus **every set of four positive sites belongs to at most one selected high field**. This does not exclude the native case or assert a cap of one for a single exterior isolate.

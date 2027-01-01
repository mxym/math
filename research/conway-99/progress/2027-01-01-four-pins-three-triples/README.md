# Four positive pins with three triple neighbours have at most eleven 018 completions

Zhang, Yongxian

Let U be four independent vertices of an SRG(99,14,1,2). Suppose **exactly three vertices have three neighbours in U**. Then at most eleven distinct genuine 018 lines can be oriented positive on U. This holds in all ranks and palettes. The case where every triple neighbour is used by every line is already covered by the [four-pin bound](../2027-01-01-four-positive-pins/). Here we handle omissions. We do not infer any general eleven-line cap for smaller numbers of triple neighbours.

## A synchronization rule on five pins

Suppose two different 018 fields f,g both have a five-set P on their positive shores, and a vertex h sees four points of P. Then **every vertex seeing three points of P is negative in both fields or in neither**.

Indeed h must be negative in both fields, by independence and the [exterior height bound](../../unpublished-neighbor-sieve/shared-norm-18/height-three.md). For D=3I−A and z=D1_P−f−g, the [signed quintet identity](../2027-01-01-signed-independent-quintets/) gives
~~~
Σ z(v)(z(v)+1) = 2j−4,   j=f·g.
~~~
P spends ten units and h, with z(h)=−2, spends two. If a vertex seeing three of P were negative in exactly one field, it would spend another two. It cannot be positive in the other field because it sees P. Thus j≥9, so by the [actual overlap theorem](../2026-12-25-all-rank-018-slot-and-support/) it must be ten. The five common positives are P and there are exactly five common negatives. In either field the four private positives and four private negatives span at least eleven crossing edges by the [unrooted angle-ten theorem](../2026-12-24-018-angle10-low-crossing-excluded/). Thus at most five edges run from the four private negatives to P. Each of the four needs at least one by [unique completion in the presence of a missed opposite site](../2027-01-01-five-independent-witness/). None can use three. This proves the rule.

## High adjacencies

Suppose twelve lines use U. Put q(v)=|N(v)∩U|, Y={q=3}, X={q=2}, and let E be the points outside U with q=0. The [four-pin counting inequalities](../2027-01-01-four-positive-pins/) give no q=4 point and |X|=|Y|=3. Each line uses at least two members of Y as negatives. One omitting a member must use all three of X. Write L for the number of lines with an omission, now positive, and r(v) for the negative frequency at v.

The three X points are independent because some line uses all three. The Y points are independent and distinct points of Y have no common neighbours outside U: two different triples of a four-set already intersect in two pins. If an X–Y edge exists, **every** line with an omission must omit the Y end of that edge. Consequently all X–Y edges meet a single y in Y; their number v is one or two, since each X neighbour of y must see the one pin missed by y, and y and that pin have just two common neighbours.

A member of X adjacent to y can be used by at most L lines. A member of X with no Y contact has no high neighbour and can be used by at most six lines, by the four-pin bound on E-neighbours. The lines omitting no member of Y each use at least one member of X (twice three is less than seven). Thus
~~~
12+2L ≤ Σ_{x∈X} r(x) ≤ vL+6(3−v),
~~~
impossible for v=1,2 and L>0. Hence there are no edges among the six high sites.

## Distinct omissions and repeated extensions

If a line omits y in Y then y is an exterior height-three point. It sees exactly the three positive pins in its triple and three negative sites of this line. The six neighbours in the support form a matching by the height-three theorem. The negative three are therefore **fixed by y and U**: each is the unique common neighbour of y and one of the three incident pins. They lie outside X and Y. Two lines omitting the same y would share all four positive pins and at least eight negatives (three in X, the other two in Y, and the three fixed mates), violating the maximum overlap ten. Thus each omission occurs at most once.

For every y in Y, exactly six of its neighbours are in E (there is no high neighbour). Every line negative at y needs one positive neighbour v in this six-set, as its three remaining positive neighbours there are the pins. Each v can be used at most twice by the signed quintet theorem on P=U∪{v}. If two lines make the same choice, then y sees four of P and the two other Y points each see three: neither can touch v. By synchronization they must have identical selections of Y. In particular a line omitting one member of Y cannot repeat a choice at either of the other two.

There are 3·6 choices with capacity two, hence 36 places. The total used is 36−L, leaving L vacant. But every omitting line makes two choices used by no other line, forcing at least 2L vacancies. This is impossible for L>0.

Run `python3 -IB verify.py` for the integer endpoint checks and an independent three-pool capacity enumeration. No extension is asserted to exist.

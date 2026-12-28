# Individual 020 and 022 axes bound disjoint double roots of 230

Zhang, Yongxian

Assume no genuine 026. Write T for actual positive-charge 230s with two disjoint
positive-pair roots, and L20,L22 for physical **unoriented** unit neutral axes.
The bounds hold in both remaining rank-38 fourth supports, allowing 125, 228 and
230. In fact they do not use a rank restriction. We obtain

    T <= 25 L20,      T <= 33 L22.

Let Ue and J be the total number of positive edges on actual 228 and 230,
respectively. For H the number of double-root 228s and n1 the number of
unoriented 022 axes with exactly one internal edge in each shore, in fact

    T <= 25 L20 - 3 Ue/2 + 2 H,
    T <= 33 L22 - 7 J/4 - n1/2.

The last is also an upper bound without the last debit. These are alternative
prices for the *same* fields, not separate populations to add. In particular
they are not a whole-support exclusion.

## Tickets and uniqueness of the disjoint double

Fix one orientation on each underlying axis W. A ticket is an ordered pair
(p,q) of physically nonadjacent sites with W(p)=1, W(q)=-1 such that
Z=d_p-d_q-W is a sum of two distinct signed 016s u,v, positive at p and
negative at q. The cost is 18+2j, where j=u.v is 1 or 2. The signed pair is
unique at a specified ticket by the [016 Sidon theorem](../2026-12-24-all-016-sidon/).
Reversing the orientation of the axis reverses the endpoints and both parents;
it is not a second population. Draw its tickets in a simple bipartite graph
between its plus and minus sites.

By the [disjoint-root bridge](../2026-12-28-230-disjoint-tricolour-bridge/README.md),
each 230 counted by T has four independent positives and the unique {-2,-1}
cross table, and produces two opposite tickets on the *same* 020 axis and two
on the *same* 022 axis. Independently of which positive station gets the first
label, on either axis both 230 roots join a positive to a negative axis site,
different from the two ticket pairs. Here and below one may simply use the
explicit four-station signs from the bridge. For clarity, two qualifying tickets
on one oriented axis determine **at most one** such 230: write them as
(p,q),(r,s) with p,r positive. Its roots must be ps and rq (the unused
opposite-shore matching). Of the signed split of d_p-d_q-W, exactly one
parent f has value +1 at s and 0 at r; the other parent has the values
0,-1 at s,r. Of the split at (r,s), exactly one has value -1 at p and 0
at q. Its negative is the second parent g of the root ps. Then
w=d_p+d_s-f-g. For W020, for example, use (p,q,r,s)=(a,c,d,b) and the
splits (f,-h),(k,-g) of the bridge; W022 uses (b,c,d,a) and
(f,-k),(h,-g), where the 230 parents at the new ps root are f,g as well.
The second split at (r,s) has values at p,q of 0,+1 or -1,0 in these
orderings. Thus counting compatible unordered pairs of tickets is an upper
bound on T. Incompatibility need not be characterized.

## Shared ends and adjacent ends

If two tickets share p and use different q,s, none of their parents on
different tickets are the same line, even projectively. A common signed
parent would make d_q-d_s the difference of the remaining two, impossible
with its square 42 or 56 versus the 016 difference squares (at most 40 for
distinct and 0,64 for coincident physical axes); opposite parents cannot have
the same negative product u.W=-(2+j). The product of a first parent with
the second sum is 2+j+7(1-u(s)), at most 8. Thus each first parent has
u(s)=1. Their sum there is 1+[qs], proving q~s. Conversely, with those
actual tickets, H'=W+d_q+d_s has charge two and square
18+2j+36-28=26+2j. Its three named sites are positive, and it has roots
(p,s),(p,q), directly by the two ticket equations. Such charge-two costs
28 and 30 are signed-unit by the [positive-pair transfer](../2026-12-26-230-roots-global/).
Negate W to handle a repeated negative end. When j=2, this would be a
shared-root 230, impossible by the [shared-root exclusion](https://github.com/mxym/math/commit/a2a1bc12abf267e9205eeed47b2d6f940a3dd27f). All
022 tickets therefore form a matching, *even when genuine 230 is present*.
For j=1 each repeated endpoint produces a double-root 228. The repeated
center x and the other two roots y,z determine the oriented axis as
H'-d_y-d_z, hence at most one repeated endpoint, including orientation
reversal, can be charged to one such 228.

For two tickets (p,q),(r,s) with **distinct endpoints**, positive p,r are
nonadjacent. If p~r and q~r, the first sum is -1 at r, yet neither parent
can be negative next to its own negative at q. Thus if p~r then q misses r
and both first parents are negative at r. By symmetry p misses s.
At s their sum is 1+[qs], so one first parent u has u(s)=1. It then pairs
to 2+j-14<-8 with the second sum. An opposite cross parent is impossible
by its product with W, and an equal parent by its sign at r. This is a
contradiction, proving the assertion, and by reversal for q,s. This is the
independence part of the [crown argument](https://github.com/mxym/math/commit/2b5e685eb907c43ff4524a6658ddb3a440091d70); we do not use its
no-230-only prohibition of zero crossings.

## Paying per physical axis

The [shore height identity](../2026-12-24-unit-long-slot-020-022-024-actual-supply.md)
gives at most one internal edge in each shore of a true 020 and at most two
in each shore of a true 022, with the two shore counts equal. In a 022
those internal edges form a matching by [the positive-edge 230/022
reflection](../2026-12-24-337-r8-common-022-230-positive-edge-payment.md).

For W020 the preceding shared-end rule now bounds every ticket degree by
two. Two repeated stations of the *same* sign would both use the unique
opposite internal edge as neighbors. All four endpoints of this K2,2 would
be repeated. But no ticket can have both ends repeated: its two parents
already agree at p(+),q(-); repetition at p gives the third agreement
s(+), and repetition at q gives the fourth r(-). For an acute-one pair
there are at most three agreements, since its norm-30 near difference has
at most one double of each sign. The four sites are distinct: for a ticket (p,q) the repeated-at-p third site
belongs to W-negative, the repeated-at-q third site to W-positive. Thus
h, the number of degree-two endpoints, is 0,1,2 with at most one of each
sign. There are m <= floor((20+h)/2) tickets; the degree-two stars are
edge-disjoint. Their 2h incident tickets are K2 acute-one invoices (three
agreements, two oppositions). By [the matching invoice](https://github.com/mxym/math/commit/ff0a18d1dfc1c75509d21b05184c719aacb14e23),
each K2 ticket participates in at most four disjoint doubles, and each
other ticket in at most five. Each double uses two distinct tickets on
this axis, giving at most floor((5m-2h)/2) fields. At h=0,1,2 these
maxima are 25,24,25. When W has an internal edge and h=0, matching and
the independence of its used shore sites improve m to at most nine, hence
the price to 22. Compared with 25 per axis, an edged axis saves at least
3-2h. Finally Ue=2 times the number of such edged unoriented 020s:
the [reversible positive-edge 020/228 transfer](../2026-12-27-rank38-020-k2-four/)
takes a given edge xy to d_x+d_y-W. Each orientation of an edged axis
has exactly one edge in its positive shore, while each positive edge of
a 228 recovers this orientation. Sum h<=H as above. This proves both
020 prices.

For W022 its tickets are a matching; on each shore their used ends form
an independent set. Let e=0,1,2 be its number of positive edges. Then
m<=11-e. A positive endpoint p has 4+deg_+(p) neighbors in the negative
shore by the field equation. A complementary ticket for a disjoint 230
must have its negative endpoint nonadjacent to p, different from the
present q. There are at most 6-deg_+(p) choices, with no repetitions by
matching. Consequently twice the number of double roots charged to this
axis is at most 6m minus the sum of the positive internal degrees over its
used positive endpoints. If m=11-e, each internal edge supplies one used
vertex, so the subtracted sum is e; for smaller m simply use 6m. This
gives respectively 33,29,26. The 022/230 edge bijection gives J=2 sum_W e,
using each of the two orientations once, which proves the refined 022
upper price. The two axis prices bound the very same set of 230s.

Run `python3 -IB verify.py` for the finite sign and integral accounting
checks. This does not enumerate SRGs or independently reprove the cited
geometric inputs.

The later [all-rank 228 root uniqueness theorem](../2026-12-28-shared-centre-228-impossible/) proves H=0, so the refined 020 price may be used with that term removed even when true 230s occur.

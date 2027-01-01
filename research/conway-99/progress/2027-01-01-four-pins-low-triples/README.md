# Low triple counts at four positive pins: at most nine or ten 018 lines

Zhang, Yongxian

Fix four independent vertices U in an SRG(99,14,1,2). Let q(v) count the neighbours of v in U, and b count sites with q=3. Count genuine 018 lines that admit an orientation positive on U. **If b=0 the count is at most nine; if b=1 it is at most ten.** There is no rank or palette condition. These bounds do not address the case of two or three triple sites.

## Notation and necessary loads

We use the [four-pin incidences](../2027-01-01-four-positive-pins/), the [independent quintet bound](../2027-01-01-signed-independent-quintets/), and the [angle-ten crossing bound](../2026-12-24-018-angle10-low-crossing-excluded/). Select m of the lines, oriented positive on U. Write X for the double sites (q=2), E for the zero sites (q=0 outside U), and r(y) for the number of selected lines negative at y. The positive shore outside U consists of five points from E per line; each point of E occurs at most twice. Write W for the number of negative occurrences in E. As usual a counts q=4 sites, c=|X| and R is the total triple frequency. Then
~~~
6a+3b+c=12,      3am+2R+Σ_{x∈X} r(x)=7m+W.
~~~
The first equation counts pin pairs, the second counts sixteen incidences to nine negatives per line. There is at most one quadruple site, and if present it is negative in every line and b=0.

At a double x let d_x and t_x count its double and triple neighbours. It cannot neighbour a quadruple, and
~~~
d_x+2t_x≤3,      |N(x)∩E|=6+d_x+2t_x,      r(x)≤6+d_x+2t_x.
~~~
The last inequality follows because each of the r(x) occurrences consumes two positive neighbours outside U. Along any edge of high sites the two frequencies sum to at most m, by independence. Write e for the number of edges on X.

## Ten lines with no triple site are impossible

Take b=0 and m=10. We first treat the loads on X, with or without a quadruple. There are no triple neighbours, so each r(x)≤6+d_x. Each x with r(x)>6 sends r(x)−6 distinct marks, one to each of that many different neighbours in X. All recipients have frequency at most three, and each receives at most three marks. Thus every recipient's deficit below six pays for all incoming marks. It follows that Σ_X r≤6c. This already contradicts the required 40 when a=1,c=6. Hence a=0,c=12 and Σ_X r≥70, leaving total unpaid deficit at most two.

**First, e≤4.** Each x of frequency at most three has unpaid deficit at least one. Otherwise it has r(x)=3 and three incoming marks. Its three marked neighbours would all have frequency seven, since they exceed six but cannot be used with x. They are therefore all negative on the same seven lines omitting x. At x each of those lines has at least three negative neighbours. By the [height-three theorem](../../unpublished-neighbor-sieve/shared-norm-18/height-three.md), x is a height-three site and its three negative contacts are matched to its three positive contacts in the fixed matching on N(x). The three positives are therefore fixed, one of them outside U. This repeats a fifth positive seven times, which is impossible.

Consequently there are at most two sites with r≤3. With none, all frequencies are at most six, and each edge uses a sum of endpoint deficits at least two. Summing over the edges, and using maximum degree three and total deficit at most two, gives e≤3. With one such site, at most one unpaid unit remains elsewhere. After removing that site the remaining graph has no edge: sites above six can only be adjacent to sites of frequency at most three, and among the other sites each edge needs at least two units. Again e≤3.

With two such sites, each has exactly one unpaid unit and therefore at least two incoming marks. A site of frequency three with two marked neighbours of frequency seven cannot have any third neighbour of frequency at least three: at least three of those seven lines would use all three, forcing a repeated fifth positive as above. A site of frequency two with one unpaid unit requires three marks; all three neighbours have frequency at least seven among the eight lines omitting the site. At least 21−16=5 lines use all three, also impossible. Frequencies below two cannot have just one unpaid unit. So both low sites have frequency three and degree two. There are no edges away from them by the remaining deficit, hence e≤4.

**Second, the global pair budget requires e≥5.** The twelve doubles have in total 2·C(12,2)−e=132−e common-neighbour incidences. Each pin lies on six doubles (the three pairs involving that pin have two common neighbours apiece and no higher site). Thus the pins use 4·C(6,2)=60.

There are 56−24=32 sites with q=1. Since the sum of q over N(x) for a double is six, the doubles have 72−4e incidences with those sites. By C(n,2)≥n−1 this uses at least 40−4e further common-neighbour incidences.

Finally the doubles have 72+2e incidences with E. The 50 positive occurrences outside U occupy any one station at most twice; call the set of twice-used sites P, so |P|≤25. At least 2·70=140 positive occurrences are needed along the incidences from X to E when the double is negative. Each incidence pays at most one, plus at most one more if it ends in P. Thus at least 68−2e of the incidences end in P. By C(n,2)≥2n−3 this costs at least 2(68−2e)−3·25=61−4e common-neighbour incidences within P. The three payments are disjoint, so
~~~
132−e ≥ 60 + 40−4e + 61−4e,   i.e.  7e≥29.
~~~
This contradicts e≤4.

## Eleven lines with one triple site are impossible

Let b=1, c=9, m=11, let h be the triple and put L=11−r(h). Then Σ_X r≥55+2L.

For any graph of maximum degree three on n sites with loads bounded by six plus the degree and edge sums at most eleven, the total is at most 6n+floor(n/4). Send marks for excess over six as before. Every recipient has load at most four. A gain beyond its deficit can occur only at load four with three marks, giving just one additional unit. The three senders then all have load seven, and each sends just one mark. These exceptional four-sets are disjoint, proving the estimate.

Let t be the number of doubles adjacent to h, at most two by the missing-pin codegree. These have frequency at most L. Remove them. Each removed site had at most one neighbour in X because d_x+2t_x≤3. For the remaining graph, trimming any loads that exceed six plus the new degree costs at most t in all. Therefore
~~~
55+2L ≤ Σ_X r ≤ tL+6(9−t)+floor((9−t)/4)+t.
~~~
This requires t=L=0.

The triple h now needs eleven positive choices among six E neighbours. As in the [obstructing fifth pin proof](../2027-01-01-four-positive-eleven/), the pin u missed by h has two common neighbours with h, each of q=1. They cannot be matched to one another in N(h) and the three pin mates already account for the other q=1 neighbours. Thus they are matched to two distinct points of E. At least one such v is used by two lines, since eleven choices on six sites of capacity two leave just one vacancy. Call its mate y. For these two lines f,g put P=U∪{v} and z=(3I−A)1_P−f−g. The five points of P give +1 and h,y both give −2: y is adjacent to h and u so is zero in both lines. The [charge identity](../2027-01-01-signed-independent-quintets/) gives 2f·g−4≥14, forcing product ten.

The five common negatives must receive at least fifteen edges from P. After h supplies four, the remaining four have to supply at least eleven. Each sees at most three, and at least three must see three. These are doubles adjacent to v. They all see u: otherwise each offending double would share two pins and v with h. This gives at least three common neighbours of u and v, a contradiction.

The code `python3 -IB verify.py` audits the degree and integer-budget implications, not existence of any graph.

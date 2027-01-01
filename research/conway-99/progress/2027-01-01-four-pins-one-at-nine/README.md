# Four positive pins with a single triple neighbour: at most nine extensions

Zhang, Yongxian

Let U be four independent vertices in a hypothetical SRG(99,14,1,2). Suppose **exactly one vertex sees three members of U**. At most nine genuine 018 lines can be positive on U. This holds at every rank, without restrictions on the other fields. The [no-triple bound](../2027-01-01-four-pins-low-triples/) and [three-triple bound](../2027-01-01-four-positive-three-at-nine/) already give nine in their respective cases. We make no claim here about the two-triple case.

## 1. Frequencies and the single triple h

Suppose there are ten such lines. Each has two independent shores of nine, with degree four across. Write q for degree into U. There is one triple h (q=3), no quadruple, and a set X of nine doubles (q=2), since the four pins have twelve common-neighbour incidences. Let E be the sites of q=0 outside U. A positive choice outside U is in E and can be made by at most two lines, by the [quintet theorem](../2027-01-01-signed-independent-quintets/).

Use the [four-pin local inequalities](../2027-01-01-four-positive-pins/). Let L count lines not negative at h, W the total number of negative occurrences in E, and r_x the negative frequency of x in X. Put Y=Σ_X r_x. Counting the sixteen incidences from U to the nine negative sites on each line gives
~~~
Y=50+2L+W.
~~~
High sites (X and h) joined by an edge have disjoint sets of negative users. Write d_x for degree within X and t_x for adjacency to h. Then
~~~
d_x+2t_x ≤ 3,     |N(x)∩E|=6+d_x+2t_x,     r_x ≤ 6+d_x+2t_x.
~~~

First h has no double neighbour. Indeed, if there are t≥1 such neighbours, they have frequency at most L and degree at most one within X. Delete them. On the remaining graph trim the loads down to at most six plus the remaining degree, losing at most t units in total. Their sum after trimming is at most six times the number of remaining vertices: as in the [low-triple proof](../2027-01-01-four-pins-low-triples/), send one mark per unit of excess over six to distinct neighbours. A recipient has load at most three by the edge bound, so its deficit covers all its at most three marks. Hence Y≤6(9−t)+t+tL, less than 50+2L since t≤2. Here each such neighbour of h must see the pin u missed by h, so t≤2 by the common-neighbour bound.

Nor can a line omit h. It would need at least seven doubles as negatives, plus the three distinct mates of h's pins in its neighbourhood, all negative by the [height-three theorem](../../unpublished-neighbor-sieve/shared-norm-18/height-three.md). Those mates are not doubles. This is too many, so L=0. Every line now uses 5+w doubles, where w is its number of negatives in E. There is at most one such negative, since two would need four neighbours each among the five positives outside U.

## 2. Repeats and products ten

Let p be the number of sites in E used positively by two lines (repeats), and a the number of pairs of product ten. Distinct repeats give distinct pairs. Indeed if two owners f,g agree on six positives, choose five P of them. For z=(3I−A)1_P−f−g the [charge identity](../2027-01-01-signed-independent-quintets/) gives Σz(z+1)=2f·g−4, while the five sites charge ten and the sixth gives z=−2, hence f·g≥8. The [support theorem](../2026-12-25-all-rank-018-slot-and-support/) forbids six positive agreements in that range. Every ten pair has a repeat v and exactly five common negatives. By the [angle-ten crossing bound](../2026-12-24-018-angle10-low-crossing-excluded/) these negatives receive at least fifteen edges from P=U∪{v}.

No ten pair can have v adjacent to h. If it did, h supplies four of those edges; among the other four negatives at least three must supply three apiece. Each of those is a double seeing v. Each must see u as well (otherwise it shares v and two pins with h). This exceeds the common-neighbour budget of u,v. So h supplies just three, and all other four common negatives must be doubles adjacent to v. The four pin pairs indicated by those doubles are distinct (a repeated pair would already share v as a third neighbour), and each pin occurs at most twice by its codegree with v. They form a four-cycle on U. In particular exactly two of them avoid u. There are just three doubles avoiding u, one on each pair of the other pins. Any two of these doubles already share one pin, leaving room for only one repeated v as common neighbour. Thus **a≤3**.

At h there are six E neighbours, of which two cannot be repeats. For clarity, in the matching on N(h) the other five neighbours besides the three pins and six E sites are q=1 sites. Three are mates of pins; the remaining two see u and therefore cannot be paired to one another. Each is paired with some v in E. If this v repeats on f,g, put z=(3I−A)1_P−f−g. The [charge identity](../2027-01-01-signed-independent-quintets/) gives Σz(z+1)=2f·g−4. The five positive pins cost ten units, and h and the q=1 mate of v cost two each: they both have z=−2. This forces product ten, just excluded here. Thus ten positive choices at h require exactly four repeats and two single uses.

For any of the four repeats at h, the same identity using just P and h forces product at least eight, hence exactly eight. It spends the entire budget. No double can be missed by both owners, for then it would have z≤−2. Therefore the four disjoint repeat pairs at h give r_x≥4 at each x. The edge bound and the isolated-site capacity give r_x≤6. For one pair f,g the number of common doubles is (5+w_f)+(5+w_g)−9=1+w_f+w_g. The three common negatives consist of h, these doubles and 1−w_f−w_g other sites.

## 3. Two counts force at least four double edges

Let e be the number of edges on X and k the number of frequencies four. The total deficit from six is 4−W. Each edge has endpoint deficits summing to at least two. Thus 2e≤3(4−W), and
~~~
Σ_X C(r_x,2) = 115+5W+k.
~~~
Sum the products over all 45 unordered pairs of lines. There are no opposite contacts: the charge identity on U forces each product at least six, so the support theorem applies. The four pins contribute 180, h contributes 45, the extra positives contribute p, and the doubles contribute the displayed sum. At least 4−W further negative agreements are paid by the four repeat pairs at h. Since only a pairs can exceed eight, each by two,
~~~
180 + 45 + p + 115+5W+k + 4−W ≤ 360+2a,
p ≤ 16+2a−4W−k.
~~~

Set H=X∪{h}. There are 60+2e edges from H to E. Counting an edge once for each line with negative H end and positive E end requires 2Y+10=110+2W uses. Each edge pays at most one plus an extra unit only if its E end repeats and both owners select its H end. At the four h-repeats these extra units number at most 8+W in all (one h and at most 1+w_f+w_g doubles per pair). Elsewhere a repeat not of product ten can pay at most two: h is common negative but not adjacent and the pair has at most three common negatives. Each ten pays at most four. Hence
~~~
110+2W ≤ 60+2e + 8+W + 2(p−4) + 2a,
e ≥ 9−3a+k+4W+ceil(W/2).
~~~
Since a≤3 and 2e≤3(4−W), we have W=0.

Now count common neighbours of pairs in H. There are 90−e incidences. The pins contribute 3·C(5,2)+C(6,2)=45: each pin other than u sees four doubles and h, while u sees six doubles. The 35 single sites (q=1) have 59−4e edges to H, by summing neighbour q-loads at the nine doubles and at h. Thus they contribute at least 24−4e by C(n,2)≥n−1. The repeat sites together have at least 50−2e neighbours in H counted with multiplicity, by the extra-unit requirement above. Every repeat of product ten has four such neighbours and pays six pairs instead of the linear bound three. The repeats therefore contribute at least 50−2e−p+3a. Finally H itself pays D=Σ_X C(d_x,2). These four sets of payers are disjoint. Thus
~~~
90−e ≥ 45 + 24−4e + 50−2e−p+3a + D,
5e−D ≥ 13+a+k.
~~~
This excludes e≤2. At e=3 we would need a≥2 by the preceding bound on e, and hence D=0. Three disjoint edges need at least six units of endpoint deficit, not the available four. Therefore **e≥4**.

## 4. No frequency diagram has that many edges

Each line uses five doubles. The following restrictions depend only on actual sites, not any graph symmetry.

* No three doubles can be used by the same four lines. Otherwise each of those lines uses two more doubles from the remaining six. The eight uses demand at least two pairwise shared double sites among those lines. Two lines cannot share all five doubles, since they already share h. Thus at least two distinct pairs share four doubles; they must be tens (at least nine agreements). Their two different repeat sites are both adjacent to the original three doubles, impossible.
* Two doubles of frequency six cannot have identical users if both are adjacent to the same double x. Each of their six users selects three further doubles among the six remaining after removing those two and x. These eighteen uses force at least 6·C(3,2)=18 pairwise overlaps there. Any two users already share two doubles, h and U. They can share at most one further double unless a ten, when at most two are available. Hence at least three of the fifteen pairs must be tens. Their three different repeat sites are all adjacent to the same two doubles, impossible.

If k=0, there are just four frequency-five doubles and all other frequencies are six. Only the four can carry edges. Each edge joins complementary user sets of size five, so e≥4 requires a four-cycle with two equal user sets on each side. The five users of one side must select three further doubles from the five sites off the cycle, forcing at least 5·C(3,2)=15 pairwise overlaps. At most ten plus two are possible, since the tens are a matching by the [four-pin theorem](../2027-01-01-four-positive-pins/).

If k=1, only two sites have frequency five. The unique frequency-four site must have degree three and the two fives must be adjacent, to reach four edges. At most one of this adjacent pair can neighbour the four (their user sets partition all ten). Thus the four has at least two neighbours of frequency six; their users are both its complement, contrary to the second restriction.

If k=2, all other sites have frequency six and as above each four can neighbour at most one six. This allows at most three edges. Larger k is impossible by the total deficit. This proves the bound.

Run `python3 -IB verify.py` for independent exact checks of the frequency, count and graph implications.

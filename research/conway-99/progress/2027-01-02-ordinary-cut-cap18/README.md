# At most eighteen mutually +2 ordinary fields

Zhang, Yongxian. Let a family of distinct ordinary 016 axes of a hypothetical SRG(99,14,1,2) admit orientations for which *every* mutual real product is +2. Then it has at most **18** elements. There is no Seidel-rank or palette assumption. At Seidel rank 42 this gives D≤36 by the [two-bucket dichotomy](../2027-01-02-rank42-ordinary-heavy-bank/README.md). The result is not about an arbitrary unsigned product-two family lacking coherent orientations.

Take exactly 19 fields, and sum them to s. The [all-rank no-light theorem](../2027-01-02-all-rank-ordinary-no-light-pair/README.md) implies that two such fields overlap in exactly two sites with signs agreeing at both: a repeated sign cell makes up the entire intersection (a heavy square is impossible), and if all four sign cells are singletons or empty, product +2 forces both positive-product cells and neither negative one. In particular every occupied site has a well-defined common sign e(x). Choose signs arbitrarily at any unoccupied sites. Write m=|s| for occupancy, so s(x)=m(x)e(x). The moments are
~~~
Σm=16·19=304,      Σm²=14·19+2·19²=988.
~~~
There are no heavy squares in the family. The thirteen-block argument of the same physical theorem gives m≤12. Alternatively its use for the computation below can be dispensed with: at any x the four-tip sets through x have disjoint pairs by the next paragraph, and each of the seven mate pairs is forbidden, so 6m≤84 and m≤14.

Let d(x) count neighbours with opposite sign to x, including the chosen signs at unoccupied sites. Each of the m fields through x has exactly four opposite-sign neighbours there. The resulting four-subsets of the d opposite tips meet pairwise in at most one, since two sources have only two common sites in total, one already being x. Thus 6m≤binom(d,2). Writing 4m=dq+r (0≤r<d), the minimum tip-load count of intersecting pairs is
~~~
(d−r) binom(q,2)+r binom(q+1,2) ≤ binom(m,2).
~~~
For m>0 also d≥4. For m=0 there is no restriction. At x, ((A+4I)e)(x)=2e(x)(9−d(x)). Taking its product with s, a minus-four field, gives Σm(d−9)=0. Consequently the integer costs
~~~
l(m,d)=2m(d−9)+30−13m+m²
~~~
have total precisely 6. They are all nonnegative by the elementary packing bounds just given (check 0≤m≤14 and 0≤d≤14). The *entire* list with cost at most six is
~~~
(m,d)           cost
(2,7)             0
(2,8)             4
(3,9)             0
(3,10)            6
(4,10)            2
(5,10)            0
~~~
In particular there are at most three sites of load four. The two moments and the total 99 sites force the numbers of loads (2,3,4,5) to be (14,74,1,10). For example, writing n₄=c gives 3n₅+c=31, hence c=1 and the displayed counts follow. The remaining cost after the unique four-site is 4: exactly one of the fourteen two-sites has d=8; the other thirteen have d=7 and all 74 three-sites have d=9. Therefore Σd=13·7+8+74·9+11·10=875. This is impossible: Σd is twice the size of the cut defined by e.

Run `python3 -IB verify.py` (standard library). No field, orientation, or sign cut has been assumed to exist.

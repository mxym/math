# The odd nonpositive square sum has at least 22 odd sites

Zhang, Yongxian

Work at any rank in an SRG(99,14,1,2). Choose four actual one-negative-cap 226s on one induced square, one for each of its four directions, and use the notation of the [even square theorem](https://github.com/mxym/math/commit/8322fbb4779c5b22ebbc52b69cf7566ddf26c941). The sum of the four fields minus the sum of the four station columns of the square is W. Assume that W has **no positive site**, and that its parity word is nonzero. Then the word has weight at least 22. At weight exactly 22, W canonically determines both a genuine 133 and a genuine 444 and an equitable four-class partition. We do not assume that the latter case exists. The theorem says nothing about the minimum odd weight when a wing admits a positive site.

## The two moment restrictions

For a charge-q field b, (A+4I)b=−2q·1 and its sum is −11q. Here W has charge four. A site with W≤−3 would have positive neighbor sum, impossible. Write I,E,B for the classes of values −2,−1,0 respectively, with populations j,m,55+j, where m=44−2j>0. Every I-site sees only B; E induces a 4-regular graph. On B the equation is d_E+2d_I=8.

An E-pair has one common neighbor on an edge and two otherwise. Summing over all E-pairs gives m(m−1)−2m common-neighbor tickets, of which E supplies 6m. The 10m incidences from E into B contribute at least 5m more tickets because each d_E on B is even and binom(d_E,2)≥d_E/2. Hence m≥14 and j≤15. The independent class I has all 14j neighbors counted with multiplicity in B; its pairs have j(j−1) common-neighbor tickets, all there. Thus, with binom(x,2)=x(x−1)/2 also at negative integers,
~~~
sum over B of binom(d_I−2,2) = j(j−1)−28j+3(55+j)=(j−11)(j−15).
~~~
Each summand is nonnegative. Thus j≤11 or j=15.

## Removing the exceptional population 15

At j=15 the shifted binomial sum vanishes, so all B see two or three I. The average 210/70 is three: each sees three I and two E. The four corners are B and the four edge-triangle leaves are I. In the ten ordinary tips of each corner wing there must therefore be precisely one I and two E (the corner also sees its two neighboring corners and its two incident leaves). The other seven I are far. Every far I is negative in exactly two of our four 226s. The wing I-tip is negative in all three fields in which the wing can be used, since in it W=1−j'−x=−2, where j' counts the two positive-corner fields' negative signs and x the zero-cap field's negative sign.

Fix one mother b. Its two positive sites are corners and hence outside I and E. Let n,v be its numbers of negative sites in I,E. Sum its neighbor equation over I. As each B site sees exactly three I, this yields
~~~
−4·15+4n = 3(−22+n+v),      n=3v−6.
~~~
Exactly seven near I are negative in b: four leaves, the I-tip in each of the two positive wings and the I-tip in its zero-cap wing. Its y remaining negative I-sites belong to the five far negatives in b. Thus y∈{2,5}, since 7+y=n. Across all four fields the sum of y is 14 from the seven doubly occupied far I-sites. Exactly two mothers have y=5. Take one. Then n=12,v=6, and six of its 24 negatives are in B. All six negative E-sites must be the six available in its three nonempty wings: all five of its far negatives already lie in I, its negative cap is B and the leaves are I. Its zero-cap wing has four isolated negatives, including two E, one I and **one B**. Here isolated means no neighbor is negative in the same mother.

The three I-sites not negative in b are zero. They see no positive of b: each positive corner has all three of its I-neighbors negative (the two leaves and its wing I-tip). Each of these three zero sites must therefore see four negative B-sites, all its neighbors being B. The three neighbor four-sets among the six B-negatives have pairwise overlap at most two by codegree, hence exactly two. Their two-element complements partition the six B-negatives. Every one of those negatives thus sees exactly two of the three zero I-sites and, since it sees three I, at least one negative I. This contradicts the isolated B negative in the zero-cap wing. This excludes j=15, proving the weight bound m≥22.

## What is actually paid at equality

At j=11, m=22 and B has 66 sites. The same shifted binomial forces d_I=2 or 3 there, with class sizes 44 and 22, denoted B2,B3. Put D_I=(3I_99−A)1_I. Then
~~~
V=D_I+2W+2·1 = 1_I−1_B3,
V+W+1 = 1_B2.
~~~
The charge of the all-ones field is −9, and each station has charge one. Hence V and −1_B2 are actual signed-unit fields of charges one and four and norms 33 and 44. The positive shore of V determines I, hence B2 (degree two to I), B3 (degree three to I), and E (degree zero but outside I). No bound on multiplicity of quartets for the same V is asserted.

In the class order I,E,B2,B3 the exact neighborhood quotient is
~~~
0 0 8 6
0 4 8 2
2 4 4 4
3 2 8 1
~~~
Indeed use first the W equation, then d_I−d_B3=−2−4V, then degree 14. In particular B3 induces a matching on 22 sites. Each corner has two designated I leaves, so its ten-tip wing has i_c=d_I(c)−2∈{0,1} sites of I and 4−2i_c sites of E. The number of far I sites is 7−sum i_c. Since i_c=1 marks exactly a B3 corner, there cannot be three such marks on a square. This is an actual equality-case restriction, not an exclusion of equality or a count of distinct 133 fields on distinct squares.

Run `python3 -IB verify.py` for the integer tables. Neither a rank hypothesis nor an absence of short fields is used.

# X=28 matching e=4: two one-endpoint singletons cannot lie in the same shore

Author: Zhang, Yongxian.

Let an actual signed-unit 026 have four disjoint edges and five singletons in each shore of a (99,14,1,2) graph. As usual E is the set of 16 endpoints, X counts opposite-endpoint edges, and a light singleton has exactly one opposite endpoint neighbor (t=1). **If X=28, each shore contains at most one light singleton.** This eliminates the entire same-shore pair, including both possible high-point endpoint counts. The proof is rank-free, with no cap or root-count assumption, and does not eliminate two lights on *opposite* shores or all X=28 axes.

Assume f1,f2 are two lights in the same shore P. Use the [all-X light-singleton theorem](https://github.com/mxym/math/commit/432dbecfee1b3736ea187041b3fe1710ffaf73de). Its X=28 endpoint has:
* P singleton t-values (1,1,3,3,4); write m,v,w for the non-light ones with t=4,3,3.
* On the opposite shore N the values are (2,2,2,3,3). The three-subsets of N singletons seen by f1,f2 overlap at exactly one x with t=2; their union consists of all five. Their opposite endpoint neighbors e1,e2 are distinct (the two free sites already share H and x).
* With g=(3I-A)1_E+2, Ag=4-4g. The whole double budget is spent by g_m=-2, and all negative mass is on signed singletons. All matching endpoints and all zero sites have g in {0,1}. The unique exceptional high point H sees f1 and f2; w_H, its total endpoint-neighbor count, is 1 or 2.

There are four g=1 endpoints on each shore: their total on each eight-set equals 32-X=4. The sum of g on the 26 signed sites is four (the two eight-sets contribute eight, the ten singletons contribute minus four). Thus there are exactly **18 zero sites with g=1**, since sum g=22. These are actual sites, not candidate decompositions.

The two opposite t=3 singletons have just one singleton neighbor each and are already covered by f1 or f2. The shared x has its two singleton incidences exhausted by f1 and f2. Each of the remaining two opposite t=2 singletons therefore sees precisely one light and precisely one of v,w. Indeed m sees no opposite singleton, and v,w have exactly one such neighbor apiece. Consequently the latter two neighbors are distinct and both have g=0.

Let e be the number of g=1 sites among e1,e2. Each g=1 endpoint in N has two opposite singleton neighbors (opposite-shore degree five and t=3); each g=0 endpoint has only one. Hence the sum of signed-neighbor fields at m,v,w is 8-e: the four g=1 endpoints contribute eight incidences minus the e used by f1,f2, and their two signed singleton neighbors carry zero. By Ag=4-4g at m,v,w, the incidences from these three sites to g=1 zero sites must total
```
             (12 + 8 + 8) - (8-e) = 20+e .
```

How many of these incidences can repeat? Each of the three unordered pairs from m,v,w is nonadjacent and has two common neighbors in the full graph. Already 4-e of the resulting six pair slots are used by opposite endpoints: exactly the g=1 endpoints whose two opposite singleton neighbors both belong to {m,v,w}. No g=0 endpoint sees two, and e1,e2 are distinct. Thus at most 2+e slots remain for common zero neighbors (counting one per pair). The union of the three g=1 zero-neighbor sets therefore has at least (20+e)-(2+e)=18 sites by inclusion-exclusion. This exhausts **all 18** of them.

But in the height-one class Z1 alone there are 10-w_H >= 8 positive-g sites: |Z1|=33 and sum_{Z1} endpoint-neighbor counts is 2X+w_H, by the [actual height inventory](https://github.com/mxym/math/commit/8237b3a738ab4ffaad865b50aaa2fd0c44b5f790). Thus sum_{Z1} g=66-(56+w_H). On the other hand, their total possible incidences to m,v,w are at most five, even without requiring g=1. At each of these three singletons i the height-one degree is t_i-2+1_{i adjacent H}. Summing gives 4 plus the number of them adjacent to H. At most one is adjacent to H, since H sees exactly three members of P and already sees both f1 and f2. This contradicts the required coverage of all positive-g zeros.

Run `python3 -B verify.py` for the finite unlabelled endpoint arithmetic. The full physical proof is the common-neighbor and height count above.

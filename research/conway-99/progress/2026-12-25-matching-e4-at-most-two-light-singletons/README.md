# A matching e=4 true 026 has at most two one-endpoint singletons, across all X and all root counts

Author: Zhang, Yongxian.

In a (99,14,1,2) Conway graph let u be a true signed-unit 026 with each shore four disjoint edges and five singletons. A **light singleton** means an individual singleton with t=1 opposite matched endpoint among its four opposite neighbors. Let f be their combined number. There is no hypothesis on rank, cap positions, number of eligible roots, or X (the number of edges between opposite endpoints).

**Theorem.** f<=2. Two light singletons in the same shore force X>=26. At X=28, if two are in the same shore, the field and heights have the forced profile below. At the minimum two-root X=27 layer the stronger [no two opposite light free roots](https://github.com/mxym/math/commit/7a794363b5d6ccbca27d5276e98bab228818eb2a) applies; it concerns a different, smaller domain.

## One shared high point and the five opposite singletons

The [rank-free height equations](https://github.com/mxym/math/commit/8237b3a738ab4ffaad865b50aaa2fd0c44b5f790) imply every singleton has t>=1, and every light singleton is adjacent to the same unique high zero H of height three. Its remaining nine zero neighbors are all height two. Each light singleton sees exactly three of the five opposite singletons. Two light singletons in the same shore are nonadjacent and already share H, so their three-element opposite-singleton neighborhoods share at most one point. They must share exactly one and cover all five. Three such three-subsets cannot coexist: inclusion-exclusion gives union size at least 9-3=6. Thus at most two light singletons exist per shore.

If a shore has two, let x be their unique common opposite singleton. It is not adjacent to H: otherwise its two neighbors in N(H) would contradict that N(H) induces seven disjoint edges. The singleton identity d_1(x)=t_x-2+1_{x adjacent H} forces t_x>=2; seeing the two light singletons also forces t_x<=2. Thus t_x=2. All four other opposite singletons have t<=3, since each sees at least one of the two roots. The sum of t over the opposite five is 40-X, giving X>=26. If in addition the opposite shore has a light singleton, it is not x and the sum is at most 2+1+3+3+3=12. Then X>=28.

## Global mass rules out three light singletons

Let g=(3I-A)1_E+2 for the 16 endpoints E, and C=sum |g|(|g|-1)/2. As in the [endpoint identities](https://github.com/mxym/math/commit/ee376854790f9ab16aa8a5f5bc5027df8d0d01f6), sum g=22 and sum g²=428-14X, so total negative mass is 203-7X-C. On a singleton g=2-t. Its positive part is exactly one for a light singleton and zero otherwise, because t>=1. On each shore sum of t over its five singletons is 40-X, so their combined negative mass is exactly 60-2X+f. In particular
```
               5X + f + C <= 143 .
```
By the shore count, f>=3 would give two on one shore and at least one opposite, hence X>=28. The inequality now forces X=28, f=3 and C=0. With C=0 all singleton t are at most three; the shore with two light singletons would have sum t<=1+1+3+3+3=11, contradicting its actual sum 40-28=12. This also covers a putative 2+2 split. No support enumeration or assumption about distinct caps is used.

## A remaining endpoint, not an exclusion

Suppose X=28 and two lights are in the same shore. Then f=2 and C<=1. Their shore must have t-list (1,1,3,3,4): total twelve forces t=4 somewhere, consuming all of C at that singleton; the other two non-light values can only be three. The opposite shore has no light or double, hence t-list (2,2,2,3,3). All six units of the graph's negative mass are already on the ten singletons, so all external zeros and all endpoints have g in {0,1}. The common high H has w_H=1 or 2. The two light sites have distinct opposite endpoint neighbors e1,e2 (their two common neighbors are already H and x). Their nine-point height-two neighbor sets V1,V2 are disjoint for the same reason. Summing Ag=4-4g at the two lights gives the actual 18-site identity
```
         g(e1)+g(e2)+2g(H)+sum_{V1 union V2}g = 2 .
```
Indeed their five opposite singleton neighbors are counted once each, except x twice, and have sum -2 with g(x)=0. In particular if w_H=1, H has g=1 and all twenty other terms vanish individually. No contradiction for this remaining endpoint is claimed.

Run `python3 -B verify.py` for an exact check of the finite subset and marginal arithmetic. The physical necessity follows from the preceding graph proof.

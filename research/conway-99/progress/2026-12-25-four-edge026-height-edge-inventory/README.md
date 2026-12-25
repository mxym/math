# Rank-free height and actual edge inventories for a matching e=4 true 026

Author: Zhang, Yongxian.

Let the graph have parameters (99,14,1,2), adjacency A, and let u be a neutral signed unit eigenvector of eigenvalue -4 with 13 vertices per shore P,N. Assume each shore is four disjoint edges and five singletons. The 16 matched endpoints form E. Write X for the number of edges from a positive endpoint to a negative endpoint. No rank, condition on other marker classes, opposite-cap assumption, or minimum-root hypothesis is required.

Each endpoint has one neighbor in its own shore and five in the other; each singleton has zero and four. At a signed site i let t_i count its opposite endpoint neighbors. At a vertex z of the 73-site zero set Z let h_z count neighbors in each shore (the two counts agree) and w_z its total endpoint neighbors. Write Z_j for the zeros with h=j, and d_j(v) for the number of neighbors of v in Z_j.

## Exceptional zero and exact neighborhood equations

Counting edges gives sum_Z h = 13*14-8-8*5-5*4=114. Since A²=12I-A+2J, the squared norm of A1_P is 12*13-8+2*13²=486. Subtract 8*1²+8*5²+5*4²=288 on the signed support to obtain sum_Z h²=198. Hence sum_Z (h-1)(h-2)=2: exactly one H is exceptional, either a blind point h=0 (then |Z_1|=30, |Z_2|=42), or a high point h=3 (then |Z_1|=33, |Z_2|=39). Write kappa=-2 for the blind case, +1 for the high case, and a_H(v)=1 if v sees H, 0 otherwise.

For a signed endpoint i, sum of h at its eight zero neighbors is 16-t_i. Indeed evaluate A²1_P at i, orienting its shore as P: the result is 37, with its signed neighbors contributing 1+5t_i+4(5-t_i)=21+t_i. A singleton i has ten zero neighbors with sum of h equal to 22-t_i: the A² value is 38, of which 5t_i+4(4-t_i)=16+t_i comes from signed neighbors. Thus
  * d_1(i)=t_i+kappa*a_H(i) at endpoints;
  * d_1(i)=t_i-2+kappa*a_H(i) at singletons.

In particular every singleton has t_i>=1. A singleton with t_i=1 is adjacent to H with h_H=3 and has nine other zero neighbors, all of height 2. In the blind case every singleton has t_i>=2.

For any zero z apply the same equation at z. The signed neighbors contribute 4h_z+w_z (each positive endpoint contributes one, each negative endpoint five and negative singleton four), leaving sum h over its 14-2h_z zero neighbors equal to 26-5h_z-w_z. Hence
  * d_1(z)=2+h_z+w_z+kappa*a_H(z).

For blind H, w_H=0 and H has two height-one and twelve height-two neighbors. High H has eight zero neighbors, of which 5+w_H have height one; thus w_H<=3 and at least three of its six signed neighbors are singletons. At every other zero w_z<=2h_z<=4. In particular all zeros satisfy w_z<=4. If w_z=4 then h_z=2 and its signed neighborhood contains exactly two endpoints of each sign, no singletons. On a signed singleton the number of endpoint neighbors is t_i<=4; the physical field g=(3I-A)1_E+2 has g_i=4-t_i on endpoints (t_i<=5), g_i=2-t_i on singletons, g_z=2-w_z elsewhere, so **g>=-2 globally for every matching e=4 026**, not just rank-38 X=27.

## A genuine edge inventory, not a formal parameter

Summing the endpoint identity gives sum_{z in Z_1} w_z = 2X+kappa*w_H, since sum_E t_i=2X. Every edge of the ordinary induced graph on Z_1 is counted twice by sum_{Z_1}d_1(z). As sum_{Z_1}a_H(z)=d_1(H), the zero-site equation yields:

| Exceptional zero | size of Z_1 | exact number of ordinary edges induced by Z_1 |
|---|---:|---:|
| blind | 30 | 43+X |
| high | 33 | 52+X+w_H |

For example at X=27 the actual graph on the 30 or 33 height-one vertices must have 70 or 79+w_H edges respectively. This trades X for a measurable graph-edge count, not an upper bound on how many axes can share a single edge. It neither excludes X=27 nor closes a large rank branch. The independently established [X=28 two-root exclusion](https://github.com/mxym/math/commit/397ef0e0e5fce9941dbfda0d4a220ed6e2514c43) may be combined with the identities when opposite caps and its root convention apply. The identities themselves are rank-free.

Run `python3 -B verify.py` for an exact standard-library check of all finite counting cases and both edge formulas; the proof of necessity is the double counting above.

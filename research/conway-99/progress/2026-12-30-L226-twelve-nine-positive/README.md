# A full four-direction square with twelve odd sites has at most nine positives

Zhang, Yongxian

Assume the rank-38 L+226 palette. Let four genuine one-negative-cap 226 mothers occupy the four directions of a physical square C, and put W equal to their sum minus (3I−A)1_C. If O is the set of twelve odd coordinates of W, then **t=|{W=1}|≤9**. This is not an exclusion of the twelve-word layer. We allow triple negatives and all contact patterns at the outset.

Write P={W=1}, τ(v)=|N(v)∩O|/2. The [rank-free twelve-word result](https://github.com/mxym/math/commit/23b1321ff741657de6ca50b0509f18a1a16883a6) gives τ≤3 and prohibits W≤−4. Thus W takes values 1,0,−1,−2,−3, and AW=−4W−8. For the [physical square and overlap restrictions](https://github.com/mxym/math/commit/3270ec264a2f896fa33d2efd56ef602a4d043086), the four corners have value zero, and the four distinct edge-triangle leaves are blind double negatives. The ten other tips at a corner constitute its ordinary wing. Wings are disjoint, any ordinary tip sees exactly its own corner, and a far vertex sees no corner. At a tip of wing i the field is 1 minus the number of negative mothers there; the mother opposite i is absent. At a far station W is minus its number of negative mothers. Consequently all positives are in the wings, and a triple negative can only be far.

Let wing i contain p_i positives and m_i odd stations. Its number q_i of triple-mother negative tips (ordinary tips with W=−2) is
```
q_i = 2+p_i−m_i/2 .
```
Indeed the only two other negative neighbors of its zero corner are the two edge leaves when counting the even negatives; the signed contribution of the odd neighbors is 2p_i−m_i, and the neighbor sum is −8. The triple-mother tips in wings i and i+2 are shared negatives of the same two opposite mothers, on their two shared wings. Their summed count is at most six: the opposite mothers' total shared-wing and far overlap is at most six, excluding the four leaves (same reference). Therefore Σ q_i≤12 and
```
t ≤ 4 + Σ m_i/2 ≤ 10.
```
The first inequality holds at any weight when these square and overlap premises apply. If t=10, all twelve odd vertices lie in the wings, so there are no triple negatives.

Now write I={W=−2}, M=O minus P, e=e(O), u=Σ_{p∈P}τ(p). The charge-four mass is −44, so |I|=16+t. At every vertex d_I=4+2W+d_P−τ. Let h_j count I-sites with j contacts into O and b=h_0. Summing d_I over O gives 24+4t+2u−e; half of this quantity is |I|−b+h_4+2h_6. Thus
```
b=4−t−u+e/2+h_4+2h_6 ≥ 4 .
```
Let β be the total number of six-hits. The total number of four-hits is 12−e/4−3β. In particular e is a multiple of four. For a set X put α_X=Σ_{x∈X}max(0,τ(x)−1). Since I is disjoint from O and C, the entire high-contact budget gives
```
h_4+2h_6 ≤ 12−e/4−β−α_P−α_M−α_C.
```
Meanwhile u=e−Σ_M τ ≥ e−(12−t)−α_M, and α_C ≥ Σ_C(τ−1)=6−4=2 because Σ m_i=12. Combining with the four blind leaves yields
```
2t ≤ 24−3e/4−β−α_P−α_C.
```
For t=10 a positive multiple-of-four e is impossible. At e=0, u=0, so the blind-leaf inequality requires h_4+2h_6≥10. Its upper bound is 12−β−α_C≤10. Equality forces β=0, α_C=2, and all four-hits outside the corners belong to I. There are twelve four-hits total. Precisely two are corners: τ≤2, and α_C=2 counts the corners of height two.

Take either of the two negative odd vertices z. It lies in a single wing and O is independent, hence d_I(z)=2. Thus z has at most three four-hit neighbors: at most two in I and at most its own corner. But A²=12I−A+2J gives Σ_{v∼z}(τ(v)−1)=4−τ(z)=4. Every neighbor of z sees z, so τ(v) is one or two and the left side counts precisely its four-hit neighbors. Contradiction.

Run `python3 -IB verify.py` for the integer audit of the four-corner budget, all e, six-hit and two-negative internal height choices, and the equality obstruction. No graph or completion is assumed to exist.

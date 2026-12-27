# At most one reflected 127 pair in an unoriented three-center frame

Zhang, Yongxian

Work in either rank-38 fourth support without true 230, with the physical fields from the [125–131–127 triangle](https://github.com/mxym/math/commit/73a1c74d4889bc83d2439f8a8bfddd39971fad79). The conditional geometric proof uses no finite-field rank. Fix the old root p, one mate edge H among its fourteen neighbors, and **three unoriented** dormant mate pairs among the other six. The remaining three pairs are active. Then all true fields of the displayed 127 template (including reflections) are contained in a **single** pair {V,D_H−V}. Consequently at most four different triple-center 125 sources use the same unoriented frame, by the proved inverse bound of two per oriented V. This is not an exclusion of all such sources.

For a mate pair K in the link of p, let S_K denote the 24 remote labels containing either tip in K. Its induced graph has degree exactly two. Indeed, for u labeled k i the adjacent k has exactly one common neighbor with u; this neighbor is another remote label containing k (neither p nor the mate of k sees u). The other tip k′ of K is nonadjacent to u and has two common neighbors with it, namely k and exactly one remote label containing k′. No remote meets both k and k′. For a remote u whose two label tips are outside a mate pair J and not mates of tips of J (automatic for a mate pair), u has precisely four neighbors in S_J: the two common neighbors with each tip of J. There are no common tip neighbors and the two pairs of common neighbors are disjoint.

Write A for one chosen tip in each dormant pair, and B for their mates. In the input 127 field V the values on A,B are −1,+1 respectively. On the remote labels AA and BB they are +1,−1 respectively; on B × H they are −1; each of the six active tips selects one −1 at its two H labels, with three selecting each hole. The H tips are +1, p is −1 and every other entry vanishes. Reflection V↦D_H−V swaps all three dormant signs and the word of six hole choices. For a fixed orientation the word is unique in a physical graph, since two choices would differ by a neutral vector of squared norm at most twelve, below the known neutral minimum fourteen. Alternatively the difference would be supported entirely on the degree-two shell S_H, which cannot carry a nonzero real −4 eigenvector; this argument does not require a lattice minimum.

Suppose there are two different reflection pairs. By reflecting one of them if necessary, the two triples of dormant signs differ on exactly one mate pair J={a,b}. Put W=V₁−V₂ and orient so W(a)=2, W(b)=−2. The integral neutral vector
```
                         R = 2W − d_a + d_b
```
is a real −4 eigenvector, since each neutral difference and d_a−d_b are. Its complete support is:
* all 24 sites in S_J, at which |R|=1;
* a set T in S_H on which |R|=2, consisting of both hole labels of each active tip whose choice differs. In particular T and S_J are disjoint;
* zero elsewhere.

To check this directly, at a the difference d_a−d_b is +4, at b it is −4, and other tips cancel. On a remote label through a, W is −1 if the other tip is in H or another dormant pair, zero if active; d_a−d_b there is −1. On a label through b all signs reverse. The only remaining changes are at the active × H labels. The small optional verifier exhausts the signs without any unspecified graph edges.

At x in T the eigenrow requires |sum of neighboring R|=8. Exactly four neighbors are in S_J, each of magnitude one, and at most two are in T because S_H has internal degree two. Equality forces **both** its neighbors in S_H to lie in T. Thus T is a union of full components of S_H (including possibly the empty union). A site y with label in J × H belongs to S_J ∩ S_H but not T, so has no neighbor in T. Its only possible nonzero neighbors are its two neighbors in S_J. They can contribute at most two in absolute value, whereas the eigenrow at y requires four. Contradiction.

There are 99·7·C(6,3)=13,860 unoriented frames as counted by their actual roots and holes. The multiplicity statement bounds the number of physical fields **per frame**; it does not show a useful small all-graph total by itself.

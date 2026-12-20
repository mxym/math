# A triangle line cannot meet just one or two uncovered squares

Research progress, 2026-12-20. Zhang, Yongxian. For SRG(99,14,1,2), no symmetry, rank or prism-count assumption.

For a triangle L, its three physical wings contain twelve sites each. Let P send each to its unique cross-wing neighbor of the next color cyclically mod 3. Its directed cycles have lengths divisible by three. Call a P-cycle of length three fixed (these cycles are the prism partners of L), all other P-cycles moving. Let M be the within-wing mate, a color-preserving, fixed-point-free involution. A moving cross step x→Px is aligned precisely when M(Px)=P(Mx). Indeed any cross edge between the colors of x and Px is oriented this way, not backwards. Every square using a side of L has the form (parent of x, x, Px, parent of Px) for a unique directed cross step, and it is uncovered precisely if that step is moving and not aligned: in the direction using the other two mate vertices the cap test is exactly alignment; in the other direction the third line vertex meets the cap of x,Px precisely when x belongs to a fixed transversal triangle. Write d_L for these unaligned moving steps.

**Theorem 1.** Every d_L is zero or at least three. Consequently at most floor(4U/3) lines meet an uncovered square, since every uncovered square has its four sides on four different lines.

A completely aligned moving cycle maps via M onto a moving cycle of the same length; the image is completely aligned by M²=1. Remove all these cycles and mates. Cut each remaining moving cycle at all its bad steps into directed paths of vertices called runs (allow a singleton). The number of runs is d_L. A run landing under M on moving vertices maps bijectively onto another full run: every aligned step with both images moving is aligned in reverse under M², and an extension at either end of the image run would, by the same argument, extend the original. More explicitly the predecessor in the image under an aligned step must map to the unique physical-color predecessor in the source cycle; the successor case is identical. Such paired runs are distinct because the only orientation-preserving automorphism of a finite directed path is the identity, whereas M has no fixed points. A run landing at fixed vertices has at most three vertices, all in one fixed triangle. These two alternatives exhaust the runs: P connects only vertices of the same cycle.

At d_L=1, the sole run is too long (≥6) to land on a fixed triangle and has no second moving run. At d_L=2, if both runs land on fixed triangles they cannot be two entire moving cycles, as each has size ≥6. Hence they cover one length-six cycle in triples, landing on different fixed triangles by injectivity. Write its vertices v_0,...,v_5 in order, and call those triangles A and B for the first and second triple. The twelve sites consisting of the six-cycle and both triangles form a closed wing component. With each color c ordered as (A_c,v_c,v_{c+3},B_c), all three mates are (01)(23), the first two cross transfers identity, the final one (12). This is the explicit unconditionally forbidden first type in [Two exclusions for twelve sites](https://github.com/mxym/math/blob/1a9b4bee63e909b91279afdec61204e0c131405b/research/conway-99/unpublished-neighbor-sieve/twelve-sites.md), whose integer certificate does not require any condition on the other components. Otherwise both runs pair with one another. If they make two cycles, their closing edges map to one another and so are aligned; if they make one cycle, the two joins (end of run 1 to start of run 2, end of run 2 to start of run 1) also map to one another. Both conclusions contradict the assumed cuts. Exactly one internal run is impossible because internal runs occur in pairs. This proves Theorem 1.

**Exact pricing identity.** Let t be the number of fixed triangles; there are 3m moving cross steps, m=12−t. Let b_L count unordered pairs of aligned moving cross steps exchanged by M. They have different positions since M has no fixed points and preserves colors. Let a_L count unordered fixed-triangle pairs with exactly two mate edges between them. Write v_L for the number of squares using a side on L that lie in two prisms but in no rook grid. Then
           q_L=3m−2b_L,          d_L+v_L=q_L+2a_L.
In fact each aligned moving step mapped to a fixed step gives exactly one V-square on that fixed step. It has a prism both from the fixed triangle and from the two aligned mates, but no grid because a transverse triangle cannot contain its moving mate edge. Conversely any V on a fixed step is either of this kind or has its mates on another fixed triangle. Between fixed triangles only same-color mate edges are possible. With three mate edges the two fixed triangles and L are a grid; with exactly two the two occupied colors give two nongrid V-squares, one on each fixed line. With fewer than two none results. A moving step itself never gives a V-square, as the only possible coverage is alignment. Counting the moving steps gives the identity.

**Odd t.** With m odd each color has at least one moving vertex mated to fixed, by parity. Three such points, one per color, are incident with at least four moving steps: a union of disjoint cycles of length ≥6 cannot induce a triangle. All these steps are absent from the 2b_L internally paired steps. Hence q_L≥4 and it is odd, so q_L≥5. When t=9, the transverse moving part is just one nine-cycle; when t=10 it is just one six-cycle. On each of these cycles there is no internally aligned pair of steps: index one at (0,1); by color its image can only be the step shifted by ±3. If the mate edges run 0~3 and 1~4, vertices 1 and 3 have three different common neighbors 0,2,4, impossible. For the negative shift exchange the two steps and relabel. This proves q_L=9,6 respectively. The accompanying finite check directly generates 64 and 8 possible partial mate tables, retains 37 and 4 respectively on internal pair quotas, all of the claimed q value. If N_j is the number of triangle lines with j prism partners and N_odd counts lines with odd t, summing gives
           4(U+V) ≥ 5 N_odd + 4 N_9 + 6 N_10.
No lower bound on these populations is asserted.

**Sharp-cut structures to test.** If d_L=3, there are either three external runs or two internally paired runs and one external run. In the first case the total number of defective moving sites is ≤9, so there is just one defective cycle; its runs have lengths 3+2+1, 2+2+2, or 3+3+3. The three fixed destination triangles are distinct (two consecutive runs landing in the same fixed triangle would have an aligned join, and any two of these three runs are cyclically consecutive). In the other case, if all three runs make one cycle, the paired runs are consecutive with identical initial color and length r, so 3 divides r. If they occupy two cycles, the lone run in a cycle is internal and again r is a multiple of three. Three cycles cannot occur since the external run is at most three. The external run thus has length three in either case. For a single defective cycle r=3 makes the internal mate edges separated by three positions, forbidden by the same three-common-neighbor argument; require r≥6. For the two-cycle case r≥6 since the shorter cycle is moving. These are necessary layouts, not existence assertions.

## `odd-line-mates.py`

```python
from collections import Counter
from itertools import combinations, product

def check(n):
    opts = []
    for c in range(3):
        g = list(range(c,n,3))
        # At most three sites of a color for this check.
        opts.append([()] + list(combinations(g,2)))
    allq, legal = Counter(), Counter()
    for choice in product(*opts):
        M = {}
        for e in choice:
            if e:
                a, b = e; M[a]=b; M[b]=a
        W = [{(i-1)%n,(i+1)%n} | ({M[i]} if i in M else set()) for i in range(n)]
        good = sum(i in M and (i+1)%n in M and M[(i+1)%n]==(M[i]+1)%n for i in range(n))
        q=n-good
        allq[q]+=1
        if all(int(i in W[j])+int(i%3==j%3)+len(W[i]&W[j])<=2 for i in range(n) for j in range(i)):
            legal[q]+=1
    return dict(sorted(allq.items())), dict(sorted(legal.items()))

if __name__ == '__main__':
    print(check(6),check(9))
    assert check(9)==({5:9,7:18,9:37},{9:37})
    assert check(6)[1]=={6:4}
```

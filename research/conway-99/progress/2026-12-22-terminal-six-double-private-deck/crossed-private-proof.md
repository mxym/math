# A crossed private pairing pays two nonsaturated reverses

Zhang, Yongxian

Use the terminal six-family face and its native \(J_0\) \(D_0\) companion pairing. The notation and the exact private cross-block/“seven-set” descriptions are those of
- [2026-12-21-last-six-H0-101692/full-private-D0.md](../2026-12-21-last-six-H0-101692/full-private-D0.md)
- [2026-12-21-last-six-Q-at-most-six/e4-exterior-audit.md](../2026-12-21-last-six-Q-at-most-six/e4-exterior-audit.md)
- [2026-12-22-terminal-six-low-tail-envelope/m4-third-line.md](../2026-12-22-terminal-six-low-tail-envelope/m4-third-line.md).

This strengthens the joint \(\rho+u+m_4\) price. A pure endpoint is not assumed, nor is a condition on negative triangles of 337. Use the previously proved fact that either shore of a true native028 has at most five edges, and each connected component is an isolate, an isolated \(K_2\), or a whole \(P_3\). A paired private edge of a D0 line is necessarily isolated and good, even with no other paired private group on either shore (the pointwise product in the third-line proof).

## Two crossed marks, regardless of saturation of the other

Label the original six-cycle \(p_i,z_i\) with \(p_i\sim z_j\) iff \(i\ne j\). For a line omitting \(i\), its positive root \(P_3\) is \(p_j-z_i-p_k\), its negative one \(z_j-p_i-z_k\). Here \(\{i,j,k\}=\{0,1,2\}\). The two positive private groups are \(V_j,V_k\) and the two negative groups are \(U_j,U_k\). Suppose \(V_j\) and \(U_k\) are paired, \(j\ne k\). Other private groups may or may not be paired.

A private edge whose good reverse is already nonsaturated pays itself. If the reverse at \(V_j\) is saturated, it leaves an intact exterior negative edge \(E\) avoiding \(V_j\), in addition to its retained negative root edge \(p_i z_k\): among the five old negatives avoiding the marked pair there must be two disjoint matched edges. The diagonal \(V_j-U_j\) is a perfect matching, even if \(U_j\) is unpaired. Thus \(E\) contains no \(U_j\). And \(U_k\) is an isolated \(K_2\) by the paired-private lemma, with \(V_j-U_k\) nonempty. An edge avoiding \(V_j\) cannot use that \(K_2\). So \(E\) is contained in the negative seven-set outside the opposite root and the four private sites.

An edge of that seven-set consists of two single-touch sites at the positive root center \(z_i\), is capped there, and misses both positive root leaves. The seven-set itself induces a matching. It cannot attach to a whole negative root or the isolated \(U_k\). If it attached to \(U_j\), a whole negative \(P_3\) would have one \(U_j\) endpoint \(a\) and two seven-set points. Adding that path's station sum to the old true028 gives native charge 3, norm 39. Both path leaves become positive singles, the old positive root \(p_k\) survives (the \(U_j\) site sees only \(p_j\) on the old ring), as does one old \(V_j\) endpoint (the diagonal is a perfect matching and the two seven-set sites miss \(V_j\)). Four positive singles contradict the signed defect six. Hence \(E\) really is an isolated good edge in the opposite sign. Its reverse is nonsaturated, since the two positive root leaves both miss \(E\) and survive as isolated positives, after removal of their center. This construction does **not** need to assume whether the \(U_k\) reverse is saturated.

Apply the same statement in the opposite orientation to \(U_k\). If neither private reversal is saturated, the two outputs are the two marked private edges. If just one is saturated, its replacement seven-set edge is geometrically distinct from the other private edge on that shore. If both are saturated the replacements occur in opposite signs. Thus there are **two distinct marked good nonsaturated reverses** on this line. The output is a pair \((g,E)\), with the sign/orientation of the old 028 read from \(f=D_E-g\). No unmarked-vector injectivity is needed.

## Four flags in a usable line

If both shores have their two groups paired, all four private edges are isolated. If there are only four edges per shore, an opposite seven-set edge as required for any saturation has no slot, so all four private reverses are nonsaturated. If there are five, each side's only extra outside edge lies wholly in its seven-set and is isolated and good with cap at the opposite root center. Its reverse is nonsaturated by the two surviving root leaves. The two private reversals on one side cannot both be saturated: the sole possible opposite seven-set edge would have to miss both of the paired private edges and already misses both root leaves, giving six misses, while a good isolated edge has only five opposite misses. Select one nonsaturated private edge and the nonsaturated fifth edge on each side. This gives four distinct marked outputs.

## At most one qualifying D0 line on a sign-pair

Any crossed line has one paired private K2 on each sign. If the same sign-pair admitted two such D0 line markings with different positive whole paths, the paths would be disjoint components using four edges. Hence their required positive isolated private edge would have to be the same unique remaining edge. Its physical cap would then belong to the two different opposite whole paths, which are disjoint. The opposite paths really are distinct: recovering the opposite native339 from its marked path determines the other member of its D0 pair by the D0 involution, then determines the forward path by its station sum. If the original marked path was the same, it directly recovers the same D0 source. Consequently each qualifying sign-pair is used at most once. Two physical marked edges recover their orientations, so the selected flags over all qualifying lines are disjoint.

## Exact deck and its use in the current chart

For each unordered D0 companion pair, use bitmasks \(A,B\subseteq\{0,1,2\}\) of paired private indices on its two sides. On the line omitting \(i\), use a payment 4 if both remaining masks have size two; otherwise use a payment 2 if they contain a pair of **different** chosen indices, one from each mask. Pay 0 otherwise. These are actual sign-pair prices, not separate copies of older \(\rho\) or usable charges. If \(b=6-|A|-|B|\), \(p_1\) counts one-sided orientations, and \(u\) counts usable orientations, the standard eleven-deck rows and minimum proofs are:
\[
\begin{array}{c|rrr|r}
k&b&p_1&u&\text{price}\\\hline
0&0&6&6&12\\
1&1&4&2&8\\
2&2&3&0&4\\
3&2&2&2&4\\
4&2&2&0&6\\
5&3&3&0&0\\
6&3&1&0&2\\
7&4&1&0&0\\
8&4&0&0&0\\
9&5&0&0&0\\
10&6&0&0&0
\end{array}
\]
The finite check can be reconstructed by the following exact loop. In particular for row 6 the singleton is in the other side's 2-set, giving a single crossed line; or lies outside it, giving two crossed lines and hence an even stronger price. For row 8 the two singletons can coincide, which is why we use zero in that coarse row.

```python
deck = {}
for a in range(8):
    for b in range(8):
        miss, one, both = 6 - a.bit_count() - b.bit_count(), 0, 0
        price = 0
        for i in range(3):
            A, B = a & ~(1 << i), b & ~(1 << i)
            x, y = A.bit_count(), B.bit_count()
            one += (x == 2) + (y == 2)
            both += 2 * (x == y == 2)
            crossed = any((A >> j & 1) and (B >> k & 1)
                          for j in range(3) for k in range(3) if j != k)
            if crossed:
                price += 4 if x == y == 2 else 2
        deck.setdefault((miss, one, both), []).append(price)
assert {k: min(v) for k,v in deck.items()} == {
    (0,6,6):12, (1,4,2):8, (2,3,0):4, (2,2,2):4, (2,2,0):6,
    (3,3,0):0, (3,1,0):2, (4,1,0):0, (4,0,0):0, (5,0,0):0, (6,0,0):0
}
```

Write \(\Pi=12m_0+8m_1+4m_2+4m_3+6m_4+2m_6\). A true236 with \(k\le2\) isolated edges and otherwise a matching can receive at most \(k\) marks, while its isolate surplus is \(6-2k\ge k\). Whole-positive-\(P_3\) fields pay none. Thus
\[
  n-S-3Z\ge\Pi.
\]
The companion good-edge row separately holds in the existing zero-\(T\) chart:
\[
  2R_{\rm good}-9S+3n\ge2\Pi .
\]
Indeed the marked good edges avoid all saturated fields, and the saturated true236 flags already require at least \(3(3S-n)/2\) good edges in this scope. These rows replace, not add to, the old \(\rho+u+m_4\) prices. The geometry itself is independent of the numerical cone or whether these cuts shrink a particular endpoint.
# Exact 10-deletion trade bound at the fixed binary norm-circle 66-set

Author: Zhang, Yongxian.

In the additive group of \(\mathbb F_{64^2}\), let \(S_0=\{z:N(z)=1\}\cup\{0\}\), the familiar binary Sidon set of cardinality 66 (cf. the [public upper-76 proof, lower-bound paragraph](https://github.com/mxym/math/blob/428c93aeaf4d984774200976bb45bb069ece34b2/research/theory-2026-12-12/sidon12-upper-76/README.md#statement-and-fixed-inputs)). If a binary Sidon set \(S\) shares at least 56 points with this exact \(S_0\), then \(|S|\le66\). Equivalently, no deletion of at most 10 of its actual 66 points, with arbitrary binary outside replacements, can increase it to 67. This does **not** upper-bound distant Sidon sets, all 66-sets, or the global maximum. It does not assume involution symmetry of any resulting set.

## Physical blocker condition

For an actual outsider \(x\notin S_0\), enumerate all unordered triples of distinct actual points of \(S_0\) summing to x. These are exactly the blockers to adjoining \(x\) to \(S_0\setminus D\): a newly forbidden zero-sum four-tuple must contain x and three distinct retained old points. Thus D must meet every blocker, and this condition is sufficient for x alone. Any two different blockers for the same x are disjoint. Sharing two points would force the third equal; sharing exactly one would give four distinct old points of sum zero. The fixed arithmetic explicitly generates all \(\binom{66}{3}\) physical triples and checks each outsider has disjoint blockers and at least nine. Hence no outsider is freed if \(|D|\le8\).

With \(d=|D|\), any increase to 67 requires at least \(d+1\) individually freed outsiders. The reported bounds two and three for \(d=9,10\) already preclude this, without any assumption that separately admissible outsiders could be inserted simultaneously. The exact checker nevertheless has a complete physical pair-sum tail if a shortlist did reach that threshold.

## One anchor and cyclic deletion gauge

Use coordinates \(y+\omega x\) over \(\mathbb F_{64}\), with \(\omega^2+\omega+\alpha=0\) where \(\alpha\) is the first field element of absolute trace one; \(\mathbb F_{64}\) uses \(t^6+t+1\). The fixed source chooses the first actual norm-one element w of order65, and the old norm circle is indexed \(1,w,\ldots,w^{64}\), with the point zero in a separate 66th bit. Multiplication by w is an invertible additive map preserving \(S_0\), Sidon, and every literal blocker/survival relation. It cycles the first 65 deletion bits and fixes the zero bit. In particular masks deleting 0 are neither omitted nor inadvertently identified with masks retaining it. The code checks old pair-sum uniqueness and the 65-step permutation identity on all 4096 actual points.

For every outsider orbit anchored at its smallest member \(x_0\), enumerate every exact d-deletion mask meeting the blockers of \(x_0\). The triples are disjoint. In each triple choose the least deleted element, exclude the earlier elements of that triple, and allow any later elements among the fixed-cardinality fillers. Elements outside all blockers are optional fillers. This yields each exact mask once for this anchor, including cases where more than one element of a triple is removed. It is not a greedy “hit each with one only” search.

For each emitted pair \((D,x_0)\), choose a rotation \(T^j\) sending D to its least mask m and store \((m,T^jx_0)\). At m take the union of the images of those outside points under the **actual stabilizer** of m (the rotations that fix the mask). This recovers exactly all individually admissible outsiders at m, as follows. Any admissible pair \((m,x)\) can be rotated by \(T^r\) so that x becomes its unique anchor \(x_0\); its rotated deletion set D is generated because its blockers are all hit. The normalization chosen when emitting D may differ from \(T^{-r}\), but their composition stabilizes m, so the recorded point's orbit under that stabilizer contains the actual x. Conversely every emitted point satisfies the blockers after rotation, and all stabilizer images remain admissible. Any unrepresented deletion mask has no admissible outsider, and therefore cannot increase the set. Distinct old or outside values are not equated outside this exact joint cyclic action.

## True fixed computation

| d | Outside anchor orbits | Generated anchor–mask pairs | Canonical masks freeing ≥1 outsider | Largest freed pool |
|---:|---:|---:|---:|---:|
| 9 | 6 | 118098 | 118071 | 2 |
| 10 | 20 | 6495390 | 6486897 | 3 |

At d9 the pool histogram is \(1:118044,\ 2:27\). At d10 it is \(1:6478416,\ 2:8469,\ 3:12\). All actual terminals have zero eligible \(d+1\)-outsider pools and exit 0. The native C++ SHA-256 is `a178ad0818065db77948dd0e468cc79eb722c1abd54d340ae6bbc227b0e38d1d`. The fixed [C++ source](2026-12-12-sidon12-norm66-binary-trades-v1.cpp), [replay script](verify.py) and [original output](runlog.txt) are included. Run `python3 -B -S verify.py`; this uses only Python stdlib and GNU C++17/binutils with Linux memfd. The wrapper checks the complete actual transcript, not merely a zero process exit.

The separate involutive experiment preserving fixed points 0,1, adding exactly one fixed z and replacing ≤10 complete trace-Frobenius pair orbits has a **different** hypothesis and radius (up to 20 individual moving points). Its logs do not enter this theorem, nor does this theorem substitute for its outer radii.

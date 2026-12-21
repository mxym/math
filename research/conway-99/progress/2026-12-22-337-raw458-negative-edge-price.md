# Negative-edge decoding of raw458 and paired-root inventory

Zhang, Yongxian

Write \(A\) for the adjacency matrix of a hypothetical SRG(99,14,1,2), \(d_x=3e_x-Ae_x\), and \(D_E=\sum_{x\in E}d_x\). A charge-\(a\) field obeys \(Au=-4u-2a\mathbf1\) and has sum \(-11a\). A raw458 here is an **integral** charge-four norm58 field. No unit-coordinate assumption is made for it. Genuine337 always means a signed-unit charge-three norm37 field. The [unit 026–337 transfers](2026-12-20-unit-26-37-transport.md) in particular show that its two positive sites are nonadjacent, without any absent-family hypothesis.

## Exact inverse with a unique negative double edge

For a genuine337 \(b\) and an unordered negative edge \(E=\{x,y\}\), put
\[
 H=-b-D_E-\mathbf1 .
\]
It is raw458: \(\|D_E\|^2=36\), \(b\cdot D_E=-2\), and the squared norm is \(37+36-4+99-110=58\). At both endpoints \(H=-2\). The complete exterior rule is
\[
 H(z)=d_E(z)-1-b(z).
\]
The unique common neighbor of the endpoints is the physical cap, so \(d_E(z)=2\) occurs at exactly one exterior point. Explicitly,
\[
\begin{array}{c|rrr}
 & b(z)=-1 & b(z)=0 & b(z)=+1\\\hline
d_E(z)=0 & 0&-1&-2\\
d_E(z)=1 & 1&0&-1\\
d_E(z)=2 & 2&1&0
\end{array}
\]
Thus the only other negative doubles are old positive roots missing both edge ends. Such roots miss the whole edge and are nonadjacent to one another. The two endpoint doubles are consequently the unique adjacent pair of negative doubles in \(H\). The cap is a positive double, positive single, or zero according as it was negative, zero, or positive in \(b\); it is the only possible positive double. This also describes all possible coordinate values in this family.

Conversely take any raw458 with an adjacent \(-2,-2\) pair \(E\). Its reverse \(-H-D_E-\mathbf1\) has charge three and norm \(58+36-24+99-132=37\). This norm is automatically unit: a positive double exceeds the signed defect four, and a negative double would require neighbor sum at least two while the defect leaves at most one positive single. Both endpoints become negative. The same exterior table applies on reversing, so the raw458 must have the stated shape and **cannot have a second adjacent negative-double pair**. The field itself reads the mark \(E\), then the source \(b\). In particular this is a graph-wide injection into unmarked fields, not an injection requiring that the edge be kept in the key.

A second exact transport is \(H=b+d_x\) at any negative site \(x\) of a genuine337. It is raw458, with a unique positive double at \(x\). Conversely a positive double in raw458 can be removed by its station, giving charge three norm \(58+23-44=37\); larger positives would fall below the signed floor. In this type the negative doubles are exactly the old negative neighbors of \(x\) and are all adjacent to \(x\). Since any raw458 has at most one adjacent negative-double pair, no vertex of any genuine337 negative shore belongs to two negative triangles. This last conclusion requires neither no121 nor no026.

## Exact and lower atlas counts when 026 is absent

Let \(B\) count genuine337 and \(\Theta\) their total number of negative triangles. Both common hats of the positive roots are negative, no positive root lies in a triangle with two zeros, and the negative degrees are \(2,3,4\) on \(17,16,2\) sites of each genuine337. There are 45 negative edges. Thus the unmarked raw458 population with an adjacent negative-double pair is exactly \(45B\). Of these, \(3\Theta\) have a positive double (the old negative cap of the edge) and \(45B-3\Theta\) do not. Positive-double raw458s altogether number \(35B\) by the second transport. Independently, every negative triangle of a genuine337 meets each of its positive roots in incidence: if it missed a root \(p\), it would be a negative triangle on the single entries of \(b-d_p\), and adding its stations would give charge five norm55 while retaining the negative double at \(p\). At most one of its vertices can see a given root, by the unique triangle on an edge. Consequently each old triangle has exactly one edge missing \(p\).

Consider nonadjacent unordered negative-double pairs of raw458. Two **disjoint** populations give physical counts:

1. For positive-double \(H=b+d_x\), the total pairs of negative doubles is
   \[
       B\left(17\binom22+16\binom32+2\binom42\right)=77B .
   \]
   Their adjacent pairs count exactly \(3\Theta\). Thus this type contributes \(77B-3\Theta\) nonadjacent pairs.
2. For a raw458 with an adjacent double pair and **no** positive double, use the first inverse. For each old positive root both near-negative link size and the negative degree identity give precisely sixteen negative edges missed by that root: the near ten negative sites have degree sum 32 and three internal link edges, so the 25 remaining negatives have \(45-32+3=16\) edges. Total blindness is \(32B\); remove \(2\Theta\) for the negative-triangle-cap edges, since each old triangle has exactly one edge blind to each root. If the remaining field has \(k\) blind roots, it contributes \(2k+\binom{k}{2}\) nonadjacent negative-double pairs. Thus it contributes at least \(64B-4\Theta\) in aggregate. The extra \(\binom{k}{2}\) is separately valid and counts edges missed by both positive roots with nonnegative cap.

The two types combine to give the graph-wide demand
\[
 \# R_{--}^{\rm n.a.}(458)\ \ge\ 141B-7\Theta.
\]
Here and below \(-\) in a raw double-pair subscript denotes value \(-2\). The optional both-blind edges may be added as just described. This is the **same coordinate** as the earlier raw351 nonadjacent negative-double pair demand: from a raw351 mark on two nonadjacent negative doubles, add their two stations and fold by \(-1\) and sign. The resulting raw458 still has \(-2\) at the two marks, and this operation is its own inverse between the two shells with the marks retained. In the rank-38 atlas it is \(344\cdot4158\,a_{350}\), canonical \([0,\mathrm W,(-4,58,2,2)]\). The stronger inequality replaces the previously proved \(105B-3\Theta\), it is not added to it. In the terminal face the elementary bound \(\theta_b\le7\) gives domination; more generally the two inequalities are both valid separately.

For independent triples of negative doubles, the positive-double type alone gives
\[
 \# R_{---}^{\rm ind}(458)\ \ge\ 24B-2\Theta.
\]
Indeed the uncorrected triple sum is \((16\binom33+2\binom43)B=24B\), and at a vertex \(x\) on an old negative triangle the correction is \(d_+(x)\): the invalid triples contain the one adjacent pair and one of the other \(d_+(x)\) negative doubles. The sum of \(d_+(x)\) over an old triangle is two. The physical atom is \(344\cdot98406\,a_{1302}\), descriptor \([\mathrm T0,\mathrm W,(-4,58,2,2,2)]\). The no-positive-double type adds two independent triples for each optional both-blind edge mentioned above.

## Normalization table

Raw458 is nonnative (\(9\cdot58-11\cdot4^2=346\not\equiv0\pmod7\)); the following \(W\) sectors require the factor 344 to undo extension averaging. Adjacent unordered pairs number 693. Triangles number 231, so a distinguished entry in a marked triangle with two equal other entries gives 693 patterns. These are physical counts, not per-extension values.

\[
\begin{array}{l|l|l}
\text{raw458 mark}&\text{atlas descriptor}&\text{graph-wide flags}\\\hline
(-2,-2)\ \text{adjacent}&[1,\mathrm W,(-4,58,2,2)],\,a_{709}&344\cdot693a_{709}=45B\\
(+2,-2)\ \text{adjacent}&[1,\mathrm W,(-4,58,2,2)],\,a_{709}&344\cdot1386a_{709}=90B\\
(+2,-2,-2)\ \text{triangle}&[\mathrm T3,\mathrm W,(-3,37,1,1,1)],\,a_{3959}&344\cdot693a_{3959}=3\Theta\\
(+1,-2,-2)\ \text{triangle}&[\mathrm T3,\mathrm W,(-3,37,0,1,1)],\,a_{3957}&344\cdot693a_{3957}=39B-3\Theta\\
(0,-2,-2)\ \text{triangle}&[\mathrm T3,\mathrm W,(-4,58,0,2,2)],\,a_{3914}&344\cdot693a_{3914}=6B
\end{array}
\]
The last two equalities separate zero-capped old negative edges from the three negative-negative link edges at each positive root. These exact three-station equalities can already be implicit in the atlas. No numerical improvement or branch exclusion is inferred solely from these identities.


## Optional restriction for the no121/no026 terminal support

Two distinct old negative triangles of a true337 in this support are mutually anticomplete. They are already vertex-disjoint by the unconditional raw458 argument above. Their cross edges form a matching, because any exterior point meets a triangle at most once. If \(c\) is the number of cross edges, the reflection \(-b-D_{T\cup T'}-\mathbf1\) has charge zero and squared norm \(40-14c\). For \(c\ge2\) this is negative or below the minimum nonzero neutral norm14, while \(c=1\) produces raw026, forbidden because a nonunit raw026 would yield true121. Thus \(c=0\).

Every negative triangle meets either positive root exactly once. Select its unique neighbor in the negative part of that root's link. The selected sites, one per triangle, are independent because distinct old triangles are anticomplete. In that link the ten negative sites are three matched edges and four unmatched sites (the four zeros are independent), so its independence number is seven. This recovers \(\theta_b\le7\) under these two missing types. Neither the terminal theta cap nor the anticompleteness is needed for the exact raw458 inversions above.


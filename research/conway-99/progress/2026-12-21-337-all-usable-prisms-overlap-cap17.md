# A triangle-free \(337\) has at most seventeen usable prisms

Zhang, Yongxian

Work graph-wide, or in a single fixed maximal marked extension with its eligible fields. Assume no true \(026\), no true \(121\), and that every eligible true \(337\) has a triangle-free negative shore. A prism \(Q\) is **usable for \(b\)** if \(D1_Q-b\) is a true \(337\), where \(D=3I-A\). We count **physical prisms**; different prisms with the same station image are still counted separately.

For one \(b\), any two distinct usable prisms meet in at most one vertex. If they meet at one vertex, their two moving sets are anticomplete; if they are disjoint, they have at most three cross edges. In total \(b\) has at most seventeen usable prisms. If \(b\) has a productive companion leaf, it has at most sixteen. No claim is made that a prism is necessary.

## Exactly three sign templates, and no shared face

A prism has six sites and nine edges. Its station cost is \(72\) and \(b\cdot D1_Q=36+7\sum_Q b\); hence \(Q\) is usable precisely when its old label sum is zero, by the true charge-three cost-37 shell. Each of its triangles has at most one positive and cannot have a positive with two zeros, by the no-\(026\) root-link theorem. Thus a triangle's \(b\)-sum is at most zero; both faces must have sum exactly zero, so both are \(ZZZ\) or \(PNZ\).

* Two \(ZZZ\) faces are the [old zero prism](2026-12-21-337-zero-prisms-clean.md). Both original positives miss it: at an exterior positive the reflected value is \(-1-|N(x)\cap Q|\).
* One \(PNZ\) and one \(ZZZ\) face give exactly [an ordinary rooted PNZ arrow](2026-12-21-337-pnz-prism-arrow-matching.md) from the original \(PNZ\) triangle: the other old positive misses the prism, so the original negative at the PNZ face is private.
* For two \(PNZ\) faces, each old positive must be matched across to the other face's negative. The two positives are nonadjacent, and an old zero cannot be the common neighbor of both positives under no \(026\). The negatives are therefore the two common negatives \(h_1,h_2\) and the zeros are adjacent opposite-deck sites \(z,w\). The old companion component is the four-path \(h_1-z-w-h_2\) (a larger component is impossible by the companion path theorem). Conversely this old component is the two-common-ended prism of the PNZ arrow proof.

A face \(T\) cannot be shared by two usable prisms on the same \(b\). To verify this uniformly, put \(f=b-D1_T\), of raw norm \(40\) in either \(ZZZ\) or \(PNZ\) type. If an opposite face is \(ZZZ\), it appears in \(f\) as a positive-single triangle, since each of its sites has exactly one contact with \(T\). If an opposite face is \(PNZ\), it appears as \((+2,0,+1)\), hence as a halo in \(-f\). These alternatives cannot coexist: the latter makes \(-f\) have a negative double, and a negative-single triangle in a raw040 cannot coexist with a negative double because its inverse station shift gives a unit \(337\). There is at most one positive-single triangle in \(f\): shifting \(-f\) on such a triangle gives a true \(337\); a second cannot intersect (the other two negative corners would become doubles), cannot contact the first (again a double), and if disjoint and anticomplete would remain a negative triangle in that shifted field. The halo in \(-f\), if present, is unique by the [PNZ inverse](2026-12-21-337-040-pnz-halo-inventory.md). Thus for either type of \(T\) its opposite face is uniquely determined.

## The signed station test for intersections

Let \(Q,U\) be distinct usable prisms for the same \(b\), set \(I=Q\cap U\), \(s=|I|\), \(e=e(I)\), and let \(k\) count edges between \(Q\setminus I\) and \(U\setminus I\). Both moving shores have \(6-s\) vertices and \(9-3s+e\) internal edges. With \(b_Q=D1_Q-b\) and \(b_U=D1_U-b\), the norm difference is
\[
\|b_Q-b_U\|^2=\|D(1_Q-1_U)\|^2=42s-28e+14k .
\]
Each old-to-switched dot product is \(-1\). Consequently the neutral eigenspace field \(b+b_Q+b_U+\mathbf1\) has squared norm
\[
82-42s+28e-14k .
\]
The low candidates \(26\) and \(12\) are impossible in our scope: a neutral norm-26 double would shift to the excluded true \(121\) up to sign (higher coordinates shift below the charge-one floor), whereas a unit norm-26 field is the excluded \(026\). The neutral floor excludes norm 12, as in the PNZ arrow proof.

There is no shared face, so \(s\le4\) and \(I\) is triangle-free. For \(s=2,3,4\) use \(e\le1,2,4\), respectively. The displayed cost is then at most \(26,12,26\), respectively, and is \(12\) modulo \(14\), leaving no possible nonnegative value. If \(s=1\) the cost is \(40-14k\), requiring \(k=0\); if \(s=0\) it is \(82-14k\), requiring \(k\le3\). This extends the old zero/zero prism intersection constraint to all three types simultaneously.

## The per-\(337\) physical cap

Let \(z,a,j\) be the numbers of the three types (zero, ordinary, both PNZ). There are exactly 31 all-zero triangles in \(b\), and no face is shared, so \(2z+a\le31\). Also \(a+2j\le4-\ell(b)\) by the rooted arrow matching and the deleted target seats of the [arrow proof](2026-12-21-337-pnz-prism-arrow-matching.md); \(j\) is zero or one and \(\ell(b)\) is the productive-leaf flag. Thus
\[
z+a+j=\Big\lfloor\frac{(2z+a)+(a+2j)}2\Big\rfloor\le17 .
\]
If \(\ell(b)=1\), its productive leaf has a cross edge with far-zero cap. That all-zero triangle touches both original roots, so cannot be used in a zero prism or as the zero face of an ordinary PNZ prism. Hence \(2z+a\le30\), and the other term is at most three, giving sixteen. More generally if \(F\) of the 31 all-zero triangles are far from both roots and \(O\) touch exactly one root, then the same flags give the sharper conditional bound \(z+a+j\le\lfloor F/2\rfloor+\min(O,4-\ell(b)-2j)+j\).


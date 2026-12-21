# The six native Hoffman cocliques cannot have intersection-one graph \(2P_3\) when \(L=0\)

Zhang, Yongxian

Work in a hypothetical SRG\((99,14,1,2)\), in the original-zero native class. Assume no native neutral norm-14 field (in particular the known rank-38 native scope) and \(L=C339-231-22C222=0\), in the notation of [the native Hoffman stock](../2026-12-21-native339-empty-Hoffman-four-six/README.md). Suppose there are six native \(22\)-cocliques, with all pairwise intersections one or eight. Their intersection-one graph cannot be the disjoint union of two three-vertex paths \(2P_3\). This rejects that intersection graph, not every six-coclique arrangement or the full \(L=0\) branch. No hypothesis on \(026\) or on \(337\) negative triangles is used.

## Three short native facts

Write \(D=3I-A\), \(d_x=De_x\), and use \(u\cdot d_x=7u(x)+2a(u)\) for a charge-\(a(u)\) field.

1. A native neutral norm-28 field is unit. At a \(+2\), subtracting \(d_x\) would give a native charge-\(-1\) norm-23 field. Such a field is a negative literal station: after sign reversal the short shell excludes a negative double by the charge-two norm-22 sign floor, a positive double by the absent native \(014\), a positive triple gives a station, and larger magnitudes violate the shifted mass floor. The remaining unit \(123\) is absent under \(L=0\): adding the two stations at one of its negative edges gives a native \(339\) with two positive singles, and if literal then the original was itself a single station. The negative edge exists since \(e(N)=1+e(P)\) for a true \(123\). Thus subtracting at a \(+2\) would make the original norm-28 field a difference of two stations, whose costs are zero, 42 (nonadjacent), or 56 (adjacent), not 28. At magnitude at least three the shifted cost is at most nine, below the charge-one mass 11. Negate to handle negative coordinates.
2. Both shores of a true native \(028\) are matchings with isolates under \(L=0\). A same-sign triangle would give charge-three norm 25 by reflecting in its triangle station, below the mass floor. Thus if a site has two same-sign neighbors, they give an induced physical three-path. Reflect at the three stations of this path (negating the input first for the negative shore). The result \(D1_W-f\) is raw native \(339\) because \(\|D1_W\|^2=53\) and \(f\cdot D1_W=21\). Its endpoints are two nonadjacent positive singles, excluding both the literal triangle class and the Hoffman \(+2\) class, regardless of any negative double. It is forbidden by \(L=0\). The same station calculation also rules out a zero cap on an isolated same-sign edge, but the verifier does not need that condition or the total \(e(P)\le5\) bound.
3. If \(f\) is a true native \(028\) and \(C\) a native \(22\)-coclique with \(f(C)=7\), then \(C\) contains seven \(f\)-positives and no \(f\)-negatives. Otherwise \(g=f-1_C\) has charge two, norm 36 and a \(-2\) at some \(x\in C\). Now \(g+d_x\) is raw native \(339\), with a \(+1\) at \(x\) and no value exceeding one. It must be \(D1_T\) for a literal triangle through \(x\), since it has no Hoffman \(+2\). But \(g=D1_{T\setminus\{x\}}\) would give \(+2\) at the two remaining sites, although \(g\le1\) coordinatewise. Negation gives the analogous conclusion at angle \(-7\).

## Only two physical membership tables

Name the two groups \(A,B\), each with two leaves and a center. All four intersection-one edges have the same physical point \(p\): for a pair \(C,D\) meeting in its unique point \(p\), and a third coclique \(E\) meeting each in eight, use the true neutral native \(028\) \(1_D-1_E\), with product \(-7\) against \(1_C\). Fact 3 says \(C\) has no positive site of this difference; hence \(p\in E\). Apply this to every coclique in the opposite path group, and then interchange the groups.

Put \(f=\sum_{C\in A}1_C-\sum_{C\in B}1_C\). It has native neutral cost \(132+2(10+10-72)=28\), since each path has two intersections one and one eight, and the nine cross intersections are eight. By Fact 1 it is true unit \(028\). Outside \(p\), memberships within either group can only be none, center, first leaf, second leaf, or both leaves, denoted \(0,c,\ell_1,\ell_2,b\). Within either group the far-site sizes of these five classes are \(28,21,14,14,7\): the center is disjoint from its leaves away from \(p\), and the two leaves share seven far sites. There are no memberships at any of the fourteen neighbors of \(p\).

At either \(A\)-leaf \(C\), \(f(C)=22+8+1-3\cdot8=7\). At either \(B\)-leaf it is \(-7\). Unit \(f\) disallows types \((b,0),(0,b)\). By Fact 3, a site belonging to both \(A\)-leaves and to a single \(B\)-coclique must belong to the \(B\)-center, not a \(B\)-leaf: its \(f\)-value is \(+1\). The sign-reversed statement is identical. Let \(t\) be the number of far sites of type \((b,b)\). The four leaf cocliques meet pairwise in eight, and their four triple intersections all equal their full intersection (the only other potential threefold types with two leaves from one group were just disallowed). The [established three all-eight bound](../2026-12-21-native339-empty-Hoffman-four-six/README.md) says their intersection size \(t+1\) is three or four. Thus \(t=2,3\).

The full \(5\times5\) physical occupancy table on the 84 vertices outside the closed neighborhood of \(p\), with rows for \(A\) and columns for \(B\) in the listed order, is
\[
\begin{pmatrix}
21-t&7-t&t&t&0\\
7-t&7&t&t&7-t\\
t&t&7-t&7-t&0\\
t&t&7-t&7-t&0\\
0&7-t&0&0&t
\end{pmatrix}.
\]
Indeed the cross leaf–leaf far intersections seven give their individual entries \(7-t\); the sole possible types with a double in one group and a single in the other are the opposing-center types of size \(7-t\). The center–leaf far intersections seven then give the four entries \(t\), the center–center intersection gives seven directly, and the prescribed class margins determine the entries involving no membership. Add the root \(p\) and its fourteen neighbors as two separate classes. Both tables have 21 nonempty classes.

## The integer separator on all physical columns

For a type \(x\), enumerate the possible neighbor counts \(d_i\) into every class \(i\). The root row is fixed. At any neighbor of \(p\) there is one root and one other such neighbor (the matching in \(N(p)\)); at every far site there are zero roots and exactly two neighbors of \(p\). Hence each nonroot has twelve further far-neighbor positions. Exclude adjacency for types sharing an original coclique and cap by the available size of each class, excluding the source itself. The total count into each \(C\) must be \(4(1-[x\in C])\), the Hoffman row. The verifier exhausts multiplicities into all multi-membership far classes; each one-membership count is then forced by its own remaining coclique quota and the far empty-class count by total degree. It rejects an \(f\)-signed row only if its same-sign degree exceeds one, by Fact 2. This enumerates every column of a physical realization, without assigning any graph automorphism or matching the rows to each other. It does not use the total edge bound.

Write \(c_i=[x=i]\) on a column, and \(n_i\) for the exact class size. Over all 99 vertices the following are exact:
\[
 \sum c_i=n_i,\qquad
 \sum(c_i d_j-c_j d_i)=0,\qquad
 \sum(d_i d_j+c_i d_j-12c_i c_j)=2n_i n_j .
\]
The middle equality is edge reciprocity. The last holds also for \(i=j\) by \(A^2=12I-A+2J\). The provided [standard-library script](verify.py) evaluates an integer signed combination of these equality rows **on every original column**, with no symmetry quotient. Its minimum column value is zero in both cases. The right sides from the physical class sizes sum respectively to \(-8904\) and \(-7969\), impossible.

```text
t  classes  original columns  nonzero weights  min column  right side
2     21          12517             142             0         -8904
3     21          15907             193             0         -7969
```

Run `python3 verify.py`. It uses only the Python standard library and no optimizer for replay.

Independent replay verified all 28,424 original columns. SHA-256 of `verify.py`: `6fa467fdc191a11d145bf3258c36d2b0350d94c4d1b0c82a257220a793dc684b`.

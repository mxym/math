# A double-ruling bound for every actual mixed 020/024 box at rank 38

Zhang, Yongxian. Work on the face $G_{016}=G_{026}=B=0$; the neutral shell counts are oriented and raw. Put $G_{018}/2=3612+m$ and let $T=T_0+T_1$ be the total number of genuine mixed boxes of both native-center types. We prove the uniform budget
\[
 T\ \le\ {9800\over97}\,m\left(m+{65\over16}\right).
\]
In particular $G_{018}\ge7242$ unconditionally on this face, and $G_{018}\ge7300$ if $T_0=0$. Neither inequality excludes the whole face.

## A first moment on every split grid

For a maximal totally singular line $H$ write $a_H$ for its unoriented 018 count and $d_H=a_H-84\ge0$. Recall from the [orthogonal box resource](https://github.com/mxym/math/commit/f90381592f6156c8f581429d0e1dc338cd9ddecb):
\[
 \sum_H d_H=400m,\qquad
 \sum_{H'\sim H}d_{H'}=48d_H+8m .
\]
Adjacency means two distinct lines have a common projective point. For an actual box with axes $q,r$ of norms 20,24, the lines $H$ perpendicular to both residues are the sixteen generators of a hyperbolic quadric in a four-space $W$: the orthogonal complement of the anisotropic plane spanned by those two nonisotropic, perpendicular residues. Write $\mathcal G$ for these sixteen lines. They form two reguli of eight. Each is adjacent to eight others in the grid, and each of its 64 points lies on one line from either ruling.

Any outside singular line intersects $W$ in at most one point; otherwise it is entirely in $W$ and is one of its generators. If the intersection is a point, that point is singular and lies on exactly two grid lines. Thus every outside line is adjacent to either zero or two grid lines. Set $D=\sum_{\mathcal G}d_H$, and let $X,Y$ be the total excess on outside lines that are respectively adjacent or not adjacent to the grid. Summing the local identities on the grid gives
\[
 D+X+Y=400m,\quad 8D+2X=48D+128m,\quad
 Y=336m-21D\ge0 .
\]
In particular $D\le16m$. This also holds for arbitrary split grids; it is not a concentration assumption or a global average.

## Weighted payment by a physical box on all sixteen lines

The [84-line exclusion](https://github.com/mxym/math/commit/4c0e3de2784d8db81b60f2fa19556c52090c2121) and evenness of $a_H$ show that every $H$ in a genuine box grid has $d_H\ge2$. Let $O_H$ be the complete opposite-sector product counting every 020 axis against the whole opposite 024/335 sector. By the physical injectivity of boxes into real orthogonal axes, the number of genuine boxes seen at any one $H$ is at most $O_H$; both native-center types are seen on **all sixteen** lines here. We do not replace $O_H$ with a count that requires all four 018 corners visible.

Put $A=392/97$ and $c=65/16$. We have
\[
 O_H\le A d_H(d_H+c)\qquad(d_H\ge2,\ d_H\text{ even}).
\]
Indeed [the preceding exact sector bounds](https://github.com/mxym/math/commit/f90381592f6156c8f581429d0e1dc338cd9ddecb) for $d=2,4$ are 49 and 95. The first equals the displayed majorant; the second is smaller. For $d\ge6$ the continuous sector price $O_H\le(49/3104)(28+16d)^2$ is no larger because $(c-7/2)d\ge49/16$.

By convexity or Cauchy–Schwarz each genuine box, separately, satisfies
\[
 \sum_{H\in\mathcal G}{1\over d_H+c}
 \ \ge\ {16\over D/16+c}\ \ge\ {16\over m+c}.
\]
Sum this over the actual boxes, using the same per-line supply only once. The total weighted supply on the lines that can carry a real box is at most $\sum_{d_H\ge2}O_H/(d_H+c)\le A\sum_H d_H=400Am$. This proves $T\le25Am(m+c)$ even when multiple physical boxes have the same grid. No distinct-grid hypothesis is made.

At $m=8$ the integer upper bound is 9749, less than the published lower bound 11437; at $m=37$ it is 153497, less than 157806 when the native-center box count is zero. Both ceilings increase with $m$. The lower bounds on oriented $G_{018}$ follow.

**A per-box incidence interpretation.** Write $L=W^\perp=\langle q,r\rangle$ for the residue plane. An actual 018 with residue $x$ contributes 16 to $\sum_{\mathcal G}a_H$ when $x\in L$, 2 if its $W$ component is singular nonzero, and zero otherwise. In the middle case the $W$ hyperplane is tangent to the hyperbolic quadric and contains its two generators through that point; when the $W$ component is nonisotropic it contains no maximal singular line. If $p=x\cdot q$ and $t=x\cdot r$ are the actual physical integer products, a zero or singular $W$ component is equivalent to $p^2+2t^2=3\bmod7$, since the residues have norms 4,6,3. Thus every single true box forces at least 688 in the actual inventory
\[
 \#\{x:\ p^2+2t^2=3\bmod7\}+7\,\#\{x:\ x\in L\},
\]
counting actual unoriented 018s. This is not an independent copy of the shell. It is the same lower bound $\sum_{\mathcal G}a_H\ge16\cdot86$ expressed by underlying physical fields. Its corresponding upper bound is $672+8m$ from $D\le16m$.
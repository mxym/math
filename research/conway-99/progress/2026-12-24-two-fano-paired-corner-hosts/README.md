# A corner lies in zero or exactly two nonendpoint hosts, which form their own component

Zhang, Yongxian

Assume two eligible Fano lines in one common determinant-49 extension of a hypothetical Conway 99 graph. A corner $x$ belongs to exactly two of the four endpoint cocliques, denoted $E_x,E'_x$; these intersect in the singleton $\{x\}$. For each of the four corners, either **no** nonendpoint Hoffman 22-host contains $x$, or **exactly two** do. In the second case they meet only at $x$ and form a whole isolated edge component of the overlap-one graph on all nonendpoint hosts. The components belonging to different corners are disjoint. Rank and colored support are unrestricted; not even one occupied corner is being asserted.

Use the [corner matching and exact site census](https://github.com/mxym/math/commit/aa45aee59cbaf0e8d6159137510a91d78341b64e). With $D_x=(3I-A)e_x$ define the **native integer** field
$$F_x=D_x+\mathbf1-1_{E_x}-1_{E'_x}.$$
It has value 2 at $x$. On the rest of $E_x\cup E'_x$ its value is zero since all those sites are nonadjacent to $x$ and have precisely one of the endpoint labels. Outside that union it is 1 at nonneighbors of $x$ and zero at neighbors. Thus $F_x=2e_x+1_{X_x}$ with $|X_x|=42$ (the coordinate sum of $F_x$ is 44). Among $X_x$, four sites are sign-exclusive (two in each opposite-sign group that are nonneighbors of $x$) and the other 38 are remote. No corner or blank site is in $X_x$. The native field uses only the two endpoint fields, a canonical point field and the ambient integer constant charge fold. From $A1_E=4\mathbf1-4\,1_E$ and $AD_x=-2\mathbf1-4D_x$ one gets $AF_x=8\mathbf1-4F_x$. In particular $X_x$ induces a 4-regular graph: each of its vertices is a nonneighbor of $x$ and has exactly four neighbors in $X_x$.

If a nonendpoint host $H$ contains $x$, its other 21 sites are nonadjacent to $x$ and not in $E_x\cup E'_x$, since either old endpoint meets $H$ once. Therefore
$$1_{H'}=F_x-1_H=e_x+1_{X_x\setminus(H\setminus\{x\})}.$$
This is a 0/1 vector of weight 22, in the same extension. Its negative has charge two and cost 22, hence is a new eligible Hoffman host. Alternatively the adjacency equations give $A1_{H'}=4\mathbf1-4\,1_{H'}$. It misses both blank sets and so is a nonendpoint, is distinct from $H$, and meets $H$ just at $x$. The two parts of $X_x$ are independent, each of size 21.

For every other nonendpoint host $K$, the two old endpoint intersections are one each, hence
$$|H\cap K|+|H'\cap K|=F_x\cdot1_K=(7\,1_K(x)-4)+22-1-1=16+7\,1_K(x).$$
Each intersection on the left is 1 or 8. Thus $x\notin K$, and both intersections are 8. This proves uniqueness and the isolated-edge conclusion. No nonendpoint contains two corners by the matching theorem, so the four possible components are distinct. In particular all three-vertex paths, isolated vertices, and (where permitted) pentagons consist wholly of corner-free hosts.

Let $j$ denote the actual number of occupied corners. There are exactly $2j$ hosts with one corner and all other nonendpoints have none. Each occupied corner supplies the native neutral field $1_H-1_{H'}$, supported on its 42 sites $X_x$, of squared norm 42, with 21 entries of each sign; fields supplied by distinct occupied corners are pairwise perpendicular since all the cross-host intersections are 8. Conversely, bipartiteness of $X_x$ alone has not been used to assert the existence of an *eligible* pair in the specified extension.


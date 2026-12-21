# Small induced-density constraints in both halves of a native single-intersection pair

Zhang, Yongxian

Assume an SRG\((99,14,1,2)\) with no native neutral norm-14 field and \(L=0\), in the notation of [the native Hoffman stock](../2026-12-21-native339-empty-Hoffman-four-six/README.md). If two original-native 22-cocliques \(C,D\) meet in exactly one point \(p\), put \(Y=N(p)\), \(G=(C\cup D)\setminus\{p\}\), and \(R=V\setminus(N[p]\cup C\cup D)\). Each of \(G,R\) has 42 sites and induces a connected 4-regular graph. For **each** half and every subset of the indicated size, the following edge caps hold:
\[
\begin{array}{c|rrrrr}
s&5&6&7&8&9\\ \hline
e(S)\le&6&7&9&10&12 .
\end{array}
\]
The first entry is just the ambient graph bound. This is not a claim that \(R\) is bipartite or that an entire Hoffman intersection graph is excluded.

Let \(D_0=3I-A\) denote the station operator, \(d_p=D_0e_p\), and \(\mathbf1\) the constant-one vector. The usual equality row for a Hoffman 22-coclique is \(d_C(x)=4\) outside the coclique and \(0\) on it. It gives four neighbors in \(G\) for each site of \(G\), and eight neighbors in \(G\) for each site of \(R\); each far site has 12 far neighbors, so \(R\) is also 4-regular. Either half is connected, since otherwise its second adjacency eigenvalue would be 4, violating interlacing with the full graph's second eigenvalue 3.

The native field \(F=1_C+1_D-d_p\) equals \(-1\) at \(p\), \(+1\) on \(Y\cup G\), and zero on \(R\). The native field \(\mathbf1-d_p-F\) has the same shape with \(G,R\) switched. Thus take \(F\) to denote either field, and \(S\) a subset of its far 42-point zero half. Its charge is \(-5\) and squared norm is 57. Write \(v=F+D_0 1_S\). Using \(a(v)=s-5\), the station pairing \(F\cdot d_x=7F(x)+2a(F)=-10\) for \(x\in S\), and the station norm \(21s+2s^2-14e(S)\), gives
\[
 \|v\|^2=57+s+2s^2-14e(S),\qquad
 v(x)=3-d_S(x)\ (x\in S),\qquad v(p)=-1.
\]
Everywhere outside \(S\), \(v\le1\), and \(v(y)=1-d_S(y)\) for \(y\in Y\). Use the integral mass floor \(\|u\|^2\ge11|a(u)|\).

* **Five sites.** If they contain a triangle, each of the other vertices meets it at most once, so there are at most \(3+2+1=6\) edges. Otherwise Mantel's theorem gives the same bound.
* **Six sites.** Eight edges give native \(123\), which must be a literal station under these hypotheses by the short-shell argument in the [native \(2P_3\) exclusion](../2026-12-21-native-L0-hoffman-2P3-exact/README.md), short native fact 1; nine edges already violate the mass floor. If the station's \(+3\) is outside \(S\), then all six sites have \(d_S\ge3\), inconsistent with degree sum 16. If it is in \(S\), it is isolated, and the other five points would contain eight edges, also impossible.
* **Seven sites.** Ten edges give charge two and norm 22, hence no positive entry. This forces \(d_S\ge3\) at all seven vertices, exceeding the degree sum 20. Larger edge counts miss the mass floor.
* **Eight sites.** Eleven edges give a native \(339\); larger counts miss the mass floor. Under \(L=0\), a native \(339\) is either a literal triangle station or the Hoffman \(+2\) form, with its sole positive entry and all of its neighbors negative. In the second case its \(+2\) must be at a degree-one site of \(S\). All other sites of \(S\) have degree at least three, and degree sum 22 forces each of them to have degree exactly three. In particular the degree-one site's neighbor has \(v=0\), contradiction. In the literal case, \(v(p)=-1\) implies that the positive triangle contains a vertex \(y\in Y\). Since the degree sum 22 is below 24, there is also a positive triangle vertex in \(S\), so \(d_S(y)\ge1\), contrary to \(v(y)>0\).
* **Nine sites.** Thirteen edges give charge four and norm 46. The defect \(\sum_x v(x)(v(x)+1)=46-44=2\) permits at most one positive coordinate, and any such coordinate is \(+1\). The degree sum 26 is below 27, so there is such a site in \(S\), of degree two. Removing it leaves an eight-set with eleven edges, already forbidden. Fourteen or more edges miss the mass floor.


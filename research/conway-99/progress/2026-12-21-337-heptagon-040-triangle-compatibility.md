# Triangle flags on a seven-cycle norm-40 image

Zhang, Yongxian

Let \(b\) be a true337 on a hypothetical SRG(99,14,1,2), with positive roots \(p,q\). Let \(T\) be an induced negative seven-cycle missed by \(q\). As in the [seven-cycle transport](2026-12-21-337-negative-heptagon-040-unique.md), write
\[
 f=b+\mathbf1+D_T-d_q,\qquad b=f-\mathbf1-D_T+d_q .
\]
Then \(f\) is neutral norm40, positive single on \(T\) and negative single at \(q\). This note does not assert that such a flag must exist.

## A positive triangle forces a neutral 020

Suppose that \(S\) is a triangle of \(+1\) sites of \(f\). Its inverse \(c=-f+D_S\) is charge three and norm37, hence true337. Every exterior \(+1\) site of \(f\) misses \(S\), since otherwise it would be at most \(-2\) in \(c\). As \(T\) is a connected seven-cycle, it is disjoint from and anticomplete to \(S\). Also \(q\notin S\) meets it in at most one site. Put \(d=d_S(q)\). Directly computing
\[
 b+c=D_S-D_T+d_q-\mathbf1,\qquad
 \lVert b+c\rVert^2=142-14d
\]
uses \(\lVert D_S\rVert^2=39,\ \lVert D_T\rVert^2=147,\ \lVert d_q\rVert^2=23\), \(D_S\cdot D_T=42\), \(d_q\cdot D_T=14\), and \(d_q\cdot D_S=6-7d\). At \(d=0\) the squared difference is six, impossible for a nonzero neutral field by the known norm-14 lower bound; for completeness a field of norm six is signed-unit or has a double, the latter permitting an inadmissibly small-norm charge-one shift, and a unit shore supported on three sites cannot supply the required four opposite neighbors per site. Thus \(d=1\) and \(b-c\) is a true neutral020: \(\lVert b-c\rVert^2=20\), and a doubled entry would shift it to a charge-one norm at most 15, below the charge-one minimum 21. In \(b\) the pattern of \(S\) is \((-1,0,0)\) with its negative vertex the sole \(q\)-neighbor. In \(c\) the same \(T\) remains negative and meets **both** positives of \(c\): any positive there arises at a negative single of \(f\) missed by \(S\) (at a negative double, a \(+1\) in \(c\) is also possible if it meets \(S\)). Such a site other than \(q\) must touch \(T\), or the expression for \(b\) would give at most \(-2\); \(q\) has \(c(q)=0\). These facts do not exclude a positive triangle.

## The negative triangle case under negative girth at least six

Here assume there is no true026 and the negative graph of this original \(b\) has girth at least six. Suppose there is a triangle \(R\) of \(-1\) sites of \(f\), and let \(c=f+D_R\), a true337. Because \(D_R\) is nonpositive off \(R\), \(f\) has no negative doubles (or lower) anywhere, and all negative single sites outside \(R\) miss \(R\).

In fact \(f\) is unit. Let \(h(v)=d_T(v)\). The original positive \(p\) has \(f(p)=2-h(p)\), so \(h(p)\le3\); at the four zero neighbors of \(q\), \(f=2-h\) likewise gives \(h\le3\). The exit identity of the seven-cycle note gives \(\sum h\ge14-h(p)\ge11\) at those four sites, hence each \(h\ge2\). This also rules out \(+2\) in the whole \(f\): a \(+2\) can only come from an original positive missing \(T\) or an original zero adjacent to \(q\) and missing \(T\); the former is impossible because \(q\) has value \(-1\) and \(p\) has at least two cycle neighbors, and the latter has just been ruled out. Moreover \(T\) has no exterior positive neighbor in \(f\): such a neighbor would be \(p\) with \(h(p)=1\), or a zero neighbor of \(q\) with \(h=1\), as proved in the seven-cycle note. Thus \(T\) and \(R\) are entire components of their respective sign shores in the unit \(f\).

If \(q\in R\), each of the remaining \(R\) vertices \(v\) has \(b(v)=-3+h(v)\), so \(h(v)\ge2\). When \(h(v)=2\), \(v\) is negative in \(b\), and its two \(T\)-contacts yield a negative cycle of length at most five. Likewise \(h(v)=4\) would make \(v=p\), contradicting \(h(p)\le3\), and a larger value violates the unit bound. Therefore both have \(h=3\); in \(b\) they are zeros and \(R\) is a PZZ triangle. This forces 026 and is excluded. Thus \(q\notin R\), and consequently \(q\) misses \(R\).

Put \(k=e(T,R)\). The unit pair distance is
\[
 \lVert b-c\rVert^2=\lVert-\mathbf 1-D_T-D_R+d_q\rVert^2=154-14k.
\]
In this formula use \(d_q\cdot D_R=6\), \(D_T\cdot D_R=42-7k\), and the norm identities above. The distance is at most 82, so \(k\ge6\). For \(v\in R\), \(b(v)=-2+h(v)\). Each \(h\le3\), and at most one can be three because \(q\) is already positive. Thus \(k\le7\). If \(k=7\), the values on \(R\) in \(b\) are \(+1,0,0\), again forcing 026. Hence \(k=6\), the distance is 70 and \(b\cdot c=2\).

The 21 cross pairs \(T\times R\) have 36 common-neighbor slots. The internal contributors from \(T\) and \(R\) use \(2k=12\) each. All other contributors are zero sites of \(f\): an exterior positive misses \(T\), and an exterior negative misses \(R\). Thus only twelve slots remain for the eighteen zero neighbors of \(R\) (there are exactly eighteen, since each negative triangle vertex in the unit \(f\) sees six positive and six zero neighbors, with no overlap between triangle vertices). At least six of these zeros miss \(T\). Such a site is a negative both in \(b\) and in \(c\): for \(b\) its value is \(-1-[v\sim q]\), which by the unit bound is \(-1\). The identity \(b\cdot c=2\) forces exactly six common negatives and all four possible opposite-sign products. In particular \(p\) is negative in \(c\), so \(p\notin R\). The six contacts of \(R\) to \(T\) must then split \(2,2,2\): \(R\) is all zero in \(b\). The twelve remaining zero neighbors of \(R\) each meet one \(T\) site, exactly, and each misses \(q\), since a \(q\)-neighbor among them would give a seventh common negative. The other six already miss \(q\) by the unit bound. Thus \(R\) is one of the far all-zero triangles of the original \(b\) once we also show \(p\) misses \(R\).

Indeed, all six common-neighbor slots on \(q\times R\) have \(f\)-positive contributors: there are no from \(f\)-negative sites because \(R\) is isolated in its sign, and none from \(f\)-zeros by the preceding paragraph. The 6 contributors are distinct because each exterior site meets \(R\) at most once. Now \(c\) has exactly one positive site on \(T\) (six sites of \(T\) are covered by \(R\)), and \(q\) misses \(T\). Therefore \(q\) sees at most six \(f\)-positives that meet \(R\) and at most one \(f\)-positive which misses \(R\) (the other positive of \(c\)). Hence \(d_{P(f)}(q)\le7\). On the other hand the negative girth condition allows each exterior negative of \(b\) at most one neighbor on \(T\). Of the ten old negative neighbors of \(q\), the \(10-E\) missing \(T\) have \(f=+1\), so \(d_{P(f)}(q)\ge10-E\ge7\), where \(E\le h(p)\le3\). Hence \(E=h(p)=3\), all negative exits are accounted for, and \(f(p)=-1\). The isolation of \(R\) in the negative shore of \(f\) now shows \(p\) misses \(R\).

In particular, under the stated assumptions a negative triangle can coexist with the marked seven-cycle only in this exactly saturated pattern. A marked seven-cycle with exactly two negative exits toward its missed root gives a raw040 with no negative triangle. No conclusion is drawn that either pattern occurs, or that the globally triangle-free-negative branch is excluded.

# Balanced completions of a twelve-odd square field

Zhang, Yongxian

Let \(W\) be a charge-four integral field, \(AW=-4W-8{\bf1}\), taking only the four values \(1,0,-1,-2\). Let \(P,M,I\) be its positive, odd negative and negative-double sets. Suppose \(O=P\cup M\) has twelve sites and \(1\le t=|P|\le6\). The following statements use no modular rank or additional palette. They apply in particular to the pole-free twelve-odd L+226 four-direction fields. They do not assert that every field or neighborhood surviving the bounds exists.

**The 22-site invoice.** The mass \(-44\) gives \(|I|=16+t\). For *every* \(X\subseteq M\) of size \(6-t\), set \(U=I\cup X\) and \(S=W+2{\bf1}_{U}\). Thus \(U\) has size 22, whereas \(S\) is signed unit, supported on \(O\), with six sites of each sign. Define \(F=(A+4I_d){\bf1}_U-4{\bf1}\), where \(I_d\) is the identity matrix. Then \((A+4I_d)S=2F\), and the graph identity \((A+4I_d)^2=7(A+4I_d)+2J\) gives \(\|F\|^2=14e(U)\). As \(S\) has zero sum, this yields the pointwise completion price
\[
  4e(U)=24+e(O)-2e(S^+,S^-).
\]
In particular the exact left side is \(4[e(I)+\sum_{x\in X}d_I(x)+e(X)]\). This concerns distinct choices of physical negative sites in one word, not an average and not an inventory of distinct axis directions. It can equivalently be obtained from the signed transfer and the station-degree identities.

Using the full [twelve-word atlas](../2026-12-31-twelve-word-atlas/) gives \(2\le e(U)\le9\). There are only six parent graphs admitting the lower end: indices 72,129,132,252,261,290 in the published zero-based enumeration. In each there is just **one unordered bipartition**, with each side having four sites of degree two and two of degree four. Indeed \(e(U)=2\) entails \(e(O)=16\) and every edge crosses the balanced cut. Exhaustion of all 392 initial atlas graphs, *before* the outer-row reduction to 231, suffices for these claims. Since the positive \(P\) is nonempty and must be contained in \(S^+\), at most **one** of the \(\binom{12-t}{6-t}\) choices for a fixed \(W\) costs two; every other costs at least three.

**Five positives.** Now \(X=\{x\}\) and \(k=e(I)\). Each of the seven \(M\) sites has \(d_I(x)\ge2-k\); at most one reaches equality. If one does, the six-site positive side of the balanced cut is \(P\cup\{x\}\), and \(d_U(x)=F(x)=2-d_O(x)/2\le1\), since this whole cut has no isolated site. Thus for \(k=0\) equality cannot occur: **every \(M\) site has at least three \(I\)-neighbors**. (The original labelled L+226 five-positive moment sample already discarded \(k=0\); this assertion itself is rank-free.)

At any station \(y\), put \(\tau(y)=d_O(y)/2\), which is integral and at most three by the twelve-word atlas/fan bound. Then
\[
 d_I(y)=4+2W(y)+d_P(y)-\tau(y).
\]
Hence outside \(I\) positive sites have at least three \(I\)-neighbors, and an ordinary zero has at least one. A zero with exactly one must see six \(M\) and none of \(P\). No two zeros can do so, since two six-subsets of the same seven share at least five stations. Moreover such a zero cannot coexist with a negative site achieving \(k+d_I(x)=2\): five of those six neighbors would still belong to the negative side \(S^-=M\setminus\{x\}\). Each positive degree-four vertex of the balanced cut would share at least three of its four negative neighbors with the zero, contradicting the all-pair codegree bound two. Consequently for \(k=1\), **every exterior station sees \(I\), and at most one sees it just once**, including both odd and zero stations in this single cap. For \(k=2\), a blind station is unique if it exists, is an odd negative, and precludes an ordinary zero singleton. Nothing here identifies all \(I\)'s or bounds the number of square presentations by the number of completions.

The checker enumerates \(392\binom{12}{6}=362208\) pairs in the published complete initial atlas and uses only integer masks:
~~~
python3 -IB verify.py ../2026-12-31-twelve-word-atlas
~~~

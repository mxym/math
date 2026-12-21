# A unique marked seven-cycle in an oriented norm-40 field

Zhang, Yongxian

Let \(A\) be the adjacency matrix of a hypothetical SRG\((99,14,1,2)\). Put \(D=3I-A\), \(d_i=De_i\) and \(D_S=D1_S\). An integer charge-\(a\) field satisfies \(Af=-4f-2a\mathbf 1\) and sums to \(-11a\). A 337 has two positive sites \(p,q\), 35 negatives, and no other nonzero entries. Use \(W_{040}\) for the full oriented neutral norm-40 shell, including vectors with doubled entries. No rank or missing-type hypothesis is used below.

**Theorem.** For each oriented raw040 \(f\), there is at most one flag \((T,q)\) where \(T\) is an induced seven-cycle on \(+1\) sites and \(q\) is a \(-1\) site anticomplete to \(T\). These flags correspond exactly to \((b,T,q)\) with \(b\) a true337, \(T\) an induced negative seven-cycle, and \(q\) a positive root missing \(T\). The total of such oriented 337 flags is consequently at most \(W_{040}\). This does not require the existence of any negative seven-cycle.

In addition, a negative seven-cycle of a 337 missing one positive \(q\) sends at least two edges to negative neighbors of \(q\) outside the cycle, from distinct cycle sites. In particular its other positive \(p\) meets at least two cycle sites. If the resulting raw040 has a negative double at one of the four old zero neighbors of \(q\), this strengthens to at least three such edges and three \(p\)-contacts. If the negative shore of \(b\) has girth at least six, the exterior endpoints of these two or three edges are also distinct.

## Flag correspondence

Use \(\lVert D_S\rVert^2=21|S|+2|S|^2-14e(S)\) and \(\langle f,d_i\rangle=7f_i+2a\). The maps are
\[
f=b+\mathbf 1+D_T-d_q,qquad b=f-\mathbf 1-D_T+d_q.
\]
For a seven-cycle, \(\lVert D_T\rVert^2=147\) and \(D_T=1\) on \(T\). In the inverse, \(V=D_T-d_q\) satisfies \(\lVert V\rVert^2=147+23-2\cdot14=142\), since \(q\) misses \(T\). Its entry sum is \(-66\). Also \(\langle f,V\rangle=56\). Hence \(\lVert f-\mathbf1-V\rVert^2=40+99+142-112-132=37\), and its charge is three. Every integer field of charge three and norm 37 is a true337: the sum \(\sum_i b_i(b_i+1)\) is four, so any nonunit coordinate would be \(-2\); adding its site mark would give charge four and norm 44 with a positive entry, contradicting the signed-sum floor. The coordinates on \(T,q\) are \(-1,+1\) respectively. The same identities read backwards check the forward map and its norm.

Each old positive has ten negative and four zero neighbors, as follows from the eigen-equation and the nonadjacency of its two roots (see the [unit 026–337 transports](2026-12-20-unit-26-37-transport.md)). Call the four zero neighbors of \(q\) its zero deck; for \(v\) in it let \(h(v)=d_T(v)\). At such a vertex \(f(v)=2-h(v)\). Every site of \(T\) has two common neighbors with \(q\), giving exactly fourteen incidences. Their common neighbors are outside \(T\) and consist of zero-deck incidences and edges from \(T\) to old \(q\)-near negatives. If \(E\) counts these latter edges then
\[
E=14-\sum_{v\ \mathrm{in\ the\ zero\ deck}}h(v).
\]
A \(T\)-site has negative degree \(2+[p\sim v]\), because it misses \(q\). It already uses two negative edges on \(T\), so \(E\le d_T(p)\). No exterior vertex can see three consecutive cycle sites: the middle edge to the exterior vertex would have two different triangle caps. Five sites in a seven-cycle contain three consecutive sites (the at most two missing sites separate runs of length at most two). Thus \(\sum h\ge10\).

Every neutral norm-40 field has no coordinate below \(-3\), since adding the mark at a coordinate at most \(-4\) would give charge one and norm at most seven. If \(f(v)=-3\), then \(f+d_v\) is charge one and norm 21 and is a true signed-unit field by the [short-shell classification](../unpublished-neighbor-sieve/short-shell-moments.md). This forbids \(v\) being a zero-deck site: its neighbor \(q\), already \(-1\) in \(f\), would become \(-2\). Hence every zero-deck \(h\le4\). There can be at most one \(h=4\): two such sites \(x,y\), together with \(q\), would give \(f+D_{\{q,x,y\}}\) charge three and norm at most \(40+53-70=23\), below 33.

If some \(h(x)=4\), every other deck-site \(y\) with \(h(y)=3\) gives \(f+D_{\{q,x,y\}}\) of charge three and norm \(37-14[x\sim y]\). The lower floor 33 forces \(x\not\sim y\) and the resulting field is true337. Two distinct \(y,z\) would give two true337s whose difference \(d_y-d_z\) has a coordinate of magnitude at least three, impossible. Thus in the \(h=4\) case \(\sum h\le4+3+2+2=11\); otherwise \(\sum h\le12\). This proves the exit claims. The distinct endpoints on \(T\) follow from the negative degree bound at its sites. If an exterior negative endpoint touched two sites of \(T\), joining those contacts by the shorter arc of the seven-cycle yields a negative cycle of length at most five.

## Two cycles cannot intersect

For a fixed flag \((T,q)\), let \(B\) be the exterior \(+1\) sites of \(f\) touching \(T\). Any exterior \(+1\) vertex has at most one \(T\)-neighbor: in \(b\) its value is \(d_T(v)-[v\sim q]\); two or more neighbors would give at least two if it misses \(q\), or a positive adjacent to \(q\) if it sees \(q\). Hence a member of \(B\) either is the other root \(p\) of \(b\) or lies in the zero deck of \(q\) and has \(h=1\). Since \(h\le4\) and at most one \(h=4\), two \(h=1\) deck sites give \(\sum h\le1+1+4+3=9\), contradicting \(\sum h\ge10\). In fact \(p\notin B\): that would imply \(d_T(p)=1\), contrary to the exit bound. Thus \(|B|\le1\).

If another positive induced seven-cycle \(Q\) intersects but is unequal to \(T\), take one consecutive block of \(Q\setminus T\) on \(Q\). If the block is a singleton, its site has two \(T\)-neighbors, impossible. Otherwise its two distinct endpoints belong to \(B\), again impossible. This argument also covers distinct flags with different cycles and the same marked \(q\). If \(Q=T\) and \(r\ne q\) is another marked missed negative, the inverse \(b\) at \(r\) would be \(-2-[q\sim r]\), impossible.

## Two cycles cannot be disjoint

Suppose \(T,Q\) are disjoint. For the same marked root \(q\), the two images have difference \(D_Q-D_T\), with squared norm \(98+14e(T,Q)>82\), impossible because at most four signed products between two true337s are negative and so their squared distance is at most 82.

Now let the missed roots \(q,r\) be distinct. Write \(x=d_Q(q),\ y=d_T(r),\ w=e(T,Q),\ z=[q\sim r]\). Both marked roots are outside both cycles, having value \(-1\) in \(f\). Then the two images \(b,b'\) satisfy
\[
b(r)=-2+y-z,qquad b'(q)=-2+x-z,
qquad \lVert b-b'\rVert^2=14(10-x-y+w+z).
\]
For the last equality use \(b-b'=D_Q+D_{\{q\}}-D_T-D_{\{r\}}\), zero coefficient sum, and \(D^2=7D+2J\). The positive coefficient shore contributes \(7+x\) edges, the negative one \(7+y\), and their cross edges are \(w+z\). Each of \(x,y\) is at most 3; a value 4 would either exceed the unit bound or make the distinct roots \(q,r\) positive and adjacent in one image.

Since the squared distance is a multiple of 14 and at most 82, it is at most 70. If \(z=0\) and \(x=y=3\), both images share the two positive roots. On any such common-positive pair, at least ten negatives are shared: each of the two 12-site private root neighborhoods contributes at least \(8-c_1-c_2\), where \(c_i\le2\) is the number of negative common caps in image \(i\); the two common caps contribute at least \(c_1+c_2-2\). The total is at least \(14-c_1-c_2\ge10\). Such a field-pair has squared distance at most 50, whereas the displayed expression is at least 56.

If \(z=0\) otherwise, the expression must have \(x+y=5\) and \(w=0\), and its value is 70. The cycles are anticomplete, so the \(x\) neighbors of \(q\) on \(Q\) and the \(y\) neighbors of \(r\) on \(T\) are shared negatives of \(b,b'\). The images share the positive root corresponding to contact count three, and the other marked root has value zero in the opposite image. Thus at most one product is negative, yielding \(b\cdot b'\ge5+1-1=5\), contrary to the product two at squared distance 70.

Finally if \(z=1\), the only surviving arithmetic is \(x=y=3,w=0\), again squared distance 70. Now each marked root is zero in the opposite image. The same count gives six shared negatives and at most two negative products. Thus \(b\cdot b'\ge4\), again a contradiction. All flags are unique as claimed. The proof does not use any claim about cohabitation of seven-cycles with triangle flags.

# Exact common-star many-field angular pressure for 337

Zhang, Yongxian

Assume no genuine 026. Let \(b_1,\ldots,b_k\) be distinct genuine 337s on the same nonadjacent positive pair \(P=\{p,q\}\) that agree on the whole closed star of \(p\). Let \(H=N(p)\cap N(q)\) be their two negative hats, \(O\subset N(p)\) their common independent four zero neighbors, \(l=e(O,H)\in\{0,1,2\}\), and
\[
 Q=\sum_{i<i'} b_i\cdot b_{i'},\qquad R=\sum_{i<i'} r_{ii'}=37\binom{k}{2}-Q.
\]
The bound below is graph-wide and does not require any negative triangle or Seidel rank assumption. The conclusion \(Q\ge48\) for three fields on a common star with possibly different \(q\) was already obtained by the separate near/far argument; the station calculation gives a short independent proof and a stronger common-positive-pair result.

Let \(W=\{p\}\cup O\). Its induced graph is a 4-star, so \(\|D_W\|^2=99\). It misses \(q\) throughout, whence \(D_W\cdot d_q=10\). For each \(b_i\) we have \(b_i\cdot D_W=13+4\cdot6=37\) and \(b_i\cdot d_q=13\). For integers \(j,s\), set
\[
 f=\sum_i b_i-jD_W-sd_q .
\]
Its charge is \(3k-5j-s\) and cost is \(37k+2Q+99j^2+23s^2+20js-74kj-26ks\).

On the following known sites the exact entries of \(f\) are:
\[
\begin{array}{c|c|c}
\text{class}&\text{number}&f\\\hline
p&1&k+j\\
q&1&k-3s\\
O&4&-2j\\
\text{private negatives of }p\text{ mated to }O&4-l&-k+2j\\
\text{other private negatives of }p&4+l&-k+j\\
H\text{ mated to }O&l&-k+2j+s\\
H\text{ not mated to }O&2-l&-k+j+s
\end{array}
\]
Here “mated” is the unique partner in the matching induced by \(N(p)\); each of the four independent zeros has a distinct negative mate. Since \(f\) is integral, every missing contribution to \(\|f\|^2-11\operatorname{charge}(f)=\sum f(x)(f(x)+1)\) is nonnegative. Substituting the table gives, for every integer \(j,s\),
\[
 2Q\ \ge\ 12k^2-12k+48(k-1)j-60j^2
  +\bigl[16k-12+(2l-16)j\bigr]s-12s^2 .
\]
For \(k=3\) take \(j=s=1\): \(Q\ge58+l\), or \(R\le53-l\). For \(k=4\) take \(j=1,s=2\): \(Q\ge126+2l\), so the mean exchange is at most \(16-l/3\). The same formula can be optimized over the two integers for any larger family.

For comparison, when only \(p\) and its star are common, omit the mark at \(q\) and its singleton row and use \(s=0\). The bound is \(2Q\ge11k^2-13k+48(k-1)j-60j^2\), giving \(Q\ge48\) at \(k=3,j=1\).

A graph on such a fixed-star family, joining two fields if their exchange is at least 18, is triangle-free: three such exchanges total at least 54. By Mantel it has at most \(\lfloor k^2/4\rfloor\) edges. The analogous graph for exchanges at least 17 has no four-clique, by the four-field inequality. If \(l>0\), even the threshold 16 graph has no four-clique. These are fixed-star statements, not restrictions on triangles in the full positive-pair fiber.

If also 018, 024, 121 and 230 are absent, the only possible third sides when two incident distances are at least 20 are as follows (7,8,9,12,13 are excluded, by the same-positive midpoint transfers and the direct neutral difference):
\[
\begin{array}{c|ccc}
\text{two given distances}&l=0&l=1&l=2\\\hline
20,20&10,11&10,11&10,11\\
20,21&10,11&10,11&10\\
21,21&10,11&10&\text{none}
\end{array}
\]
These lists are necessary, not existence claims. When \(l=2\) in particular the \(r=21\) edges in one fixed-star family form a matching. For all \(l\), the angular inequality also gives a quantitative high-pair edge bound when lower distances are at least 10: \(8E_{\ge18}+10\binom{k}{2}\le R\). The pair budget can be summed over disjoint star families on a fixed positive pair, but no statement here forces most fields of that fiber to lie in a single star family.


# Two high positive-degree patterns for native N12 sources

Zhang, Yongxian

In an SRG(99,14,1,2) with no genuine 026, take an actual Hoffman 22-coclique \(C\) and a genuine \(337\) \(b\) with its two positive roots \(p,q\) outside \(C\) and exactly twelve negatives in \(C\). The result below does **not** actually need original-native eligibility if such a physical flag exists. Put \(f=b+1_C\), a true unit135. Write \(e_p,e_q\) for the degrees of \(p,q\) in the positive graph of \(f\), and \(c=|C\cap N(p)\cap N(q)|\). The roots are nonadjacent and their common neighbors are negative in \(b\) under no026. The [135 positive-path theorem](2026-12-21-135-positive-paths-337.md) gives \(e_p,e_q\le2\). Then:
\[
(e_p,e_q)=(2,2)\ \Longrightarrow\ c=0,\qquad
 c=2\ \Longrightarrow\ e_p+e_q\le2.
\]
Both claims are rank-free and allow every number of negative triangles. In particular the all-far-common-neighbor pattern \(c=0,e_p=e_q=2\) is **not** excluded here.

## Projection onto the actual coclique and the two roots

Let \(P_E=(3I-A+J/9)/7\) be the orthogonal projection to the \(-4\) eigenspace, \(x=b+\mathbf1/3\), and \(h_v=d_{C\cap N_b}(v)\) for \(v\notin C\). The squared norm of \(x\) is 26. The Gram of the 22 \(C\) axes is \((3I+J/9)/7\), with inverse \(7(I-J/49)/3\). The restriction \(x_C\) has twelve values \(-2/3\) and ten \(+1/3\); its projection therefore costs exactly 14. At an outside point its projected coordinate is \(h_v/3-2/3\), because every point outside a Hoffman 22-coclique has exactly four neighbors in it. Thus the vector residual to the \(C\) axes has squared norm 12 and coordinate \(b(v)+1-h_v/3\).

For outside \(v,w\), the Gram of the site axes after removing \(C\) is
\[
 \frac{9[v=w]-3A_{vw}+1-|N(v)\cap N(w)\cap C|}{21}.
\]
Indeed subtracting the projection onto \(C\) subtracts \((|N(v)\cap N(w)\cap C|-2/3)/21\) from the original Gram. On \(p,q\) this gives the positive definite \(2\)-by-\(2\) Gram with diagonal \(6/21\) and off-diagonal \((1-c)/21\). The two required residual coordinates there are \((2+e_p)/3,(2+e_q)/3\). For two degrees 2 the extra projection costs \(224/(3(7-c))\), which exceeds 12 when \(c>0\). For \(c=2,(e_p,e_q)=(2,1)\) it instead has the inverse coefficients \(27/5,22/5\), costs \(58/5\), and leaves squared norm \(2/5\). This is the norm of the orthogonal residual (not a putative arbitrary signed budget).

## The exact exterior certificate for \(c=2,e_p=2,e_q=1\)

Partition \(C\) into these six groups, with column labels \(0,\ldots,5\):
\[
\begin{array}{c|r|c|c|c}
i&|C_i|&\text{sees }p&\text{sees }q&b|_{C_i}\\\hline
0&2&1&1&-1\\
1&2&1&0&0\\
2&1&0&1&-1\\
3&1&0&1&0\\
4&9&0&0&-1\\
5&7&0&0&0
\end{array}
\]
For each of the 75 exterior sites \(v\notin C\cup\{p,q\}\), let \(x_i=d_{C_i}(v)\), \(a=A_{vp},d=A_{vq}\), \(j=b(v)+1\in\{0,1\}\), \(h=x_0+x_2+x_4\), \(c_p=x_0+x_1\), and \(c_q=x_0+x_2+x_3\). Physical point types satisfy
\[
 \sum_i x_i=4,\quad ad=0,\quad c_p\le2-a,\quad c_q\le2-d.
\]
If \(j=0\), also \(h\le2+a+d\) by the negative eigenrow. If \(j=1\), then \(a x_1=d x_3=0\): an edge of \(f\) from an old root to a \(C\)-leaf has negative cap under no026 (the old 337 forbids a positive-zero-zero triangle). No higher order constraint is used.

The full orthogonal residual from the preceding section is zero on \(C\cup\{p,q\}\). In units of \(1/105\) its exterior values are
\[
 R=105j-35h-49+27c_p+22c_q+81a+66d .
\]
Thus \(\sum R^2=105^2(2/5)=4410\). The following pointwise inequality holds on the 217 possible types:
\[
\begin{split}
0\le{}&878d+234jd-61x_4+57ax_4-379dx_4-235dx_5\\
 &+257jx_0-81jx_1+203jx_2+129jx_3-135jx_5+2R^2.
\end{split}
\]
Its summed right side is \(-86\), a contradiction. The corresponding sums of the twelve monomials in order are
\((10,3,126,18,18,14,16,12,10,6,56,4410)\).
For clarity: \(d\) counts the ten neighbors of \(q\) outside \(C\); \(jd\) is the three old zeros among them. The sum of \(x_4\) is \(14\cdot9\) because that group misses both roots. For \(a x_4,d x_4,d x_5\), use the two common neighbors of a nonadjacent pair consisting of a root and one of the respective \(C\)-sites; they are outside \(C\) since \(C\) is independent, and are not the other root. Finally for \(jx_i\), each \(C_i\)-site \(z\) contributes \(\sum_{\Gamma(z)\setminus\{p,q\}}(b(v)+1)=8-4b(z)-2(A_{zp}+A_{zq})\), by the eigenrow at \(z\).

The entire finite check needs no optimization package:
```python
from itertools import product
sizes = [2, 2, 1, 1, 9, 7]
weights = (878, 234, -61, 57, -379, -235, 257, -81, 203, 129, -135, 2)
rhs = (10, 3, 126, 18, 18, 14, 16, 12, 10, 6, 56, 4410)
dot = lambda u, v: sum(a*b for a, b in zip(u, v))
cols = []
for X in product(*(range(min(v, 4)+1) for v in sizes)):
    if sum(X) != 4:
        continue
    x0,x1,x2,x3,x4,x5 = X
    h, cp, cq = x0+x2+x4, x0+x1, x0+x2+x3
    for a,d,j in product(range(2), repeat=3):
        if a*d or cp > 2-a or cq > 2-d:
            continue
        if (not j and h > 2+a+d) or (j and (a*x1 or d*x3)):
            continue
        R = 105*j-35*h-49+27*cp+22*cq+81*a+66*d
        cols.append((d,j*d,x4,a*x4,d*x4,d*x5,j*x0,j*x1,j*x2,j*x3,j*x5,R*R))
assert len(cols) == 217 and min(dot(weights, col) for col in cols) == 0
assert dot(weights, rhs) == -86
```
The \(c=2,(e_p,e_q)=(1,2)\) case follows by swapping the roots. This rules out these positive graph patterns for actual N12 fields; it is not a bound on the complete positive or negative inventories.


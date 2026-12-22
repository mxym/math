# A square root comparison for positive semidefinite subtractions

**Yongxian Zhang** · AI-assisted research draft. We improve the finite estimates in the [Gaussian comparison](quantitative-flat.md). The main points are a square root in the test polynomial and a Frobenius contraction for a Schur complement. The results concern arbitrary finite complex bipartite spaces.

Write $\Gamma$ for transposition on the first factor, $H_D=\mathrm{Tr}_B D$, $K_D=\mathrm{Tr}_A D$. Use $\|\cdot\|$ for operator norm. A Hermitian $W$ is block positive when its quadratic form is nonnegative on product vectors. Such an operator satisfies $\|W\|_{\rm F}\le\mathrm{Tr}\,W$ by the [block estimate](en/triangular.md#1-local-marginals). In particular a zero-trace block-positive operator vanishes.

## 1. A single square root

Let $Y$ be block positive of trace one. For a Hermitian $Z$ assume
$$
 Z\preceq sI,\qquad \|Z\|_{\rm F}\le C,\qquad
 \|Z^\Gamma\|\le e,\qquad \|H_{Z^2}\|\le\delta,\qquad s>0.
$$
Then
$$
 \mathrm{Tr}(YZ)\le s+E,\qquad
 E=\left(1+\frac{C}{2s}\right)\frac{\delta}{s}+\frac{Ce}{2s}. \tag{1}
$$

In fact let $D=I-\sqrt{I-Z/s}$. For $z\le s$ we have
$|1-\sqrt{1-z/s}|=|z|/(s(1+\sqrt{1-z/s}))\le|z|/s$.
Thus $D^2\preceq Z^2/s^2$, $\|D\|_{\rm F}\le C/s$ and $2D-D^2=Z/s$. By the bound $\|L^\Gamma\|\le\|H_L\|$ for $L\succeq0$ from [the Gaussian comparison, (3)](quantitative-flat.md#1-a-second-moment-test-used-twice),
$$
 \|D^\Gamma\|\le\frac12\left(\frac{e}{s}+\frac{\delta}{s^2}\right).
$$
For a standard circular complex Gaussian $g$ on the second factor put $Y_g=(I\otimes g^*)Y(I\otimes g)$ and $\Delta_D=D_g-H_D$. Using the first and second moment identities in [that proof, (2)](quantitative-flat.md#1-a-second-moment-test-used-twice) gives
$$
 \begin{aligned}
 0&\le\mathbb E\,\mathrm{Tr}[Y_g(I-\Delta_D)^2]\\
 &=1-\mathrm{Tr}(YZ)/s+\mathrm{Tr}[Y^\Gamma(D^\Gamma)^2]
                         +\mathrm{Tr}(H_Y H_{D^2}) .
 \end{aligned}
$$
The last two terms are bounded above by $\|D^\Gamma\|\|D\|_{\rm F}$ and $\delta/s^2$, since $\|Y^\Gamma\|_{\rm F}\le1$ and $H_Y$ is a density matrix. This yields (1). No lower spectral bound on $Z$ was used.

## 2. A contraction for eliminating rows

Assume $0\preceq X\preceq bI$, $\|X\|_{\rm F}^2\le M$ and $T=X^\Gamma\preceq sI$, $s>0$. Choose a positive integer $r$ with $rb<s$. Define
$$
 \begin{gathered}
 d=s-(r+1)b/2,\qquad D_0=s+(r-1)b,\qquad
 p_0=rb^2/(4d),\\
 C=\sqrt M,\qquad
 \delta=\left(1+\frac{M}{4d^2}\right)\frac{M}{r+1},\qquad
 e=b+p_0,\qquad j^2=\frac{sD_0rb^2}{4d^2}.
 \end{gathered} \tag{2}
$$
All are nonnegative and $d>0$.

**Theorem 1.** For every trace-one block-positive $W$, with $E$ given by (1) using (2),
$$
 \mathrm{Tr}(WX)\le s+\frac{E+p_0+\sqrt{(E+p_0)^2+4j^2}}2. \tag{3}
$$
In particular, if $s<1$ and $(1-s)(1-s-E-p_0)>j^2$, then $\mathrm{Tr}(WX)<1$.

Split the first factor into the leading $p=\min(r,\dim A)$ eigendirections of $H_{T^2}$ and the rest. Work in this basis for $T$ and the conjugate basis for $X$. Write
$$
 T=\begin{pmatrix}G&J^*\\J&F\end{pmatrix},\qquad
 Y=W^\Gamma=\begin{pmatrix}Y_0&U^*\\U&Y_1\end{pmatrix},\qquad
 R=(sI-G)^{-1},\qquad Z=F+JRJ^*.
$$
Indeed $\|G-(b/2)I\|\le rb/2$, since every block of $G-(b/2)I$ has norm at most $b/2$ by taking the transpose of the first block indices of $X-(b/2)I$. Thus $0\prec R\preceq I/d$ and $Z\preceq sI$ by the Schur complement.

**Contraction.** Put $L=JRJ^*$ and $B=R^{1/2}J^*JR^{1/2}$. The nonzero spectra of $L,B$ agree. Since $L\succeq0$,
$$
 \begin{aligned}
 \|Z\|_{\rm F}^2
 &=\|F\|_{\rm F}^2+2\mathrm{Tr}(ZL)-\|L\|_{\rm F}^2\\
 &\le \|F\|_{\rm F}^2+2s\mathrm{Tr}\,B-\|B\|_{\rm F}^2
 =\|T\|_{\rm F}^2-\|G-B\|_{\rm F}^2\le M .
 \end{aligned} \tag{4}
$$
Here $\mathrm{Tr}[(sI-G)B]=\|J\|_{\rm F}^2$. This calculation holds for any Hermitian $T\preceq sI$ with $sI-G\succ0$.

The sign flip $S$ on the first group of rows gives
$0\le\mathrm{Tr}(XSXS)=\|X\|_{\rm F}^2-4\|J\|_{\rm F}^2$ because the two off-diagonal rectangles have the same Frobenius norms before and after partial transpose. Thus $\|J\|_{\rm F}^2\le M/4$. From $Z=[F\ \ J]\binom{I}{RJ^*}$ we get
$$
 Z^2\preceq(1+M/(4d^2))(F^2+JJ^*) .
$$
The last parenthesis is the compression of $T^2$ to the remaining rows. Its first marginal has norm at most $M/(r+1)$ by their choice, proving the $\delta$ bound in (2).

## 3. Completing the comparison

For a unit vector $u$ of the first group let $E_u f=u\otimes f$. For a map $V$ from the second factor into the remaining rows tensored with the second factor put $\nu(V)=\|K_{VV^*}\|^{1/2}$. This is the operator norm of the horizontal concatenation of the row blocks of $V$. We use $\nu(VQ)\le\nu(V)\|Q\|$.

The horizontal concatenation for $JE_u$ comes from compressing a block row of $X-(b/2)I$. Thus $\nu(JE_u)\le b/2$. Summing $K_{JE_u E_u^*J^*}$ over a basis of $u$ gives $\|K_{JJ^*}\|\le rb^2/4$. Consequently $\|K_L\|\le p_0$ and $\|Z^\Gamma\|\le b+p_0$ by the positive operator bound on partial transposes applied to $L$. Also
$$
 \nu(JR E_u)\le b/(2d). \tag{5}
$$
To see this, set $G'=G-(b/2)I$ and expand $R$ in powers of $G'/(s-b/2)$. For $k\ge1$ each block of $(G')^k E_u$ has norm bounded by $(b/2)(rb/2)^{k-1}$, by multiplying successively starting with the column in direction $u$. Hence $\nu(J(G')^k E_u)\le(b/2)(rb/2)^k$. Summing the series proves (5).

Use Haar measure on the unit sphere of the first group with total mass $p$, and put
$$
 L_u=sI+K_G-(p+1)E_u^*GE_u .
$$
As in [the cross term calculation, (9)–(10)](quantitative-flat.md#3-the-cross-terms),
$$
 \int uu^*\otimes L_u\,d\mu=sI-G,\qquad
 \int L_u\,d\mu=psI-K_G\preceq rsI .
$$
Each diagonal compression of $G$ lies between $0$ and $bI$. In a basis starting with $u$, write $K_G-E_u^*GE_u$ as the sum of the other compressions. This gives $(s-rb)I\preceq L_u\preceq D_0 I$.

Set $a=\mathrm{Tr}\,Y_0$, $t=\mathrm{Tr}\,Y_1$. Both are nonnegative and $a+t=1$. To spell out the constants in the cited calculation, for the columns $f_i$ of $\sqrt{L_u}$ put $w=u\otimes f_i$, $v=JRw$. With $K_1=K_{Y_1}$ and $K_v=K_{vv^*}$, the product-vector inequality (10) there gives for $q>0$
$$
 \begin{aligned}
 2\mathrm{Re}(v^*Uw)\le{}&w^*Y_0 w+v^*Y_1 v+\mathrm{Tr}(K_1 K_v)\\
 &+q\,\mathrm{Tr}[(E_u^*Y_0 E_u)K_v]+q^{-1} f_i^*K_1 f_i.
 \end{aligned}
$$
Sum over $i$ and integrate. The integrals of $ww^*,vw^*,vv^*$ are $sI-G,J,L$, respectively. Thus the third cost is at most $p_0 t$. By (5), $\sum_i K_v\preceq D_0 b^2 I/(4d^2)$ before integration. The final two costs total at most
$$
 q D_0 b^2 a/(4d^2)+q^{-1}rs t ,
$$
with infimum $2j\sqrt{at}$. Add the diagonal terms in the pairing to obtain
$$
 \mathrm{Tr}(WX)=\mathrm{Tr}(YT)
 \le sa+\mathrm{Tr}(Y_1 Z)+p_0 t+2j\sqrt{at}.
$$
Use (1) with $Y_1/t$ when $t>0$. When $t=0$, $Y_1=0$, including the empty case. The result is bounded by $s+(E+p_0)t+2j\sqrt{at}$. The two-by-two Rayleigh bound gives (3).

# A dimension-free quantitative comparison with the partial transpose

This is a research draft. The estimates below are uniform in both local dimensions. They give explicit bounds for supporting functionals on signed perturbations, and will be used in the [subtraction theorem](flat-subtractions.md). No priority or independent verification is claimed.

Let $A,B$ be finite-dimensional complex Hilbert spaces, and take $\Gamma$ on $A$. A Hermitian operator $Y$ is block positive if its quadratic form is nonnegative on every product vector. Write $\|\cdot\|$ for operator norm and $\|\cdot\|_{\rm F}$ for Frobenius norm.

**Theorem 1.** Suppose $X=X^*$ on $A\otimes B$ satisfies
$$
 \|X\|_{\rm F}^2\le 2.01,\qquad \|X\|\le b\le10^{-6}.
$$
Then for every block-positive $W$ of trace one,
$$
 \boxed{\quad
 \mathrm{Tr}(WX)\le
 \max\{0.99,\lambda_{\max}(X^\Gamma)\}+5 b^{2/3} .
 \quad} \tag{1}
$$
Consequently if $I-X$ is PPT then $(1+5b^{2/3})I-X$ is separable. If in addition $I-X^\Gamma\succeq5b^{2/3}I$, no extra noise is required. Section 5 gives constants for any fixed Frobenius bound.

For the application to PPT the first consequence by itself is weaker than the qualitative existence of a uniform neighborhood in [the flat perturbation theorem](flat-exact.md). The quantitative gain here is that a trace-one block-positive operator with $\mathrm{Tr}(WX)\ge1$ forces an eigenvalue at least $1-5b^{2/3}$ in $X^\Gamma$. We will prove this without compactness, estimates on the dimensions or assumptions on the two marginals of $W$.

## 1. A second-moment test used twice

For any block-positive $Y$ of trace one, $H=\mathrm{Tr}_B Y$ and $K=\mathrm{Tr}_A Y$ are positive semidefinite of trace one, and $\|Y\|_{\rm F}\le1$. Indeed the row blocks satisfy $\|Y_{ij}\|_1\le\sqrt{\mathrm{Tr}(Y_{ii})\,\mathrm{Tr}(Y_{jj})}$, by summing the product-vector two-by-two bound in an eigenbasis of any unitary on $B$, then using trace norm duality. Squaring and summing gives the assertion. This argument also shows that a trace-zero block-positive operator vanishes. Partial transpose preserves block positivity.

For Hermitian $D$ put $H_D=\mathrm{Tr}_B D$, and for a standard complex Gaussian $g$ on $B$ set
$$
 D_g=(I\otimes\langle g|)D(I\otimes|g\rangle),
 \qquad \Delta_D=D_g-H_D .
$$
The coordinates of $g$ are independent and circular with variance one. Since $Y_g\succeq0$ and $\mathbb E\,\mathrm{Tr}\,Y_g=1$,
$$
 \begin{aligned}
 \mathrm{Tr}(YD)&=\mathbb E\,\mathrm{Tr}(Y_g\Delta_D),\\
 [\mathrm{Tr}(YD)]^2
 &\le\mathbb E\,\mathrm{Tr}(Y_g\Delta_D^2)\\
 &=\mathrm{Tr}(YD^2)+\mathrm{Tr}[Y^\Gamma(D^\Gamma)^2]
      +\mathrm{Tr}(H H_{D^2}). \tag{2}
 \end{aligned}
$$
The first identity uses the two Gaussian pairings. The inequality is Cauchy–Schwarz with weight $Y_g$. To see the last identity, pair each conjugate Gaussian coordinate with an unconjugated one in the product of three compressed blocks. The two centered copies of $D$ exclude permutations fixing either of their positions. The transposition of the two copies gives the marginal term, and the two three-cycles give the ordinary and partially transposed products. Transposing $B$ in both operators gives the same traces as transposing $A$.

If $L\succeq0$ we also have
$$
 -\mathrm{Tr}(YL)\le\mathrm{Tr}(H H_L),
 \qquad \|L^\Gamma\|\le\min\{\|H_L\|,\|\mathrm{Tr}_A L\|\}. \tag{3}
$$
The first follows by retaining $\mathbb E\,\mathrm{Tr}(Y_g L_g)\ge0$. For the second, in a Schmidt basis one has
$-I\otimes\mathrm{Tr}_A L\preceq L^\Gamma\preceq I\otimes\mathrm{Tr}_A L$
for $L$ of rank one, by the two-by-two blocks on $|ij\rangle,|ji\rangle$. Sum over a rank-one decomposition, then exchange the two factors.

**Lemma 2.** Let $s>0$, $Z=Z^*\preceq sI$, $\|Z\|_{\rm F}\le C$, $\|Z^\Gamma\|\le e$ and $\|H_{Z^2}\|\le\delta$. For every such $Y$,
$$
 \mathrm{Tr}(YZ)\le s+E,\qquad
 E=\frac{\delta}{4s}
  +\frac{(2+C/s)\delta+(e+\delta/(4s))C}{2s}. \tag{4}
$$
To prove this, let $R=(-sI-Z)_+$, $D=Z+R$, $L=D^2$. Then $0\preceq R\preceq Z^2/(4s)$ by the scalar inequality $(x-s)_+\le x^2/(4s)$, and $L\preceq Z^2,\ L\preceq s^2 I$. By (3), it costs at most $\delta/(4s)$ to replace $\mathrm{Tr}(YZ)$ by $\mathrm{Tr}(YD)$, and $\|D^\Gamma\|\le e+\delta/(4s)$.

Write $u=\mathrm{Tr}(YL)$. Apply (2) to $L$, and use (3) on the positive operator $s^2 L-L^2$. The marginal terms combine to give
$$
 u^2\le s^2 u+s^2\delta+\delta s C .
$$
Here $|\mathrm{Tr}[Y^\Gamma(L^\Gamma)^2]|\le\|L^\Gamma\|\,\|L\|_{\rm F}\le\delta s C$. It follows that $u\le s^2+(1+C/s)\delta$, directly if $u\le s^2$, and otherwise by dividing $u(u-s^2)$ by $u$. Now apply (2) to $D$ to obtain
$$
 [\mathrm{Tr}(YD)]^2\le s^2+(2+C/s)\delta+(e+\delta/(4s))C .
$$
Using $\sqrt{s^2+x}\le s+x/(2s)$ proves (4).

## 2. Finitely many rows and a Schur complement

Write $T=X^\Gamma$, $Y=W^\Gamma$, $s\ge\lambda_{\max}(T)$, $\|T\|_{\rm F}^2\le M$. Fix a positive integer $r$ with $(2r+1)b<s$. In the first factor let $A_0$ be the span of the first $r$ eigenvectors of $H_{T^2}$ in descending order, taking the whole factor when necessary. Work in the corresponding basis, with the conjugate basis for matrices before partial transpose. Write $A_1=A_0^\perp$ and decompose
$$
 T=\begin{pmatrix}G&J^*\\ J&F\end{pmatrix},\qquad
 Y=\begin{pmatrix}Y_0&U^*\\ U&Y_1\end{pmatrix},\qquad
 a=\mathrm{Tr}\,Y_0,\quad t=\mathrm{Tr}\,Y_1,\quad a+t=1 .
$$
Both diagonal compressions are block positive. Each block of $G$ in a pair of unit row directions has norm at most $b$, so $\|G\|\le rb$. Put
$$
 R=(sI-G)^{-1},\qquad Z=F+JRJ^*,\qquad d=s-rb,\quad D_0=s+(2r+1)b .
$$
The Schur complement of $sI-G$ in $sI-T$ shows $Z\preceq sI$.

We first bound the quantities in (4) for $Z$. From
$Z=[F\ \ J]\binom{I}{RJ^*}$ and $\|J\|^2\le\|J\|_{\rm F}^2\le M/2$,
$$
 \|Z\|_{\rm F}^2\le C^2=M\left(1+\frac{M}{2d^2}\right),
 \qquad
 \|H_{Z^2}\|\le\delta=\frac{C^2}{r+1}. \tag{5}
$$
Indeed $Z^2\preceq (1+M/(2d^2))(F^2+JJ^*)$, and the last matrix in parentheses is the compression of $T^2$ to the omitted rows.

For any unit $u\in A_0$, define $E_u f=u\otimes f$. For a map $V:B\to A_1\otimes B$ use the norm
$$
 \nu(V)=\|\mathrm{Tr}_{A_1}VV^*\|^{1/2}
       =\left\|\begin{pmatrix}V_1&\cdots&V_{\dim A_1}\end{pmatrix}\right\|,
$$
where $V_j$ are its row blocks. In particular this satisfies the triangle inequality and $\nu(VQ)\le\nu(V)\|Q\|$. Since $J$ comes from transposing the first factor of $X$, the block row corresponding to $JE_u$ is a compression of a block row of $X$, with the conjugated row direction. Thus $\nu(JE_u)\le b$. In an orthonormal basis of $A_0$, the row blocks of $G E_u$ have norm at most $b$, and those of $G^k E_u$ have norm at most $r^{k-1}b^k$ for $k\ge1$. The Neumann series gives
$$
 \nu(JR E_u)\le\sum_{k\ge0}\frac{b(rb)^k}{s^{k+1}}=\frac b d .
 \tag{6}
$$
Also $\|\mathrm{Tr}_{A_1}JJ^*\|\le rb^2$ by summing over basis vectors $u$. By (3) applied to $JRJ^*$,
$$
 \|Z^\Gamma\|\le e=b+\frac{rb^2}{d}. \tag{7}
$$

## 3. The cross terms

We claim
$$
 \mathrm{Tr}(YT)
 \le sa+\mathrm{Tr}(Y_1 Z)
       +\frac{rb^2}{d}\,t+\frac{2D_0 b}{d}\sqrt{r a t} . \tag{8}
$$
This step keeps the actual matrix $R$ of the Schur complement. Replacing it by a scalar bound in the mixed terms can cost a multiple of $rb$.

Let $p=\dim A_0\le r$. Use the Haar probability measure on the unit sphere of $A_0$, multiplied by $p$ and denoted by $\mu$. The identities for the first two tensor moments of $uu^*$ give
$$
 \int uu^*\,d\mu=I_{A_0},\quad
 sI-G=\int uu^*\otimes L_u\,d\mu,\qquad
 L_u=sI+\mathrm{Tr}_{A_0}G-(p+1) E_u^*G E_u .
 \tag{9}
$$
Indeed the integral of $uu^*\otimes uu^*$ is $(I+\mathrm{Swap})/(p+1)$, as follows by normalizing a circular complex Gaussian and pairing its fourth moments. Each $L_u$ lies between $(s-(2r+1)b)I$ and $D_0 I$.

Choose columns $f_i=L_u^{1/2}e_i$ in a fixed orthonormal basis of $B$. For each column take
$$
 w=u\otimes f_i,\qquad v=JR w\in A_1\otimes B .
$$
The sum over $i$ and integral over $u$, denoted by $\int\sum_i$, satisfy
$$
 \int\sum_i ww^*=sI-G,\qquad
 \int\sum_i vw^*=J,\qquad \int\sum_i vv^*=JRJ^* .
$$
Let $g$ be standard complex Gaussian in $A_1$, $v_g=(\langle g|\otimes I)v$, $K_1=\mathrm{Tr}_{A_1}Y_1$, and $K_v=\mathrm{Tr}_{A_1}vv^*$. For $q>0$ test block positivity of $Y$ on
$$
 (\sqrt q\,u+g)\otimes(f_i/\sqrt q-v_g).
$$
Averaging over the common phase of $g$ keeps the interaction between $w$ and $-g\otimes v_g$, and removes all other cross terms. Since $\mathbb E(g\otimes v_g)=v$, the Gaussian second and fourth moments yield
$$
 \begin{aligned}
 2\mathrm{Re}\langle v,Uw\rangle\le\;&
 \langle w,Y_0 w\rangle+\langle v,Y_1 v\rangle
  +\mathrm{Tr}(K_1 K_v)\\
 &+q\,\mathrm{Tr}[(E_u^*Y_0 E_u)K_v]+q^{-1} f_i^*K_1 f_i .
 \end{aligned} \tag{10}
$$
For the first term in the second line use (6) and $\sum_i f_i f_i^*=L_u\preceq D_0 I$ to get $\sum_i K_v\preceq D_0 b^2 I/d^2$. Also $\int\sum_i K_v=\mathrm{Tr}_{A_1}(JRJ^*)\preceq rb^2 I/d$. The integral of $\mathrm{Tr}(E_u^*Y_0 E_u)$ is $a$. The total second line is therefore at most
$qD_0 b^2 a/d^2+q^{-1}rD_0 t$.
Taking the infimum over $q>0$ and adding the diagonal pairings proves (8), including the cases $a t=0$. Empty summands, for instance when $A_1=0$, are zero.

## 4. Numerical parameters

For $b>0$ use $M=2.01$, $s=\max\{0.99,\lambda_{\max}(T)\}$ and
$r=\lceil6b^{-2/3}\rceil$. Then $rb\le0.060001$, $d>0.929$, $D_0/d<1.2$ and $(2r+1)b<s$. Equations (5)–(7) allow
$$
 C\le2.10,\qquad \delta\le4.36/(r+1),\qquad e\le1.065b .
$$
In (4) this gives $E\le 2.61\delta+1.14b$. Apply that lemma to $Y_1/t$ if $t>0$. Otherwise $Y_1=0$. In (8) we have $2\sqrt{a t}\le1$, hence
$$
 \mathrm{Tr}(YT)-s
 \le \frac{2.61\cdot4.36}{6} b^{2/3}
 +1.205 b+1.2\sqrt{6.0001}\,b^{2/3}
 <5b^{2/3}.
$$
For $b=0$ the assertion holds directly. Since $\mathrm{Tr}(WX)=\mathrm{Tr}(YT)$, this proves (1). The two separability statements use the duality of the separable and block-positive cones.

## 5. A signed bound for arbitrary Frobenius norms

For an arbitrary Hermitian $X$, set $M=\max(1,\|X\|_{\rm F}^2)$, $b=\|X\|$, $s=\max(1,\lambda_{\max}(X^\Gamma))$. The proof gives
$$
 \mathrm{Tr}(WX)\le s+7 M^3 b^{2/3}. \tag{11}
$$
For $0<b\le1/64$, take $r=\lceil b^{-2/3}\rceil$. We have $rb\le17/64$, $d\ge47/64$, $D_0/d\le 1+52/47<2.12$. In (5)–(7) one may use $C\le1.4M$, $\delta\le2 M^2 b^{2/3}$ and $e\le1.37 b$. Thus (4) gives $E\le2.125M\delta+0.96M b$. In (8), $rb^2/d\le0.37b$ and $b\sqrt r\le1.04 b^{2/3}$. The combined coefficient is at most
$4.25+(0.96+0.37)/4+2.12\cdot1.04<7$.
For $b>1/64$, use $\mathrm{Tr}(WX)\le\sqrt M\le1+(7/16)M^3$ by concavity of the square root and $(M-1)/2\le (7/16)M^3$ for $M\ge1$. This proves (11) with $b=0$ immediate.

In particular, for any PPT $I-X$, adding $7 M^3 b^{2/3}I$ suffices for separability. When $I-X$ is APPT the same bound applies to every global unitary conjugate. Neither estimate requires $X$ to have a fixed sign.

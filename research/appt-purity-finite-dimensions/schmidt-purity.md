# A larger separable ball under a Schmidt purity bound

**Yongxian Zhang** · AI-assisted research draft. This note uses [the uniform bound](hyperplane-uniform.md) a second time, inside a smaller tensor product. The [verification script](schmidt-purity-check.py) uses integer arithmetic for the polynomial comparisons.

**Theorem 1.** Let $\psi$ be a unit vector with squared Schmidt coefficients $u_1\ge u_2\ge\cdots$ in a finite complex bipartite space. If $d_\psi=\sum_i u_i^2\le2/9$, then for $P=I-\psi\psi^*$ one has
$$
 E=PEP=E^*,\quad \|E\|_{\rm F}\le2/\sqrt{21}
 \quad\Longrightarrow\quad P+E\text{ is separable}.
$$
Equivalently, for every block-positive $W$ one has
$$
 Y=PWP,\qquad \|Y\|_{\rm F}^2\le(21/4)(\mathrm{Tr}\,Y)^2 .
$$

## 1. Keeping the norm on the inner hyperplane

Let $h=u_1$. Then $h<1/2$ and $m=u_2/(1-h)\le1/2$. Indeed $m>1/2$ would imply $h>1/3$ and $d_\psi>h^2+(1-h)^2/4>2/9$. If $h\le1/5$, use [the pairwise bound, Section 4](hyperplane-pairs.md#4-an-improvement-from-triples-of-edges) with $H=1/5,\ p=3/10$. Its final scalar comparison holds with $21/4$ in place of $25/4$.

Use [the notation in Sections 2 and 3 of the uniform bound](hyperplane-uniform.md#2-the-cross-blocks-after-separating-one-schmidt-term) in the remaining range $1<x=\sqrt{(1-h)/h}\le2$. Thus $m$ is the largest squared Schmidt coefficient after removal of the first term of $\psi$ and renormalization to $e$. Write $H_0=1-h$, $P_e=I-ee^*$, $\Lambda=P_e+\sqrt h\,ee^*$, $q=xr$, and
$$
 b_0=\mathrm{Tr}(P_e Z),\quad c=e^*Ze=g-q-b_0,\quad
 t=\mathrm{Tr}\,Y=hg+H_0 b_0+L-hq,\quad y=\|Y\|_{\rm F}.
$$
The inner compression $P_e ZP_e$ is the compression of a block-positive operator, namely the $11$ block of the original witness. The uniform bound applies since $m\le1/2$. Using $\|Z\|_{\rm F}^2\le g^2-qc$ gives
$$
 \begin{aligned}
 \|\Lambda Z\Lambda\|_{\rm F}^2
 &=h^2 c^2+h(\|Z\|_{\rm F}^2-c^2)+H_0\|P_e ZP_e\|_{\rm F}^2\\
 &\le h^2c^2+h(g^2-qc-c^2)+(25/4)H_0 b_0^2 .
 \end{aligned}
$$
In comparison with $g^2-qc-(1-h^2)c^2$ in the earlier estimate, this permits subtraction of
$$
 H_0(g^2-qc-c^2-(25/4)b_0^2)
 =H_0(gq+2gb_0-qb_0-(29/4)b_0^2). \tag{1}
$$
Both estimates hold regardless of the sign of (1).

## 2. Two intervals for the inner trace

Let $K=21/4$, $v=(1-z^2)/(1+z^2)$, $w=2z/(1+z^2)$, $z\in[0,1]$, $r=vL$, and $l=1-hxv$. Use the following upper bound $m_0$ for $m$ and scalar $j$,
$$
 m_0=\begin{cases}
  1/2,&1\le x\le7/5,\\
  1/x^2,&7/5\le x\le2,
 \end{cases}\qquad j=\frac{400(1-m_0)}{683(1+2m_0 w)} .
$$
Either choice applies at $7/5$. Then $0<j<1/2$. Equations (2), (5), (6) of the uniform bound, keeping $m_0$ in the conditional estimate, give
$$
 \mathcal E\le 4 Lg-4H_0 L(g-b_0/j)_+ .
$$
In particular the bound is independent of $z$ when $L=0$.

For $f\in\{0,1\}$ denote by $P_f$ the quadratic
$$
 A g^2+2B_f g b_0+C_f b_0^2+D L^2+2E_f gL+2F_f b_0 L,
$$
where
$$
 \begin{aligned}
 A&=(K-1)h^2-1/(2x^2),&
 B_f&=H_0((K-1)h-1+f),\\
 C_f&=K H_0^2+1-h^2-(29/4) fH_0,&
 D&=K l^2-1+(1/2-h^2 x^2)v^2,\\
 E_f&=K h l-2-(1/2-h^2)xv+ fH_0 xv/2,&
 F_f&=K H_0 l+(1/2-h^2)xv-fH_0 xv/2 .
 \end{aligned}
$$
By expansion, using (1) for $f=1$,
$$
 Kt^2-y^2\ge P_f+4H_0 L(g-b_0/j)_+ .
$$
Here $D>0$ since $hx\le1/2$ and $A>0$ since $(x+1/x)^2\le25/4$. When $b_0\ge g/2$, $P_0$ is increasing in $b_0$ in the weak sense, since $F_0>0$, $C_0>0$ and $B_0+C_0/2>0$. When $0\le b_0\le g/2$, $C_1=H_0((K-1)H_0-21/4)<0$. Thus the lower bound with $f=1$ is concave separately on $[0,jg]$ and $[jg,g/2]$. It suffices to test the endpoints.

At zero the mixed term uses $E_1+2H_0=h[Kl-2-(1/2-h)xv]>0$ since $Kl\ge21/8$ and $(1/2-h)xv\le3/5$. The other tests are
$$
 D(A+2sB_f+s^2 C_f)-(E_f+sF_f)^2>0
 \qquad (f,s)=(0,1/2),(1,1/2),(1,j). \tag{2}
$$
These imply the required nonnegativity by completing a square in $L$.

## 3. Integer certificates

The [script](schmidt-purity-check.py) uses the [integer substitution of the uniform check](hyperplane-uniform-check.py). For $X=x^2,\ H=1+X,\ J=1+z^2$ and $s=n/m'$ it multiplies (2) by $16 H^4 J^2 X(m')^2$. Substitute $x=(a+b u)/(d(1+u))$ on $[a/d,b/d]$, and likewise for $z$, clearing the powers of the denominators. All coefficients, including those at the far endpoints, are positive. The first two tests use the entire rectangle $[1,2]\times[0,1]$. The last uses $[1,7/5]$ with two equal subintervals in $z$, then $[7/5,2]$ with four. The degrees in $(x,z)$ before substitution are $(12,4),(10,4),(10,8),(14,8)$ respectively. This proves (2) and completes the proof.

## 4. One more step

**Corollary 2.** If $d_\psi\le7/50$, the squared norm factor $21/4$ in Theorem 1 can be replaced by $5$, giving a radius of $1/\sqrt5$.

For $h\le1/5$ the same scalar calculation works. Otherwise $m\le9/25$, since $m>9/25$ would imply $h>9/34$ and $d_\psi>h^2+(9(1-h)/25)^2>2(9/34)^2>7/50$. Moreover the inner purity satisfies
$$
 \frac{d_\psi-h^2}{(1-h)^2}\le\frac{7/50-(1/5)^2}{(1-1/5)^2}=\frac5{32}<\frac29 .
$$
Here the quotient with $d_\psi$ replaced by $7/50$ decreases for $h\ge1/5$. Apply Theorem 1 on the inner hyperplane. In (1) the coefficient $29/4$ becomes $25/4$. In Section 2 use $K=5$, replace $29/4$ by $25/4$ in $C_f$, and use $m_0=9/25$ up to $x=5/3$ and $m_0=1/x^2$ thereafter. Again $C_1<0$ and $E_1+2H_0\ge0$ by $Kl\ge5/2$ and
$$
 Kl-2-(1/2-h)xv=3-4hxv-xv/2\ge0.
$$
All other elementary signs persist. For (2) the script uses the full rectangle for $s=1/2$ and the two stated $x$ intervals with two equal $z$ intervals each for $s=j$. This proves the corollary.

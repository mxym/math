# An unrestricted AND-gate lower bound from a saturated Walsh prefix

Let \(F:\mathbb F_2^n\to\mathbb F_2^m\). The vectorial nonlinearity here is the minimum Hamming distance from an affine Boolean function of **every** nonzero scalar component \(\beta\cdot F\), not just the individual coordinate bits. Count two-input AND gates and allow arbitrary XOR, NOT, constants, fanout and AND depth. The following bound uses no assumption of a single nonlinear layer.

**Theorem.** Suppose \(n\ge6,\ m\ge2\), and that every nonzero component of \(F\) has Walsh peak at most \(2^{n-3}\), equivalently \(NL(F)\ge 2^{n-1}-2^{n-4}\). Then its multiplicative complexity is at least
$$
m+3.
$$
In particular an \(8\)-input \(8\)-output function of vectorial nonlinearity at least \(112\) needs at least **eleven** AND gates. This includes bijective functions meeting that nonlinearity and any further differential condition, but does not fix their exact minimum gate complexity, their total XOR–AND cost, or any result for a named cipher.

The proof is an analytic prefix reduction followed by a small, exact, reproducible six-variable Walsh certificate. The certificate does not enumerate functions on eight inputs or whole ten-gate circuits.

## 1. General circuit normalization and a rigid three-gate prefix

Put the AND gates \(g_1,\ldots,g_c\) in topological order. Each gate can be written as the product of two affine functions of the primary input bits and earlier AND outputs: between successive nonlinear gates all operations are affine. Each scalar component of \(F\) is an affine function of the primary inputs plus a linear combination of the \(g_i\). Fix such expressions for the \(m\) output bits and extend them linearly to all components. The linear image of the output-mask space on the gate coefficients is an \(m\)-dimensional subspace \(C\subseteq\mathbb F_2^c\), because a nonzero kernel mask would give an affine component, forbidden by the Walsh bound.

A function that, modulo an affine term, depends on only \(d\) independent linear input forms has Walsh peak at least \(2^{n-d/2}\): use an invertible input change and apply Parseval in the \(d\) effective variables, then lift its Walsh coefficients by \(2^{n-d}\). Adding an affine function only reindexes or negates coefficients. A component supported on the first \(h\) gate coefficients depends, modulo its output affine term, on at most \(2h\) independent forms, namely the primary-input linear parts of the two operands of each of these gates. In particular no nonzero high-nonlinearity component can be supported on the first two gates.

Suppose a permitted nonzero component is supported on the first three gates. The six input forms in the prefix must be independent, by the preceding peak bound with \(d<6\). An invertible affine change of variables absorbs the original operand constants and makes the operand forms the variables \(x_1,\ldots,x_6\). The three gates have the form
$$
 g_1=x_1x_2,\quad
 g_2=(x_3+ag_1)(x_4+bg_1),\quad
 g_3=(x_5+c_1g_1+c_2g_2)(x_6+d_1g_1+d_2g_2).
\tag{1}
$$
All displayed coefficients are in \(\mathbb F_2\). Remove the output affine term. The component necessarily has coefficient one on \(g_3\), since otherwise it would use only the first two gates. Write it as \(g_3+\nu_2g_2+\nu_1g_1\). On the six effective variables it must be bent: its peak is at most \(8\), and Parseval forces every coefficient to have absolute value \(8\).

For any \(A,B,u,v\in\mathbb F_2\),
$$
\sum_{x,y\in\mathbb F_2}(-1)^{(x+A)(y+B)+ux+vy}
       =2(-1)^{uA+vB+uv}.
\tag{2}
$$
Sum first in \(x_5,x_6\), at Walsh frequency \((u,v)\) there. The coefficient of \(g_2\) in the resulting four-variable phase is \(\nu_2+uc_2+vd_2\). If it vanishes at any \((u,v)\), the phase on the four earlier variables is independent of \(x_3,x_4\), giving a zero Walsh coefficient in a nonzero frequency on that pair. Bentness therefore forces \(\nu_2=1,c_2=d_2=0\). Next sum in \(x_3,x_4\) at frequency \((s,t)\) there. The remaining coefficient of \(g_1\) must be nonzero at every choice of the four frequencies. It is \(\nu_1+uc_1+vd_1+sa+tb\), so \(\nu_1=1\) and \(c_1=d_1=a=b=0\). Thus:

* the first three gates are the disjoint products \(p_i=x_{2i-1}x_{2i}\), \(1\le i\le3\);
* the only high-nonlinearity prefix coefficient on these gates is \(111\), representing \(w=p_1+p_2+p_3\) modulo affine terms.

This is a gate-prefix assertion, stronger than merely identifying the scalar Boolean function up to affine equivalence.

## 2. Redundancy two forces a pair on the fourth gate

If \(c<m\), the injection to \(C\) already fails. If \(c\le m+1\), the intersection of \(C\) with the first \(c-m+1\le2\) coordinate positions is nonzero by the dimension formula, which was ruled out above. It remains to assume \(c=m+2\). Then \(C\) has a nonzero component supported on the first three positions, so the prefix rigidity applies. Its intersection with the first three positions is exactly the span of \(111\).

Take any full-rank two-row parity-check matrix of \(C\). Its first three columns are the three distinct nonzero vectors in \(\mathbb F_2^2\): their only nonzero kernel vector is \(111\). The fourth column either vanishes or equals one of them. In the first case there is a component with nonlinear part \(f=g_4\); in the second there is one with nonlinear part \(f=g_4+p_i\) for that \(i\). Also \(f+w\) is a nonzero component after adding the \(111\) mask. Up to permuting the three coordinate pairs, we need to rule out simultaneous peaks of the claimed size for
$$
 f=g_4+c p_1,\qquad f+w,\qquad c\in\{0,1\}.
\tag{3}
$$
Affine input and output terms may be normalized without affecting the peak. This reduction relies on two parity-check rows of the **coefficient code**, not on a false lower bound on the weight of an arbitrary nonlinear circuit's output coefficient vector.

## 3. Eliminate the fourth gate

The two primary-input linear parts of \(g_4\)'s operands have rank zero, one or two modulo the span of \(x_1,\ldots,x_6\).

If the rank is two, use the two whole affine input parts as additional coordinates \(y,z\). Then \(g_4=(y+A(p))(z+B(p))\), with \(A,B\) linear in \(p_1,p_2,p_3\). At zero Walsh frequencies on \(y,z\) and the old six variables, (2) gives a coefficient for \(f\) of magnitude \(2^{7-c}\) on the eight effective variables. This is larger than \(32\), the allowed peak on eight variables. Dummy variables, if any, multiply both the coefficient and the required peak by the same power of two.

If the rank is at most one, take one extra coordinate \(y\) (dummy if needed). After retaining any operand constants, write
$$
 g_4=(u(x)+\alpha y)(v(x)+\gamma y),\qquad
 u,v\in\operatorname{span}_{\mathbb F_2}
       \{1,x_1,\ldots,x_6,p_1,p_2,p_3\}.
\tag{4}
$$
If \(n=6\), adding a dummy coordinate just repeats every output; both sides of the Walsh requirement double. Each operand space in (4) has \(2^{10}\) possibilities (the listed distinct multilinear monomials are independent). Swapping the two operands leaves \(g_4\) unchanged, so \((\alpha,\gamma)\) ranges over \((0,0),(1,0),(1,1)\). At \(y=0,1\) the six-variable restrictions of \(f\) are
$$
 f_0=uv+cp_1,\qquad
 f_1=(u+\alpha)(v+\gamma)+cp_1 .
$$
The maximum absolute value over the seventh frequency, for a fixed old frequency \(a\), is \(|W_{f_0}(a)|+|W_{f_1}(a)|\), since its two choices give the sum and difference. The corresponding restrictions of \(f+w\) just add \(w\) to both. Thus a necessary and sufficient condition for both functions in (3) to have peak at most \(16\) on these seven effective variables is
$$
\begin{aligned}
 |W_{f_0}(a)|+|W_{f_1}(a)|&\le16,\\
 |W_{f_0+w}(a)|+|W_{f_1+w}(a)|&\le16
                       &&\text{for every }a\in\mathbb F_2^6.
\end{aligned}
\tag{5}
$$
The attached certificate represents each six-variable truth table by a 64-bit integer; \(W_g(a)=64-2\,\operatorname{wt}(g\oplus\ell_a)\), where \(\ell_a(x)=a\cdot x\). It exhausts the six choices of \((\alpha,\gamma,c)\) and the \(2^{20}\) ordered pairs \((u,v)\) for each, finding no pair satisfying (5). More strongly, every candidate satisfying the first line alone is $w$ plus an affine function: the two counts for $c=0,1$ are $384,384$ for $(0,0)$, and $128,128$ for each of $(1,0)$ and $(1,1)$. The checker independently validates the seventh-frequency reduction on fixed fixtures by a direct seven-variable Walsh transform. All operations are exact integers. Run `python3 verify_walsh_prefix_gate_bound.py`. This rules out \(c=m+2\) and proves the theorem.

## Attribution and exact scope

The scalar multiplicative-complexity versus nonlinearity bound is classical; see [Boyar–Find, *Multiplicative Complexity of Vector Valued Boolean Functions*, Proposition 1.4](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=919080). Their Theorem 3.1 is a stronger coding-theoretic bound for a single nonlinear layer; it does not apply to the unrestricted circuit above. [Çalık–Turan–Peralta, *Boolean Functions with Multiplicative Complexity 3 and 4*](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=928931) classify low-complexity **scalar** functions modulo affine equivalence; the proof here uses the labeled prefix shared by several scalar components and does not assume that classification. Existing bounds from differential uniformity alone, e.g. [Corollary 1.9 of the finite-field multiplicative-complexity paper](https://link.springer.com/article/10.1007/s12095-023-00661-3), are a different restriction; the present bound uses only vectorial nonlinearity. The small exhaustive step is fully declared and concerns abstract truth tables, not a concrete primitive.

For \(m=2\) and \(n\ge10\), the bound can be met as a plain Boolean-function bound: take five disjoint bilinear products as gate outputs and choose two output coefficient words \(11100\) and \(10011\); their three nonzero combinations have weights \(3,3,4\) and the required Walsh peaks. This example does not assert bijectivity or good differential uniformity, or settle any eight-input eight-output optimum.

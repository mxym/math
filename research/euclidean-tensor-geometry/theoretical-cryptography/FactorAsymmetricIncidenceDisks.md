# Unequal incidence disks for signed phases: a global budget and a strict improvement

**Result.** In the [signed incidence polynomial](FactorIncidencePhaseThreshold.md),
a site can give different disk radii to different occurrences. There is
nevertheless a sharp bound on the product of all radii at that site,
yielding a necessary inequality for every monomial subfamily. This rules
out *all* centred incidence-disk assignments on two existing normalized
H/CCZ stress echoes in their fixed Gaussian residual coordinates. On the
positive side, a new exact unequal-radius certificate gives a signed
relative FPTAS on a cubic read-three family of arbitrary 3-regular
bipartite geometry, even though every one of its quadratic monomials
fails the uniform local disk test. This is a result about a specified
proof template and a restricted family, not a general circuit simulator
or an assertion about \(P=BQP\).

## 1. A necessary budget for any unequal assignment

For a square-free ANF \(f=\sum_{v\in V}\prod_{i\in S_v}x_i\) over
\(\mathbb F_2\), let \(d_i\) be the number of its written nonconstant
monomials containing \(x_i\). A constant in the ANF only multiplies the
final bias by a known sign and is ignored here. The relevant incidence
polynomials and activities are
\[
 g_{d_i}((z_{i,v})_v)=\tfrac12\bigl(1+\prod_{v\ni i}(1+2z_{i,v})\bigr),
 \qquad \lambda_v=-2^{1-|S_v|}.
\]
An unequal **centred disk certificate** chooses positive radii \(r_{i,v}\)
so that each \(g_{d_i}\) is nonzero in its open product of incidence
disks, and each activity satisfies
\[
                |\lambda_v| < R_v := \prod_{i\in S_v} r_{i,v}.
                                                                    \tag{1}
\]
The signed bias is the multiaffine incidence contraction at
the \(\lambda_v\)'s: retain, at each monomial, either all its incidences
or none. Its explicit expansion is
\[
 P((t_v)_v)=\sum_{A\subset V}\prod_{v\in A}t_v
       \prod_i 2^{\max(0,\,|\{v\in A:i\in S_v\}|-1)}.
\]
In particular \(P((\lambda_v)_v)=\mathbb E(-1)^{f(x)}\).
The disk form of Asano contraction shows that \(P\) is nonzero when
\(|t_v|<R_v\), even for unequal incidence radii. Indeed for a bilinear
polynomial \(a+bz+cw+dzw\) nonzero on \(|z|<r\), \(|w|<s\), evaluate
on \(z=r\zeta,w=s\zeta\). Its quadratic in \(\zeta\) has both roots of
modulus at least one when \(d\ne0\), so \(|d|rs\le |a|\). Thus
\(a+dt\ne0\) for \(|t|<rs\). This applies with all other allowed
variables held fixed, and composing it joins more than two incidences.

For a single \(g_d\), any valid radii \(r_1,\ldots,r_d\) obey
\[
     \sum_j\arcsin r_j\le\pi/2,\qquad
     \prod_j r_j\le \sin(\pi/(2d))^d.                               \tag{2}
\]
First each radius must be at most one, since setting other incidences
to zero makes \(g_d=1+z_j\). If the displayed angle sum were greater
than \(\pi/2\), choose angles \(0\le\theta_j<2\arcsin r_j\) with sum
\(\pi\), for example by common proportional rescaling. Then
\(z_j=(e^{i\theta_j}-1)/2\) is strictly inside its disk, but
\(\prod_j(1+2z_j)=-1\), a contradiction. Convexity of
\(a\mapsto\arcsin(e^a)\) for \(a<0\), extending continuously at zero,
proves the product bound by Jensen. The product bound is attained:
the equal open disks of radius \(\rho_d=\sin(\pi/(2d))\) are
zero-free by Grace--Walsh--Szegő, and the nearest diagonal
root lies on their boundary.

For \(W\subseteq V\), write \(d_i(W)\) for the number of its
monomials containing \(i\). In the local polynomial set incidences
outside \(W\) to zero; it reduces exactly to \(g_{d_i(W)}\).
Multiply the inequalities (1) on \(W\), use (2) and
\(\sum_{v\in W}|S_v|=\sum_i d_i(W)\), and take logarithms base two.
For every nonempty \(W\), the following budget is necessary:
\[
 |W| < \sum_{i:\,d_i(W)>0}
          d_i(W)\log_2\bigl(2\sin(\pi/(2d_i(W)))\bigr).                \tag{3}
\]
For weak inequalities \(|\lambda_v|\le R_v\), replace \(<\) by
\(\le\). No converse to (3) is claimed. Its summand is 1 at
\(d=1,2\), 0 at \(d=3\), and negative at \(d\ge4\).
Consequently even the coarse necessary budget for any \(W\) is
that the number of monomials in \(W\) not exceed the number
of variables of read one or two **within \(W\)**.

For the fixed Gaussian residual ANFs in the
[two exact normalized stress replays](FactorSignedRoleContraction.md),
the read histograms and monomial counts are:

| echo | read 1 | read 2 | read 3 | read 4 | read 5 | read 6 | nonconstant monomials |
|---|---:|---:|---:|---:|---:|---:|---:|
| regular 9 qubits | 0 | 20 | 41 | 6 | 2 | 0 | 87 |
| asymmetric 12 qubits | 0 | 26 | 50 | 5 | 4 | 1 | 110 |

These are the same 69/86 residual coordinates with true prefactors
\(2^{30}/2^{37}\), and both fixed echoes have nonzero physical bias.
For \(W=V\), (3) fails even weakly. The obstruction applies
to all *unequal centred product disks* within those ungrouped
ANFs, not to changes of variables, elimination of signed groups,
noncircular regions, or general approximation algorithms. In
particular the earlier exact replays of the biases remain valid.

## 2. A certified relative algorithm beyond the symmetric test

Let \(G\) be any finite 3-regular bipartite graph, with parts \(L,R\).
Multiedges are also allowed, with distinct link variables. At each
left vertex label its three incident links \(\ell_1,\ell_2,\ell_3\),
create variables \(x,y,p_1,p_2,p_3\) private to that left vertex,
and include the monomials
\[
                xy,\quad x\ell_1p_1,\quad x\ell_2p_2,\quad y\ell_3p_3 .
\]
At each right vertex add one cubic product of the three links
incident there. Every link is a separate variable used twice.
Thus \(x\) has total read three, \(y\) and links have read two,
and each \(p_j\) has read one. For each \(xy\) the old symmetric
radius is \(\rho_3\rho_2=1/(2\sqrt2)<1/2=|\lambda_{xy}|\).
This is not merely an equality case.

Use instead:
- \(x\): radius \(13/20\) at \(xy\), and \(9/25\) at each of
  its two cubic occurrences;
- \(y\): radius \(39/50\) at \(xy\), and \(19/50\) at its cubic;
- links: radius \(7/10\) at both incidences, and private \(p_j\):
  radius one.

All local regions are valid. Link disks are inside the symmetric
\(g_2\) region, and \(g_1\) is immediate. For \(y\), solving \(g_2=0\)
gives \(z_2=-(1+z_1)/(1+2z_1)\) except at the pole, which is
not a zero. On \(|z_1|\le39/50\) the minimum modulus of that
ratio is \(11/28>19/50\). To see the minimum is on the boundary,
maximize the reciprocal (holomorphic there); on the boundary
the squared ratio is
\((1+r^2+2r u)/(1+4r^2+4r u)\), with \(r=39/50\) and
\(u\in[-1,1]\). It is increasing in \(u\) since \(2r^2>1\),
so the minimum comes from \(u=-1\).

For \(x\), hold its \(xy\) port fixed and apply the
Grace--Walsh--Szegő theorem only to the two equal cubic-port
disks. A zero would occur with both equal to \(z\), \(|z|<9/25\),
so the supposed first-port value would be
\(-\tfrac12(1+(1+2z)^{-2})\).
The inversion \(u=(1+2z)^{-1}\) gives the disk of centre
\(a=625/301\) and radius \(b=450/301\) (including boundary
for the lower bound). The roots of \(1+u^2\) lie outside:
\(a^2+1-b^2=a+1>0\).
Thus the minimum of \(|1+u^2|^2/4\) occurs on the boundary;
write \(u=a+b e^{it}\), \(w=\cos t\).
For \(A=a^2+b^2,\ B=2ab\) its exact expression is
\[
 \tfrac14\bigl((B^2+4b^2)w^2+(2AB+4ab)w
                    +A^2+2a^2-2b^2+1\bigr).
\]
The minimum over \(w\in[-1,1]\) occurs at
\(-8546575/8662068\) and equals \(214369/481226\),
strictly greater than \((13/20)^2\).

Consequently all activities are covered with a common
multiplicative slack of \(126/125\):
\[
\begin{array}{c|cccc}
  v & xy & x\ell p & y\ell p & \text{right cubic}\\
  R_v & 507/1000 & 63/250 & 133/500 & 343/1000\\
  |\lambda_v| & 1/2 & 1/4 & 1/4 & 1/4 .
\end{array}
\]
The input graph is a minor of the monomial overlap graph: each
left gadget is connected via \(x,y\) and its quadratic, and each
right vertex is already a branch cubic linking the appropriate
gadgets. Thus a bounded treewidth assumption on the input graph
is not needed. Nor do the read-three sites here belong only to
the purely quadratic copy forest of the earlier completeness
reduction.

Apply Asano as in §1 to \(P((z\lambda_v)_v)\); it is nonzero on
\(|z|<126/125\) and equals one at zero. Its real value at one is
strictly positive. The deterministic relative algorithm is the
usual connected coefficient interpolation, included here to pin
the running time: with \(m=|V|\), truncate the logarithm at
\(q=O(\log(m/\epsilon))\) terms so that the root expansion on
this fixed disk gives error \(O(\epsilon)\) at one. The
overlap graph has degree at most six. Contributions to each
logarithm coefficient split into connected supports, since
restriction to disjoint components factors. A support
contributing through degree \(q\) has at most \(q\) vertices.
Enumerate such connected sets by rooted depth-first walks,
and compute the restriction polynomials and associated
logarithm inclusion--exclusion on their subsets. This costs
\(\operatorname{poly}(m)2^{O(q)}\) operations. The coefficients
are rational with polynomial bit growth and the final
exponential uses polynomial precision. Thus the algorithm is
a signed relative FPTAS, without a lower bound on the raw bias
(and with a known constant shift in \(f\), its exact sign).
If a physical implementation supplies a true prefactor
\(\Gamma\) with \(|\Gamma\beta|\le1\), this relative estimate
gives absolute error \(\epsilon\) in the *physical* bias.
The arbitrary graph family here is a statement about the ANFs;
no BQP-complete physical encoding in this family is claimed.

## 3. Reproducibility and prior work

The exact checker validates both local algebraic minima and
the common interpolation radius, and replays ten signed graph
fixtures. Six have three exact evaluations (the original
incidence expansion, pinned link and gadget sums, and a
collapsed formula). For a concrete \(K_{3,3}\) the raw bias
is \(1253/32768\). If the private \(p\)'s are averaged first,
each connector becomes an indicator forbidding its \(x\ell\)
or \(y\ell\) pair. The remaining sum still retains the signed
right-branch cubics; the checker does not substitute a
signless count. Run
`python3 verify_factor_asymmetric_incidence_disks.py`
in normal mode.

The foundational complex analytic ingredients are the
[Grace--Walsh--Szegő theorem](https://annals.math.princeton.edu/2009/170-1/p14)
and [Asano--Ruelle contraction](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n1-p16-p.pdf).
Using local zero-free regions with connected interpolation
is standard, e.g. [Zeros of Holant Problems](https://homepages.inf.ed.ac.uk/hguo/papers/roots.pdf).
The additions in this note are the explicit multiplicative
site budget, its application to the fixed physical residuals,
and the verified unequal-radius signed family. The analytic
tools themselves are not new.

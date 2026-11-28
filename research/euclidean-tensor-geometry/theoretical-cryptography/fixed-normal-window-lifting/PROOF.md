# Uniform lattice lifting in fixed-normal windows

Local integer relations need not remain local when support is truncated: cancellations against missing sites can force long moves. Nevertheless, fixed facet normals, with arbitrary independent offsets, guarantee one finite move list that works in every window. This includes vector-valued configurations and arbitrary finitely generated Laurent submodules, even when the observation quotient has torsion. An assertion covering all varying-normal windows would be false: for one fixed evaluation ideal, windows with varying normals can force exponentially large rounding error even while their inradii tend to infinity.

## 1. Statement

Fix positive integers \(m,s\) and an integer matrix \(A\in\mathbb Z^{m\times s}\) satisfying \(\{u\in\mathbb R^s:Au\le 0\}=\{0\}\). For each \(b\in\mathbb Z^m\) let \(W_b=\{u\in\mathbb Z^s:Au\le b\}\); these sets are finite and may be empty. Inequalities are componentwise. Let \(R=\mathbb Z[X_1^{\pm1},\ldots,X_s^{\pm1}]\), let \(k\ge1\), and fix an \(R\)-submodule \(L\subset R^k\). Write \(\mathbb Z[W]^k\) for arrays supported in \(W\); their residues are taken by the restriction of the quotient map \(R^k\to R^k/L\). Its integer kernel on \(W\) is \(L_W=L\cap\mathbb Z[W]^k\).

**Local window theorem.** There are a finite list of nonzero moves \(g_1,\ldots,g_t\in L\) and integer degrees \(b_i\), with \(\operatorname{supp}(g_i)\subseteq W_{b_i}\), such that for every \(b\)
\[
 L_{W_b}
  =\operatorname{span}_{\mathbb Z}
       \{X^v g_i:v\in\mathbb Z^s,\ Av+b_i\le b\}.              \tag{1}
\]
Each \(b_i\) can be taken as the coordinatewise maximum of \(Au\) over \(u\in\operatorname{supp}(g_i)\). Thus the allowability rule is exactly that the translate fits the window. Move lists are computable from finite Laurent generators of \(L\), but the preprocessing is not claimed polynomial if \(A,L,k\) are part of the input.

In channel \(\ell\) let
\[
 \tau_\ell=\frac12\sum_i\sum_{u\in\mathbb Z^s}
                |[X^u](g_i)_\ell|.
\]
For every \(a_0\in\mathbb Z[W_b]^k\) and every \(x\in a_0+\operatorname{span}_{\mathbb R}L_{W_b}\), there exists \(a\in a_0+L_{W_b}\) with
\[
       |a_{\ell,u}-x_{\ell,u}|\le\tau_\ell
                     \quad(\ell=1,\ldots,k,\ u\in W_b).        \tag{2}
\]
In particular, suppose the real affine space for a specified **integer residue class** meets an arbitrary coefficient box after insetting each channel on both sides by \(\tau_\ell\). Then that same class has an integer representative in the original box. A witness is computable in polynomial bit time for fixed \(A,L,k\), when the window sites, coefficient bounds and an integer class representative are explicit. The representative may be far outside the box. Equivalently the class can be specified in a computed finite-window Smith presentation, including its torsion coordinates. Infeasibility of the inset test does not imply infeasibility for the integer problem on the full box.

The statement is not a lattice-path or connectivity result under intermediate box constraints. It rounds one affine combination of many moves simultaneously. It does not take an exponentially large implicitly encoded window as an explicitly sized input.

## 2. The slack-graded module

Introduce nonnegative slack variables \(U=(U_1,\ldots,U_m)\) and put \(S=R[U_1,\ldots,U_m]\). Give its monomials the \(\mathbb Z^m\)-grading
\[
       \deg(X^vU^h)=Av+h,\qquad h\in\mathbb Z_{\ge0}^m,
\]
and give the \(k\) standard module generators degree zero. The homogeneous part \(S_b^k\) is isomorphic as an abelian group to \(\mathbb Z[W_b]^k\). The inverse to \(U=1\) on this part is the lift
\[
       \iota_b(f)=\sum_{u\in W_b}[X^u]f\,X^u U^{b-Au}.
\]
Define \(\mathcal L=\bigoplus_{b\in\mathbb Z^m}\iota_b(L_{W_b})\). It is an \(S\)-submodule of \(S^k\): multiplying a lift by \(X^vU^h\) changes the degree to \(b+Av+h\) and the Laurent vector to \(X^vf\), which belongs to \(L\); every shifted site still fits the new bounds. Since \(S\) is Noetherian by the Hilbert basis theorem and localization, \(\mathcal L\) is finitely generated. A finite generating set can be chosen homogeneous by taking the homogeneous components of any finite list. For homogeneous generators \(\iota_{b_i}(g_i)\), express a lift of degree \(b\) in terms of the generators then project the multipliers onto degree \(b-b_i\). A multiplier monomial must have \(h=b-b_i-Av\ge0\). Specializing \(U=1\) proves one inclusion of (1), and the support and module conditions prove the other.

If \(b_i'\) is the support maximum of \(g_i\), then \(b_i'\le b_i\) and \(\iota_{b_i}(g_i)=U^{b_i-b_i'}\iota_{b_i'}(g_i)\). Replacing the generator by this latter lift still generates: it lies in \(\mathcal L\) and the old generator is its monomial multiple. This normalization proves the stated exact fit rule.

For effectiveness, lift any given finite Laurent generators of \(L\) at their support maxima and let \(\mathcal L_0\) be the \(S\)-module they generate. Write \(U_*=U_1\cdots U_m\). Then
\[
                      \mathcal L=\mathcal L_0:U_*^\infty.     \tag{3}
\]
Indeed, in \(S[U_*^{-1}]\) the map \(X^v\mapsto X^vU^{-Av}\), \(U^h\mapsto U^h\) is an automorphism, and \(\iota_b(f)=U^b\phi(f)\). Under this automorphism the localized lifted module corresponds to the extension of \(L\) by independent Laurent \(U\) variables. Membership in that extension is coefficientwise membership in \(L\) when expanded in \(U\). In degree \(b\) the contraction to \(S^k\) is precisely \(\iota_b(L_{W_b})\); the contraction is graded and is the saturation in (3). This argument works over \(\mathbb Z\), without throwing away coefficient congruences. To compute it, represent the Laurent variables by extra inverse variables and the equations \(X_j X'_j-1\). Append a variable \(Y\) and the relations \((YU_*-1)e_\ell\) for the standard module vectors \(e_\ell\), along with those inverse-variable relations. Eliminate \(Y\) by an integer module standard basis and map the result to \(S^k\). This computes the contraction of the localization, equivalently (3). Split the resulting finite generating list into homogeneous components and normalize as above. Only effectiveness is intended for this compilation.

## 3. Exact lattice and constructive lifting

Let \(B\) have as columns the allowed moves in (1). Treat its rows as indexed by \((\ell,u)\); (1) says that its integer column lattice is exactly \(L_{W_b}\), not necessarily saturated. If \(x=a_0+Bc\) for a real coefficient vector \(c\), round each entry of \(c\) to a nearest integer to obtain \(a=a_0+B\operatorname{round}(c)\). At a given site in a given channel, each fixed term of a move can contribute from at most one translate of that move. Thus the row sum of absolute entries is at most \(2\tau_\ell\), proving (2). If a real point is specified to have the same real observation as this integral representative, their difference is in \(\operatorname{span}_{\mathbb R} L_{W_b}\) by tensoring the finite-window quotient sequence with \(\mathbb R\) (a flat \(\mathbb Z\)-module). Distinct torsion classes can therefore have the same real affine space. Nonetheless \(a-a_0=B\operatorname{round}(c)\) belongs to the actual integer kernel \(L_{W_b}\), and this preserves the chosen class, not just its image after tensoring.

With the window explicit, all candidate translates of one move can be listed using any one of its nonzero sites \(u_i\): the translation is \(u-u_i\) for some \(u\in W_b\). Test fit with the fixed normals or the explicit site list. At most \(t|W_b|\) columns occur, each of fixed support size. Solve
\[
          l_{\ell,u}+\tau_\ell\le(a_0+Bc)_{\ell,u}
                  \le h_{\ell,u}-\tau_\ell
\]
by exact rational linear programming. Standard rational feasibility provides a rational \(c\) of polynomial bit size if any real \(c\) exists. The construction remains polynomial in the explicit data even if the offsets or coordinates have large binary magnitudes. Smith normal form with transformations computes a presentation of \(\mathbb Z[W_b]^k/L_{W_b}\) and converts an input class in those coordinates to an integer \(a_0\). If \(W_b\) is empty or \(L_{W_b}=0\), this is the same assertion with a zero-column move matrix.

A rational shift-invariant observation with a specified rational Laurent kernel \(K\) also fits the theorem. Take integer multiples of its rational Laurent generators and let \(L'\) be their integer Laurent span. For each fixed \(W\), the rational span of \(L'_W\) equals \(K\cap\mathbb Q[W]^k\): clear denominators of a Laurent expression for any vector on the right. The permitted moves from \(L'\) therefore span the real kernel of that finite rational observation. Rounding by them preserves the observation exactly. An integer anchor for a target in the image lattice of an explicitly supplied finite rational observation matrix can be constructed by clearing its denominators and solving integer linear equations by normal form.

## 4. Examples and a limitation

**Exact extra moves.** In two variables fix normals permitting arbitrary lower and upper bounds on \(u\), \(v\) and \(u+v\). For \(L=(X-2,Y-2)\) the three integer moves \(X-2,Y-2,X-Y\) suffice in every such window. Indeed their allowed translates connect every site to a chosen bottom site of minimum \(u+v\): at any higher site one may take a coordinate step down inside the window (some coordinate exceeds its lower bound), and the bottom row is connected by diagonal moves. Use a tree with these parent steps. At a nonroot site the relation oriented toward its parent is its unit coordinate vector minus one or twice the parent's unit vector, depending on whether the sum is unchanged or drops by one. Eliminating leaves using the corresponding integer coefficients reduces any vector to a multiple of the root. Evaluation at \((2,2)\) forces the remaining coefficient to vanish precisely for the kernel, so these tree moves generate the integer kernel. This also proves it is \(L_{W_b}\), since the moves are in \(L\) and all vectors in \(L\) evaluate to zero. On the two sites \((0,1),(1,0)\), neither of the two originally supplied generators has any allowed translate. The diagonal move is indispensable there. The uniform margin for the three-move list is \(4\). Replacing \(L\) by \(2L\) doubles the moves and the margin; it preserves both evaluation and the coordinatewise residues modulo \(2\), so this is an explicit torsion example.

**No arbitrary-normal extension.** Fix instead \(L=(X-2,Y-1)\), whose quotient observation on the following windows is evaluation at \((2,1)\). Equality versus membership causes no issue: the evaluation kernel in the Laurent ring is exactly this ideal, via \(R/L\simeq\mathbb Z[1/2]\). Let \(j\ge2\) and take all integer points of the triangle
\[
      \operatorname{conv}\{(0,0),(j^2,0),(2j^2,j)\}.
\]
The inradius is at least \(j/6\): the area is \(j^3/2\) and the perimeter is at most \(6j^2\). The apex has weight \(T=2^{2j^2}\) under evaluation. On row \(v=0,\ldots,j-1\), the largest \(u\) is \(j^2+jv\), and all \(u\) are nonnegative. The sum \(S\) of the other weights satisfies
\[
       S<\sum_{v=0}^{j-1}2^{j^2+jv+1}
                \le 2^{2j^2-j+2}.
\]
The real array zero off the apex and equal to \(1/2\) there has an integer evaluation \(T/2\), achieved by an integer representative at the origin. Every integer array with that evaluation differs from it by at least \(T/(2S)>2^{j-3}\) in coefficient sup norm: the change at the apex has absolute weight at least \(T/2\), to be offset by the remaining coordinates. Thus the uniform covering assertion fails even for a fixed ideal and full-dimensional convex windows of growing inradius.

The box conclusion itself also fails with every fixed margin \(\tau\). Choose an even integer \(H>2\tau+1\) and put \(H/2\) at every site, with an extra \(1/2\) at the apex. This lies in the \(\tau\)-inset of \([0,H]^{W}\) and evaluates to an integer, hence has an integer residue representative at the origin. For an array in \([0,H]^W\) to match it integrally, other coordinates could offset the necessary apex change by at most \(HS/2\). Taking \(T>HS\) rules that out. The right-hand facet normals change with \(j\); this does not affect the fixed-normal theorem.

For comparison, a principal ideal is special: if a scalar Laurent product \(QA\) is supported in a lattice-convex window, the identity \(\operatorname{Newt}(QA)=\operatorname{Newt}(Q)+\operatorname{Newt}(A)\) ensures that every shift of \(Q\) contributed by a monomial of \(A\) fits the window. Hence the principal case directly has a uniform one-generator rounding margin for *arbitrary* lattice-convex windows. The counterexample concerns genuinely nonprincipal relations. In the general result the fixed normals and transformed generator list, rather than just the Euclidean thickness of the window, give the local support control.

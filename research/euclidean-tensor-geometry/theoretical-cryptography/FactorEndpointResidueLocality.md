# Gate-local low amplitude bits, and a physical-bias boundary
**Scope.** All-plus physical input, true perfect cubic-phase matchings, and full Hadamards between banks. This extracts low binary digits of the **integer path numerator after removing its exact common power of two**, not low digits of a floating approximation. The gate table of both original schedules satisfies the adjacent pair-linearity needed by the three-bit formula. The compact formula does not produce an archimedean probability estimate, as the exact pair below demonstrates.

## Sum local cubes before expanding Hadamard links
Fix a uniform Z or uniform X output label \(z\). With \(d\) banks let \(l=d-1\) for Z and \(l=d\) for X; this is the number of full cube layers in which the path variables are summed. For Z also retain the exterior sign of the actual final diagonal phase on \(z\). If \(l=0\), just this sign is the numerator. Write \(n=3m\) and \(B=ml\) for the number of summed cubes. The unnormalized signed path sum, without the exterior sign, is the integer \(S(z)\); [its exact common power of two](FactorCompleteBankOddSupport.md) is \(2^B\).

Make one vertex for each summed cube. Each internal Hadamard bilinear monomial is a link between the two corresponding physical wire positions in consecutive layers. Each last boundary bit \(z_w=1\) adds a half-link at that wire in the last internal cube. There are \(J=n(l-1)\) internal links and \(L=|z|\) half-links. Expand only these links as factors \(1-2M\), leaving the genuine cubic phase at each cube untouched. For a selected link set \(E\), let \(r_b\) count distinct positions touched at cube \(b\). Its exact cube sum with those positions pinned to 1 is
\[
               s_0=6,\qquad s_1=2,\qquad s_2=0,\qquad s_3=-1.
\]
Writing \(a_i(E)=|\{b:r_b=i\}|\), this gives
\[
 \frac{S(z)}{2^B}
  =3^B\sum_{E:a_2(E)=0}
      (-1)^{|E|+a_3(E)}3^{-(a_1(E)+a_3(E))}
             2^{\,|E|-a_3(E)}.
\]
All denominators on the right are odd. A saturated cube needs three incidences, and every link supplies at most two, so \(|E|-a_3(E)\ge |E|/3\). In particular, fewer than \(k\) binary places require only terms with at most \(3(k-1)\) selected links.

This observation has a fixed-parameter refinement for arbitrary complete-bank gate tables. Replace the last power \(2^{|E|-a_3}\) by a formal \(x^{|E|-a_3}\) in the sum, obtaining a partition polynomial \(F(x)\) with constant term 1. On any induced vertex subset \(T\) include only links with supported endpoints (half-links are local), and write \(F_T\). Truncate \(\log F_T\) below degree \(k\) over the rationals. Its Boolean Möbius transform on vertex subsets vanishes for disconnected supports by component factorization. At degree \(j\), each expanded product in the logarithm uses at most \(3j\) selected link occurrences, so its total vertex support is at most \(6j\); contributions with smaller support cancel in the Möbius transform of a larger one. Consequently only connected sets of at most \(6(k-1)\) vertices need be enumerated. The interaction multigraph has maximum incident degree at most six. Enumeration by bounded spanning walks and all induced subsets uses \(B\,2^{O(k)}\) choices, and each small local partition can be computed by enumerating \(2^{O(k)}\) link subsets. Up to the same parameter-dependent factors, truncated rational log, addition and exponential use bit lengths polynomial in \(k,\log B\): the degree-limited terms have odd denominator a power of 3 of size \(O(k)\) bits before log or exp, with ordinary factorial/log denominators of size polynomial in \(k\) in the intermediate expansions. Exact exponentiation returns the truncated partition polynomial with only odd denominators. Evaluate it at \(x=2\) modulo \(2^k\) and multiply by modular \(3^B\). This gives a \(B\,2^{O(k)}\operatorname{poly}(k,\log B)\) gate-defined algorithm for the low digits, independent of the amplitude array size. The verifier implements the following sharp closed \(k=3\) rule, not this general connected-set enumeration.

## Closed three-bit rule for pair-linear tables

Adjacent pair-linearity makes the graph of internal links simple, and time layering makes it bipartite. Let \(t_{b,i}\) be the number of available links at the \(i\)-th physical position of cube \(b\), including a half-link if present. Put
\[
 A=\sum_b\sum_{i<j}t_{b,i}t_{b,j},\qquad
 T=\sum_b\prod_{i=1}^3 t_{b,i}.
\]
Modulo eight, the exact digit rule is
\[
 \frac{S(z)}{2^B}\equiv
       3^B\left[1+6J+2L+4\left({J+L\choose2}-A+T\right)\right]
       \pmod 8 .
\]
The exterior sign for Z output is applied afterwards.

To see the enumerated cases, a single internal link contributes \(6\), and a single half-link contributes \(2\), after dividing by \(3^B\). A two-link set has no saturated cube; it contributes \(4\) unless it touches distinct positions at the same cube, in which case that cube makes the contribution zero. Simplicity ensures a pair is not counted twice in \(A\). Three links contribute only when they saturate exactly one cube; these are the stars counted by \(T\). Two saturated cubes would need three parallel links, which is forbidden. For four link selections, valuation below three would require at least two saturated cubes, but at most \(4+1\) incidences can reach two such cubes in a simple graph. For five links three saturated cubes require nine incidences, but can receive at most \(5+3\). For six links four saturated cubes would require all six links to run inside those four vertices, which is impossible in a simple bipartite graph (at most four links). Larger sets are excluded by the \(|E|/3\) bound. A saturated three-link star cannot invalidate another cube since its other endpoints are distinct.

Away from the last summed layer, the incidence counts \(t_{b,i}\) depend only on the time: 1 at the input layer and 2 away from either boundary. At the last summed layer \(t_{b,i}=1_{\{l>1\}}+z_{b,i}\). Thus after checking gate-table eligibility the entire \(2^n\)-point residue function is described by \(n,d\), the last summed matching, and the exterior phase for Z. No earlier matching arrangement enters the rule. One query costs \(O(n)\) elementary operations and does not evolve any amplitude.

For the frozen 15/16 and 18/10 gate tables, the uniform X version has \(J=225,162\), respectively. For labels \(0\), just the true target bit, the three bits in its last triple, and all ones, the residues are \((7,1,5,5)\) and \((1,7,3,1)\). These checks use only the gate tables and this formula. They are not an estimate of either benchmark's physical bias.

## Exact obstruction to interpreting these bits as a bias estimate

Take the nine-wire affine-plane grid, with directional matchings \(0,1,2,3\) for line equations with coefficients \((1,0),(0,1),(1,1),(1,2)\). The two four-bank programs
\[
                    (2,1,0,1)\quad\hbox{and}\quad(1,3,0,1)
\]
are both adjacent-pair-linear and use identical final two matchings. The normalized numerator functions therefore agree modulo eight **at every output label, in both Z and X**. Exact independent integer Hadamard calculations give the physical \(X_t\) biases at target \(t=4\):
\[
                       -13/512,\qquad 25/128 .
\]
Their difference is \(113/512>0.10\), even with opposite signs. No function of these common three-bit descriptions alone can estimate both to absolute error 0.05. This does not exclude combining higher bits or other gate information with the residue rule, and does not say that arbitrary fixed-color or general BQP computations are classically simulable or hard.

The script verifies all 512 labels in both bases for this exact pair and \(24{,}288\) integer-Walsh residue controls across 36 independent pair-linear programs. The frozen cases are checked gate-table-only; no full frozen simulation or speedup is claimed.

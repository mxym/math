# PromiseBQP-complete signed gaps on connected 3-uniform hypergraphs

A degree-three Boolean ANF may contain linear and quadratic terms. Here they can all be eliminated at the **same normalized gap scale**, without circuit annotations in the input. There is a polynomial-time recognizable class of connected simple 3-uniform hypergraphs of maximum vertex degree eight such that, for
\[
           F_H(x)=\bigoplus_{\{a,b,c\}\in E(H)} x_a x_b x_c,
  \qquad   A(H)=2^{-|V(H)|/2}\sum_x(-1)^{F_H(x)},
\]
it is PromiseBQP-complete to distinguish \(A(H)\le-1/3\) from \(A(H)\ge1/3\). Every named variable occurs and there are **no** lower-degree terms. The input is just the hypergraph. The recognizable class is a concrete restriction, not a claim that every 3-uniform hypergraph at this normalization is a quantum decision instance. The previous [connected cubic-matching result](FactorConnectedCubicGap.md) used maximum occurrence three and linear incidence but allowed lower degrees. Here the local pin clusters use repeated pairs, and neither the occurrence-three nor the incidence-linearity claim is retained.

## 1. A homogeneous neutral pin

Use the following balanced six-variable pure cubic, the type-A example of [Qu–Seberry–Pieprzyk, Section 3.2](https://documents.uow.edu.au/~jennie/WEBPDF/1999_08.pdf):
\[
 G(u_1,\ldots,u_6)=
        \bigoplus_{|I|=3}\prod_{i\in I}u_i
        +u_1u_2u_6+u_1u_3u_6+u_1u_4u_5
        +u_2u_3u_4+u_2u_3u_5+u_4u_5u_6 .
\]
That is, omit the six displayed triples from the complete three-uniform hypergraph. Each \(u_i\) occurs seven times. The counts of ones of \(G\), grouped by Hamming weight \(0,1,\ldots,6\), are \((0,0,0,14,12,6,0)\), so its gap is zero.

A port bit \(t\) and a leaf bit \(v\), both private to this gadget, give
\[
                P(t,u,v)=G(u)+t u_1u_6+t v u_4 .
\]
For fixed \(t=0\), summing over \(u,v\) gives zero. For fixed \(t=1\), summing over \(v\) imposes \(u_4=0\) with a factor two. On that restriction \(G(u)+u_1u_6\) is a five-variable sign polynomial with 12 ones: the four classes \((u_1,u_6)=(0,0),(0,1),(1,0),(1,1)\) have \(0,4,4,4\) ones among eight points each. Thus
\[
                     \sum_{u,v}(-1)^{P(t,u,v)}=16\,1[t=1].
                     \tag{1}
\]
Each used port, its leaf and its six internal vertices together add eight variables. The factor \(16\) is exactly \(2^{8/2}\), so this pin is **neutral at the target scale**. Pinning with an exponentially attenuating gadget would not preserve the promise; (1) prevents that.

## 2. Homogenizing the Boolean instances

Start with an accepted sparse bare ANF of the preceding connected-gap theorem. For each quadratic \(x y\), take a fresh private pin and replace the term by \(x y t\) together with that pin's internal \(P\). For each linear \(x\), use two fresh pins and replace the term by \(x t_1t_2\) together with the two internal polynomials. Keep every original cubic unmodified. No constant terms occur in the starting class. All variables in any new cubic are distinct, every new monomial has degree exactly three, and no duplicate monomial is produced.

By (1) the total gap is multiplied by \(16\) per pin, independently of the assignment of the original variables. The count of new variables is eight per pin, so the original normalized gap is unchanged **exactly**. The new hypergraph is connected: each former term becomes a cubic with the same one, two or three original vertices plus any private port vertices, and every internal vertex of each pin is connected to its port. The degrees of the original variables are unchanged and at most three. Each port has degree three, each leaf has degree one, and the six internal vertices have degree seven or eight because the two boundary monomials use the three distinct positions \(u_1,u_6,u_4\). Thus the degree bound is eight.

## 3. Recognizing and undoing pins without labels or advice

The following defines a bare hypergraph class with polynomial-time recognition. Require the input to be simple, connected and three-uniform, every vertex to occur, and the maximum degree to be at most eight. In the output above, vertices of degree at least seven are exactly the six internal vertices of each homogeneous pin. Use **all-high** hyperedges to form the components on the high-degree vertices. Require that every resulting component be a six-vertex copy of \(G\)'s support. For each component, require its complete list of other incident edges to have precisely the following arrangement, under some permutation of its six vertices:
\[
            \{t,u_1,u_6\},\qquad \{t,v,u_4\}.
\]
Here \(t,v\) are distinct low-degree vertices outside the component; \(v\) has total degree one, \(t\) has total degree three, and \(t\)'s one remaining edge is all-low. The two outside vertices are required to be private to their component in the role assignment. An edge involving high vertices of two different components cannot meet the complete-incident-edge test. These tests cost at most a fixed \(6!\) trials per component, not a joint search over all components. The roles of \(t,v\) are determined intrinsically by the edge with two high vertices and then the edge with one; any ambiguity in internal isomorphisms leaves the recovered external data unchanged.

Delete every private six-vertex component, its \(v\), and its \(t\), and replace each remaining all-low edge by its intersection with the surviving original vertex set. In this operation an edge may have zero, one, or two **ports** and correspondingly becomes a cubic, quadratic or singleton. Reject edges with three ports, duplicate recovered terms, or any leftover occurrence inconsistency. Require the resulting bare ANF to pass the complete recognizable class test of [FactorConnectedCubicGap.md](FactorConnectedCubicGap.md). Pins are automatically independent for summation: each private interior occurs only in the pin monomials, while the external port can occur only in its single designated all-low edge; multiple ports may legally appear in the same all-low edge.

On all accepted descriptions these checks prove the algebraic identity between normalized gaps before and after stripping. The construction of Section 2 always passes, so the earlier PromiseBQP-hardness reduction applies verbatim, preserving its thresholds. Conversely, on any accepted input strip its pins and run the prior reconstructed-circuit Hadamard test, giving PromiseBQP membership. Hence the class is complete under deterministic polynomial-time many-one reductions, using the hypergraph alone. A deterministic polynomial-time solver on the stated promise would imply \(\mathsf P=\mathsf{BQP}\); no such solver or general class separation is supplied.

## References and finite verification

The balanced pure cubic \(G\) is prior work, not a new Boolean-function example. The new use here is the two-term, exactly neutral port summation (1), plus the jointly recognizable bounded-degree conversion from the connected fixed-normalization class. Compare [Montanaro](https://doi.org/10.1088/1751-8121/aa565f) for the ordinary degree-three circuit representation and its circuit-width scale. Here it is essential to distinguish the bare homogeneous decision promise from an exact-counting reduction or an exponentially small normalized signal.

Run `python3 verify_factor_homogeneous_cubic_gap.py` in ordinary mode. The checker enumerates the local 8-bit truth table, recognizes randomly relabeled gadget clusters, verifies rejection of malformed clusters, and compares several exact finite signed gap ratios with an independent variable-elimination calculation. The use of the previous note for the final recognized core test is explicit rather than attributed to the finite checker.

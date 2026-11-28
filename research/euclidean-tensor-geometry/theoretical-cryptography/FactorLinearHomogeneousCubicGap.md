# Linear 3-uniform PromiseBQP-complete signed gaps at maximum degree five

There is a polynomial-time recognizable class of **connected, linear, simple 3-uniform hypergraphs of maximum degree five** on which the following bare input promise problem is PromiseBQP-complete under deterministic polynomial-time many-one reductions:
\[
   A(H)= 2^{-|V(H)|/2}\sum_{x\in\mathbb F_2^{V(H)}}
                  (-1)^{\,\bigoplus_{e\in E(H)}\prod_{v\in e}x_v},
      \qquad A(H)\le-1/3\ \text{versus}\ A(H)\ge1/3 .
\]
Here linear means that distinct edges have at most one common vertex. No phase signs on edges, lower-degree terms, wire metadata, or normalization advice are part of the input. This simultaneously restores linear incidence and improves the degree-eight bound of the [previous homogeneous reduction](FactorHomogeneousCubicGap.md). It does not claim occurrence three or membership for arbitrary hypergraphs.

## 1. A 16-variable neutral pin with linear incidence

Let \(Q(x)\) be the sum of the twelve line monomials of the affine plane \(\mathbb F_3^2\), with one Boolean variable on each of its nine points. Its hypergraph is linear and each point has degree four. Mark two distinct points \(r=(0,0)\), \(i=(1,0)\). For fixed bits \(x_r,x_i\), the signed plane sums are
\[
        \begin{array}{c|rr}
          &x_i=0&x_i=1\\ \hline
     x_r=0&40&-8\\
     x_r=1&-8&-40
        \end{array} .
        \tag{1}
\]
For clarity, a direct finite calculation is: label a point by \(a+3b\) for \((a,b)\in\{0,1,2\}^2\); loop over the 512 Boolean words and over the triples of distinct points. Include a triple precisely when both coordinate sums are zero modulo three. Start each word's sign at one, negate it once for each included triple having all three bits one, and accumulate into the table indexed by the first two bits. This uses exactly the twelve affine lines (the third point on the line through two points is their negative sum). In particular \({\rm gap}(Q)=-16\), its \(x_r=0,1\) slices have gaps \(32,-48\), and the \(x_r=0\) slice weighted by \((-1)^{x_i}\) has gap \(48\).

Introduce four distinct private bits \(a,b,c,d\) and put
\[
              G=Q+x_rab+acd .
\]
At \(x_r=0\) the gap summed over \(a,b,c,d\) is \(12\): it is two times the three-bit monomial gap six. At \(x_r=1\) summing over \(b\) forces \(a=0\), giving \(8\). Thus \({\rm gap}(G)=32\cdot12-48\cdot8=0\).

Introduce a port \(t\) and two leaf bits \(h_1,h_2\), all distinct and private. Let
\[
        P=G+t x_i a+t h_1 c+t h_2 d .
        \tag{2}
\]
At \(t=0\) its interior sum is four times \({\rm gap}(G)=0\). At \(t=1\), summing over \(h_1,h_2\) forces \(c=d=0\) with factor four. The remaining sum on the plane and \(a,b\) is
\[
  \sum_{x,a,b}(-1)^{Q(x)+x_rab+x_i a}
    =2\,{\rm gap}(Q)+2\sum_{x:x_r=0}(-1)^{Q(x)+x_i}
    = -32+96=64 .
\]
Here the \(a=0\) and \(a=1\) terms are separated, and summation over \(b\) in the latter forces \(x_r=0\). We have proved
\[
               \sum_{x,a,b,c,d,h_1,h_2} (-1)^{P}
                      =256\,1[t=1].                 \tag{3}
\]
There are sixteen new vertices including the port; \(256=2^{16/2}\) is precisely neutral for the normalized gap.

The fifteen interior variables and port have the following structural roles. Only the two distinct marked plane vertices gain an edge and become degree five. The five added edges in (2) outside the plane meet only in singletons: \(x_r\ne x_i\); the branch edges meet in \(a\); the three edges involving \(t\) have other vertices all different. In particular all edges form a **linear** 3-uniform support. The port occurs three times in (2); use it only once externally, bringing its degree to four. The degrees of \(a,b,c,d,h_1,h_2\) are respectively \(3,1,2,2,1,1\). This uses no lower-degree polynomial.

## 2. Exact reduction and attached form

Start with the [bare connected cubic-matching class](FactorConnectedCubicGap.md), whose normalized signed-gap problem is PromiseBQP-complete, whose support is linear, and whose variable occurrences are at most three. Replace each quadratic \(xy\) by \(xyt\) and a private pin (2). Replace each singleton \(x\) by \(xt_1t_2\) and two private pins. Keep every original cubic. There are no constants to replace. In the identity obtained by summing over every private vertex, (3) forces all ports to one and multiplies the unnormalized gap by \(256\) per pin; each pin's sixteen variables cancel that factor in \(A(H)\). Therefore the normalized value of the new hypergraph equals the old value exactly and the same constant promise gap applies.

The new hypergraph is connected because the original terms still connect the same original vertices and every pin attaches to its exterior term. Linear incidence between distinct exterior edges follows from the old linearity together with the privacy of the ports. An exterior edge meets any pin edge only at that pin's port, and internal edges in one pin are linear by Section 1. Original vertex degrees are preserved (at most three); the largest new degree is five.

## 3. Bare recognition, no pin map supplied

Take the following class. First check simple, connected, linear 3-uniform input, all vertices occurring and maximum degree at most five. Call vertices of degree at least four **high**. In a constructed input, the subhypergraph of all-high edges consists of disjoint nine-vertex affine plane clusters and isolated high ports. Indeed every non-plane edge of a pin has a low vertex, as does each exterior edge (at most two ports occur). Require exactly that pattern, as recognized by constant-size isomorphism tests for the affine plane clusters.

For each plane require exactly two boundary edges. One must have the shape \(\{r,a,b\}\) with two low outside vertices, the other \(\{i,t,a\}\) with a common low outside vertex \(a\), a high singleton outside vertex \(t\), and a plane vertex \(i\ne r\). These roles are determined by the shapes: in particular \(t\) is outside the plane and isolated in the all-high subhypergraph. Require \(a\) to have just one remaining edge \(\{a,c,d\}\), with distinct low \(c,d\); \(b\) has no remaining edge. Require \(c,d\) each to have just one remaining edge, respectively \(\{t,h_1,c\},\{t,h_2,d\}\), with \(h_1,h_2\) low leaves. The degrees of these named vertices are the stated ones. Require all seven vertices outside the plane in this list to be distinct within each gadget and all private to its role assignment across different gadgets. Require each high singleton to be used as a port, with exactly one further incidence after the three pin edges have been recognized. Apart from port exterior incidences, every private vertex has its full incidence list prescribed. The mark \(r,i\) is compatible with (1): the affine group of the plane acts transitively on ordered distinct anchor pairs, or a fixed finite isomorphism test can require the two marks explicitly.

Edges remaining after taking out all pin-internal edges are the exterior hyperedges; they may involve ports and surviving original vertices. Delete the ports from these edges. Require no empty image, no duplicate image, and that the recovered terms on the surviving vertices pass the entire recognized [connected bare cubic-gap class](FactorConnectedCubicGap.md). This is a polynomial-time test. Even trying every affine plane isomorphism on nine vertices is a fixed overhead per component; the boundary patterns identify all outside roles before that finite test, up to permuting the two leaf branches, which has no effect on recovery. Two ports can share their prescribed exterior edge, corresponding to a recovered singleton.

Every construction in Section 2 passes these tests. Conversely every accepted input has exactly the private pin summations in (3), so its normalized gap equals that of the recovered recognized polynomial. The earlier Hadamard-test membership therefore applies directly on the recovered circuit, and the reduction in Section 2 gives PromiseBQP-hardness in the other direction. This establishes both sides for the bare class. It does not exhibit a deterministic classical algorithm or solve P versus BQP.

## Verification and scope

The only numerical table is on the nine-point affine plane, with a 512-word exact calculation described above. The normal companion replay restates the local graph, counts all \(2^{16}\) assignments, strips random relabelings of independent examples and computes their raw gaps by integer factor elimination. It also rejects deliberately damaged branches. The reduction is at the same \(2^{|V|/2}\) scale throughout. This is a local homogeneous pin construction, not a claim of priority for signed-gap hardness or the affine plane.

Run `python3 verify_factor_linear_homogeneous_cubic_gap.py` in ordinary mode, with the earlier connected-gap checker available on the same module path.

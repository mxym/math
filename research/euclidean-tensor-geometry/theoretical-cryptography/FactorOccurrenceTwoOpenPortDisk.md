# An open-port disk obstruction to local occurrence-two simulation

The [relative gap scheme at variable occurrence two](FactorOccurrenceTwoGapSign.md) would give a deterministic classical simulation if the [PromiseBQP-complete occurrence-three gaps](FactorConnectedCubicGap.md) had a uniform gap-preserving reduction of the right kind. We rule out a natural local version of that reduction, even with approximate gadgets and no bound on their size: a real occurrence-two monomial-phase network cannot replace a ternary copy tensor, or a diagonal CCZ gate with separate input and output ports, by a scalar multiple of its full boundary table. The proof yields an open-boundary disk theorem, not merely a sign property of the closed gap.

## 1. Statement

A gadget on \(p\) distinct external bits \(x_1,\ldots,x_p\) has signature
\[
                  S(x)=\sum_y (-1)^{F(x,y)}
\]
for an explicit real Boolean monomial phase \(F\): its terms are square-free products of bits with coefficients in \(\mathbb F_2\), of any arity. Every internal bit \(y\) occurs at most twice and every external bit \(x_j\) at most once. This leaves one incidence at each external bit for the environment. A scalar global normalization is irrelevant. Write the polynomial obtained on attaching external vectors \((1,z_j)\) as
\[
                  P_S(z)=\sum_x S(x)\prod_j z_j^{x_j},
                 \qquad {\cal D}=\{z:|z-1|<\sqrt2\}.
\]
If \(S\ne0\), the polynomial is a product of separated single-port linear factors and a polynomial nonzero throughout \({\cal D}\) on its remaining ports. In particular, if the flattening of \(S\) across **each** single port has rank two, then \(P_S\) is nonzero throughout \({\cal D}^p\). The disk radius cannot be made larger in the latter assertion: a two-port copy implemented by two Hadamard sign matrices has polynomial \(2(1+z_1z_2)\), with a zero at \(z_1=z_2=i\).

There are two robust consequences. No such signature and nonzero scalar \(\lambda\in\mathbb C\) satisfy
\[
                        \sum_x |S(x)/\lambda-T(x)|\ \le\ \tfrac14      \tag{1}
\]
for any of the following targets:

* A copy of arity \(p\ge3\), \(T(x)=\mathbf1[x_1=\cdots=x_p]\).
* A diagonal gate with \(2r\) ports, \(1\le r\le3\), and
  \(T(a,b)=\mathbf1[a=b](-1)^{a_1\cdots a_r}\) for \(a,b\in\{0,1\}^r\).
  The \(r=3\) case is the complete CCZ boundary tensor.

The norm in (1) is the ordinary unweighted sum of table entry errors, with the displayed target normalized to nonzero entries of magnitude one.

## 2. Exact reduction with ports retained

Each variable is an edge between its two incident monomial nodes, a free end if used once internally, or a port if it is retained. Unused ports give the detached factor \(1+z_j\), and unused internal bits contribute two. Constant terms contribute a common sign. The arity-two tensor and the arity-one vector are
\[
    K=\begin{pmatrix}1&1\\1&-1\end{pmatrix},
       \qquad \xi=(1,-1)^{\mathsf T}.
\]
A free end carries \(\mathbf1=(1,1)^{\mathsf T}\). A component with no monomial of arity at least three is a path or cycle. With zero ports it is scalar; with one port it gives a separated linear factor. With two ports, \(K^2=2I\) reduces it to \(I\) or \(K\) up to scalar. The associated polynomials \(1+zw\) and \(1+z+w-zw\) are zero-free for \((z,w)\in{\cal D}^2\): for the second, a zero would require \((z-1)(w-1)=2\). For the first, \(w=-1/z\) would require \(|z|^2-2\Re z-1>0\), contradicting \(z\in{\cal D}\).

At each node of arity \(r\ge3\) use the decomposition
\[
                  u^{\otimes r}-2v^{\otimes r},\qquad
                  u=(1,1)^{\mathsf T},\quad v=(0,1)^{\mathsf T}.
\]
The selector at this node has raw weights \(1,-2\). An internal chain linking two such nodes is, up to positive powers of two, an \(I\) or a \(K\) connector. In selector coordinates the connectors are
\[
                M=\begin{pmatrix}2&1\\1&1\end{pmatrix},
                \qquad J=\begin{pmatrix}2&0\\0&-1\end{pmatrix}.
\]
For a chain to a fixed end, \(K\mathbf1=2(1,0)^{\mathsf T}\), \(K\xi=2(0,1)^{\mathsf T}\), so the possible selector vectors, up to positive constants, are \((2,1),(1,0),(0,-1),(1,1)\). In particular the only unpinned changes in raw activity attenuate by \(1/2\) or do nothing. Contract each \(J\)-connected group to one selector. For an unpinned group with \(n\) original high-arity nodes, \(h\) internal \(J\) edges, and \(i\) internal \(M\) edges, its non-port activity (weight of one relative to weight of zero) is
\[
                   r=(-2)^n(-1/2)^h2^{-i-b}
\]
where \(b\ge0\) counts the attenuations due to fixed-end factors. Since \(h\ge n-1\) (also with parallel edges and loops), \(r\) is a signed power of two with
\[
                       |r|\le2,\qquad |r|=2\ \Rightarrow\ r=-2 .      \tag{2}
\]
If contradictory pins occur, \(S=0\). Otherwise remove pinned groups; each attached port now gives a separated single-port factor, each \(M\) loop or edge to a pinned zero further attenuates a surviving activity by \(1/2\), and an edge to a pinned one leaves it unchanged. Factor known nonzero scalars. Any subsequently created \(M\) loop is treated in the same way.

An external chain ending in \((1,z)\) gives selector factors \((1+z,z)\) for even parity and \((2,1-z)\) for odd parity, up to a scalar independent of \(z\). On \({\cal D}\) their zero-selector entries are nonzero and both activity multipliers
\[
                   \rho_0(z)=\frac{z}{1+z},\qquad
                   \rho_1(z)=\frac{1-z}{2}
\]
have modulus strictly less than \(2^{-1/2}\). Indeed \(2|z|^2<|1+z|^2\) is exactly the disk condition, and the second bound is literal.

Peel a surviving selector of activity \(-2\) and internal degree at most two **only if it has no ports**. Isolated portless selectors of any activity can be removed as scalars, with exact zero detection. The degree-one and degree-two identities are
\[
 M(1,-2)^{\mathsf T}=(0,-1)^{\mathsf T},\qquad
 M\operatorname{diag}(1,-2)M=\operatorname{diag}(2,-1).
\]
Thus degree one pins its neighbor to one, giving any neighbor ports as separated factors. Degree two merges two different neighbors, transferring all their remaining ports and multiplying their raw activities by each other and by \(-1/2\). With the same neighbor at both incidences, multiply its single activity by \(-1/2\) instead. All updates preserve (2): a product of two activities has magnitude four only when both are \(-2\), and the factor \(-1/2\) then gives \(-2\). The equalities are exact and do not depend on any port values. The procedure terminates because it removes vertices. If an isolated vertex with exactly one port remains, factor it out as a single-port polynomial. This does not affect any other vertex. An identically zero factor makes \(S=0\).

## 3. The disk of the residual network

Let \(d_v\) be the internal degree (including parallel edge multiplicities), \(k_v\) the number of remaining ports, and \(r_v\) the real raw activity of a residual selector vertex. The edge identity
\[
    M(a,b)=2\,2^{-(a+b)/2}\,\beta^{|a-b|},\qquad \beta=2^{-1/2}
\]
puts its residual partition polynomial, up to nonzero scalars and the selector-zero port entries already factored above, into the ferromagnetic cut form
\[
      \sum_{A\subseteq V}\beta^{|\partial A|}\prod_{v\in A}t_v,
         \qquad t_v=r_v2^{-d_v/2}\prod_{j\text{ at }v}\rho_{\mathrm{parity}(j)}(z_j).
             \tag{3}
\]
If \(k_v=0\), either \(d_v\ge1\) and \(|r_v|\le1\), or \(d_v\ge3\) and \(r_v=-2\), so \(|t_v|<1\). If \(k_v\ge1\), then \(d_v+k_v\ge2\) after the isolation step, and \(|t_v|<2\cdot2^{-(d_v+k_v)/2}\le1\). The strictness here uses the open disk. In particular no hypothesis on the number of surviving ports or merged degrees is needed.

For completeness, the multivariate disk property in (3) follows by an elementary form of [Asano–Ruelle contraction](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B31%5D.pdf). Each edge is \(1+\beta z+\beta w+zw\), zero-free for \(|z|,|w|<1\), since \(|1+\beta z|^2-|\beta+z|^2=(1-\beta^2)(1-|z|^2)>0\). If \(A+Bz+Cw+Dzw\) is nonzero in this bidisk, then \(|C+Dz|\le |A+Bz|\) there, and the analogous inequality holds with \(z,w\) exchanged. Integrating squares on a circle of radius tending to one and adding the inequalities gives \(|D|\le|A|\) with \(A\ne0\). Hence the contraction \(A+Du\) is zero-free for \(|u|<1\). Apply this with all other variables fixed in their disks. Start with independent per-incidence edge variables, and repeatedly contract the copies at each vertex so that either all or none are chosen. The remaining polynomial is (3); degree-zero vertices contribute \(1+t_v\). This proves the disk assertion after multiplying back the nonvanishing port-zero factors. A separated port factor forces a rank-at-most-one flattening at that port, proving the claimed rank-two specialization.

## 4. Why the two target tensors fail, even approximately

For ternary copy the port polynomial is \(1+z_1z_2z_3\). On putting all \(z_j=z\), it has a root \(z_*=\exp(i\pi/3)\) at distance one from the disk center. For more than three copy ports, set the others to \(z_j=1\) (sum out the corresponding bits). This is again an occurrence-two gadget, and the sum of absolute entry errors cannot increase. It gives exactly ternary copy for the target. Every single-port flattening of ternary copy has a \(2\)-by-\(2\) identity submatrix. Under (1) the two diagonal magnitudes are at least \(3/4\), and the off-diagonal magnitudes at most \(1/4\), so each such minor stays nonsingular. Thus the candidate must be zero-free on the disk by Section 3. But on \(|z-z_*|=1/4\),
\[
             |1+z^3|\ \ge\ \tfrac14(\sqrt3-\tfrac14)^2\
                        >\ \tfrac14(5/4)^3
           \ \ge\ |P_{S/\lambda}(z,z,z)-(1+z^3)| .
\]
This circle and its interior lie in \({\cal D}\). The last inequality follows from (1) and \(|z|\le5/4\). By Rouché's theorem the approximating polynomial must have a root inside, a contradiction.

For a diagonal \(r\)-bit gate, every single-port flattening also has a nonsingular \(2\)-by-\(2\) minor stable under (1): set all other pairs of bits to zero and vary this port and its matched partner. The target minor has diagonal entries of magnitude one and off-diagonal entries zero, including \(r=1\). With every port variable equal to a real \(t\), the target polynomial is
\[
                       (1+t^2)^r-2t^{2r}.
\]
At \(t=0\) it is one; at \(t=9/4\) it is less than \(-t^{2r}/4\) because \(4\cdot97^3<7\cdot81^3\) and \(1\le r\le3\). The whole interval is in \({\cal D}\). Thus the real part of \(P_{S/\lambda}\) changes sign along this interval by (1). The table of \(S\) is real, and its polynomial along this interval is real; multiplication by the one complex scalar \(\lambda^{-1}\) only rotates its range. The sign change in the real part then forces a zero of \(P_{S/\lambda}\) itself, again a contradiction.

## Scope

The closed signed-gap algorithm already uses the selector algebra and ferromagnetic disk property. The extra ingredient is the two port ratios with the **same physical disk** and peeling without substituting the ports. The model uses ordinary monomial signs and the same physical basis at the external incidences. It does not cover arbitrary complex gate tensors, a change of output representation, a nonlocal compilation of a whole circuit, or cancellation that preserves only one specified final readout rather than the whole local boundary table. In particular the obstruction is not a lower bound against solving the PromiseBQP-complete gap family in another way and does not decide \(\mathsf{P}\) versus \(\mathsf{BQP}\).

Run the companion Python script in ordinary mode for exact checks of the boundary ratios, selector identities, peeling with retained ports and diagonal witnesses.

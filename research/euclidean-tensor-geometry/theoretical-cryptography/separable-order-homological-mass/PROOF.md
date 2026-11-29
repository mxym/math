# Congruence classes and finite masses for representations of separable orders

Let \(\mathcal O\) be a complete discrete valuation ring with uniformizer \(\pi\), residue field \(k\) of cardinality \(q<\infty\), and fraction field \(K\). Let \(A,M\) be unital associative \(\mathcal O\)-algebras, free of positive finite ranks over \(\mathcal O\), with \(A_K\) a separable \(K\)-algebra. No separability condition is imposed on the target \(M\), or on the special fibre of \(A\). The matrix case is \(M=M_n(\mathcal O)\). Write \(\bar M=M/\pi M\), \(m=\operatorname{rank}_{\mathcal O}M\), and let \(\mathcal R_L\) be the set of **unital** \((\mathcal O/\pi^L)\)-algebra homomorphisms \(A/\pi^LA\to M/\pi^LM\). Similarity means conjugation by units of the target algebra.

Define \(D\) to be the least nonnegative integer for which there is a tensor
\[
 \mathcal E=\sum_i x_i\otimes y_i\in A_K\otimes_K A_K,\quad
 a\mathcal E=\mathcal E a,\quad \sum_i x_i y_i=1,\quad
 \pi^D\mathcal E\in A\otimes_\mathcal O A.
 \tag{1}
\]
Here the left action multiplies the first factor and the right action multiplies the second. In estimates one may always express \(\pi^D\mathcal E\) as a sum of pure integral tensors and take the single factor \(\pi^{-D}\) outside. Such a tensor exists by separability. Equivalently \(\pi^D\) generates the scalar ideal of the integral centralizing tensors under multiplication, the scalar Higman ideal (compare UPSTREAM.md). Only this elementary form of the ideal is needed.

For an exact unital representation \(\tau:A\to M\) let \(\mathfrak c_\tau=\{U\in M:[U,\tau(A)]=0\}\), let \(\bar{\mathfrak c}_\tau=\mathfrak c_\tau/\pi\mathfrak c_\tau\) as a subalgebra of \(\bar M\), put \(d_\tau=\operatorname{rank}_\mathcal O\mathfrak c_\tau\) and \(t_\tau=m-d_\tau\). Give \(M\) its \(\tau\)-bimodule structure and define
\[
 H_\tau^i=HH_\mathcal O^i(A,M_\tau),\qquad s_i(\tau)=\operatorname{length}_\mathcal O H_\tau^i\quad(i=1,2).
\]
These cohomology groups are finite and killed by \(\pi^D\), as proved below. Write \(g_M=|\bar M^\times|\) (in the matrix case this is \(|\mathrm{GL}_n(k)|\)).

**Theorem.** The exact integral similarity classes \([\tau]\) form a finite set. For every \(L>2D\),
\[
 |\mathcal R_L|=\sum_{[\tau]}\frac{g_M}{|\bar{\mathfrak c}_\tau^\times|}
            q^{(L-1)t_\tau+s_2(\tau)-s_1(\tau)} .
 \tag{2}
\]
The natural class partition in (2) assigns a modular representation the integral type of any exact representation congruent to it modulo \(\pi^{D+1}\). If \(L>2D\) and also \(L\ge3D\), the full finite-ring similarity classes are
\[
 \mathcal R_L/(M/\pi^LM)^\times
 \ \cong\ \coprod_{[\tau]} \mathfrak c_\tau^\times\backslash H_\tau^2 .
 \tag{3}
\]
The finite action on \(H_\tau^2\) is by conjugation of coefficient matrices. An orbit \(B\subset H_\tau^2\) corresponds to exactly
\[
      \frac{g_M}{|\bar{\mathfrak c}_\tau^\times|}
        q^{(L-1)t_\tau-s_1(\tau)}\,|B|
 \tag{4}
\]
actual representations, not just a weighted quotient. Between levels in the range of (3), reduction by one level is multiplication by \(\pi\) on the orbit labels. Thus the stabilized number of classes does not mean the reduction maps are bijections: each integral class is the zero label, and every label becomes zero after at most \(D\) reductions within the stable range. For (2) the strict uniform cutoff \(L>2D\) cannot in general be weakened to \(L\ge2D\).

All class parameters in (2)–(4) are determined at finite depth independently of \(L\). This is not an efficient enumeration or bit-polynomial claim in \(D,\operatorname{rank} A,\operatorname{rank}M\).

## 1. Integral Hochschild bounds

Use two elementary unit facts throughout. A lift of a unit modulo \(\pi\) is a unit, both in \(M\) and in any of its finite truncations, by the geometric inverse of an element congruent to one modulo \(\pi\), applied on the left and right. The reduction on units is therefore surjective and \(|(M/\pi^jM)^\times|=g_Mq^{(j-1)m}\). Also an element of a unital finite-dimensional \(k\)-subalgebra of \(\bar M\) is invertible there if it is invertible in \(\bar M\): its inverse is a polynomial in that element, by Cayley–Hamilton applied to left multiplication on \(\bar M\).

The unit of \(A\) is primitive in its free \(\mathcal O\)-module. Otherwise \(1=\pi a\) would imply \(A=\pi A\), which is impossible for a nonzero free module. Put \(A'=A/\mathcal O1\), also free. Use the normalized cochains
\[
 C^r=\operatorname{Hom}_\mathcal O((A')^{\otimes r},M)\quad (r\ge1),\qquad C^0=M.
\]
These are equivalently cochains on \(A\) vanishing whenever one argument is 1. The usual differential is
\[
 \begin{split}
 (d^r f)(a_1,\ldots,a_{r+1})={}&
  \tau(a_1)f(a_2,\ldots,a_{r+1})+
  \sum_{j=1}^r(-1)^j f(a_1,\ldots,a_ja_{j+1},\ldots,a_{r+1})\\
 &+(-1)^{r+1}f(a_1,\ldots,a_r)\tau(a_{r+1}),
 \end{split}
\]
so \(d^0U(a)=\tau(a)U-U\tau(a)\). The cohomology of this normalized complex is \(H_\tau^\bullet\). In rational coefficients let
\[
 (h_r f)(a_1,\ldots,a_{r-1})=\sum_i\tau(x_i)f(y_i,a_1,\ldots,a_{r-1}),\qquad r\ge1 .
\]
Then \(d^{r-1}h_r+h_{r+1}d^r=1\) for \(r\ge1\). In the expansion the first term of \(h_{r+1}d^r\) is \(f\) by \(\sum x_i y_i=1\). Its second cancels the first term of \(d^{r-1}h_r\) by \(a\mathcal E=\mathcal E a\); all interior and final terms cancel in pairs. This also shows exactness of all positive degrees after inverting \(\pi\). Each \(\pi^D h_r\) is integral, so \(\pi^D\) kills the positive integral cohomology.

For any \(r\ge0\) the saturation of \(\operatorname{im}d^r\) in \(C^{r+1}\) is therefore \(\ker d^{r+1}\) (the latter is saturated, and they agree over \(K\)). Its quotient by \(\operatorname{im}d^r\) is \(H_\tau^{r+1}\). Consequently every nonzero Smith exponent of \(d^r\) is at most \(D\), and their sum is the length of \(H_\tau^{r+1}\). In particular the first two sums are \(s_1,s_2\); \(\ker d^0=\mathfrak c_\tau\) is saturated and \(\operatorname{rank} d^0=t_\tau\).

We also need integral conjugacy determination. If \(\tau,\upsilon\) are exact unital representations agreeing modulo \(\pi^j\), define \(P=\sum_i\tau(x_i)\upsilon(y_i)\). The tensor identity gives \(\tau(a)P=P\upsilon(a)\), and comparison with \(\sum_i\tau(x_i)\tau(y_i)=I\) gives \(P\equiv I\bmod\pi^{j-D}\). For \(j>D\) it is integral invertible. An invertible modular conjugator can first be lifted to \(M^\times\), so congruence similarity at \(D+1\) already determines integral similarity. This is the Maranda–Higman lifting mechanism, included explicitly to track precision. Since \(k\) is finite, integral classes are finite.

## 2. Repair of an approximately multiplicative map

Every modular unital representation has an integral lift as an \(\mathcal O\)-linear unital map \(\rho:A\to M\), by lifting a basis containing \(1\). For such a linear map, write \(E_\rho(a,b)=\rho(a)\rho(b)-\rho(ab)\), and measure the depth of a cochain by the least valuation of its entries on a free basis (equivalently the largest integer \(r\) for which all its values lie in \(\pi^rM\)). Suppose the defect depth is at least the integer \(r>2D\). There is an exact integral unital representation differing from \(\rho\) by a cochain of depth at least \(r-D\).

Here is the correction with no assumption of exact commuting or exact multiplicativity at the start. Define
\[
 z(a)=\sum_i\rho(x_i)E_\rho(y_i,a).
\]
It is normalized (\(z(1)=0\)) and has depth at least \(r-D\) by (1). Let \(d_\rho\) be the displayed degree-one differential with \(\rho\) in place of \(\tau\), without asserting that it forms a complex. Associativity alone gives the exact identity
\[
 \rho(a)E_\rho(b,c)-E_\rho(ab,c)+E_\rho(a,bc)-E_\rho(a,b)\rho(c)=0.
\]
In \(d_\rho z(a,b)\), substitute this identity for the terms containing \(E_\rho(y_i,ab)\). The tensor identity cancels all the terms with \(\rho(ax_i)\) against those with \(E_\rho(y_i a,b)\). The result is
\[
 d_\rho z(a,b)=E_\rho(a,b)
       +\sum_i E_\rho(x_i,y_i)E_\rho(a,b)
       +\sum_i E_\rho(a,x_i)E_\rho(y_i,b).
 \tag{5}
\]
For example the first two terms come from \(\sum_i\rho(x_i)\rho(y_i)=I+\sum_i E_\rho(x_i,y_i)\), where the unit sum is exact by linearity. The two error sums use the tensor only once and have depth at least \(2r-D\). The new normalized defect of \(\rho-z\) is \(E_\rho-d_\rho z+z(a)z(b)\), of depth at least \(2(r-D)\). Iterate: \(r\mapsto 2(r-D)\) grows, increments go to zero, and the first lower bound \(r-D\) on distance to the starting map is preserved in the limit. Completeness gives the claim. In particular every \(L>2D\) representation has an exact integral center modulo \(\pi^{L-D}\), not necessarily a lift of the entire level-\(L\) representation.

## 3. Bijection on one residue ball

Let \(j=D+1\). The deep representations, lifted as linear maps, lie in the disjoint \(\pi^j C^1\)-balls about the exact reductions at level \(j\), by Section 2. Fix a center \(\tau\) for such a ball. Write \(T_\tau=\ker d^1\subset C^1\) and fix an \(\mathcal O\)-linear complement \(S\), possible because \(\ker d^1\) is saturated. Choose also an integral complement \(J\) to \(\mathfrak c_\tau\) in \(M\). For \(w\in\pi^j T_\tau\) let \(u=u(w)\in J\otimes K\) be the unique solution of
\[
                   [u,\tau(\cdot)]=w .
\]
The signs differ from \(d^0\), without changing its Smith form. By Section 1 the solution is integral of depth at least \(v(w)-D\), and likewise \(v(u(w)-u(w'))\ge v(w-w')-D\). In particular \(I+u\) is invertible.

On pairs \((w,x)\in\pi^jT_\tau\oplus\pi^j S\) consider
\[
            \Psi(w,x)=(I+u)(\tau+x)(I+u)^{-1}.
 \tag{6}
\]
Its difference from \(\tau+w+x\) is
\[
       w\big((I+u)^{-1}-I\big)+[u,x](I+u)^{-1}.
 \tag{7}
\]
Use the additive integral basis \(C^1=T_\tau\oplus S\). The deviation (7) increases the valuation of differences by at least \(j-D>0\): the inverse difference satisfies the same depth bound as \(u-u'\), multiplication by \(x\) or \(w\) gains depth \(j\), and both \(u\) and \((I+u)^{-1}-I\) have depth \(j-D\). The subset \(\pi^jC^1\) is complete. Thus (6) is a bijection onto the entire additive ball about \(\tau\), by contraction, and induces a bijection on each reduction modulo \(\pi^L\) for \(L\ge j\). Indeed both the near-identity map and its inverse respect every finer congruence. No stabilizer equivariance of the chosen additive complements is needed.

The multiplicative equations are invariant under the conjugation in (6). At \(\tau+x\) the defect is \(d^1x+x(a)x(b)\). Every \(x\in\pi^jS\) satisfies \(v(d^1x)\le v(x)+D\) when \(x\ne0\), because the inverse on the saturated image loses at most \(D\). Since \(2v(x)>v(x)+D\), the quadratic part cannot cancel the leading layer of \(d^1x\). Thus the condition is **exactly** \(d^1x\equiv0\bmod\pi^L\). Its kernel positions in \(S/\pi^L S\) have total size \(q^{s_2}\), and are all in \(\pi^{L-D}S/\pi^L S\subset\pi^j S/\pi^L S\). The \(w\) positions independently contribute \(q^{(L-j)t_\tau}\). This proves the single-ball count, without a nonlinear Jacobian or any smoothness assumption on the special fibre.

## 4. Assembling the mass

For integral \(\tau\), the exact similarity class occupies an orbit under \((M/\pi^jM)^\times\) at level \(j\). Distinct exact classes give disjoint orbits by Section 1. Its modular stabilizer is the group of invertible points of the kernel of \(d^0\bmod \pi^j\). This kernel has \(q^{jd_\tau+s_1}\) elements by Smith form. Its reduction modulo \(\pi\) is exactly \(\bar{\mathfrak c}_\tau\), since all nonzero Smith exponents are at most \(D<j\). Reduction is additive linear with fibres of size \(q^{(j-1)d_\tau+s_1}\). A point is invertible exactly when its residue is invertible in the ambient residue algebra, and this agrees with invertibility in the residue centralizer subalgebra by the initial unit facts. Thus the stabilizer order is
\[
  |\bar{\mathfrak c}_\tau^\times|\ q^{(j-1)d_\tau+s_1}.
\]
The number of residue balls from this class is then \(g_Mq^{(j-1)t_\tau-s_1}/|\bar{\mathfrak c}_\tau^\times|\). Multiply by the single-ball count to obtain (2), including its empty-sum case. Grouping by \(t_\tau\) gives an exact finite positive sum of geometric sequences in the deep tail. The cutoff is a computation for this representation scheme, not a claim about arbitrary polynomial systems.

## 5. Stabilization of the entire finite similarity classification

Assume \(L>2D\) and \(L\ge3D\). Fix a representative \(\tau\) of an integral class. Every finite representation in its stratum is similar to one of the form \(\tau+x\bmod\pi^L\), with \(x\in\pi^{L-D}C^1\) and \(d^1x\in\pi^LC^2\), by the residue-ball bijection. It need not lift to an exact representation agreeing at level \(L\). Attach the label
\[
                  \left[\pi^{-L}d^1x\right]\in H_\tau^2.
 \tag{8}
\]
It is defined because \(d^2d^1=0\). Changing the integral lift modulo \(\pi^L C^1\) changes the cocycle by an integral coboundary. Every \(H_\tau^2\) element arises: for \(z\in\ker d^2\), solve \(d^1x=\pi^L z\) in the complement \(S\) from Section 3; the inverse loses at most \(D\). Restricted to the normalized coordinate classes \(x\in S/\pi^L S\) satisfying the depth bound, (8) is a bijection. This follows from the same inverse and from \(d^1 S=d^1 C^1\); if a label vanishes then \(x\) is divisible by \(\pi^L\) in \(S\).

Suppose \(\tau+x\) and \(\tau+x'\) are conjugate modulo \(\pi^L\), and let \(P\inM^\times\) lift a conjugator taking the former to the latter. As \(x,x'\) have depth at least \(L-D\), the commutators of \(P\) with \(\tau(A)\) have depth at least \(L-D\). Average \(P\) with the same tensor:
\[
 H=\sum_i\tau(x_i)P\tau(y_i).
\]
This \(H\) centralizes \(\tau\), and \(H-P=\sum_i \tau(x_i)(P\tau(y_i)-\tau(y_i)P)\) has depth \(\ge L-2D>0\). In particular \(H\in\mathfrak c_\tau^\times\). Write \(P=(I+u)H\) with \(v(u)\ge L-2D\), and \(w=[u,\tau(\cdot)]\). The exact identity
\[
 P\tau(a)P^{-1}-\tau(a)=w(a)(I+u)^{-1}
\]
shows \(v(w)\ge L-D\). Apply expansion (7) to \(H x H^{-1}\) in place of \(x\); the quadratic errors have depth at least \(2L-3D\ge L\). Hence
\[
                  x'\equiv H x H^{-1}+w\pmod{\pi^L C^1}.
\]
The inner cochain \(w\) is in \(\ker d^1\), and \(d^1\) respects conjugation by \(H\). Thus (8) changes exactly by the asserted action of \(\mathfrak c_\tau^\times\).

Conversely, suppose the labels of \(x,x'\) agree after conjugating by some \(H\in\mathfrak c_\tau^\times\). Then for some \(v_0\in C^1\),
\[
          w=x'-H x H^{-1}-\pi^L v_0\in\ker d^1,\qquad
          v(w)\ge L-D.
\]
Choose \(u\) with \([u,\tau(\cdot)]=w\) and depth at least \(L-2D\), by the \(d^0\) Smith bound. Formula (7) again shows \((I+u)H\) is a valid finite conjugator. No two different integral strata can be similar at level \(L\), because their level-\(j\) exact reductions would be similar. This proves (3).

For any fixed residue ball above, each element of \(H_\tau^2\) occurs once among the transverse normal coordinate classes, with all \(q^{(L-j)t_\tau}\) tangent coordinates allowed. Changing the fixed exact center within its integral class merely transports these labels by an isomorphism defined up to \(\mathfrak c_\tau^\times\). Multiplying the number of balls by this count proves (4). For the reduction statement the same \(x\) can be used at the next lower stable level, so the cocycle representative in (8) is multiplied by \(\pi\). The action commutes with that multiplication. In particular a finite similarity class at a stable level lifts one more level if and only if its label meets \(\pi H_\tau^2\); an integral lift of any conjugator transports a lift to any chosen representative in the class.

The data are effective at bounded precision. Determine \(D\) and an integral multiple of (1) by Smith form in the finite linear system for centralizing tensors and scalar multiplication to \(\pi^D1\). Equivalently first find the integral centralizing module (kernel of the commutation equations), then the preimage of the scalar line under multiplication. Kernel computation over a DVR uses exact entries or sufficient finite truncations known to determine this input order data; the depth bound below concerns the exact representation problems once a witness (1) is available. Enumerate all modular representations at depth \(2D+1\), reduce them to depth \(j=D+1\), and list the similarity orbits there; Sections 1–2 make this the exact integral class list. Keep a depth-\(2D+1\) root before choosing a linear lift, and run the repair iteration a finite number of steps to approximate its exact center to any needed bounded precision. Each round loses at most \(D\) digits when evaluated from approximate input, so finite guard digits suffice.

In a matrix of \(d^r\) with all nonzero Smith exponents at most \(D\), reducing the kernel modulo \(\pi^{b+D}\) down to precision \(b\) gives the exact integral kernel image at \(b\). This follows on each diagonal entry in Smith coordinates, including zero entries. Thus at precision \(D+1\) the nonzero invariant factors are determined, and from \(d^0,d^2\) at guard precision \(2D+1\) one obtains the reductions of \(\mathfrak c_\tau\) and \(\ker d^2\) needed for the unit count and quotient \(H_\tau^2\). To find the prospective group action at \(D>0\), take all invertible points of \(\mathfrak c_\tau\bmod\pi^D\) and act on the quotient of \(\ker d^2\bmod\pi^D\) by the coboundaries. Indeed \(\pi^D\ker d^2\subset \operatorname{im} d^1\), and reduction on the units is onto by lifting the ambient unit and observing that its inverse also centralizes. The action factors through this finite group. When \(D=0\) the positive cohomology groups are zero, and the action is trivial. These are finite-depth computations, not a runtime bound for variable rank or residue data.

## 6. Sharp comparison and examples

### The cutoff for the mass is best possible uniformly

Take a mixed-characteristic DVR with residue characteristic \(2\) and \(e=v(2)>0\), and \(A=\mathcal O[T]/(T^2-1)\). In the generic split algebra the unique tensor (1) is \((1\otimes 1+t\otimes t)/2\). This follows by expressing it as the sum of the diagonal primitive idempotent tensors. Its denominator exponent is \(D=e\) in the free basis \(1,t\). At \(n=1\) the two exact representations are \(t\mapsto\pm1\). Each has \(t_\tau=0,\ H_\tau^1=0\), and \(H_\tau^2\simeq\mathcal O/2\mathcal O\); in degree one normalization the sole basis value is at \(t\), \(d^1\) is multiplication by \(\pm2\), and \(d^2=0\). Formula (2) would give \(2q^e\) at \(L=2e\). Instead the equation \((x-1)(x+1)\equiv0\bmod\pi^{2e}\) holds exactly for \(x-1\equiv0\bmod\pi^e\): below valuation \(e\) the two factors have the same valuation. The true count is \(q^e\). This is a universal sharpness example, not a claim that the bound for each order or for (3) is sharp.

There is also a nonseparable target example. For this source and \(M=\mathcal O[\epsilon]/\epsilon^2\) in the same mixed characteristic, the only exact roots of \(1\) under squaring are \(1\) and \(-1\). Indeed if \(z=u+v\epsilon\) squares to one, \(u^2=1\) and \(2uv=0\). At \(L>2e\), there are \(2q^e\) choices of \(u\) and \(q^e\) of \(v\), for total \(2q^{2e}\). All are distinct conjugacy classes because the target is commutative; the Hochschild label on each sign is \(M/2M\). Thus the source-only separability hypothesis genuinely allows a target with nilpotents.

For the same source over \(\mathbb Z_2\) with \(M=M_2(\mathbb Z_2)\), take the scalar exact center \(t\mapsto I\). Here \(H_\tau^2=M_2(\mathbf F_2)\), with the usual matrix conjugation action, and \(H_\tau^1=0\). At every \(L\ge3\) its class split is already nontrivial: matrices \(I+2^{L-1}X\) represent all normalized labels \(X\bmod 2\), and their similarity reduces to ordinary similarity of \(X\bmod2\). The reduction of a nonzero label at the next stable level is zero. This example also illustrates why one cannot replace all level-\(L\) classes with just the liftable ones.

### A nonmaximal noncommutative example

For any \(c\ge1\) consider the rank-four order
\[
 A_c=\begin{pmatrix}\mathcal O&\mathcal O\\ \pi^c\mathcal O&\mathcal O\end{pmatrix}\subset M_2(K)
\]
with basis \(e_1=E_{11},e_2=E_{22},a=E_{12},b=\pi^c E_{21}\). Its exponent \(D=c\). One tensor is \(E_{11}\otimes E_{11}+E_{21}\otimes E_{12}\), with denominator at most \(\pi^c\). For the lower bound, every centralizing tensor of \(M_2(K)\) has the form \(\sum_{i,j,h}T_{jh}E_{ij}\otimes E_{hi}\): commuting with the diagonal projectors first forces the first row index to equal the second column index, and commuting with the off-diagonal matrix units then makes the coefficient independent of that index. Multiplication gives \(\operatorname{tr}(T)I\). Both \(T_{11},T_{22}\) must have valuation at least \(c-D\) because each multiplies a coefficient with one \(E_{21}\) in the tensor. The trace-one condition forces \(D\ge c\).

For target \(M_2(\mathcal O)\) and \(L>c\), the idempotents split the rank into \(1+1\): otherwise one vanishes and the nonzero relation \(ab=\pi^c e_1,\ ba=\pi^c e_2\) is impossible. A free rank-one direct-summand decomposition over \(\mathcal O/\pi^L\) can be put in the standard coordinate lines. The arrows are then \(A_0 E_{12},B_0 E_{21}\) for scalar parameters with \(A_0B_0=\pi^c\bmod\pi^L\). Let \(a_0=v(A_0)\), \(0\le a_0\le c\). Scale the two lines to normalize \(A_0=\pi^{a_0}\); then
\[
                  B_0=\pi^{c-a_0}+\pi^{L-a_0}z,\qquad z\bmod\pi^{a_0}.
 \tag{9}
\]
The stabilizing diagonal ratio belongs to \(1+\pi^{L-a_0}\mathcal O\). Its inverse multiplies \(B_0\), translating the parameter \(z\) through the ideal generated by \(B_0\bmod\pi^{a_0}\), exactly \(\pi^{\min(a_0,c-a_0)}\mathcal O\) modulo \(\pi^{a_0}\). Indeed \(w\mapsto w/(1+\pi^{L-a_0}w)\) permutes \(\mathcal O/\pi^{a_0}\). Thus the direct finite class count for this \(a_0\) is \(q^{\min(a_0,c-a_0)}\). The integral class instead has the single arrow pair \((\pi^{a_0},\pi^{c-a_0})\).

The integral centralizer is scalar, and the commuting-with-\(e_1\) equations give two unit Smith pivots in \(d^0\); on the remaining diagonal difference the two arrows give the ideal \((\pi^{a_0},\pi^{c-a_0})\). Hence \(t_\tau=3\) and \(s_1=\min(a_0,c-a_0)\). Directly there are \(g_2(q)q^{2(L-1)}/(q-1)^2\) line decompositions, \((q-1)q^{L-a_0-1}\) ways to choose \(A_0\), and \(q^{a_0}\) options for \(B_0\). Their product is \(g_2(q)q^{3(L-1)}/(q-1)\). The scalar centralizer acts trivially on the cohomology, so in the shared range (2)–(3) give \(s_2=s_1\) and exactly the class counts directly found in (9). The direct check for this model reaches earlier than the general bound, and makes no claim about arbitrary nonmaximal orders.

### Group algebras and the single polynomial comparison

If \(A=\mathcal O[G]\) for a finite group whose order is nonzero in \(K\), its exponent is \(D=v(|G|)\), witnessed by \(|G|^{-1}\sum_{g\in G}g\otimes g^{-1}\). Conversely the coefficients on \(g\otimes g^{-1}\) in a centralizing tensor are all equal, by the simultaneous action \(g\otimes h\mapsto ag\otimes ha^{-1}\). Their sum is the identity coefficient of the tensor's product. The factor \(|G|\) is therefore necessary. The normalized Hochschild cochains in this case identify with ordinary group cochains for the adjoint \(G\)-action on \(M\): on the group basis send \(f(g_1,\ldots,g_r)\) to \(f(g_1,\ldots,g_r)\tau(g_1\cdots g_r)^{-1}\), which intertwines the differentials by direct substitution. Thus in the matrix case (2)–(4) apply to all homomorphisms \(G\to\mathrm{GL}_n(\mathcal O/\pi^L)\), including those not coming from integral homomorphisms. The Maranda lifting result for the integral classes themselves is classical.

As a nonabelian check, consider \(G=S_3=\langle a,b:a^3=b^2=1,\ ba=a^{-1}b\rangle\) over \(\mathbb Z_2\). The central idempotent \((1+a+a^2)/3\) gives the group algebra of the quotient \(C_2\). The other rank-four component is \(M_2(\mathbb Z_2)\): the usual integral representation on the sum-zero sublattice of the three-coordinate permutation module kills the idempotent, and modulo \(2\) multiplication by the order-three generator generates \(\mathbf F_4\) while \(b\) is semilinear for the nontrivial field automorphism. Its scalar in these coordinates is a unit, which does not change the span of the resulting maps. The maps \(x\mapsto u x+v x^2\), with two free parameters \(u,v\in\mathbf F_4\), form the full endomorphism algebra over \(\mathbf F_2\): only the zero such map vanishes on \(\mathbf F_4\). Hence the rank-four component surjects onto \(M_2(\mathbf F_2)\), and over \(\mathbb Z_2\) it is an isomorphism by Nakayama and rank. With target a two-dimensional matrix representation at any finite level, a nonzero module over the matrix component has rank at least two by its diagonal matrix units. Thus the branch with \(a\ne I\) is entirely that component and has a single similarity class, with scalar centralizer and \(6\cdot2^{3(L-1)}\) elements. The remaining branch agrees with \(C_2\). The finite checkers verify this directly on the presentation as well as on the normalized cochain matrices.

If \(A=\mathcal O[T]/f\) for monic separable \(f\), the assignment \(t\mapsto G\) identifies these homomorphisms with roots of \(f\) in the target (matrix roots for a matrix target). The exponent \(D\) of (1) equals the least exponent clearing \(f'(t)^{-1}\) in \(A_K\): in \(A_K[X]/f(X)\) the unique separability tensor is represented by the monic quotient \(f(X)/(X-t)\) divided by \(f'(t)\). Its leading coefficient alone gives necessity, and all the other quotient coefficients are integral. The sharper count threshold for one polynomial in the companion manuscript uses an additional squared-derivative calculation; nothing here claims this sharpened threshold for arbitrary orders. Conversely the current theorem treats general noncommutative relations and gives the entire deep similarity partition, not only a total or an integral-center mass.

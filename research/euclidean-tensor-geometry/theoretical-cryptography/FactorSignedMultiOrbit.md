# Reducing entire signed multiplier orbits by one Gauss sum

This is a signed *dimension reduction* in the [normalized quadratic echo pencil](FactorEchoQuadraticAggregation.md). It combines many verified affine symmetries even when their signed orbits do **not** cancel to zero. A full affine orbit either vanishes or contributes as one Gaussian computation and a weighted representative. There is no proof that arbitrary BQP echoes possess enough discoverable symmetries.

## 1. Verified translations and their sign polynomial

After restricting the multiplier space to a specified affine cell and reparameterizing it as \(\mathbb F_2^r\), write its contribution as
\[
 \beta=\Gamma\,\mathbb E_{\lambda\in\mathbb F_2^r}
        G(\lambda),\qquad
 G(\lambda)=\mathbb E_x(-1)^{q_\lambda(x)} .
\]
Here \(q_\lambda\) is quadratic in \(x\), its nonconstant coefficients are affine in \(\lambda\), and the constant term may be quadratic in \(\lambda\) (the sign correction produced below). The factor \(\Gamma\) includes the true physical path scale and any earlier affine codimensions.

Suppose we have affine bijections \(F_i\) on \(x\) and shifts \(v_i\) satisfying the verified identities
\[
 q_{\lambda+v_i}(F_i x)=q_\lambda(x)+h_i(\lambda),
 \qquad h_i(\lambda)=a_i+\ell_i(\lambda)
 \quad\text{affine}.
 \tag{1}
\]
These can be checked by coefficient elimination as in [signed affine congruence](FactorSignedOrbitPencils.md). They give \(G(\lambda+v_i)=(-1)^{h_i(\lambda)}G(\lambda)\). The \(F_i\)'s need not commute. The square of the \(i\)th multiplier translation and the commuting square for two multiplier translations show that if
\[
 \ell_i(v_i)\ne0\quad\text{or}\quad
 \ell_i(v_j)\ne\ell_j(v_i),
\]
the two paths give opposite signs for the same Gauss value, which is therefore identically zero. Thus any verified inconsistent phase loop is itself a global cancellation certificate.

Choose a basis \(v_1,\ldots,v_p\) of the supplied translation span and a complementary basis with representative \(\nu(t)\). In the chosen order write \(\lambda=\nu(t)+\sum_j s_jv_j\). For every \(s,t\) one has exactly
\[
 G\!\left(\nu(t)+\sum_j s_jv_j\right)
     =(-1)^{C(s)+L(t)\cdot s}G(\nu(t)),\qquad
 C(s)=\sum_{i<j}s_i s_j\ell_j(v_i),\quad L_j(t)=h_j(\nu(t)).
 \tag{2}
\]
Indeed following the basis translations in increasing index gives the linear-in-\(s\) signs plus the corrections from each earlier translation to every later one. This identity also holds when some values are zero.

If an additional generator has \(v=\sum_j s^*_j v_j\), compare its sign to (2) at \(\nu(t)\). For a nonzero orbit it is necessary that
\[
            h(\nu(t))=C(s^*)+L(t)\cdot s^* .
 \tag{3}
\]
Those are affine constraints on the quotient variables. Comparing the two signs at \(\nu(t)+\sum_j s_j v_j\) requires the linear parts in \(s\) to agree as well. A disagreement there is independent of \(t\) and kills all orbits. An extra multiplier-fixed odd symmetry is the case \(s^*=0\). Hence such generators can discard quotient boxes before evaluating a representative.

## 2. Exact orbit summation and decreased physical scale

Let the polar matrix of \(C\) have rank \(2u\) and radical \(K\). The average of the sign in (2) over one orbit is zero unless
\[
                     C(k)+L(t)\cdot k=0\qquad(k\in K).           \tag{4}
\]
A basis of \(K\) suffices because \(C\) is linear there. These are further affine constraints on \(t\). On the surviving affine space choose one symplectic basis of \(C\) once and sum the paired variables. This gives exactly \(2^{-u}(-1)^{R(t)}\) with \(R\) quadratic in \(t\). For example each pair contributes the sign product of its two affine linear coefficients. No terms are discarded approximately.

If the combined quotient constraints from (3),(4) are inconsistent, the original scalar is zero. Otherwise let their codimension be \(c\) in dimension \(r-p\) and reparameterize the surviving representatives by \(t'\). The identity is now
\[
 \beta=\Gamma\,2^{-u-c}\,
       \mathbb E_{t'}\,(-1)^{R(t')}\,G(\nu(t')).                 \tag{5}
\]
This is another pencil with affine dependence of nonconstant coefficients and at most quadratic multiplier chirp, but with \(r-p-c\) multipliers. All the algebra before summing representative Gauss values takes deterministic polynomial bit time in the explicit identities. Exact evaluation by enumeration has cost \(2^{r-p-c}\operatorname{poly}(n+r)\). The orbit phase may have nonzero polar rank, so this is more than pairwise cancellation by a constant odd character.

An additional consequence is a correct approximation criterion at the actual decision scale. The remaining average in (5) is an expectation of a Boolean phase of degree at most three in the joint free \(t',x\) variables. A generator fooling bounded-degree polynomials, e.g. the explicit [Viola construction](https://eccc.weizmann.ac.il/eccc-reports/2007/TR07-132/index.html), gives additive approximation by deterministic seed enumeration in polynomial time **if** \(|\Gamma|\,2^{-u-c}\) and inverse requested physical error are polynomial. This invokes a known ordinary-bias approximation only after the proved exact decrease in normalization. It gives no generic guarantee at exponentially large effective scale.

### A constructive source of the translation certificates

For a raw optional-edge polynomial \(P_i=\ell m+p+c_i\) as in the sparse echo, the shear search in the predecessor admits provable variable signs as well. Let \(R\) be the common kernel of the *polar matrices* of all \(P_j\), and \(V\subset R\) their common exact translation-invariance space (also require their constant derivatives zero). Search for \(b\in V\cap\ker m\cap\ker\ell\) and \(a\in R\cap\ker m\cap\ker\ell\) so that \(F(x)=x+a+\ell(x)b\) changes the nonconstant part of \(q_0\) by the nonconstant part of \(P_i\). More explicitly take either \(\delta\in\mathbb F_2\), with
\[
 B_{q_0}b=m+\delta\ell,\qquad
 B_{q_0}a=p+(\bar q_0(b)+\delta)\ell,\quad
           \bar q_0(b)=q_0(b)+q_0(0).
\]
This is a bounded number of binary linear solves and testing a chosen quadratic value on an affine space, as in the original shear. The polar cross constant vanishes because \(a\in\ker m\cap\ker\ell\). Each \(P_j(Fx)+P_j(x)\) is now the allowed constant \(\bar P_j(a)\), potentially nonzero; the \(b\)-shear itself leaves all the \(P_j\)'s unchanged. As \(F\) is involutive, direct coefficient verification gives (1) for \(v_i=e_i\) and an affine \(h_i\) containing these constant derivatives. Thus many independent directions can be found without enumerating all supports of the state-variable substitutions. There need not be a solution for every optional edge.

## 3. An exponential nonzero sign orbit with disjoint optional edges

For \(r=2m\) let all \(p_i,q_i,u_i,v_i,x_i\) be distinct bits, and set
\[
 q_0=\sum_{j=1}^{m}x_{2j-1}x_{2j}
         +\sum_{i=1}^{2m}(p_i u_i+q_i v_i),\qquad
 P_i=p_iq_i+x_i .
\]
The optional edges \(p_iq_i\) form a matching and the fixed quadratic graph consists of disjoint paths of length one. For each \(i\), change \(u_i\mapsto u_i+q_i\) and flip the \(x\)-variable paired with \(x_i\). This realizes the shift \(e_i\) of the multiplier and \(h_i(\lambda)=\lambda_{\rm partner(i)}\). The full orbit thus has sign \((-1)^{\sum_j s_{2j-1}s_{2j}}\), of polar rank \(2m\), and it sums to a **nonzero** multiple of the base Gauss. The base Gauss is \(2^{-5m}\); the exact uniform multiplier expectation is \(2^{-6m}\) from one representative and the orbit rank. The bare algebraic family does not set its own physical normalization. There is also a concrete circuit realization of the normalized *return* sum, described next.

### Physical return and one-bit readout example

For one pair, take five wires initially zero. The main wire has five Hadamards with successive bits \(0,y_1,x_1,x_2,y_2,0\). At each \(y_i\), apply CCZ on the main wire and its own two controls. Each control has three Hadamards whose free bits are its private partner and then the bit used at CCZ; its last outgoing bit is the fixed final zero. Thus the two clusters each have wire phase \(p_i u_i+q_i v_i\) and cubic \(y_i p_iq_i\). The main wire contributes \(y_1x_1+x_1x_2+x_2y_2\). This is precisely the polynomial of the \(m=1\) example above with the \(y\)'s as multipliers. There are 12 free bits and 17 Hadamards, so the physical return amplitude of this block is \(2^{12-17/2}2^{-6}=2^{-5/2}\), not \(2^{-6}\).

On \(m\) disjoint blocks append a deterministic reversible all-zero basis test into a single flag (with clean auxiliary bits). The flag success probability is the squared product of the return amplitudes, \(2^{-5m}\), and its signed \(Z\) bias is \(1-2^{1-5m}\). The check is analytically decomposed into the identity and the product of returns; no claim is made that the raw expanded echo of this flag device necessarily has the same easy pencil. It supplies one nontrivial physical output normalization check for the exact orbit contraction.

Retaining only one of the two directions of a pair gives a linear sign whose radical forces the partner multiplier to zero in the quotient. A multiplier-fixed involution that flips the sign instead immediately annihilates the entire pencil. Both behaviors are covered by the same formula.

Run `python3 verify_factor_signed_multi_orbit.py` with the neighboring aligned-inventory helper. It verifies concrete polynomial coefficient identities for all supplied symmetries, compares complete and partial orbit reductions with direct small Gauss sums, checks radical exclusion and multiplier-fixed cancellation, and contracts a 48-multiplier nonzero example with one base Gauss, and independently checks the physical five-wire return using exact integer amplitudes. The missing issue for general BQP is not the arithmetic of (5) but a proof of sufficiently many such translations, rank, or other resolvable signed structure on arbitrary physical echoes.

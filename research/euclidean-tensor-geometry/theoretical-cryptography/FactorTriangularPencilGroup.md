# Finding complete triangular translation groups of a signed echo pencil

The [multi-orbit reduction](FactorSignedMultiOrbit.md) takes verified affine sign symmetries as input. Here one entire class of such symmetries is **found** by binary linear algebra. No candidate change of variables or direction is enumerated. It applies to a polynomially specified quadratic pencil and is complete in the stated triangular class, not in all affine congruences. Tested actual echoes can benefit, but the found directions can be too few for a general classical simulation.

## 1. A canonical class of changes of variables

Write a pencil as \(q_\lambda(x)=Q(x)+\sum_i\lambda_i P_i(x)\), optionally with a separate quadratic constant chirp in \(\lambda\). The latter can be omitted when matching the nonconstant terms. The \(P_i\)'s are quadratic, and may be assumed independent modulo constants on the cell in question as in the affine quotient of [the normalized echo reduction](FactorEchoQuadraticAggregation.md). For a quadratic \(f\) let \(B_f\) be its polar and \(\bar f(v)=f(v)+f(0)\). Put
\[
 R=\bigcap_i\ker B_{P_i},\quad
 \delta(a)=(\bar P_i(a))_i\ (a\in R),\quad B=B_Q .
\]
The function \(\delta\) is linear on \(R\). Consider affine triangular involutions
\[
               F(x)=x+a+Mx,\qquad
 a\in R,\quad M|_R=0,\quad \operatorname{im}M\subseteq R.
 \tag{1}
\]
These preserve each \(R\)-coset and are involutions since \(Ma=M^2=0\). They may change many coordinates. The desired multiplier action is a translation \(\lambda\mapsto\lambda+v\), with \(q_{\lambda+v}(Fx)+q_\lambda(x)\) independent of \(x\).

Two necessary conditions force a smaller, canonical image of \(M\). First, by comparing all \(\lambda_i\) coefficients, \(P_i(Fx)+P_i(x)\) must be constant. Its value on (1) is \(\bar P_i(a)+\bar P_i(Mx)\) because \(a,Mx\in R\). Thus \(\operatorname{im}M\subseteq\ker\delta\). Second, the nonconstant part of \(Q(Fx)+Q(x)\) must equal the nonconstant part of \(P_v(x)=\sum_i v_iP_i(x)\). That latter quadratic polar annihilates \(R\). For \(y\in R\), the mixed difference between \(x\) and \(y\) of \(Q(Fx)+Q(x)\) is \(B(Mx,y)\), since \(M y=0\). Thus \(\operatorname{im}M\subseteq R^{\perp_B}\). In particular all such \(M\) must have image in
\[
                         Y=R\cap R^{\perp_B}\cap\ker\delta .   \tag{2}
\]
This was forced by the identities, not selected by a heuristic. Since \(Y\) is \(B\)-isotropic, \(\bar Q\) is linear there and \(B(a,Mx)=0\).

Once (2) holds, the full remaining criterion is the linear system of polynomial coefficients
\[
     B(a,x)+\bar Q(Mx)+B(Mx,x)=P_v(x)+P_v(0).
 \tag{3}
\]
Each coefficient in (3) is linear in the unknown entries of \(a,M,v\). Concretely, choose bases of \(R,Y\), and of the annihilator of \(R\) (coordinate linear forms on \(V/R\)). The maps \(M\) have a basis of rank-one maps \(y\,\ell(x)\); such a column in (3) is the degree-at-most-two polynomial \(\ell(x)(\bar Q(y)+B(y,x))\). The \(a\) columns are linear forms \(B(a,x)\); the \(v\) columns are individual nonconstant \(P_i\)'s. Solve the binary nullspace once. It gives a basis for the **entire** space \(S\) of valid \((a,M,v)\) in (1), not just witnesses for the individual coordinate toggles. In particular it finds all multiplier directions in its projection \(V\) and preimage changes of variables. If the pencil is supplied with a structural optional matching, this procedure still does not require searching over its edges.

## 2. Taking the Gaussian average over the full discovered group

For \(\sigma=(a,M,v)\in S\), evaluating (3) at \(x=a\) gives \(v\cdot\delta(a)=0\). The exactly certified sign is consequently
\[
 q_{\lambda+v}(Fx)+q_\lambda(x)=
      \bar Q(a)+P_v(0)+\lambda\cdot\delta(a).                   \tag{4}
\]
If a quadratic chirp \(\chi(\lambda)\) was included, add \(\chi(\lambda+v)+\chi(\lambda)\), still affine in \(\lambda\) for fixed \(\sigma\). The realized transformations form an additive group: their compositions add \(a,M,v\) since all \(M\)'s annihilate \(R\) and map into it. A basis of \(S\) therefore encodes the whole discovered group, including possibly many multiplier-fixed symmetries. It is not necessary to *choose* a subset likely to cancel.

All directions \(v\in V\) have equally many preimages in \(S\). Therefore the signed Gauss expectation along one multiplier orbit is
\[
          \mathbb E_{v\in V}G(\lambda+v)
                 =G(\lambda)\,\mathbb E_{\sigma\in S}(-1)^{h_\sigma(\lambda)}
 \tag{5}
\]
where \(h_\sigma\) is (4), and \(G(\lambda)=\mathbb E_x(-1)^{q_\lambda(x)}\). The phase in (5) is a quadratic in the linear solution coordinates \(\sigma\); at fixed \(\lambda\) its polar is the pullback of \(B\) by \(a:S\to R\) (and of \(B_\chi\) by \(v\) if there is a chirp). Hence one common binary Gauss elimination evaluates the group average for every representative \(\lambda\). Radical compatibility imposes affine restrictions on the representative, and the surviving phase has at most quadratic dependence on it. The new physical scale is exactly \(\Gamma\,2^{-u-c}\), with \(2u\) the orbit-sign polar rank and \(c\) the quotient codimension, as in the preceding multi-orbit reduction. Computing (3)--(5) and its residual pencil takes polynomial bit time before remaining representative Gauss evaluations.

The source of the class is related to eliminating pure quadratic directions: \(Y\) consists of radical directions of \(Q\) on \(R\) whose \(P_i\) derivatives also vanish, so ordinary summation over these fibres would impose multiplier-independent affine equations. The advantage here is finding the entire triangular **congruence group with its signed response**, without selecting substitutions that may destroy the form of the pencil. It is not asserted strictly stronger than every exact Gaussian preprocessing strategy. A remaining multiplier dimension may still be large; (5) never divides by a presumed large ordinary bias.

## 3. Checks on real echoes and scope

Apply (1)--(3) directly to actual \(H,CCZ,Z\) echoes, with the physical exponent of the normalized echo note. Testing a fixed choice of one multiplier vertex per cubic is polynomial for any such circuit. Changing the chosen vertex and rebuilding the same coefficient system is also allowed. There is no proof that one or several choices give a polynomial-size surviving signed contraction for an arbitrary circuit.

`python3 verify_factor_triangular_pencil_group.py` with its three neighboring exact helpers exhaustively checks completeness in 70 small pencils against 668 candidate triangular maps. It then checks 80 independent exact physical echoes: 67 had cubic terms and 11 had nonzero multiplier shifts found automatically for the chosen pivot vertices. These are deterministic finite tests, not a claimed average-case theorem. In a structured wider test the solver finds 1,200 basis symmetries giving 24 independent multiplier shifts and reproduces the nonzero exact signed result without listing their multiplier orbit. A separate computation averages over the entire discovered solution space on small instances to verify that its kernel multiplicities and signs agree. Exact path reduction or rank tests that work on these cases do not establish \(P=BQP\).

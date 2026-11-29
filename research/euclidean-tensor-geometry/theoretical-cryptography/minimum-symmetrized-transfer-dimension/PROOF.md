# Minimum state dimension of a symmetrized transfer

## 1. Problem and results

Let \(H_1,\ldots,H_t\) be nonzero real symmetric \(m\times m\)
matrices, \(m,t\ge1\), with \(\sum_i H_i=I_m\).
Let \(\lambda_1,\ldots,\lambda_t\) be distinct real numbers and
\[
             F(z)=\sum_{i=1}^t \frac{H_i}{z-\lambda_i}.
\]
A symmetrized realization of \(F\) in dimension \(n\) is a real
\(n\times n\) matrix \(M\) and an isometry
\(U:\mathbb R^m\longrightarrow\mathbb R^n\) such that
\[
 F(z)=\operatorname{sym}\big(U^{\mathsf T}(zI-M)^{-1}U\big),
             \qquad \operatorname{sym}X=(X+X^{\mathsf T})/2. \tag{1}
\]
One may fix \(U\) to the first \(m\) coordinate directions. The
transpose acts coefficientwise; this is a rational-function
identity. Hidden eigenvalues, defective matrices, and unseen
higher pole orders are all allowed in (1).

**Minimum dimension.** The least \(n\) in (1) is
\[
          \min_{\substack{K_i^{\mathsf T}=-K_i\\\sum_i K_i=0}}
                          \sum_i\operatorname{rank}(H_i+K_i).
                                                                  \tag{2}
\]
In particular a dimension minimizer can always be diagonalizable
with no eigenvalues other than the specified real poles. No
hidden spectral part or extra Jordan order is needed. The
rank-sum formula for an already specified simple-pole transfer
is classical; (2) addresses the admissible completions and lower
bound when hidden spectra are allowed.

**Two observed coordinates.** If \(m=2\) and there are \(a\)
definite residues (positive or negative), the minimum is
\(t+a\) when \(a>0\). If \(a=0\), the minimum is \(t\) precisely
when the positive numbers
\(\sqrt{-\det H_i}\) from the indefinite residues admit signs
of sum zero; otherwise it is \(t+1\).
For rational input the sign condition has a polynomial-time
exact certificate, and deciding the minimum-\(t\) case is
NP-complete even in these two coordinates.

**Uniform complexity.** With \(m\) variable, even when every
\(H_i\) is rank one or rank two indefinite, deciding whether
\(n=t\) is possible is NP-complete on instances with rational
numerators and denominators bounded by a fixed polynomial
in the size of the source Boolean formula. At this threshold
count solutions modulo observer-fixed similarity and transpose.
This is a finite count and is parsimoniously #P-complete on
the same subclass. Similarity here must fix both the injection
\(U\) and the readout \(U^{\mathsf T}\), as defined in §3.
No unrestricted real-rank complexity upper bound in NP is
asserted. On these hardness instances the threshold can also
be required to come from strictly positive uniform-stationary
finite chains of a specified size, for exact second-order
data in a fixed, explicitly given set of reward directions.

## 2. Visible poles and exact rank minimization

First let \(M,U\) be any realization in (1), in dimension \(n\).
Over \(\mathbb C\), let \(E_i\) denote the spectral projector
onto the full primary space for \(\lambda_i\); it exists
even for nondiagonalizable \(M\). The coefficient of
\((z-\lambda_i)^{-1}\) in the resolvent is \(E_i\), by the
nilpotent expansion on each primary space. It is real because
\(\lambda_i\) is real and \(M\) is real. A visible \(\lambda_i\)
must be an eigenvalue of \(M\), since a resolvent has no pole
elsewhere. Let \(E_0=I-\sum_i E_i\) be the total projector
for the remaining primary spaces, grouping nonreal eigenvalues
with their conjugates. It is also real. Put
\[
 R_i=U^{\mathsf T}E_iU,\qquad R_0=U^{\mathsf T}E_0 U .
\]
The simple coefficients of (1) give
\(\operatorname{sym}R_i=H_i\) for \(i>0\). All hidden simple
coefficients have symmetric part zero; equivalently
\(\operatorname{sym}R_0=I-\sum_iH_i=0\).
Higher Laurent coefficients, visible or hidden, do not enter
this argument. The compressed projectors sum to \(I_m\).
Absorb \(R_0\) into \(R_1\). The resulting visible residues
have the required symmetric parts and sum \(I_m\), and their
total rank is at most
\[
  \operatorname{rank}(R_1)+\operatorname{rank}(R_0)
      +\sum_{i>1}\operatorname{rank}(R_i)
       \;\le\; \sum_{i=0}^t\operatorname{rank} E_i
       \;=\; n.
\]
Thus invisible poles and all extra orders give no saving
below (2). In particular no assumption about diagonalizability
or an a priori support restriction was used for the lower
bound.

Conversely take any real \(R_i=H_i+K_i\) with
\(\sum_iR_i=I_m\). Factor \(R_i=C_i B_i\) with
\(r_i=\operatorname{rank}R_i\) intermediate coordinates, and let
\[
\begin{split}
 n&=\sum_i r_i,\quad
 \Delta=\bigoplus_i\lambda_i I_{r_i},\\
 C&=[C_1\;\cdots\; C_t],\qquad B=[B_1^{\mathsf T}\;\cdots\;
                              B_t^{\mathsf T}]^{\mathsf T}.
\end{split}                                                       \tag{3}
\]
Then \(CB=I_m\), so \(\mathbb R^n=\operatorname{im}B\oplus\ker C\).
Take a matrix \(D\) whose columns are any basis of \(\ker C\),
and set \(T=[B\ D]\). Let \(U\) be the standard first \(m\)
coordinates in \(\mathbb R^n\).
We have \(TU=B\) and \(U^{\mathsf T} T^{-1}=C\).
Consequently \(M=T^{-1}\Delta T\) has complete observed
resolvent \(\sum_i R_i/(z-\lambda_i)\), and its symmetric
part is \(F\). This proves (2). If the poles and residues
\(R_i\) are rational, the factors, complement and realization
can be chosen rational by elementary linear algebra.

For context, without the balance constraint on the \(K_i\),
an individual term could attain
\(\max(p_i,q_i)\), where \(p_i,q_i\) are the positive and
negative inertias of \(H_i\). In fact \(\ker(H_i+K_i)\)
is totally isotropic for \(H_i\), since the quadratic form
is the same; the dimension bound by the radical plus
\(\min(p_i,q_i)\) follows by projection to either definite
coordinate subspace in a congruence normal form. Equality in
the rank bound is obtained by pairing opposite-sign
coordinates into \(2\times2\) indefinite blocks, each
completed to rank one with a skew entry, and leaving the
unpaired coordinates separate. The issue in (2) is that
the locally minimizing choices must balance globally.

## 3. Rank-one threshold, orientation certificates and similarity

Suppose each residue is rank one or rank two indefinite.
Because no residue is zero, \(n=t\) in (2) means that
every visible completed residue has rank one.

For a rank-one real matrix \(xy^{\mathsf T}\), its symmetric
part is rank one when \(x,y\) are proportional, in which case
the residue itself is already symmetric. If they are independent,
its symmetric part has rank two with range
\(\operatorname{span}\{x,y\}\), and is indefinite there. One
can see the latter by writing the symmetric part as a
congruence of the \(2\times2\) off-diagonal form. Thus when
\(H_i\) has rank one the only rank-one completion is itself,
and when \(H_i\) has rank two indefinite, all eligible skew
parts are supported on its range. Choose an \(m\times2\)
basis matrix \(Z_i\) for that range and write
\(H_i=Z_i L_i Z_i^{\mathsf T}\) with \(L_i\) symmetric and
indefinite. In these coordinates the two rank-one completions
are exactly
\[
  R_i=H_i+\sigma_i\sqrt{-\det L_i}\,Z_i J Z_i^{\mathsf T},
    \qquad \sigma_i\in\{-1,1\},\qquad
    J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.                   \tag{4}
\]
Indeed \(\det(L_i+xJ)=\det L_i+x^2\); it never gives a
rank-zero matrix at these roots.

For rational data choose \(Z_i,L_i\) rational, by selecting
independent columns of \(H_i\) and solving the resulting
two-dimensional congruence. All ranks and inertias can be
checked exactly in polynomial time. For a proposed set of
signs, to test balance of (4), group the positive radicands
by their rational square classes using only whether a ratio
is a rational square. In lowest terms its numerator and
denominator must both be integer squares, deterministically
testable in polynomial time. Within each class, divide all
the square roots by that of one representative and use
the resulting rational multipliers. The different square
classes are linearly independent over \(\mathbb Q\) in this
test: in the multiquadratic splitting field each chosen root
transforms by a character of the Galois group; equal
characters would make their ratio fixed, hence rational.
Distinct characters are linearly independent, by averaging
against a character. It follows entry by entry that the
overall sum is zero precisely when each class's rational
matrix sum is zero. This certificate requires neither
factoring integers nor computing the whole splitting field.

In dimension \(t\), every realization must have exactly the
visible simple spectrum and a rank-one actual residue at
each pole, since the \(t\) nonzero visible residues require
\(t\) distinct eigenvalues. Full residues determine the
observer-fixed similarity class uniquely. With \(U\) fixed,
the equivalence is \(M'\!=T_0 M T_0^{-1}\) with
\(T_0 U=U\) and \(U^{\mathsf T} T_0=U^{\mathsf T}\).
To see uniqueness choose an ordered eigenbasis for each
matrix. In its coordinates the readout column \(c_i\) and
injection row \(b_i\) form a rank-one factorization
\(R_i=c_i b_i\); both are nonzero. Rescale each eigenvector
of the second basis so its readout column agrees with the
first. The rank-one residues then force agreement of every
injection row as well. The map between the two rescaled
eigenbases fixes the injection and readout as required,
and conjugates the matrices. Conversely such a similarity
preserves all actual observed residues. The transpose of
the state matrix transposes every residue, so it negates
all the signs in (4). If there is any sign variable, the
time-reversal action on these similarity classes is free,
and one obtains one representative per class after
fixing the sign at a single designated indefinite residue.
If all are rank one there is a single class and no sign.
This proves membership in #P for the quotient count, on
the rational rank-one/rank-two-indefinite subclass,
by guessing the signs once and checking the balance condition.

## 4. The exact two-coordinate formula

For \(m=2\) every skew matrix is \(xJ\), so (4) describes
all locally minimizing possibilities. A definite \(H_i\)
has positive determinant, and remains rank two for every
\(x\). If any such residue is present, leave all other
residues at their individual minimum ranks and choose the
free \(x\) at one definite residue to enforce balance.
This costs exactly \(t+a\).
Without a definite residue, minimum \(t\) occurs exactly
for the stated signed balance of \(\sqrt{-\det H_i}\).
If it fails, choose locally minimizing skew coefficients
except at one residue, where one uses the unconditionally
available rank-two option to satisfy balance. The total cost
is at most \(t+1\), so is \(t+1\).

For weak NP-hardness already at \(m=2\), take a PARTITION
instance of positive integers \(w_i\) of sum \(W>1\). Use the
indefinite residues \(\operatorname{diag}(w_i,-w_i)\) and
the two rank-one fillers
\(\operatorname{diag}(1-W,0)\) and
\(\operatorname{diag}(0,1+W)\). Their sum is \(I_2\).
The fillers cannot contribute any skew part at threshold
\(t\), and the remaining admissible skew coefficients
are exactly \(\pm w_i\). Arbitrary distinct rational poles
suffice. Together with §3 this proves NP-completeness of
the two-channel threshold. Only the variable-channel
result below asserts a polynomial numerical range.

## 5. Polynomially bounded NP-hardness and parsimonious counting

We first encode a 3-CNF as a homogeneous system of integer
equations on signs. Include one anchor sign \(a\). For a
clause with three literal signs \(\ell_1,\ell_2,\ell_3\),
include two private signs \(\eta_0,\eta_1\) and the equation
\[
             \ell_1+\ell_2+\ell_3-\eta_0-2\eta_1-2a=0.       \tag{5}
\]
A negative literal is the negative of its variable sign.
Fix \(a=1\). With truth bits \((1+\ell_j)/2\) and private
bits \(b_k=(1+\eta_k)/2\), equation (5) becomes
\(\#\{\hbox{true literals}\}-1=b_0+2b_1\).
It has a unique extension of each satisfying clause
assignment and none of the unsatisfying one. Repeated
literals are allowed and summed with multiplicity.
If an original column becomes zero, add a private variable
and one equation equating it to that original sign, so
every column is nonzero without changing counts. These new
columns are nonzero as well. Negation of all signs
preserves the system, freely exchanging the two anchor
values. With the anchor fixed, the solution count is
exactly the number of satisfying assignments of the formula.

Write the coefficient columns as
\(c_1,\ldots,c_s\in\mathbb Z^q\setminus\{0\}\), with
\(s>1\), including anchor and private columns.
Their sizes are polynomially bounded, with all entries
of absolute value at most 3. Use \(m=q+1\) observed
coordinates, let \(e=e_0\), and identify \(c_i\) with
\(\widetilde c_i=(0,c_i)\) perpendicular to \(e\).
For each column put one rank-two indefinite residue
\[
 H_i=e e^{\mathsf T}-\widetilde c_i\widetilde c_i^{\mathsf T},
 \qquad
 K_i^{\pm}=\pm(e\widetilde c_i^{\mathsf T}
                      -\widetilde c_i e^{\mathsf T}).         \tag{6}
\]
These two completions are of rank one, by the factorization
\((e\mp\widetilde c_i)(e\pm\widetilde c_i)^{\mathsf T}\);
they are all the choices by (4). Add rank-one fillers:
\(\widetilde c_i\widetilde c_i^{\mathsf T}\) for each \(i\),
\(e_j e_j^{\mathsf T}\) for \(1\le j\le q\), and
\((1-s)e e^{\mathsf T}\).
They sum with (6) to \(I_m\), are all nonzero,
and have no local skew freedom at rank one. Give every
residue its own distinct real pole, say the consecutive
positive integers initially. Balance in (2) at dimension
\(t\) is exactly \(\sum_i \sigma_i c_i=0\), since the
corresponding total skew matrix in (6) vanishes only when
its first row vanishes. The construction has polynomial
size and all matrix entries and poles are of polynomial
numerical magnitude. By §3 the count modulo observer-fixed
similarity and transpose is exactly the count with a
fixed anchor, hence is parsimonious. For the #P-hard source,
the standard deterministic Boolean verifier circuit can be
translated to width-three clauses with uniquely determined
gate auxiliaries, padding shorter clauses by repetition.
This yields the claimed NP-completeness and parsimonious
#P-completeness on the stated subclass. The obstacles
already occur for unrestricted real \(M\); imposing entrywise
positivity is not what created them.

## 6. The same threshold for positive stationary chains

Here is a normalization so the variable-width construction
also represents exact second-order data of strictly positive
finite Markov chains if and only if it has a dimension-\(t\)
realization. It is not a hidden-state or whole count-law
identification claim.

If necessary, split the nonzero rank-one \(e e^{\mathsf T}\)
filler coefficient \(1-s\) into equal nonzero rational parts
and assign a distinct pole to each part, so \(d=t+1\) is a
perfect square. This takes only polynomially many new poles;
they do not affect the sign constraint at threshold \(t\).
In any balanced case the selected rank-one factors
\(C_i,B_i\) of §2 are the explicit rational vectors from
(6) or the rank-one fillers. All their Euclidean norms
have a uniform polynomial bound \(D_0\ge1\) known from the
input, independent of the signs. For example \(D_0=10(s+q+t+1)\)
is sufficient from the coordinate sizes above, also after
the split. Thus \(\|B\|,\|C\|\le R=1+tD_0^2\), uniformly.

Take distinct positive poles
\[
             \lambda_i=i\delta,\qquad
             \delta=\frac1{100(t+1)^2(R+1)^3}.               \tag{7}
\]
Multiplying all poles by the same nonzero number does not
alter (2) or the balance test. In (3) first use an orthonormal
basis \(D\) for \(\ker C\) in the coordinates of \(\Delta\).
The inverse of \(T=[B\ D]\) sends \(z\) to the coordinates of
\((Cz,z-BCz)\) in \(\mathbb R^m\oplus\ker C\).
Hence \(\|T\|\le R+1\), \(\|T^{-1}\|\le R+1+R^2\); here \(CB=I_m\)
not only proves invertibility, but avoids any loss from a
badly conditioned arbitrary completion. Consequently the
realization has
\[
               \|T^{-1}\Delta T\|<1/[10(t+1)].
\]
There is a rational choice of basis \(D'\) close enough to
this orthonormal basis to keep \(\|M\|<1/(t+1)\).
For example round entries to a common sufficiently fine
rational grid and project by the rational orthogonal
projector \(I-C^{\mathsf T}(CC^{\mathsf T})^{-1}C\).
A reciprocal-polynomial rounding mesh makes the perturbation
in operator norm at most \(1/(4(R+1+R^2))\), so invertibility,
the reciprocal norm bound up to factor two, and the strict
margin all persist. The resulting lift is rational even
though the intermediate orthonormal basis was used only to
prove the bound. This is an existence construction given
the signs, not a claim that finding a sign assignment is easy.

Let \(w=\mathbf 1/\sqrt d\) in the Euclidean state
coordinates, a rational unit vector. A rational
Householder reflection sends the last unit coordinate to
\(w\); let \(Q\) be its first \(t\) columns. Thus \(Q\) is a
rational orthonormal basis matrix for \(w^\perp\).
For the realization of dimension \(t\) above put
\[
                  P=ww^{\mathsf T}+Q M Q^{\mathsf T}.         \tag{8}
\]
It has row and column sums one and strictly positive
entries, since \(\|M\|<1/d\). Its stationary law is uniform.
Use the first \(m\) columns of \(Q\) as the fixed set of
Euclidean observation directions, equivalently scale them
by \(\sqrt d\) for unit-norm mean-zero rewards in \(L^2(\pi)\).
The time-symmetrized lag matrices are precisely the
coefficients of \(F\) at infinity, by direct block powers
on \(w^\perp\). These are also equivalent to the sequence
of covariances of sums of the rewards by second differences.
Conversely any real stochastic \(P\) with the specified
uniform stationary law on these \(d=t+1\) states leaves
\(w^\perp\) invariant. A fit to these lag data is a realization
of (1) in dimension \(t\) there, so its signs solve (5).
There is no use of the positivity of a candidate in this
last lower bound.

The proposed lag matrices also pass the basic second-order
positivity test without a chain. Their lag-\(k\) coefficient
has norm at most \(\sum_i\|H_i\|(t\delta)^k\), with
\(\sum_i\|H_i\|\le tD_0^2\) and lag zero equal to \(I\).
Equation (7) makes twice the sum of these bounds at
\(k\ge1\) less than \(1/2\). The same Toeplitz quadratic
bound using \(2ab\le a^2+b^2\) makes the entire symmetric
sequence positive definite on the observed directions.
All residues, poles, the observer, and the dimension in
this succinct input have polynomial numerical bounds.
One can also replace the succinct transfer by the first
\(2t\) lag matrices (lags \(0,\ldots,2t-1\)) using
polynomial bit size. Indeed the difference between a
dimension-\(t\) candidate's transfer and the given one
has a common denominator of degree at most \(2t\), and
that many vanishing coefficients force the strictly
proper difference to vanish. This last finite-list
version claims polynomial bit size, not polynomial
numerical magnitude of all its denominators.

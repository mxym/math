# Witt-character extension of the bounded field-quotient simulation

The [bounded nonlinear field-quotient algorithm](FactorFieldQuotientExactSimulation.md) extends from field additive characters to genuinely higher roots of unity. Fix a prime \(p\), a Witt length \(\ell\), an ordinary coordinate-polynomial degree bound, and an active rank bound \(b\). Write \(K=\mathbb F_{p^a}\) in a supplied polynomial basis, and \(W_\ell(K)\) for the truncated \(p\)-typical Witt ring. Let
\[
    \Theta(w)=\sum_{j=0}^{a-1} F^j(w)\in W_\ell(\mathbb F_p)
                \cong \mathbb Z/p^\ell\mathbb Z,\qquad
    \Psi(w)=\zeta_{p^\ell}^{\Theta(w)}.
\]
Here \(F\) is Witt Frobenius, and the sum is **Witt addition**, not coordinatewise field addition.

Allow the circuits of the preceding theorem, and in addition diagonal phases \(\Psi(G(u))\), where the \(\ell\) coordinates of \(G\) are supplied as ordinary bounded-degree field polynomials in designated field-affine forms of the work labels. As in the preceding theorem, require that the pullbacks of **all nonlinear phase forms**, ordinary or Witt, have common field-linear rank at most \(b\). The ordinary quadratic core is still unrestricted in dimension. Both the number of Witt gates and the number of Fourier gates can grow with the input. Specified amplitudes, affine whole-field output events and normalized traces under the corresponding rank certificate are still exactly computable in deterministic polynomial bit time. The fixed output field is now \(\mathbb Q(\zeta_{p^\ell},\sqrt p)\).

This result includes primitive fourth and eighth roots when \(p=2\), but **not** arbitrary qubit \(T\)-gate patterns on every bit of a large field label. The rank and coordinate-polynomial conditions remain essential. It is the same simulation series, not a new point-counting algorithm or a solution of the general quantum/classical complexity question.

## 1. Witt traces as polynomial fiber counts

Use the standard universal Witt operations, e.g. [Hazewinkel](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Hazewinkel-Witt.pdf). For fixed \(p,\ell\), addition and subtraction in Witt coordinates are fixed polynomials over \(K\). On \(W_\ell(K)\), Frobenius acts coordinatewise by \(p\)-th powers, and its fixed ring is \(W_\ell(\mathbb F_p)\). Since \(F^a=1\), the sum \(\Theta(w)\) is fixed by \(F\). The map \(\Theta\) is additive and linear over this fixed base ring. Its reduction modulo \(p\) is the nonzero absolute field trace. Taking \(w\) whose first coordinate has nonzero trace yields a unit in \(\mathbb Z/p^\ell\mathbb Z\) as its trace; scaling by its inverse gives a Witt vector \(\eta\) with \(\Theta(\eta)=1\). One can find \(w\) by testing basis elements in the first coordinate, so this construction is deterministic polynomial time in \(a\).

The additive operator \(F-1\) has exactly \(p^\ell\) elements in its kernel, namely \(W_\ell(\mathbb F_p)\). Its image lies in \(\ker\Theta\) by telescoping, and both sets have cardinality \(p^{\ell(a-1)}\). Hence, for a Witt-polynomial map \(J(u)\) on \(m\) active field variables,
\[
 \#\big\{(u,w)\in K^m\times W_\ell(K):
            F(w)-w=J(u)-j\eta\big\}
             =p^\ell\,\#\big\{u:\Theta(J(u))=j\big\}.
\tag{1}
\]
This is the finite form of the [Artin--Schreier--Witt principle](https://arxiv.org/abs/1607.00523). Equations (1) are \(\ell\) ordinary field equations in \(m+\ell\) variables of bounded degree, because Frobenius and the universal coordinate laws have bounded degree at the fixed length. Affine constraints, and a fixed number of other bounded-degree active equations, may be retained. When \(m\) is bounded, [Lauder--Wan](https://people.maths.ox.ac.uk/lauder/papers/LWZetaOct26MSRI.pdf) therefore give the exact right-side histogram in polynomial bit time in \(a\). Sum against \(\zeta_{p^\ell}^{j}\). No smoothness, distinction among individual valuations of \(J(u)\), or approximation to \(p\)-adic carry digits is assumed.

The same trick permits any fixed, explicitly tabulated function of a fixed panel of Witt traces. For each joint residue choice, append one independent Witt fiber per panel member in (1). Then count the simultaneous equations. The number of variables and equations remains fixed; the multiplicity factor is a power of \(p^\ell\). For example, a fixed number of designated absolute field-trace bits can feed an arbitrary phase table with eighth-root entries. This is not a claim for a panel whose size is proportional to the extension degree.

## 2. Closure under many gates and arbitrary quadratic fibers

Let \(H_i(u)\) denote the phase vector supplied by Witt gate \(i\), after its affine pullback to the common quotient \(u\). The product of the characters is \(\Psi(\sum_i H_i(u))\). The coordinate \(j\) of a Witt sum has a universal polynomial of weighted degree \(p^j\), where coordinate \(k\) of each summand is assigned weight \(p^k\). Indeed the ghost polynomials \(\sum_{k=0}^j p^k X_k^{p^{j-k}}\) have weighted degree \(p^j\); solve successively for the sum coordinates in characteristic zero and reduce the integral universal laws. This argument applies to any number of summands, or by iteration to the binary laws. Thus, if each initial coordinate has ordinary degree at most \(D\) in \(u\), coordinate \(j\) of the sum has degree at most \(D p^j\), **independently of the number of gates**. The same holds when adding negatives for the bra path. Explicitly collecting the polynomials uses polynomial work: the variable count and maximal degree are fixed, and the binary Witt operations are fixed formulas. An iterative degree blow-up bound obtained by forgetting the weights would not prove the theorem.

Ordinary field Gauss elimination in the remaining path variables is untouched, because the entire Witt factor depends only on \(u\). It returns its exact complex scalar times an ordinary field phase \(\chi(Q_{\rm eff}(u))\) on an affine restriction of the quotient. To absorb that ordinary phase, add the Witt vector
\[
                  (0,\ldots,0,Q_{\rm eff}(u))
\]
to the quotient phase. Its Witt trace in the base ring is \(p^{\ell-1}\operatorname{Tr}_{K/\mathbb F_p}(Q_{\rm eff}(u))\), precisely the ordinary character embedded into the higher root. This follows by addition in the last coordinate and by the last-coordinate identification with \(p^{\ell-1}\mathbb F_p\) in the base ring. The same embedding treats permitted nonlinear ordinary phases on the quotient. Now apply (1) to the resulting bounded-degree Witt map and restore the known Gauss and circuit normalization factors. Two-copy probabilities use the difference of the two Witt sums on a quotient of rank at most \(2b\), just as for the ordinary phase.

## 3. Additional exact base-digit marginal readout

There is a separate small extension of the allowable output predicates, for both the ordinary and the Witt algorithm. In addition to unrestricted affine constraints on whole field labels, allow \(k\) terminal base-digit constraints
\[
                    \operatorname{Tr}_{K/\mathbb F_p}(L_j(y))=c_j
                    \quad (1\le j\le k),
\]
where each \(L_j\) is any supplied \(K\)-affine form of the output registers, and \(c_j\in\mathbb F_p\). The \(L_j\) need not be individual coordinate maps in a chosen basis. For \(k=O(\log L_{\rm in})\) and fixed \(p\), with \(L_{\rm in}\) the explicit input bit size, exact computation of the event is still polynomial time. In the two-path sum, once the two final labels agree, insert the character identity
\[
 {\bf 1}_{\{\operatorname{Tr}(L_j)=c_j\ \forall j\}}
     =p^{-k}\sum_{\xi\in\mathbb F_p^k}
           \chi\!\left(\sum_j \xi_j(L_j(y)-c_j\eta_1)\right),
\tag{2}
\]
where \(\eta_1\in K\) has field trace one. For each of the polynomially many selector words \(\xi\), the change is an ordinary affine phase in the path variables; it does not increase the nonlinear rank, or put the digit constraint inside the field-linear Gaussian solve. The exact average therefore gives the event. No extension to a growing, unrestricted bit prefix or its efficient conditional sampling is implied.

## 4. Verification and prior scope

Artin--Schreier--Witt covers, their traces, and Witt-coordinate polynomials are established algebra. The composition here is with the bounded-field-quotient circuit certificate, exact elimination of an arbitrary ordinary quadratic core, weighted degree closure across a growing number of higher-root gates, and logarithmic-digit event readout at the original normalization scale. General diagonal phases on all base digits, Witt-ring Fourier or arbitrary quadratic cores over the Witt ring itself, and growing Witt length are not covered. Neither \(\mathsf P=\mathsf{BQP}\) nor \(\mathsf P\ne\mathsf{BQP}\) follows.

Run normal Python 3 with the predecessor checker in the same directory:
~~~sh
python3 verify_witt_field_simulation.py
~~~
The self-contained arithmetic of the checker uses an unramified truncated polynomial ring with Teichmüller lifts, independently checking length-two carry formulas and finite Witt-trace fibers, including length three. It checks the mixed quadratic/Witt phase and the digit filters by exact small-field sums. Normal replay checks 1,411 ring elements, 65 Witt trace-residue counts, 240 length-two carry instances and 21,540 digit-character terms. It is not an implementation of p-adic point counting.

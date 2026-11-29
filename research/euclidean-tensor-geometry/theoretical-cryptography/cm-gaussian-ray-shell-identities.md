# Ray-class compression of all linear identities for CM Gaussian residue laws

Varying a real Gram matrix separates shifted lattice points up to sign. Varying only the archimedean place widths of a CM field does not: the shell of a point is indexed by its relative norm, and primes in conjugate pairs can transfer valuation between the two slots. We identify **all** resulting linear relations of residue probabilities. The answer is a finite matrix of local valuation transfers. Every row is necessary, by isolating it in a global shell with a single additional prime. For moduli with no conjugate prime pairs, or after restricting to unit residues, the answer reduces exactly to the usual roots of unity and complex conjugation.

All field data, ideals, and weights describe a supplied forward distribution. The statements do not use observations, infer secrets, or concern any concrete cryptosystem.

## 1. Model and exact criterion

Let \(K\) be a CM field with ring of integers \(O\), maximal real subfield \(K^+\), and conjugation \(x\mapsto\bar x\). Let \(\sigma_v\) run over one embedding from each complex pair. On \(x\in O\), give weights
\[
    w_{\mathbf t}(x)=\exp\!\left(-\sum_v t_v|\sigma_v(x)|^2\right),
           \qquad \text{all }t_v>0 .
\]
Normalizing makes a probability law. First let the nonzero ideal \(\mathfrak m\) be conjugation-stable. Write \(S\) for its prime divisors, \(e_{\mathfrak p}=v_{\mathfrak p}(\mathfrak m)\), and take an arbitrary supplied real or complex function \(f\) on \(O/\mathfrak m\). We test whether
\[
             \sum_{x\in O} f(x\bmod\mathfrak m) w_{\mathbf t}(x)=0
             \quad\text{for all }\mathbf t .
  \tag{1}
\]
This is also the condition that the normalized expectation vanishes for all place widths.

Define the norm-one group with allowed valuation changes at \(S\):
\[
    E_S^1=\left\{u\in K^\times:
             u\bar u=1,\ v_{\mathfrak p}(u)=0
                            \text{ for }\mathfrak p\notin S\right\}.
\]
For \(a\in O\setminus\{0\}\) consider the finite integral part
\[
                 C_S(a)=\{u a\in O:u\in E_S^1\}.
\]
Finiteness follows already from the common relative norm \(a\bar a\), which fixes all squared embedding lengths.

**Theorem A (shell isolation).** Condition (1) holds iff \(f(0)=0\) and
\[
    \sum_{y\in C_S(a)}
       \bigl[f(y\bmod\mathfrak m)+f(\bar y\bmod\mathfrak m)\bigr]=0
                    \qquad(a\in O\setminus\{0\}).
  \tag{2}
\]
The pair sum intentionally counts twice if \(C_S(a)=C_S(\bar a)\). Only the valuations and local unit parts at \(S\) of the test element \(a\) matter in (2).

**Theorem B (finite local table).** Let \(h\) be any positive exponent of the ideal class group of \(K\). Let \(E\) be any common multiple of the orders of the finite local unit groups \((O/\mathfrak p^{e_{\mathfrak p}})^\times\) for \(\mathfrak p\in S\), and set \(H=hE\) (one may use \(E=1\) for empty \(S\)). For a prime fixed by conjugation it suffices to test base valuations \(0,\ldots,e_{\mathfrak p}\) in (2). For each distinct pair \(\mathfrak p_i,\bar{\mathfrak p}_i\) in \(S\), with common exponent \(e_i\), it suffices to test all nonnegative ordered base valuations \((a_i,b_i)\) with
\[
                   a_i+b_i\le \max(2e_i,H-1)+2H-1 .
  \tag{3}
\]
At each prime, test all independent local unit parts modulo \(\mathfrak p^{e_{\mathfrak p}}\). The resulting finite table, together with \(f(0)=0\), gives exactly (1). The table is computed by norm-one generators for finitely many fractional ideals and ordinary finite ring arithmetic; it does not require finding any of the witness primes, evaluating a Gaussian sum, or enumerating a bounded range of global norms. No polynomial bit-time or small-period claim is made.

**Corollaries.**
* If all primes in \(S\) are fixed by conjugation, the linear span of the residue probability laws is exactly the space invariant under multiplication by roots of unity and conjugation. Two residues have the same probability for all place widths iff they are in the same orbit. This covers powers of the ramified prime in a power-of-two cyclotomic field.
* The same exact orbit statement holds on the unit residues for any conjugation-stable modulus, using the law conditioned to be a unit or using unnormalized masses on those labels. Distinct conjugate prime pairs can create genuine further relations among the **nonunit** residues.
* The finite test also applies to a supplied fractional ideal, any algebraic affine shift of it, any ideal modulus on that lattice, and any finite readout on its residue quotient. Use a congruence restriction after clearing the denominators, as in §5.

## 2. Why every local row is necessary

The equality of two relative norms \(\gamma=x\bar x\in K^+\) means equal squared lengths at every place. Conversely distinct \(\gamma\)'s have distinct vectors of real embeddings. For a fixed positive direction \(\mathbf t_0\) outside countably many proper hyperplanes, the scalar energies of the relative norm shells are therefore all distinct. There are finitely many points with energy below any fixed bound, by discreteness of the full Minkowski lattice. Restrict (1) to \(T\mathbf t_0\) and let \(T\to\infty\); the least energy coefficient must vanish, after multiplication by its leading exponential. The remaining terms are dominated by a fixed positive-width Gaussian. Iterate over the ordered energies to recover every shell coefficient. Thus (1) is equivalent to \(f(0)=0\) and vanishing of the unweighted sum of \(f\) on each nonzero relative-norm shell.

In a nonzero relative-norm shell, partition its integral points by the exponents of their principal ideals outside \(S\). The class containing \(a\) is exactly \(C_S(a)\), since the quotient of two elements of the same norm and the same outside valuations belongs to \(E_S^1\), and conversely. Conjugation pairs these classes, sometimes fixing a class. Each paired sum of \(f\), or twice the sum on a fixed class, is (2). This proves sufficiency of the displayed local equations.

For necessity take any \(a\ne0\) integral. Put
\[
 \mathfrak j=\prod_{\mathfrak p\in S}\mathfrak p^{v_{\mathfrak p}(a)},
 \qquad \mathfrak b=(a)\mathfrak j^{-1}.
\]
The latter integral ideal is prime to \(\mathfrak m\). Choose an absolute residue-degree-one prime \(\mathfrak l\) in the ray class of \(\mathfrak b\) modulo \(\mathfrak m\), excluding \(S\) and all primes ramifying in \(K/K^+\). This follows from Artin reciprocity and Chebotarev for the ray class field: each class has positive prime-ideal density, and prime ideals of absolute residue degree at least two have zero such density. This last fact follows for instance from convergence of their prime reciprocal-norm sum, since their norms are at least the squares of rational primes. Since \(\mathfrak l\) is unramified and degree one, it cannot be fixed by conjugation: an unramified prime fixed by conjugation in the quadratic extension \(K/K^+\) has relative residue degree two.

Write \(\mathfrak l=(s)\mathfrak b\) with \(s\equiv1\bmod\mathfrak m\) in the local ray sense. Then \(x=sa\) is integral and \((x)=\mathfrak j\mathfrak l\). Let \(y\) be any integral point with \(y\bar y=x\bar x\). At primes outside \(S\), the ideal \((y\bar y)\) has exponent one at each of \(\mathfrak l,\bar{\mathfrak l}\), and zero elsewhere. The two outside exponents of \((y)\) must sum to one and be nonnegative, so its outside factor is exactly one of \(\mathfrak l,\bar{\mathfrak l}\). The whole shell is consequently the **disjoint union** \(C_S(sa)\sqcup \overline{C_S(sa)}\). Moreover multiplication by \(s\) maps \(C_S(a)\) bijectively to \(C_S(sa)\): inside \(S\) it is a local unit, and outside \(S\) membership in the corresponding integral class is automatic. It preserves the residue of every such integral point, since \(s\equiv1\) locally modulo each prime power in \(\mathfrak m\). Because \(\mathfrak m=\overline{\mathfrak m}\), conjugation preserves this congruence as well. The shell coefficient at \(x\bar x\) is exactly the left side of (2) for the original \(a\). This proves necessity, including the case when the two classes of the original \(a\) had the same outside valuations. The witness prime is used only for the proof.

## 3. From the local rows to a finite matrix

Choose one prime \(\mathfrak p_i\) from every distinct conjugate pair in \(S\), and choose a uniformizer \(\pi_{\mathfrak p}\) in each local field with \(\mathfrak p\in S\). For a nonzero field element, its local **unit part** means division by that uniformizer raised to its exact valuation, followed by reduction modulo \(\mathfrak p^{e_{\mathfrak p}}\). This is a multiplicative map to the finite local unit group, even for negative valuations. It is legitimate to use arbitrary such uniformizers; final residues do not depend on this choice.

The valuation vectors of \(E_S^1\) are determined by their values \(d_i\) at the selected \(\mathfrak p_i\); at \(\bar{\mathfrak p}_i\) the value is \(-d_i\), and at fixed primes it is zero. The image \(\Lambda\le\mathbb Z^k\) contains \(h\mathbb Z^k\), where \(k\) is the number of pairs. Indeed choose a generator \(g_i\) of the principal ideal \(\mathfrak p_i^h\); the element \(g_i/\bar g_i\) has norm one and vector \(h\mathbf e_i\). Raising it to the \(E\)th power gives a representative at \(H\mathbf e_i\) whose unit part is one at **every** prime of \(S\), modulo the prescribed power. The kernel of the valuation vector consists of integral units of norm one; all their complex absolute values equal one, so by Kronecker's theorem these are precisely the roots of unity of \(K\), denoted \(\mu(K)\).

Consequently one can precompute a table indexed by \(\rho\in\{0,\ldots,H-1\}^k\). Record whether \(\rho\in\Lambda\), and for each such \(\rho\) record the local unit parts of a single norm-one generator with this valuation vector. All vectors with these residues modulo \(H\) are represented by multiplying that generator by positive or negative powers of the above periodic representatives. Their local unit parts are unchanged; the remaining choices are multiplication by all roots of unity. The table can be computed, for example, from the fractional ideal
\(\prod_i\mathfrak p_i^{\rho_i}\bar{\mathfrak p}_i^{-\rho_i}\): test whether principal; if so, for one generator \(u\) test whether \((u\bar u)^{-1}\) is the relative norm of an ordinary unit. The latter is an integer image problem on the finitely generated unit group, since \(u\bar u\) is a unit of \(K^+\). This uses standard exact class and unit group data, with no asserted complexity bound on computing them. Both the allowed-vector test and all local unit parts are finite data.

Given exact local base valuations \((a_i,b_i)\), put \(M_i=a_i+b_i\). The possible output valuations at \((\mathfrak p_i,\bar{\mathfrak p}_i)\) are \((j_i,M_i-j_i)\) with \(0\le j_i\le M_i\), and the valuation change is \(d_i=j_i-a_i\). A row of (2) is computed by summing over these vectors of \(j_i\), keeping only those whose \((j_i-a_i)\bmod H\) lies in the table, and over all \(\zeta\in\mu(K)\). The local output unit parts are the input parts multiplied by the precomputed parts and those of \(\zeta\); the resulting residues are determined by a valuation and a unit part, with any valuation at least the relevant exponent producing zero. Evaluate \(f\) on the residue and its conjugate. This computes (2) exactly, including multiplicities when distinct integral orbit points have the same residue. All possible input valuations and local unit parts independently occur for some nonzero \(a\in O\): prescribe congruences modulo \(\mathfrak p^{v_{\mathfrak p}(a)+e_{\mathfrak p}}\) at the finite set of primes and apply the Chinese remainder theorem. At a conjugation-fixed prime the valuation is not changed, so if it is at least \(e_{\mathfrak p}\), replacing it by \(e_{\mathfrak p}\) changes no output term.

It remains to bound the \(M_i\)'s, since they were not a priori bounded. Fix the local input unit parts, fix the exact \(M_i,a_i\) on small coordinates, and call a coordinate large if \(M_i\ge T_i=\max(2e_i,H-1)\). On each large coordinate fix \(a_i\bmod H\) and \(M_i\bmod H\). All choices of the first residue are feasible once \(M_i\ge H-1\), and no other information about \(a_i\) affects this sum. In computing a row with a fixed transfer residue \(\rho\), partition the output allocations of a large coordinate into three disjoint pieces:

1. \(j_i<e_i\), where the opposite coordinate reduces to zero and only finitely many fixed \(j_i\)'s are possible;
2. \(M_i-j_i<e_i\), the analogous opposite endpoint;
3. \(e_i\le j_i\le M_i-e_i\), where both residues are zero.

The first two pieces have patterns and counts independent of \(M_i\) once its residue is fixed. In the third piece only the count of integers in the displayed interval with \(j_i-a_i\equiv\rho_i\bmod H\) matters. Increasing \(M_i\) by \(H\) adds exactly one to that count. The unit characters used in all cases depend only on the full vector \(\rho\), not on this increase. Across different coordinates the counts multiply for fixed \(\rho\) and a choice of pieces, including when \(f\) couples all the local residues. Therefore the sum in (2) is separately affine in every large coordinate's quotient step \(M_i=M_{i,0}+\ell_i H\), at fixed unit parts and fixed residues. Here \(M_{i,0}\) is the least integer at least \(T_i\) in the selected residue class. Testing \(\ell_i=0,1\) simultaneously for all large coordinates determines the multi-affine polynomial, and the small coordinates already lie below \(T_i\). This is exactly the bound (3). It proves that the finite matrix imposes every local relation, not just necessary conditions on a collection of small global shells.

## 4. Two sharp consequences of the valuation transfer

If \(S\) has no distinct conjugate pairs, \(E_S^1=\mu(K)\). Each row of (2) is then the group sum over multiplication by roots of unity and conjugation, acting on the base residue. For the induced action on any orbit, all points appear equally often in this group sum. The residue class zero is fixed under that action, so its zero-shell condition agrees with its orbit condition. The rows say exactly that \(f\) annihilates every invariant measure; conversely every observed residue law is invariant. The claimed span and pairwise equality criterion follow.

For the unit-residue statement, extend any test \(f\) on units by zero off the units. If an original local valuation is nonzero at a fixed prime, no point in its norm-one class has unit residue. At a conjugate pair, a nonzero valuation sum likewise precludes both coordinates being units. Thus only base valuations all zero matter, and then all valuation changes must be zero. Again (2) consists exactly of the finite symmetry-orbit sums, giving the same span on the units. The varying normalization for the conditional unit law is a positive common scalar and does not change its linear span.

There really are extra nonunit relations when distinct conjugate primes occur. Take \(K=\mathbb Q(i)\), \(\pi=2+i\), \(\bar\pi=2-i\), and modulus \(5^3O\). For a valuation pair with sum two each of the three allocations \((0,2),(1,1),(2,0)\) is realized with equal cardinality in each integral \(E_S^1\) class, since \(\pi/\bar\pi\) has norm one and moves one unit of valuation. The classes of base elements with other sums contribute nothing to these events; here all the tested valuations are strictly below the exponent three. Hence
\[
    \Pr\{(v_\pi,v_{\bar\pi})=(0,2)\}
     =\Pr\{(v_\pi,v_{\bar\pi})=(1,1)\}
     =\Pr\{(v_\pi,v_{\bar\pi})=(2,0)\}
  \tag{4}
\]
for every width, as an identity of the supplied Gaussian law. These events are already determined by reduction modulo \(5^3 O\). Conjugation exchanges the two endpoints but never exchanges an endpoint with the middle, so equality with the middle is not explained by roots of unity and conjugation alone.

## 5. Arbitrary ideal sources and the literature boundary

For a not necessarily stable modulus, pass to its product with its conjugate and pull back any test by reduction, which does not change (1). More generally let \(I\) be a nonzero fractional ideal and \(c\in K\) a supplied shift, with input \(x\in I\) weighted by the place lengths of \(x+c\). Choose a positive integer \(D\) with \(J=D I\subseteq O\) and \(D c\in O\). Write \(w=D(x+c)\). The new support is \(D c+J\), which is a congruence class, and the chosen residue label \(x\bmod \mathfrak a I\) is a function of \(w\bmod\mathfrak a J\) on that class. The modulus \((\mathfrak a J)\overline{(\mathfrak a J)}\) sees both conditions. Extend the supplied test by zero off that class and divide all widths by the common scale \(D^2\). This reduces its universal linear identities to (1). In particular equality of two given readouts on the **same** source follows by using the difference of their label indicators. The assertion does not compare normalizations of different source families, or classify a single fixed place width.

The choice of \(\mathfrak l\) above is a standard consequence of ray class Artin reciprocity and Chebotarev; see for the ray class conventions [Sutherland, MIT 18.785, Lecture 20](https://math.mit.edu/classes/18.785/2015fa/LectureNotes20.pdf), and for Chebotarev prime ideals of degree one [Kadiri and Wong](https://www.sciencedirect.com/science/article/pii/S0022314X22000865). [Okano, *Theta functions with congruence conditions*, Theorem 2.2](https://www.rs.tus.ac.jp/sutjmath/_userdata/57-1/01-okano.pdf) relates binary congruence theta series to ideal ray class theta series in quadratic fields and is a close precedent for the use of ray classes. The [marked-shell certificate](correlated-gaussian-marked-shell-identity.md) in this repository uses modular form truncation for comparing two specified correlated rational forms at a common scalar base. In contrast, the statements here concern all place widths and characterize the full relation space by local norm-one data, including residues divisible at both sides of split primes. The use of prime density is qualitative and not a search guarantee, and no exhaustive priority claim is made.

## Exact replay

Run `node verify-cm-gaussian-ray-shell-identities.js`. The integer checker replays 44 complete Gaussian-integer norm shells with one external prime (including an inert-prime-power control), 13440 CRT records with angular factors and conjugation, 480 endpoint/interior groupings, and 10416 large-row interpolation tests. It also checks (4) on every shell of integer norm at most 2400, including 540 points in the three relevant valuation classes. These tests check the local mechanisms; they do not replace the general ray-class argument.

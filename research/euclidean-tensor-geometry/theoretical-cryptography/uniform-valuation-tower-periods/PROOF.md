# Uniform periods for valued-support towers, and a lower bound for their format modulus

## 1. The format question

Fix a polynomial format: the number of parameter variables, a bound on total degree, the number of output groups, and a bound on the number of polynomials in each group. Give each monomial of allowed degree its own coefficient slot; repeated generators or zeros can be used for padding. A coefficient tuple c consists of arbitrary elements of the integer ring of a finite extension E/Q_p. Let E[f]/E be the unramified extension of degree f in a fixed local algebraic closure. Define V_f(E,c) to be the set of all finite nonnegative exponent vectors

    (min_j v(P_ij(c,x)))_i,       x in O_{E[f]}^k,

where v is normalized by a fixed uniformizer of E, which remains a uniformizer in E[f]. Zero polynomial values have valuation infinity; only all-finite vectors are included. We do not need a primitivity assumption for the upper bounds. In the lower bounds the examples are primitive integral groups with one output.

**Uniformity theorem.** Fix a format and a bound R on the absolute ramification index e(E/Q_p). There exist positive integers M,Q and an integer H>=0 depending only on the format and R such that:

1. For all p, all E of absolute ramification at most R, and all coefficient tuples c, the entire support V_f(E,c) for f>H depends only on gcd(f,M).
2. If the base residue field has size at least Q, this statement holds from f=1, with no finite initial exception.
3. For sufficiently large residue characteristic, the same conclusion from f=1 holds without a bound on absolute ramification; its modulus and characteristic threshold depend only on the format.

In particular, positions f up to H+M determine the exact infinite tower profile in (1), and positions up to M suffice in (2) and (3). The existence of a modulus is not a small-description result when the format varies.

**Lower bounds.** Already with one output group, quadratic polynomials, at most 2n+2 parameter variables and at most 2n+2 generators, any universal eventual modulus in (1) or (3) must be divisible by

    lcm(1,2,...,2^n).                                                         (1)

This lower bound is for one modulus covering every instance in a format, not a bound on the least period of a single instance. It applies even in arbitrarily large prime residue characteristic with E=Q_p, and all the divisors can be forced at the same prime for a fixed n. In particular the numerical value of such a universal modulus is at least 2^(2^n)/(2^n+1). Independently, at p=2 there are formats with degree two and O(h) variables and generators for which any eventual description requires initial cutoff at least h, irrespective of its modulus. Thus the finite initial part cannot uniformly be deleted at small residue size while preserving the format family.

## 2. Reduction to a finite collection of residue formulas

Use a single generalized Denef--Pas formula for membership of a finite vector z in the support. It quantifies over the integral coordinate vector x and asserts for each group i that all polynomial values have valuation at least z_i and some value has exact valuation z_i. Its free variables are the valued-field coefficients c and the value-group tuple z. Apply Cluckers--Halupczok, Theorem 5.1.4 and (5.1.6), with the Presburger value group. This gives a finite disjunction of clauses of this type:

    Theta(z, ord F(c))  and  Phi(ac_n F(c), cross_n(t(z,ord F(c)))).

Here F ranges over finite lists of integer polynomials in c, Theta is a fixed Presburger formula with the extra constants ord(a) for fixed positive integers a if needed, and all remaining quantification in Phi is in finitely many residue-ring sorts. The cross arguments t are Presburger terms. Different occurrences and clauses can use different n, but the indices used are a fixed finite set for the format. Infinite values of valuations may be handled on the corresponding slices; the formula form already accommodates them. This use of elimination is uniform before any coefficient specialization.

Choose a uniformizer pi of E and use it throughout the tower to define the compatible angular components. For this normalization ord(a)=e v_p(a) for each positive integer a, where e=e(E/Q_p). The source's sort RF_n is O/(n times the maximal ideal), hence RF_n=O/pi^{e v_p(n)+1}. The associated map cross_n(s) is pi^s in that quotient if 0<=s<=e v_p(n), and zero otherwise, including s=infinity. The auxiliary predicate A_n is just the finite list of these nonzero powers and zero. These identities follow from the definitions: a representative of valuation s and nth angular component one is pi^s, and terms outside the range give zero by truncation or the projection convention.

For fixed p,e each cross occurrence can therefore be split into finitely many cases by fixed Presburger tests on z and ord F(c), replacing its value in Phi by a fixed power of pi or zero. Now the support is a finite union of Presburger slices guarded by formulas in residue-ring sorts **with parameters in the base residue rings**. The numerical Presburger parameters ord F(c) and ord(a) remain unchanged as f varies. We need only a uniform degree signature for the residue guards, not uniform bounds on these numerical parameters or on the exponents z.

For residue characteristic larger than every index n appearing in these clauses, all residue-ring sorts involved reduce to the ordinary residue field, independent of e. Then the cross values and A_n are determined by 0 and 1. Reductions and projections between the sorts are identities; angular components of the coefficient expressions are elements of the base residue field. Thus after the finite splitting we have finitely many pure ring formulas over the prime field with some free residue parameters in k_E, where the formula text can be taken uniformly in these characteristics and all e. We will return to their interpretation across degrees in §4.

## 3. Uniform residue-ring parameters in bounded ramification

For any p among the finitely many small characteristics and fixed e<=R, let E_0 be the maximal unramified subextension of E/Q_p. A chosen uniformizer pi of E has an Eisenstein minimal polynomial Psi of degree e over O_{E_0}, with O_E=O_{E_0}[pi]. If E_0[f] denotes the unramified extension of E_0 of degree f, Psi remains Eisenstein over O_{E_0[f]}. Its root pi generates E E_0[f], which has absolute ramification e and residue field k_E extended by degree f. Over E this is unramified of degree f, so it equals E[f]. In particular we use the same polynomial Psi at all stages.

Put q=|k_E|. Choose N>=v_p(n)+1 for all the residue indices n used. For k=e v_p(n)+1, the sort RF_n at degree f is the quotient

    O_{E[f]}/pi^k
       = (W_N(F_{q^f})[X]/(Psi_N(X)))/(X^k),                              (2)

where the truncation Psi_N of Psi has coefficients in W_N(F_q) and is read in the unramified extension by inclusion. Indeed O_{E_0[f]}/p^N=W_N(F_{q^f}), and p^N lies in (pi^k) since its valuation is eN>=k. This proves the asserted description of the truncated integer ring as a quotient; the ring before the last quotient is just O_{E[f]}/p^N. In particular X represents pi coherently in every such quotient.

Here is an explicit ring-language interpretation of (2), including its possible nontrivial nilpotents. Represent W_N(F_{q^f}) in N Witt coordinates, with ring operations given by the universal Witt polynomials reduced modulo p. The middle algebra has unique coefficient representatives of degree below e in X since Psi_N is monic; addition and multiplication use these Witt operations and polynomial remainder by the monic Psi_N. Two such representatives give the same element in the last quotient exactly when their difference is X^k times some other representative in that middle algebra. This is a ring formula with finitely many coordinates and one quantified representative. Equivalently the coefficient a_i of X^i in a lift has v_{pi}(a_i pi^i)=e v_p(a_i)+i; these finite valuations are distinct modulo e, so the quotient ideal can also be checked by the corresponding coordinate divisibility thresholds. Thus ring operations, residue projections, equality, and the elements represented by pi^s are uniformly interpretable in the residue field, with finitely many free coordinates for Psi_N.

Angular-component and ordinary-residue constants coming from the coefficient tuple have representatives in the corresponding base rings; choose any such representatives in the middle base algebra in (2), and include their Witt coordinates as extra residue parameters. They remain representatives under the inclusion at every f, so they do not become newly variable with f. Once p and e are fixed, this translates each of the finitely many guards from §2 to a ring formula over F_p with free parameters in F_q. Importantly, q and the parameter values are not fixed in the translation. This treats all base unramified degrees and all coefficients at this p,e at once.

## 4. Galois stratification makes the periods uniform

We use the parameter version of finite-field Galois stratification, not a separate eventual statement with a cutoff depending on each parameter. Precisely, use Fried--Haran--Jarden, Proposition 6.1 with no counted variables, and Remark 6.2(a). Given a fixed ring formula with a finite parameter tuple, there are a starting field-size threshold and a finite stratification of its parameter space. The strata are defined over a localization of Z for the uniform large-characteristic case, or over F_p for the fixed-characteristic case. Each stratum has a fixed finite Galois cover and a conjugacy domain of cyclic subgroups. Above the threshold the truth of the formula is determined by the stratum and the cyclic subgroup obtained by applying the fiber action to the absolute Galois group of the finite field. In the counting formulation with no counted variables, the count is zero or one with an error tending uniformly to zero, so truth is exact after increasing the size threshold. The finitely many excluded residue characteristics in the localization can be added to the small-characteristic list.

Let a particular base parameter point be defined over F_q. Its stratum does not change in F_{q^f}, because locally closed strata are defined by polynomial equalities and inequations. Choose a geometric point over it in the finite cover. Its Frobenius action gives an element gamma of the cover group, up to conjugation. Over F_{q^f} the same point sees gamma^f: this follows either by applying the f-th power to the Frobenius action on the fiber, or by restricting the specialization homomorphism to the corresponding subgroup of the absolute finite-field Galois group. Thus the conjugacy domain tests <gamma^f>. If m is the order of gamma, it depends only on gcd(f,m). In particular, one may take the same modulus equal to any common multiple of the orders of all the cover groups appearing in the fixed finite stratification, regardless of the parameter point or its base field.

In the large-characteristic reduction of §2 there are finitely many formulas over localized Z, so take one common modulus M_large and one characteristic bound P that is at least every required field-size threshold and discards all excluded characteristics and all primes dividing the residue indices. For p>P, every q>=p satisfies the field-size conditions from f=1. This works for arbitrary e because that reduction used no bound on e.

For p<=P and e<=R there are only finitely many possibilities for p,e; by §3 each has finitely many fixed parameter formulas. Take the least common multiple of their moduli and M_large, and a uniform field-size threshold Q covering them all. Choose H so that 2^{H+1}>=Q. This gives q^f>=Q whenever f>H, and automatically for all f>=1 if q>=Q. Every individual coefficient tuple now has one fixed truth signature for each large-degree gcd class. Since its Presburger slices in §2 are already fixed across all degrees, this proves equality of entire supports simultaneously for each class. The argument supplies existence of common bounds but no complexity estimate for the elimination and stratification, or tractability of repeatedly evaluating those panels.

Finally each gcd class of M occurs in every interval of M consecutive degrees. Therefore knowing all the initial panels and those in one full interval past the cutoff really does determine every support, even when the supplied M is not minimal.

## 5. The universal modulus can require exponentially many bits

Fix n>=1, D=2^n, and L=lcm(1,...,D). Choose a prime p congruent to 1 modulo L, as large as desired by Dirichlet. For this one prime, for every integer d in [1,D] use a generator g of F_p^times (use any integer lift). Over F_p the equation x^d=g has roots in F_{p^f} exactly when d divides f. Indeed all roots are nonzero and simple. For any root alpha in an algebraic closure the ratio alpha^p/alpha=g^{(p-1)/d} is a primitive d-th root of unity already in F_p. Consequently Frobenius acts on alpha by multiplying by that same fixed ratio at every iteration, and its orbit has length exactly d. This proof includes d=1.

Encode x^d in a quadratic system by scanning the binary expansion of d, starting with x at the leading bit: at each remaining bit introduce a variable for the square of the previous quantity and, if the bit is one, a further variable for its product with x. Require the final quantity to equal g. There are at most 2n intermediate variables and at most 2n+1 equations. Take these equations as the polynomial generators of one group, and add one independent variable Y as another generator. This is a quadratic format with at most 2n+2 coordinates (x, intermediates, and Y), and at most 2n+2 polynomials, all nonzero. Primitivity over Q holds since the independent Y shares no nonconstant factor with the other generators.

If d does not divide f the quadratic system has no residue solution, so one of its members always evaluates to a unit and the support is {0}. If d divides f, choose a lift of the simple root to the unramified p-adic field by Hensel's lemma, evaluate the intermediate variables exactly, and let Y have any finite desired valuation. Thus the support is N_0. In every case zero is also attainable directly by Y=1.

If an eventual gcd modulus M works for this instance, it is an eventual additive period. Take a sufficiently large multiple f of d. Both f and f+M are beyond the cutoff, and have the same gcd with M. Equality of the supports forces d to divide M. Taking all systems at this same p proves (1), including for a uniform large-characteristic threshold since p can be arbitrarily large.

By Legendre's factorial valuation formula, for every prime ell the valuation of any binomial coefficient binom(D,j) is a sum of at most floor(log_ell D) digits, each zero or one. Hence every binom(D,j) divides lcm(1,...,D). The largest binomial coefficient is at least 2^D/(D+1). The claimed lower bound on the universal modulus follows without an estimate on the distribution of primes. It describes the integer size of the shared modulus, not the work required by every conceivable compressed representation of a tower profile.

## 6. A cutoff lower bound at fixed characteristic

Fix h>=1 and p=2. Encode

    product_{j=1}^h (x^(2^j)-x)

as a quadratic system with O(h) variables and generators: compute each successive square by a new equation, compute each successive product by multiplying the previous product by the indicated difference, and append an equation requiring the product times a new independent inverse variable to be one. As before append a free Y to the group. At residue degree f<=h the product vanishes for every x, because one factor is x^(2^f)-x. For f>h, an element x of degree exactly f over F_2 makes every factor nonzero. Choose an integral lift of that element, evaluate the chain exactly, and invert the unit product. The resulting support is {0} for all f<=h and N_0 for all f>h. A cutoff smaller than h would place degree h in the tail, but every gcd class of a modulus containing h also contains arbitrarily large degrees (for example h+kM). Hence any exact eventual description needs cutoff at least h. All equations can be taken with coefficients 0,1,-1, and the group is primitive due to the independent Y.

The lower bounds do not assert nonuniformity for unbounded ramification at small primes, nor do they identify the best asymptotic upper bound on the modulus or cutoff as the polynomial format changes.

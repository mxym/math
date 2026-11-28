# Joint polynomial gcd supports in every unramified local degree

## 1. Statement

Let K/Q be finite Galois with group G. For a prime p choose a place of K above p. Write D_p for the decomposition group, I_p for its inertia subgroup, and phi_p for the Frobenius generator of D_p/I_p. For f>=1 set

    H_{p,f} = preimage in D_p of <phi_p^f>,
    C_{p,f} = intersection_{sigma in H_{p,f}} S(sigma).

The table S is conjugacy-invariant on G. Each S(sigma) is a nonempty finite union of finitely generated additive submonoids of N_0^r, and S(sigma) subset S(sigma^a) for every a>=1. All definitions involving C are independent of the place choice. At an unramified p, C_{p,f}=S(Frob_p^f).

A tuple means r finite nonempty groups of nonzero integer polynomials in a finite shared set of variables. It is primitive if each group has no common nonconstant divisor over Q. For the unique unramified degree-f extension F_{p,f}/Q_p inside a fixed local algebraic closure let V_{p,f} be its support on O_{F_{p,f}}, namely all finite vectors of the minima, group by group, of the p-normalized valuations. Here p is a uniformizer in F_{p,f}; thus passing between nested unramified fields preserves the exact integer values.

Let B be a finite set of rational primes, and prescribe T_{p,f} subset N_0^r for every p in B and f>=1. Ask for one primitive tuple with those supports at B and with V_{q,f}=C_{q,f} at every other q and every f>=1. Such a tuple exists if and only if the following hold, separately for each p in B.

1. **Finite description in residue degree.** There are integers h>=0 and m>=1, and sets U_d indexed by d|m, such that T_{p,f}=U_{gcd(f,m)} for all f>h. The sets T_{p,j} for 1<=j<=h are the initial panels.
2. **Divisibility.** T_{p,f} subset T_{p,g} whenever f|g.
3. **Common content bound.** There is a vector c in N_0^r such that every entry of every T_{p,f} is coordinatewise >=c, and c belongs to each U_d. Initial panels need not contain c.
4. **Decomposition-gated directions.** Each initial panel T_{p,j} is a nonempty finite union of translates b+M with M a finitely generated additive monoid contained in C_{p,j}. Each U_d has such a description with M contained in C_{p,d}.

The necessity already holds if the table S is required only for f=1 at cofinitely many rational primes outside B. In the constructed realization, at every unramified q of K outside B the same formula S(Frob_q^f) also holds over *all* finite extensions of Q_q of residue degree f, using valuations normalized on their own uniformizers. The prescriptions at B, and the defaults at ramified primes of K, concern only unramified local extensions. There is no claim of prescribing Haar probabilities or describing arbitrary ramified extensions at those primes.

Every primitive polynomial tuple produces a family admitting this finite description at all exceptional primes, for some K and B: use a common splitting field of the geometric strata for the good table, and designate the finitely many primes where the model is not good. Thus the result is a classification of the full family of supports on the unramified towers, not merely a sufficient condition under a guessed periodicity promise.

## 2. Why the description is necessary

### 2.1. Uniform periodicity of the entire support

Fix p and the polynomial tuple, leaving f variable. Membership of a vector e in V_{p,f} is one generalized Denef--Pas formula with free value-group variables e only. It asserts the existence of integral coordinates for which each polynomial in group i has valuation at least e_i and one has valuation equal to e_i. Require all e_i to be finite nonnegative integers.

Use the uniform elimination form of Cluckers--Halupczok, Theorem 5.1.4, equation (5.1.6), in the theory gDP0 plus Presburger. Its hypotheses hold over every F_{p,f}, with compatible angular components obtained by choosing the same uniformizer p. This gives a finite disjunction of clauses: a Presburger condition on e and a residue-ring formula whose only dependence on e is through finitely many truncated cross maps applied to Presburger terms. In the notation of that source RF_n is the quotient by n times the maximal ideal, not the n-th power of the maximal ideal. Thus on our tower

    RF_n = O_{F_{p,f}} / p^{v_p(n)+1} O_{F_{p,f}}.
    cross_n(z) = p^z mod p^{v_p(n)+1}  if 0<=z<=v_p(n), and zero otherwise.

The latter assertion follows from the source's definition of cross_n and the use of p as uniformizer: choose the representative p^z when its valuation is z and its angular component is 1. Infinity, negative values, and valuations above v_p(n) give zero under the stated truncation convention. Valuations of fixed nonzero integer constants are constant on this tower. By splitting into the finitely many possible cross values using fixed Presburger equalities or inequalities, the entire formula becomes a finite union of fixed Presburger sets, each guarded by a pure residue-ring sentence. The predicate A_n on that sort, if used, is now just the list of the powers p^a in the displayed range together with zero. Angular components and residues of fixed integer constants yield fixed integer classes. No free value-group coordinate remains in the guards.

For a fixed length a the ring O_{F_{p,f}}/p^a is the ring W_a(F_{p^f}) of truncated p-typical Witt vectors. The finite Cartesian powers, ring operations, integer constants and truncation maps are uniformly interpretable by the Witt coordinate polynomials over F_p. Hence each guard translates to one sentence of the ring language over F_p, independently of f. The finite-field Galois stratification result of Fried--Haran--Jarden, Proposition 6.1 and the proof of Theorem 6.7 with no free variables, says that for sufficiently large f its truth depends only on the subgroup <Frob_p^f> in a fixed finite cyclic extension of F_p. Equivalently it depends on gcd(f,m_0) for that extension degree m_0. This can also be read from their counting statement for a sentence: the count of satisfying empty tuples is zero or one, and for each subgroup it is constant past the field-size threshold.

Use the least common multiple of these finitely many degrees and a single cutoff beyond all the finite thresholds. Then **all** the Presburger clauses determining V_{p,f} are identical for large f in each gcd class. This proves condition 1 for the *whole* support, uniformly in every exponent vector, rather than a separate degree-periodicity assertion for each fixed exponent.

### 2.2. Divisibility and the common least content

If f|g, then F_{p,f} embeds into F_{p,g} preserving normalized p-valuation. So the supports are included. Define c_i to be the minimum valuation of all nonzero coefficients of the given polynomials in group i. It is a lower bound on every minimum when evaluated at an integral argument. Divide by p^{c_i} in each group and choose a polynomial in it with nonzero reduction. The product of these r reductions is nonzero over F_p. It has a nonzero value on F_{p^f}^k for all sufficiently large f: for example use a residue field of size exceeding its total degree and the standard polynomial zero bound. At any lift of such a residue vector all the minima equal c_i. Every gcd class contains arbitrarily large f, so c is in each U_d. This explains the difference between finite panels and periodic tails. If a table is purely periodic from f=1, all its panels must contain the same least vector.

### 2.3. Local charts bound the directions

Here we recall the portion of the all-rational-prime support argument needed over F_{p,f}. Over Q log-principalize the product of the group ideals by a projective sequence of smooth blowups, an isomorphism off the zero locus of the product. Each group ideal pulls back invertibly. On the smooth result Y let the strict simple normal crossings labels be E_j, with multiplicity vectors N_j in N_0^r minus {0}. Let E_J^o be the intersections of the indicated labels with all other labels deleted. In a finite Galois extension L/Q containing K, split all the geometric components of these strata and of their closed intersections.

At almost all rational primes q the normal crossings model, ideals, open isomorphism and strata spread out, and the good support at degree one for gamma=Frob_q in Gal(L/Q) is

    union of <N_j : j in J> over strata E_J^o with a gamma-fixed geometric component.

Indeed properness and étale coordinates give positive independent orders at each residue point; by smoothness components in a stratum are disjoint, and fixed components have rational points at all sufficiently large good residue fields by Lang--Weil. Allowing zero coefficients does not change the union: a fixed component lies in a unique fixed component of each smaller smooth closed intersection, and transversality guarantees that its open stratum is nonempty. Chebotarev then identifies the displayed expression with S(gamma|K) for every gamma, already under the weaker cofinite f=1 requirement. The identical argument over finite residue extensions works uniformly for all f at the remaining good rational primes, since the point-count threshold is a bound only on residue-field size.

At any particular F=F_{p,f}, including when p is a prime of bad reduction of that model, the inverse image of O_F^k in Y(F) is compact open by projectivity. All finite vectors lift by the open isomorphism. Around any center y, the branches through y have analytic coordinates z_j vanishing there. The ideal identities express each group minimum as c'_i+sum_j N_ij v_p(z_j) on a sufficiently small coordinate polydisk: after factoring the local monomial from each polynomial, one quotient in each group is nonzero at the center, and the group minimum of the quotient valuations is locally constant. The coordinates of branches through y vary independently over p^{a_j}O_F after shrinking, so the finite support of the chart is exactly

    b + <N_j : j among the branches through y>,

where b is nonnegative because one can take every branch coordinate to have its minimal valuation a_j and project to an integral parameter. All finite points in a chart have nonzero branch coordinates; every nonzero choice of these coordinates contributes finite minima. Compactness gives finitely many such charts.

Under one embedding into the local algebraic closure, y is on a unique geometric component of its smooth open stratum. The absolute Galois group of F fixes this component. Its image on K is H_{p,f}: the image in D_p contains inertia and maps onto the subgroup of the cyclic residue quotient generated by phi_p^f. More explicitly, use the absolute local inertia exact sequence and the subgroup whose image in the procyclic residue group is f times that group. Therefore every sigma in H_{p,f} has a lift to the group acting on L that fixes this component. By the good support formula and Chebotarev, the chart monoid lies in C_{p,f}. This proves condition 4 for each initial panel.

For the bulk index d|m choose a large f=d(1+k m s_p) where s_p=|D_p/I_p|. It has gcd(f,m)=d and gcd(f,s_p)=gcd(d,s_p), so H_{p,f}=H_{p,d}. Hence the local argument at that f proves the required condition for U_d. This comparison is important: using an arbitrary large f in the gcd class without preserving H need not establish compatibility with C_{p,d}.

## 3. Ingredients for sufficiency

For every p that is ramified in K and outside B, add it to the finite designated set B' with cutoff zero and modulus s_p=|D_p/I_p|. At its bulk index d choose U_d=C_{p,d} and c=0. These sets satisfy all the required conditions. In particular finite intersections of finite unions of finitely generated additive monoids are again such unions: distribute intersections, represent a simultaneous equality of finitely generated nonnegative integer combinations by nonnegative integer points in a rational polyhedral cone, and project its Gordan generators to the common value.

We construct group ideals by products of powers of finitely generated integer polynomial ideals. The value of an ideal at an integral parameter is the smallest valuation of its generators; product values add and powers multiply the value. Powers zero are omitted. As in the rational-prime realization, every block with rays gets a distinct global binary tag t. Add new shared variables Z and use the generators Z_j-t_j wherever this block must be gated by its tag. At most one tagged ray block at any prime in any local extension can have all such differences in the maximal ideal. Also give each bulk block with zero rays its own tag so its offset can be gated uniquely. At the chosen tag all differences can be zero exactly.

An H-selector, for any subgroup H<=G, is the finite list of multiplication-table equations of the ring of integers A_H of K^H. In an integral basis with first element 1 (possible because Z times 1 is a primitive sublattice), use a coordinate for each other basis element, with W_1=1, and equations W_i W_j-sum_k a_ijk W_k. Their common zeros over a ring mean unital homomorphisms from A_H into that ring. Append 1+M V, using a shared new variable V, where M is the product of the finitely many rational primes at which the block is disabled. This ensures a unit generator at those primes and is exactly solvable in all local integer rings at other primes. In particular:

- At unramified q of K, in a field of residue degree f over Q_q, all the equations can vanish in the residue field only if Frob_q^f fixes a coset in G/H. When it does, all equations have a common exact solution in the integer ring: the finite étale Z_q-algebra A_H tensor Z_q has factors with residue degrees the orbit lengths of Frobenius on G/H. A factor whose residue degree divides f embeds into the maximal unramified subextension. This works even for a ramified input field over such q.
- At F_{p,j}, the selector for H_{p,j} can be exactly solved unless deliberately disabled. Indeed the subgroup H_{p,j} was defined as the image of its absolute local Galois group acting on K. Hence its fixed field embeds into F_{p,j}; its integral basis elements map into the local integer ring. It remains solvable over F_{p,f} if j|f.

Choose one good block per nonzero monoid in each chosen decomposition of S(sigma), for a representative sigma of each conjugacy class, with selector for <sigma> disabled at B'. With rays v_l and shared ray variables Y_l, give it in group i the factors

    (selector list, tag differences, Y_l)^{v_{l,i}}.

At unramified q outside B' it can supply precisely its entire monoid if the required Frobenius power is conjugate into <sigma>, and otherwise only zero. Its whole contribution is in S(Frob_q^f) by power containment. Those blocks realize all the allowed vectors, since the block indexed by a conjugate of Frob_q^f is present for every nonzero allowed component, and Y_l=1 always permits zero. They are all inactive at designated primes. Later proof shows no changes to their support outside B'.

## 4. Cuts between finite and large residue fields

Fix p in B' with data h,m,c. Put the global constant factor (p^{c_i}) into group i. It supplies c at p and is a unit elsewhere. Every offset b used at p is coordinatewise >=c. There are two kinds of offset factors at p. They use shared address variables T=(X,T_2,...,T_k) and the same binary tags as above where indicated.

**Small addresses.** Consider the finite set of tuples

    A = union_{j=1}^h F_{p^j}^k   in the algebraic closure of F_p.

It is empty for h=0. Partition it into Frobenius orbits. Every orbit has a degree j<=h, the degree of the field generated by its coordinates. Take k sufficiently large to supply at least one distinct degree-j orbit for every piece of the initial panel T_{p,j}: for example choose the first coordinate of degree exactly j, and the others arbitrary in F_{p^j}; the number of resulting orbits tends to infinity with k. Assign the pieces of T_{p,j} to these distinct orbits. Assign each unused orbit of exact degree j a point b of T_{p,j}, with no rays. A common k can be used for all p.

Every orbit in A is the common zero set of a finite list of integer polynomial reductions over the algebraic closure. To construct the list for a tuple a, choose a primitive element beta of its field F_{p^j}; express beta as a polynomial l(a) over F_p, and each coordinate a_i as h_i(beta). Use the minimal polynomial P of beta and the equations P(l(T))=0, T_i-h_i(l(T))=0. Conversely a solution has l(T) equal to a conjugate of beta and so T equal to the corresponding conjugate tuple. After choosing integer representatives of the equation polynomials R_b, replace each by R_b+p U_b with a separate slack variable shared across blocks. These congruences hold on precisely that residue orbit. If the residue of T is in the orbit, all the adjusted equations can be made zero exactly, simultaneously, by setting U_b=-R_b(T)/p. Here we use unramified input fields at p: having positive valuation means divisibility by p in their integer rings. Let A_o be the resulting list for orbit o.

For the piece b+M at orbit o put the factor

    (p, A_o)^{b_i-c_i}

in group i, where listing A_o means all its entries are generators. This **untagged** offset has exactly the stated valuation b_i-c_i whenever the address is in o, regardless of slack variables, and zero otherwise. Its use without a tag ensures a nontrivial required offset cannot be lost at small degrees by deliberately choosing an inactive tag. For each ray v_l of that orbit also place the tagged factor

    (A_o, selector for H_{p,j}, tag differences, Y_l)^{v_{l,i}},

with the selector disabled at B' minus {p}. Ray variables remain independent of addresses, slack, and selector variables.

**Large addresses.** Form

    D_h(X) = product_{j=1}^h (X^{p^j}-X)

with empty product 1. The additional shared-variable equation D_h(X) U-1 is a unit modulo p for every input at f<=h. If f>h it can be made exactly zero by taking X of residue degree exactly f, so each factor is a unit and U can be its inverse. Moreover, if it is zero modulo p, the residue of X is outside all small fields, so no small orbit address can be present.

For each d|m, choose a monic lift P_{p,d}(J) of a monic irreducible polynomial over F_p of degree d, with J a further independent shared variable. Its roots modulo p exist exactly for d|f, and are simple, hence lift to exact roots. For a bulk piece b+M of U_d let B_o be the list D_h(X)U-1, P_{p,d}(J), and its own binary tag differences. The bulk factors in group i are

    (p, B_o)^{b_i-c_i},
    (B_o, selector for H_{p,d}, Y_l)^{v_{l,i}},

with the same disable convention at other designated primes. No selector is needed when the piece has no rays. All the coordinate sets apart from the shared X are independent where exact simultaneous solutions are required: the bulk inverse variable U, J, the tag, the fixed-field selector variables, and Y_l can each be set on their own. Slack variables for the small addresses are separate from this bulk U. Throughout, lists for blocks can reuse the same coordinates as long as their stated internal independence is respected.

## 5. Exactness everywhere

At a designated p, all constants and offsets from other primes are units; their rays are disabled by the prime selector. Good blocks are disabled too. If f<=h then every T-residue is in exactly one orbit in A. The untagged small offset therefore forces c+(b-c)=b for that orbit. Its degree j divides f, so b plus any enabled ray combination belongs to T_{p,j} subset T_{p,f}; no bulk block is active. Conversely choose one of the assigned orbits of degree f to realize any of the pieces of T_{p,f}; set all its adjusted address equations to zero, the tag exactly, solve its H_{p,f}-selector, and choose Y_l=p^{a_l} for the requested combination. All other ray factors are inactive. This realizes precisely the requested small panel even if c does not occur there.

If f>h and a small orbit is present then the bulk inverse gate is a unit and the contribution is a point of T_{p,j} subset T_{p,f} with j|f. If no small orbit is present, the output is either c or b plus an allowed ray combination from a single bulk block: two bulk offsets cannot be active because they have different binary tags. Its degree d divides f and m, so belongs to U_{gcd(f,m)} by divisibility of the bulk panels. The default c in the latter panel is guaranteed. Conversely for d=gcd(f,m), every piece of U_d is realized by choosing X with full residue degree f, setting the inverse equation to zero, lifting a root of P_{p,d}, choosing the tag and solving the H_{p,d}-selector over F_{p,f}, then setting the ray variables. X ensures every small offset or ray is inactive. Thus the entire bulk panel, not just its eventual large directions, is realized at every f>h.

At q outside B' all offset factors and constant factors are units. At most one tagged ray block contributes. If it is a graft for p and index j, its selector can contribute only if Frob_q^f is conjugate into H_{p,j}, so its allowed M lies in S(Frob_q^f) by the condition M subset C_{p,j}. The same argument is valid when the input is a ramified finite extension of Q_q of residue degree f, with its own uniformizer. Good blocks can still realize all of S(Frob_q^f) without interference by setting their tags exactly. This proves exactness and shows that no additional exceptional primes are introduced. The constants and offsets become unit ideals over Q, and each ray factor includes both the independent Y_l and the polynomial 1+MV not involving Y_l. No nonconstant prime divisor divides all generators of such a factor, nor of their product, since a common prime divisor in the quotient domain would have to divide all generators of at least one factor. Expanding generating lists gives the primitive integral tuple.

## 6. Finite decision from exact Presburger data

For given p,h,m and Presburger panels, the conditions above are effective. First test nonemptiness, the existence of c by a Presburger sentence, and the relative shifted-monoid condition for each panel as in the rational-prime support classification. Here is a summary of the latter test. Partition a quantifier-free panel into retained residue cells of rational polyhedra P in the nonnegative orthant. Pick a common multiple q of all relevant congruence moduli strictly greater than all absolute inequality constants of C. Then each cell must satisfy q(rec(P) intersect Z^r) subset C. Necessity follows by taking an integer recession direction, following a residue-preserving ray until one monoid cone captures an infinite subsequence, and taking a common large multiple; its sign and congruence pattern in C is the same as that of q times that direction. Sufficiency follows by reducing the coefficients of finitely many integral recession rays modulo q to leave boundedly many lattice anchors, then adjoining the corresponding Gordan monoid in q Z^r. Each containment is a Presburger sentence. This part makes no new claim about general Presburger complexity.

The full tower divisibility condition can also be checked finitely. Test:
- T_{p,j} subset T_{p,k} for 1<=j|k<=h;
- U_d subset U_e for d|e|m;
- T_{p,j} subset U_e for 1<=j<=h, e|m, gcd(j,m)|e.

To see necessity of the third case, choose a sufficiently large multiple of lcm(j,e) with gcd exactly e with m; multiply by any sufficiently large integer congruent to 1 modulo m. For the second, choose a sufficiently large f of gcd d and apply the same extension argument with f in place of j. The three tests exhaust the possible divisibility pairs, since a larger degree in a divisible pair cannot fall in the initial panel while the smaller one lies in the tail. No computational complexity bound for the full construction or for extracting number-field data is claimed.

## 7. An initial panel without the generic least vector

Let K=Q(sqrt(2)), G={1,tau}, S(1)=N_0^2 and S(tau)={0}. Use p=3, cutoff h=1 and modulus m=2; prescribe

    T_{3,1} = {(2,1),(1,3)};
    U_1 = {(1,1),(2,1),(1,3)};
    U_2 = U_1 union ((2,3)+<(1,1),(2,0)>).

The content vector c=(1,1) is absent at f=1. The inert prime 3 has C_{3,f}={0} for odd f and N_0^2 for even f, so only the even bulk panel carries nonzero rays. Give the residues X=0,1,2 the respective small offsets (1,0),(0,2),(0,2) beyond c, via the capped ideals (3,X-a). Those suffice with X in F_3, and preserve the same points at larger f. For the additional even-degree bulk piece use the equations

    (X^3-X)U-1,   J^2-2

and a separate binary tag. Once both hold modulo 3, add (1,2) to c by the capped offset, and use the rays (1,1),(2,0) gated by the same equations and the selector for the quadratic field. At 3 it is exactly solvable for even f. One may use W^2-2 as that selector, since this is the integral algebra equation for Z[sqrt(2)]. A prime gate 1+2V disables it at 2, where the unchanged default is {0} for all unramified degrees. Use the good orthant block with the same W^2-2, a different tag, and prime gate 1+6V. The exact supports follow from the construction; the tests verify finite residue and valuation panels independently.

The finite initial cutoff is essential. For instance a scalar group (p(X^p-X),p^2) has support {2} in degree one, and {1,2} in every larger unramified degree. These supports are monotone in divisibility, but are not periodic from degree one: degree 1 in every putative period class is repeated arbitrarily far out.

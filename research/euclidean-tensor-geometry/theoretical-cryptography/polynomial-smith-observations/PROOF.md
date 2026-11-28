# Exact polynomial Smith observations at a scalar depth

## 1. Model and results

Let R be a finite commutative chain ring of length e with uniformizer π and residue field k=F_q. Thus (π^e)=0 and (π^{e-1})≠0. Use v(0)=e and v(x)=i for x∈(π^i)∖(π^{i+1}). For any n×n matrix the Smith exponents, in nondecreasing order, are in {0,…,e}, with e for a zero diagonal entry. Fix n≥1 and 1≤h<e. The hidden object is a conjugacy class of A=π^h B. A query is any public scalar polynomial f∈R[X]; the response is the whole Smith tuple of f(A). The matrices, entries of f(A), vectors f(A)v, and polynomial-matrix Smith form of XI−A are not supplied. This is an exact decision-tree model; it makes no claim about computing Smith responses, their implementation, or bit complexity for a hidden explicit matrix.

Write S=hn and u=max(0,e−S). For a monic degree n polynomial P∈R[Y] with irreducible residue, consider the class of A=π^h C_P, where C_P is multiplication by Y on R[Y]/P in the power basis. Such objects will be called irreducible-residue companions. The full observable equivalence on them is exactly equality of P modulo π^u, including equivalence of all P if u=0 (Theorem A).

**Distinct residue labels (Theorem B).** Take any nonempty public list of L distinct monic degree n irreducibles in k[Y], with one arbitrary known fixed lift P per label. Define c_0=1 and
\[
c_{j+1}=c_j+\left\lfloor\frac{e c_j}{S c_j+1}\right\rfloor .
\]
The maximum number of nonempty transcript leaves on this list in j adaptive queries is min(L,c_j). The optimal worst-case classical randomized probability of correct identification in j queries is min(1,c_j/L). Thus the least zero-error worst-case budget is the first j with c_j≥L, or infinity if no such j exists. If every probe must have degree at most r≥0, replace the increment by the minimum of its displayed expression and floor(r/n). The claims include e≤S, where no nontrivial information is ever returned.

**All lift labels at first informative depths (Theorem C).** Assume S<e≤2S, so u=e−S≥1. Take any nonempty list of L distinct monic degree n irreducible residue polynomials, and all their monic lift classes modulo π^u. There are LQ^d observable classes for Q=q^n and d=u−1. Put
\[
T_d(j)=\sum_{0\le i\le j}[z^i](1+z+\cdots+z^{Q-1})^d \quad(j\ge0).
\]
The maximum number of nonempty transcript leaves is
\[
K(L,d,j)=\mathbf 1_{L>j}+\sum_{i=0}^{\min(L,j)-1}T_d(j-i),
\]
where an empty sum is zero. Optimal worst-case classical randomized success is K(L,d,j)/(LQ^d). The least zero-error worst-case budget is L−1+d(Q−1). Neither budget statement about all lift labels is asserted above e=2S. A known single residue label is L=1; in that case its formula actually persists up to e=2S+2, as explained in §4.

**General residue similarity (Theorem D).** Without the irreducible-residue companion promise, the full observations determine the similarity type of the reduction of B whenever e≥S+1, and, for q=2,n=2, already whenever h<e. For every other (q,n), if h<e≤S, two different residue similarity types have identical observations. Thus this is the exact depth for general residue similarity (within h<e), not a claim about full similarity over the chain ring or the optimal query count on general matrices.

The choice of B dividing A does not affect its reduction: the annihilator of π^h is (π^{e-h}), which is contained in (π), entrywise. If two such A are conjugate, their B reductions are conjugate, by cancelling the scalar at least modulo π. The same argument actually gives equality of the B similarity classes modulo π^{e-h}, but we will only use the residue implication and the observable precision u≤e−h.

## 2. Normalization and the whole observation equivalence

Fix P as above and write S_P=R[Y]/P with θ=Y mod P. Monic division gives the R-basis 1,θ,…,θ^{n-1}. The quotient S_P/πS_P=k[Y]/bar P is a field and πS_P is nilpotent. Thus every element outside πS_P is a unit: lift an inverse in the field and invert the nilpotent error by the finite geometric series. Every nonzero element in π^a S_P∖π^{a+1}S_P is π^a times a unit, by the free basis. Its multiplication operator is π^a times an invertible matrix, so every Smith exponent is a. For zero, all exponents are e. These statements apply to the observed scalar f(π^h θ), and are unchanged by a conjugate of π^h C_P.

For f(X)=Σ_j c_j X^j put F(Y)=f(π^hY). Terms with hj≥e are zero. If F=0 all responses are e. Otherwise let a be the minimum valuation of its coefficients. A coefficient c_jπ^{hj} has valuation min(e,v(c_j)+hj), by the chain ring unit description, with zero treated separately. Divide the coefficients of F by π^a to obtain G in (R/π^{e-a})[Y]. This normalized G is unique: in a chain ring multiplication by π^a has kernel (π^{e-a}). Its residue g is nonzero, and
\[
\deg g\le \min(\deg f,\lfloor a/h\rfloor).
\tag{1}
\]
The response exponent is a plus the valuation of G(θ) in the free quotient over R/π^{e-a}, with its zero valuation truncated at e−a. In particular, the response is a unless bar P divides g.

If u=0, (1) always has degree <n, so the response depends only on f. If u>0 and two P agree modulo π^u, then for a<S both yield a. For a≥S the normalized rings and the element θ agree modulo π^{e-a} since e−a≤u. Thus the observations agree for every f. Conversely, for any monic Q=Σ_{j=0}^n b_jY^j, the probe
\[
F_Q^{\rm probe}(X)=\sum_{j=0}^n b_j\pi^{S-hj}X^j
\tag{2}
\]
is valid and evaluates at π^hθ as π^S Q(θ). The label Q itself gives zero. At a different P, Q(θ)=(Q−P)(θ), whose coefficients are exactly its coordinates in the power basis since deg(Q−P)<n. Therefore the exponent is
\[
S+\min\bigl(u,\min_{0\le j<n}v(b_j-P_j)\bigr)
\tag{3}
\]
when u>0, and distinguishes labels differing modulo π^u. This proves Theorem A. In particular, Theorem C's targets are precisely observable classes even when their original monic lifts have arbitrary higher coefficients.

## 3. Exact bounded-pool transcript capacity for distinct residues

By (1), for a nonzero F at baseline a there is one default response a; at most
\[
\left\lfloor \min(r,\lfloor a/h\rfloor)/n\right\rfloor
\tag{4}
\]
labels can have nondefault responses in the degree r variant. Indeed distinct degree n irreducibles are relatively prime over the residue field. Nondefault answers lie in the e−a levels a+1,…,e. Drop r from (4) in the unrestricted model. The default branch can be empty.

The necessary constraints suffice to realize any assignment on any current label list: choose a baseline a<e and targets t_P∈{a,…,e}, with at most the number in (4) targets >a. For b=a,…,e−1 define
\[
H_b(Y)=\prod_{P:t_P>b}P(Y)=\sum_{i=0}^{\deg H_b}b_{b,i}Y^i,
\qquad
f(X)=\sum_{b=a}^{e-1}\sum_{i=0}^{\deg H_b}b_{b,i}\pi^{b-hi}X^i .
\tag{5}
\]
The repeated empty product means 1. The number of factors never rises with b, hence h deg H_b≤a≤b and the coefficients are valid. They obey the degree cap if one is imposed. At label P with target t<e, every term b<t evaluates exactly to zero in R[Y]/P, because the factor P is in the product. At b=t the product reduces to a product of distinct other irreducibles. It is a unit at θ, so this summand has valuation t, and subsequent summands cannot cancel it. At a target e all summands vanish. No coefficient field is needed; in particular, multiplying reduced factors without choosing the actual lifts is not the argument.

Induct on remaining queries. With no queries the leaf count of a nonempty list is 1. If j further queries give at most c_j leaves on any list, a first probe with baseline a can produce at most c_j default leaves and at most min(floor(a/S),(e−a)c_j) nondefault leaves, because a leaf is nonempty and there are at most floor(a/S) labels in the latter union. The degree cap imposes floor(r/n) as another minimum. The identically zero probe cannot improve this. This is a bound on all leaves, not only on fully separating trees. Conversely, choose any c_j or fewer labels for the default branch and distribute the desired nondefault labels among tail levels with at most c_j labels per level. If L is smaller than the formal bound, use no more labels than L. Formula (5) realizes the assignment and induction separates every label when the total list has size at most the resulting capacity. For larger lists one can separate an arbitrary subset of that capacity; on the full list it still has at least as many nonempty leaves. The upper bound is therefore attained.

For integer t≥0 and c≥1, the smallest a that permits t nondefault labels is at least St, and the tail allows t labels exactly when e−a≥ceil(t/c). Thus the largest permissible t satisfies St+ceil(t/c)≤e. For t>0 this also ensures a<e; for t=0 choose a=0. Equivalently t(Sc+1)≤ec. This gives the recurrence and its capped version.

Use uniform labels as an upper bound on worst-case success: every fixed deterministic tree guesses at most one correctly per nonempty leaf, and averaging over its coins does not improve this bound. Conversely, choose a uniform random subset of size min(c_j,L) and run a tree that separates that subset, with arbitrary results on branches not prescribed for it. Every fixed label is in the subset with probability min(c_j,L)/L and is correct when included. For zero-error worst-case budgets, all labels must fit the capacity; this also rules out bounded-query zero-error randomization below the deterministic budget. For example, when e=S+1 each increment is exactly 1, so even though all labels are distinguishable, L−1 probes may be necessary. The result concerns explicit query counts; constructing (5) from its indicated label products uses elementary polynomial arithmetic over R, with no assumption that an exponentially long input label list is succinctly accessible.

## 4. What a general probe becomes when S<e≤2S

In the stated joint range S<e≤2S, whenever a candidate residue polynomial divides g, there is at most one such residue label χ among the candidates, and it occurs with multiplicity one: deg g≤floor((e−1)/h)<2n. Write g=χH_0, with H_0 coprime to χ. There is a unique monic degree n factor Q of G over R/π^{e-a} with residue χ; the complementary factor H is a unit on every companion with residue χ. Here H is allowed to have leading nonunits or changing degree.

For completeness, monic division gives the following direct factor-lifting argument including nonmonic G. If a monic Q_l has been found modulo π^l, choose a monic lift to the next precision and divide G by it, getting a quotient reducing to H_0 and a remainder π^l R_l of degree <n. To change the monic divisor by π^lΔ, deg Δ<n, the new remainder divided by π^l modulo π is R_l−Δ H_0 mod χ. This follows by substituting the new divisor in the division identity; only the residue quotient matters. There is exactly one Δ modulo π with the desired zero remainder, since H_0 is invertible in k[Y]/χ. Induction from χ to l=e−a proves existence and uniqueness. The quotient residue H_0 then shows its value at any θ with residue χ is a unit by §2. Hence the response on that residue is a plus the truncated minimum coefficient valuation of P−Q, by the same power-basis argument as (3). The truncation is at e−a, and Q may be extended arbitrarily modulo π^u because a≥S. For all other labels the response is the known baseline a.

Choose any set of representatives for R/π and write coefficients successively as digits, from low π-adic place to high, using recursive division modulo the remaining precision. This gives a trie independent of any additive structure on the digits: coefficient vectors sharing the next j levels are exactly the vectors congruent modulo the corresponding power of π. Once a residue label is fixed, a monic lift class is a length d=u−1 word over Q=q^n vector digits. By the above lifting, every probe is either constant or a deterministic function of a full probe (2) targeted at one residue label with one guessed word. Such a full probe reports a distinguished miss for every other residue, and for the matched residue the exact common-prefix length from 0 to d (after subtracting the baseline S+1). Conversely every such probe is available in degree n. Thus replacing arbitrary probes by these full probes, at the same cost, cannot reduce achievable success; the full-probe model is exact.

For one *known* residue χ only, the same reduction remains true through e=2S+2. If the factor χ occurs just once in g, the same monic-factor argument applies (regardless of the degree of the coprime cofactor). If it occurs at least twice, then a≥2S and e−a≤2. Write G=Q_0^2 H+πU using any monic lift Q_0 of χ and a lift of the residue cofactor. Every candidate value Q_0(θ) is divisible by π; the first term is zero modulo π^{e-a}. The residue of U(θ) in k[Y]/χ is fixed and is all that could matter for the valuation of πU at this precision. Thus this case is constant too.

The band restrictions concern a structural reduction, not just a proof technique. In the joint-residue problem the reduction can fail at e=2S+1. For example take q=5,n=h=1,e=3 and any four distinct linear residue labels. Form the product of two known monic lifts and encode it at baseline 2S. The two selected residue buckets have exponent 3, and the other two have exponent 2, since their residue evaluation is a unit. A single full probe targets at most one residue and is constant on the other three. No function of its answer gives this two-against-two split. In the known-residue problem the reduction to a function of a single prefix probe can already fail at e=2S+3: take q=2,n=2,h=1, e=7, and χ=Y^2+Y+1. Let Q_0 be a monic lift and let Q_1=Q_0+π. Encode Q_0Q_1 with baseline 4. In two of the four possible first lift-digit branches, the valuation of this product is at least 3 before scaling, while in the other two it is exactly 2 (the two factor values have valuation 1 there). Thus the returned exponent splits the four entire first-digit branches two against two. Every single prefix probe is constant on the three branches outside its guessed first digit; no function of its answer can give this split. This example does not classify optimal capacity outside the stated regimes.

## 5. The prefix-tree capacity and minimax

For a single residue label with d remaining digits, suppose t potential first digits are still allowed and every one carries a full Q-ary subtree of depth d−1. Write M(d,t,j) for its maximum nonempty leaves in j prefix probes, d≥1,1≤t≤Q. Use M(0,t,j)=1 when there is just the empty word and M(d,t,0)=1. For t=1, the first digit is fixed and M(d,1,j)=T_{d-1}(j), writing T_{d-1}(j) for the full suffix tree. For t≥2,j≥1 the first probe chooses a first digit. Guessing an inadmissible digit yields no information. With an admissible guess, a first-digit mismatch leaves t−1 eligible digits and j−1 probes. On the match, the suffix comparison is included in the same first reply; that branch is a full suffix problem with j probes, its first suffix guess already specified. Its optimum is attainable with this first guess: automorphisms of the full rooted Q-ary tree act transitively on guesses, so any optimal first guess can be relabeled without changing its number of leaves. Thus
\[
M(d,t,j)=M(d,t-1,j-1)+T_{d-1}(j).
\tag{6}
\]
The recurrence also covers an optimal strategy which elects not to use all j: refining by an available nonconstant query cannot reduce the number of nonempty leaves. Unrolling t with the endpoint or with j=0 gives
\[
M(d,t,j)=\sum_{b=0}^{\min(t-1,j)} T_{d-1}(j-b).
\]
With T_0(j)=1 this is exactly the coefficient-sum formula for T_d(j)=M(d,Q,j).

For L labels, a full probe picks one residue. Outside it, the state is the uniform union of L−1 full tries with j−1 probes. Inside it, by the same first-guess argument the capacity is T_d(j). With K(0,d,j)=0 and K(L,d,0)=1 for L>0, this gives K(L,d,j)=K(L−1,d,j−1)+T_d(j) for L,j≥1. Unrolling proves the stated formula. Attaining LQ^d requires every leaf in every label; for L≥2 the deepest remaining label (after L−1 misses) still needs d(Q−1) probes, equivalently the displayed recurrence and the top nonzero degree of (1+…+z^{Q−1})^d give the same minimum. More explicitly, if j<L−1 there is a nonempty missed group of at least two labels, and if j≥L−1 the last label's individual capacity is T_d(j−L+1), strictly below Q^d exactly when j−L+1<d(Q−1). The case L=1 follows from T_d alone; d=0 is included.

Uniform labels and one representative per leaf give the same randomized upper bound as §3. For equality, take a maximum-leaf tree, output one member of each leaf, and apply uniformly random permutations of the residue labels and of the child branches at every internal trie node. These finite automorphisms permute possible labels transitively and preserve miss/prefix answers, with relabeled guesses always legal by (2). Every fixed label therefore has average success exactly the uniform mean K/(LQ^d). The randomized lower bound does not assume uniform matrix representatives: the oracle only depends on the lift class, so success against any representative of a fixed class is the same. This proves Theorem C.

## 6. Sharp depth for determining an arbitrary residue similarity type

Suppose e≥hn+1. For each monic irreducible φ in k[Y] of degree s≤n, choose any monic lift and use the powers H=tilde φ^j of degree sj≤n for 1≤j≤floor(n/s). Encode π^{hsj}H(B) as a probe on A as in (2) with hs j in place of S. Since hsj<e, the number of returned Smith exponents exactly hsj is the rank of H(bar B): multiplying a matrix with Smith exponents a_i by π^{hsj} adds hsj and truncates at e, and its mod-π rank counts precisely a_i=0.

On the rational canonical primary block k[Y]/φ^a, the nullity of φ^j is deg(φ) min(a,j). On other primaries it is zero. First differences of nullities, divided by deg(φ), therefore count the φ-primary blocks of size at least j. This classical primary-block computation determines the residue rational canonical form. It may use enumeration of all small-degree irreducibles and is not a polynomial query bound in n or log q.

If there are two degree n irreducibles, their companions give different reductions and the same full observables when e≤hn, by §2. For n=1 this depth range is empty under h<e. For n=2 there are q(q−1)/2 degree-two irreducibles, so only q=2 is exceptional. When n≥3, at least q^n−Σ_{j≤floor(n/2)}q^j elements of F_{q^n} have degree n: an element of smaller degree belongs to a proper subfield of degree at most floor(n/2). This lower bound is at least 2n, by q≥2 (divide by q^n and compare with q=2; check n=3 and use floor(n/2)+1≤n−1 for n≥4). Every irreducible has n distinct roots, giving at least two.

For q=2,n=2, the two probes π^h I−A and A give the two nullities of bar B−I and bar B at any e>h. They distinguish the six possible rational canonical types: irreducible quadratic, two different roots, and scalar or a single size-two Jordan block for each of the two repeated linear roots. Their ordered nullity pairs (for bar B,bar B−I) are (0,0),(1,1),(2,0),(1,0),(0,2),(0,1). This completes the depth assertion.

## 7. Scope

This is an observation theorem for an explicitly defined finite algebra oracle; there is no cryptosystem, actual target, side channel, or access assumption. Ordinary cyclic similarity classification and primary nullities are prior algebra, and monic Hensel factor lifting is standard. The added mechanism is a sharp precision loss in the scalar-depth Smith oracle, the exact multilevel bounded-pool realization, and the finite-depth reduction to prefix probes yielding the complete randomized transcript profile. The distinct-residue result is all-depth; the joint full-lift profile is restricted to e≤2hn, where the residual hitting factor occurs only once. The single-known-residue formula also holds through e=2hn+2. Outside those ranges the observation equivalence remains exact, but no analogous full-lift query budget is asserted. The separate general-matrix result determines a reduction, not all lifts or their Smith-query complexity.

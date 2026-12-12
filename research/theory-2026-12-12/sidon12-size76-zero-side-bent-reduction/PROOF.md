# A bent-function reduction on the zero-sum side, and two coupled spectra

Let P be a Sidon subset of binary twelve-space of size 76, of affine hyperplane width at most 45, with sum g≠0. On H=g⊥ use the quadratic form q obtained by taking half the weight of a character on P, modulo two. Fix a in the polar radical with q(a)=1.

By [G §§1–2](https://github.com/mxym/math/blob/25ebe20c8d29a50b0f1143b1bacb491e7a9fb39a/research/theory-2026-12-12/sidon12-size76-g-side-projected-ranks/README.md) one side sums to zero, the other to g. Translate both into ker a and project to X=ker a/⟨g⟩, retaining multiplicities and denoting the remaining lift coordinate by λ. The two projected lists have sum zero, and both sizes belong to {34,38,42}. In this note the **zero-sum side** comes first. Write N for its size, c for its projected multiplicities and r for the binary rank of A=∑yyᵀ over its projected entries.

**Necessary conditions.**

1. For all three N, r≥2.
2. If N=34 and r=2 then the zero-side projection has a bent cubic-or-lower phase. After one normalization it differs on a single four-point plane from either a 32-point Sidon set or a 33-point Sidon set partitioned into eleven concurrent line triples (three noncentral points of each binary affine two-flat through a common center). Both auxiliary sets have an explicit three-valued nonprincipal spectrum after centering.
3. In this rank-two case the two spectra must satisfy the simultaneous equations (6)–(8) below. In particular the entire ordinary magnitude-ten spectrum of the 42-point side lies among specified zeros on the other side.

These are not exclusions of rank two, of any of the three section sizes, or of size 76. The [6/8/8 lower bounds](https://github.com/mxym/math/blob/856d4cd6cbc72c7732dd67b7de7451be5bcbb428/research/theory-2026-12-12/sidon12-size76-g-side-34-rank-six/README.md) concern the **other** side.

## 1. An inverse triple count

Use unnormalized Walsh transforms, normalized inverses, unnormalized XOR convolution * on X, δ the point mass at zero, and 1 the constant function. Set U=ĉ and α=(−1)^((U−2)/4). As in G, at every nonprincipal character αU∈{2,−6,10}: each projected list has even evaluation weights, and the ordinary magnitudes add to at most 14. The same quadratic-sign argument applies to either ordinary spectrum. Its sign exponent has polar matrix A, and its normalized inverse J can be supported on W=im A by translation of the list, multiplying α by the corresponding character. The values on W then have magnitude 2^(−r/2), and their sum is α(0).

Let m count unordered pairs of distinct entries by projected sum, e=m(0), and τ count unordered triples of distinct entries by projected sum. True pair sums are distinct, so m≤2, e≤1. For a fixed true triple sum, the triples are disjoint (a common point would repeat a pair sum) and none can target an occupied point by the Sidon property. In particular

    0 ≤ τ(x) ≤ (2−c(x)) floor(N/3).                             (1)

The transform U³ inverts to (3N−2)c+6τ. At nonprincipal characters U³=6αU²+52U−120α. Using U²=N+2 m̂ and evaluating the correction at the principal character gives

    τ + (N/2−9)c = h · 1 + (N−20)J + 2(m*J),                    (2)
    h=5,10,10 for N=34,38,42.

The elementary counting identity m*c=3τ+(N−1)c will also be useful.

At rank zero J is +δ,−δ,+δ respectively. For N=38 the right side of (2) at zero is negative; for N=42 it is at least 32 whereas (1) bounds the left side by 28. For N=34 the value there is 19+2e. If c(0)=2 this is impossible by (1); if c(0)=1 then τ(0)≥11. Eleven disjoint triples at the remaining true lift would leave one entry of the 34. As the true sum is zero, this leftover must be their common target, which is unoccupied. This step specifically uses the zero-sum side.

Otherwise c(0)=0. At a nonzero occupied position (2) entails c(x)=1 and m(x)=2 since 8c(x)≤5+2m(x). Hence e=0, so (m*c)(0)=68 but 3τ(0)=57, impossible. This proves the first assertion.

## 2. A flat Walsh transform and a signed list

From now on N=34 and r=2. The four values of 2J on W are three plus ones and one minus one. Translate within W to place the minus at zero, and put j=2J, zero outside W. In dual coordinates in which the two restrictions to W are z₁,z₂, the sign α is positive for restriction zero and negative for any other. Define

    f(z) = (α(z)U(z)−2)/8 modulo two.

This is integral, including at zero where the expression before reduction is 4. Its binary degree is at most three: the integer multilinear polynomial of U has degree-d coefficients divisible by 2^d. For d=2 they are divisible by eight unless the indices are 1,2, since A has only this nonzero off-diagonal pair in adapted coordinates. Multiplying by α=1−2z₁−2z₂+2z₁z₂ makes all terms of degree at least four divisible by 16 (reduce squares to first powers). Divisibility of all coefficients of αU−2 by eight follows from its values by finite differences.

Off zero f is the square of its integer precursor. Thus as a real indicator it equals (U²−4αU+4)/64 minus 16 at the principal character. The Walsh transform of the sign (−1)^f on the 1,024 sites is

    B(x) = 32 − 192δ(x) − 64m(x) + 64(j*c)(x).                 (3)

Every value is 32 modulo 64, so each square is at least 1,024. Parseval gives exactly that mean square. Therefore |B|=32 everywhere: f is bent.

Let n=∑_{x∈W} c(x). First c(0)=0: at zero the right side of (2) is −2−e+∑_{x∈W∖{0}}m(x)≤4, too small for c(0)≥1. The value of (3) at zero now gives n−e∈{2,3}. If n=3,e=1 and the three projections in W are distinct, put p=∑_{x∈W∖{0}}m(x). Then τ(0)=p−3 and p=(m*c)(0)=3(p−3), impossible. If instead a doubles and b is single in W, put d=a+b. We have m(d)=2, and τ(a)=0 implies by (2) that m(b)=m(a)+1. Hence τ(0)=2m(a), but (m*c)(0)=3m(a)+1 cannot equal 3τ(0). These exhaust n=3,e=1.

Put

    D=c−j,       D̂=U−2α,      D̂(0)=32,    D̂(z)∈{0,−8,8} off zero.
    D*D*D = 64D + 30 · 1.                                     (4)

The last equality is immediate by cubing the spectrum. There are just two forms:

* If n−e=3 then n=3,e=0 or n=4,e=1. In both cases all three nonzero positions of W are occupied, with the only possible duplicate in W. Thus D is an ordinary set of size 32. Formula (4) at each entry gives 94=3·32−2; there is no distinct triple targeting an entry. D is Sidon.
* Otherwise n=2,e=0. At the unique unoccupied nonzero point z of W the list D has coefficient −1; elsewhere it is zero or one. Let D=P′−δ_z, with P′ a 33-point set not containing z. Its signed support has 34 entries. The part of the triple convolution with repeated indices is (3·34−2)D=100D, since each coefficient on the support squares to one. At z, (4) therefore gives (−34+100)/6=11 triples from P′ summing to z. At each x in P′ it gives signed triple count (94−100)/6=−1. Consequently the number of pairs of P′ summing to x+z is one plus the number of distinct triples of P′ summing to x. Summing over x in P′, the left side is 3·11 and the right side is 33 plus four times the number of zero-sum four-sets in P′. Thus P′ is Sidon. The eleven triples at z are disjoint and partition P′. After translating by z they become triples of the form u,v,u+v, and the nonprincipal spectrum of the translated set is in {1,−7,9} by (4).

## 3. Coupling to the 42-point g-sum side

In the same space X write c′,m′,V,α′,J′ for the analogous ordinary quantities of the other side, of size 42. The sign α′ has its actual coordinates, not an independently shifted copy while keeping c′ fixed. Put

    I={z≠0: |U(z)|=|V(z)|=6},     T=D*(m′+19δ).                (5)

At a nonprincipal character with |V|=10 one has |U|=2, hence D̂=0. Conversely at nonprincipal sites with D̂≠0 and V²≠4 the only possibility is membership in I, since both ordinary spectra have magnitudes 2,6,10 summing to at most 14. There D̂=−8α. Applying this observation to D̂(V²−4)/2 gives the first pointwise equation:

    T(x)=55/2 − (1/8)∑_{z∈I} α(z)(−1)^(z·x).                  (6)

Indeed the principal coefficient is 32·880 and each other nonzero coefficient is −128α. The ordinary magnitude-ten indicator on the other side equals (V²+4α′V−12)/128 minus 15 at zero. Multiplying by D̂ annihilates the indicator, and inversion gives

    D*(m′+2J′*c′+15δ) = 30 · 1.                               (7)

A few further simultaneous tests follow:

    ∑_x D(x)T(x) = 880 + |I|,     ∑_x (T(x)−55/2)² = 16 |I|,
    ∑_{z∈I} zzᵀ = 0 over the binary field,      |I| ≡ 0 mod 4.  (8)

The first two are Parseval applied to (4)–(6). For the last two, integrality of T forces every signed sum in (6) to be 4 modulo eight. Subtracting the sum at zero shows that the α-weight of the portion of I on any linear one-side is zero modulo four. Inclusion-exclusion with the one-side of the sum of two characters shows that every intersection of two such one-sides has even size, including the diagonal. Thus the binary Gram matrix vanishes. The negative positions of α in I have even cardinality since its exponent is quadratic with zero constant term. The signed sum at zero then gives |I| divisible by four. All conditions use the same list D and the same pair counts on the other side.

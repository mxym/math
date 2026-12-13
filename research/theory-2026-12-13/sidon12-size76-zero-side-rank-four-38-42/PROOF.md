# Polar rank at least four on the true zero-sum side of sizes 38 and 42

**Theorem.** Suppose a 76-point Sidon set in binary twelve-space has affine hyperplane width at most 45 and sum g≠0. On H=g⊥ let q be half the evaluation weight modulo two. Fix a character in the polar radical with q-value one. Translate the side whose true sum is zero into the kernel of that character and project along g to the binary ten-space X, keeping multiplicities. If the side has size 38 or 42, its projected polar rank is at least four.

The matrix in question is the sum of yyᵀ over the projected entries y. We need **no** assumption of ambient polar rank ten. The result concerns neither the rank-two case at size 34 nor the opposite side, whose true sum is g. It does not exclude either side size, or 76 points.

The argument uses the [zero-side reduction Z](https://github.com/mxym/math/blob/563e276b8b6a3bbff00c82e08a6e6043c26d394b/research/theory-2026-12-12/sidon12-size76-zero-side-bent-reduction/PROOF.md) and, in the ordinary-set branch only, the [length-40 projective three-weight theorem](https://github.com/mxym/math/blob/973b8244e0f3750ba7d15d349e8951c9c7ae19ff/weight40/README.md) ([archived version](https://doi.org/10.5281/zenodo.25130124)). The latter uses finite checks. There is no new computer search here.

## 1. The plane and the ordinary-set branch

Z §1 excludes rank zero. Since the matrix is alternating we need only exclude rank two. Assume this rank. Write N=38 or 42, c for projected multiplicity, U=ĉ for its unnormalized Walsh transform, and α=(−1)^((U−2)/4). Write m and τ for the numbers of unordered pairs and triples of distinct entries by projected sum, and e=m(0). The true Sidon property gives m≤2, e≤1 and τ(y)=0 if c(y)=2. A translation does not change the second moment, as N is even and the vector sum is zero.

By Z the normalized inverse of α can be placed on the plane W given by the image of the matrix. Write twice that inverse as j. On W it consists of three signs of one kind and a single exceptional sign, since α(0)=−1 or +1, respectively. Translate the exception to 0. Thus j vanishes outside W and

    N     j(0)   j(y), 0≠y∈W
    38      +1       −1
    42      −1       +1.

For W∖{0}={a,b,c₁}, let m_y=m(y), P=m_a+m_b+m_c₁, and P_x=∑_{y∈x+W}m(y) for exterior x (meaning x outside W). Specializing Z (2) gives

    N=38:   τ(x)+10c(x) = 10+2m(x)−P_x           (exterior x)
            τ(0)+10c(0) = 19+e−P
            τ(y)+10c(y) =  1+2m_y−e−P            (0≠y∈W).

    N=42:   τ(x)+12c(x) = 10−2m(x)+P_x           (exterior x)
            τ(0)+12c(0) = −1−e+P
            τ(y)+12c(y) = 21−2m_y+e+P            (0≠y∈W).          (1)

In particular neither size allows exterior duplicates. At size 38 the three nonzero positions in W are empty, while at size 42 the origin is empty.

The corrected list D=c−j has transform U−2α, hence principal value 40 in both cases, and nonprincipal values 0,±8 because αU is 2,−6 or 10 off zero. **If D is an ordinary set**, translate by a point outside D and use the resulting forty distinct nonzero vectors as columns of a binary ten-row matrix. Every nonzero row combination has weight 16,20 or 24, so the matrix has rank ten. In fact the two nonprincipal sign counts at +8 and −8 have sum (1024·40−40²)/64=615 and difference −5 by inversion at zero. The three weight counts are 305,408,310. This contradicts precisely the length-40 projective theorem above.

This disposes of N=38 whenever c(0)=1 or 2, and of N=42 whenever all three nonzero positions of W are occupied, with or without a duplicate. Indeed on W the correction respectively adds or subtracts one at the three nonzero positions and makes the opposite change at zero. All remaining cases have at least one negative coefficient in D; we do not apply the code theorem to them.

## 2. Pair multiplicities and four-point planes

Let n be the total number of entries on W. Denote by d the number of directions with m=2. The following moment calculation also records the constants used below. With uniform frequency averages,

    𝔼 U²=N+2e,      𝔼 αU=n/2,
    𝔼 U⁴=88(N+2e)+96n−720+R_N
         =3N²−2N+4Ne+8d,      R_38=1920, R_42=2880.

The first expression for the fourth moment follows by using U⁴=88U²+192αU−720 away from zero and correcting at zero. For the second, square U²=N+2m̂ and use ∑m²=binom(N,2)+2d. If e=1, remove both copies of the doubled point to obtain an ordinary set R; otherwise let R be the projection itself. When a point a is doubled, each direction x+a for x∈R already occurs twice, so no such direction occurs inside R.

A plane of R means a four-subset with sum zero. Two pairs of R with a common sum give one plane. Each plane accounts for exactly three such directions, denoted its directions; no other plane can have any of the same directions since the pair cap is two. In particular distinct planes share at most one point. Thus the number Q of planes of R is (d−e(N−2))/3. In the cases left from §1 this is

    N     e       n               d               Q
    38    0       0               36              12
    42    0       0,1,2           81+12n          27+4n
    42    1       2,3             82+12n          14+4n.            (2)

For an ordinary R write m_R, τ_R for its pair and triple counts. For y in R, τ_R(y) is the number of planes through y. For y not in R say that a plane hits y if one of its three directions r has r+y∈R. **At most one direction of that plane can do this.** Translate y to zero. The plane is disjoint from its two-dimensional direction space (otherwise it would contain zero). Two hits would put six points in a three-space, impossible since 15 pairs exceed twice the seven available directions. It follows that the number of planes hitting y is

    H_y = #{x∈R : m_R(x+y)=2}
        = 3τ_R(y)−|R| + #{x∈R : m_R(x+y)=0}.                     (3)

Indeed the sum of the multiplicities here is 3τ_R(y); a hit uniquely specifies both its plane and x. We will repeatedly count hits on missing nonzero positions of W.

## 3. Size 38, the signed case

Now R consists of 38 distinct exterior points. Write m,τ also for its pair and triple counts. By (1), nonnegativity of the three τ(y) on W∖{0} gives P≤3 on summing. Also ∑_{x∈R}m(x)=3τ(0)=57−3P. Applying (3) at zero yields

    12 ≥ H₀ = 19−3P + #{x∈R : m(x)=0}.

Hence P=3. At an occupied x, (1) gives τ(x)=2m(x)−P_x. Summing τ(x) over R counts each of the twelve planes four times, giving

    ∑_{x∈R} (P_x−m(x)) = (57−3P)−48 = 0.

Each summand is nonnegative. Thus if two or more points of R share a W-coset, all their m-values vanish. The P=3 pairs in common W-cosets use at least three points, so H₀≥19−9+3=13, impossible.

## 4. Size 42 without duplicate

Here R has 42 points summing to zero, none at zero. Call an occupied nonzero position of W an anchor. Write m,τ for the counts on R. For a missing y in W∖{0}, (1),(3) give

    H_y ≥ 21+3P−6m_y,                                             (4)

with slack exactly the number of x∈R with m(x+y)=0. An anchor y has plane degree 9+P−2m_y. When a plane through an anchor u hits a missing y via r, the two points r+u and r+y of R form a pair of sum u+y. There are at most 2m(u+y) such planes, since either endpoint of a pair may be r+u and a direction determines the plane.

### No anchors

By (2) there are 27 planes, and the total number of hits on a,b,c₁ is at least 63+3P by (4). Thus at least 9+3P planes hit all three. We bound these in two ways according to the three directions realizing their hits.

* If the directions are distinct, their sum is zero. The corresponding three points r+y also sum to zero and are distinct (zero is absent). A fixed zero-sum triple gives at most three planes: fix a point of the triple, choose one of the three possible y for its hit, and the resulting direction fixes the plane.
* If a direction repeats, the two corresponding points form a pair of sum in W∖{0}. A fixed such pair gives at most two planes: its sum determines the unordered pair of distinct missing positions, and matching the endpoints to those positions fixes the direction.

By (1), τ(0)=P−1. Therefore

    9+3P ≤ 3(P−1)+2P,

forcing P=6 and equality throughout. In particular (4) is exact at each position, so m(x+y)≥1 for every x∈R and each y∈W∖{0}. Every endpoint of a pair with sum in W∖{0} thus belongs to a zero-sum triple (apply this inequality to the other endpoint). For each zero-sum triple the first upper bound must be attained, so every choice of a missing position for any fixed point of that triple determines a plane hitting by three distinct directions. But equality in the second bound also requires a repeated-direction hit at endpoints of such pairs. The direction would determine both types of plane, impossible.

### Two anchors

Take a,b occupied and c₁ missing. The number of planes through both is m_c₁−1, since their pair has direction c₁. The number through neither is

    35−(9+P−2m_a)−(9+P−2m_b)+(m_c₁−1)=16−m_c₁.

Counting also the possible hits by planes through anchors gives

    21+3P−6m_c₁ ≤ H_c₁ ≤ 16−m_c₁+2m_a+2m_b,

which would require 5+m_a+m_b≤2m_c₁≤4.

### One anchor

Let a be occupied. The number of planes avoiding it is 22−P+2m_a. Hence

    21+3P−6m_b ≤ H_b ≤ 22−P+2m_a+2m_c₁,

and likewise with b,c₁ interchanged. Together these inequalities give 2m_a+2|m_b−m_c₁|≤1, so m_a=0 and m_b=m_c₁=l. Since τ(0)=P−1≥0, l is 1 or 2. If l=2, the 13 planes through a cover 40 points with total sum zero (a is counted an odd number of times). The two remaining distinct points cannot sum to zero.

Let l=1. There is exactly one zero-sum triple T. The pairs with sums b and c₁ are disjoint as otherwise m_a>0, and neither uses a as the other endpoint would be a missing position. Each pair contains at most one point of T: two would force the missing position itself into T. Consequently for y=b,c₁ some x∈R has m(x+y)=0, by taking the mate of a pair endpoint outside T. Thus H_b and H_c₁ both attain the upper bound 22, since the lower bound 21 has positive slack. There is exactly one zero in (3) for each y, so each pair has one endpoint in T. Write the pairs

    x,x′=x+b     and     z,z′=z+c₁,      T={x,z,h}.

Every plane avoiding a hits both missing positions. Also both possible planes through a hitting b, and both through a hitting c₁, are required. Therefore each of the four endpoints belongs to a plane through a, i.e. m(u+a)=2 for each endpoint u. Now m(x)=1 and m(x′)=0, while m(x+c₁)=m(x′+a)=2. Thus P_x=5, and (1) gives τ(x)=1 and τ(x′)=3. Likewise τ(z)=1.

At most one plane through x′ can contain a, so two others must hit b. In either such plane let r be the direction for the hit and u=x′+r its other vertex on that pair. Then x+u=b+r belongs to R. As zero is absent, {x,u,x+u} is a zero-sum triple, necessarily T. We cannot have u=z, whose only plane contains a. Both planes must therefore contain h as well as x′, contradicting the intersection bound.

## 5. Size 42 with a duplicate

Write a for the doubled point, which must be on W∖{0}. Thus R has 40 points. Since τ(a)=0, equation (1) gives

    P=2+2m_a.

For any missing nonzero y∈W, the triples targeting y do not use both copies of a. Those using one contribute twice the number of pairs in R with sum a+y. Thus

    τ_R(y)=22+P−2m_y−2m_R(a+y).                                   (5)

For x∈R, in contrast, the two duplicates together with x contribute one triple at x; none can use exactly one duplicate because m_R(x+a)=0. Thus τ_R(x)=τ(x)−1.

If b is occupied once and c₁ missing, m_c₁=2 and m_b=m_a. Hence τ_R(c₁)=20 by (5), while τ_R(b)=11 by (1). There are 26 planes, 15 avoiding b. Among planes through b at most 2m_R(a)≤4 can hit c₁, by the endpoint argument in §4 applied to R. This gives H_c₁≤19, contrary to H_c₁≥3·20−40.

Finally suppose only the doubled a is occupied on W. Then m_b+m_c₁=2+m_a, so (5) gives τ_R(b)=τ_R(c₁)=20. Moreover for each endpoint x of a c₁-pair, m_R(x+b)=0 since x+c₁∈R and x+b=(x+c₁)+a. All c₁-pairs are inside R. Equation (3) gives

    22 ≥ H_b ≥ 20+2m_c₁,

and likewise for c₁. Consequently m_b=m_c₁=1, m_a=0, and every plane hits both b and c₁. Now τ(0)=0, so m(x)=0 for every occupied x. Take the b-pair x,x′=x+b in R. The two directions x+a and x+c₁=x′+a are each used twice by the duplicate, so P_x=4. Formula (1) gives τ_R(x)=4−2−1=1. Its plane must hit b by some direction r; then u=x+r belongs to R and x′+u=b+r also belongs to R. This is a zero-sum triple, impossible.

This exhausts both sizes and proves the theorem.

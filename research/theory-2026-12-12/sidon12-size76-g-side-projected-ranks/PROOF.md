# Polar ranks of the projected g-sum side of a 76-point binary Sidon set

**Theorem.** Let P be a Sidon subset of the binary vector space of dimension 12: the sums of distinct pairs, taken unordered, are all different. Suppose |P|=76, every affine hyperplane contains at most 45 points of P, and the vector sum of P is g≠0. On H=g⊥ define q(a) as half the number of points on which a is one, modulo two. Take any a in the radical of the polar form of q with **q(a)=1**.

Of the two actual sides of a, let E be the one summing to g, and put N=|E|. Translate it into ker a and project along g to X=ker a/⟨g⟩, retaining multiplicities. The alternating matrix A=∑ y yᵀ of the projected list has rank r satisfying

    N     34   38   42
    r ≥    4    8    8.

These are ranks on the **g-sum side**, not the opposite zero-sum side or the polar rank on H. This is a necessary condition, not an exclusion of size 76 or of any of the three sizes in this table. No lower bound for these projected ranks is taken as an input.

## 1. Two spectra on each side

For a∈H the defining weight is even. The polar form against b∈H is the parity of the intersection of the two one-sides, hence a radical one-side sums into H⊥=⟨g⟩. The two sides sum to g in total. Both sizes lie between 31 and 45, and are 2 modulo 4, proving the alternatives above. Either side may be translated independently to ker a; pair sums within each side are unchanged.

Split ker a into X and a bit λ along g. Both projected sides have sum zero, so A is alternating and independent of the translation. On X* set

    U(z) = ∑_E (−1)^(z·y),          K(z) = ∑_E (−1)^(z·y+λ).

Use V,L on the opposite side of size M=76−N. Write 𝔼 for uniform mean on X* (1,024 sites). We have U,V,L≡2 and K≡0 modulo 4, since λ has odd sum on E and even sum on its opposite. For each nonzero z, the two extensions of the corresponding unsigned character give, up to signs, U+V and U−V. Similarly K±L occur for all z, since those characters are already nontrivial along g. Thus

    |U|+|V|≤14 off zero,      |K|+|L|≤14 everywhere.

In particular |U|≤10 off zero and |K|≤12 everywhere.

Write c(x) for projected multiplicities on E. Let m(x) count the unordered pairs of E projecting to sum x and p(x) their signed count, with pair sign (−1)^(λ_i+λ_j). Then m≤2 and |p|≤1: any two pairs at the same x have opposite signs because their true sums are different. Also m(0)=e≤1 and p(0)=−e. Write f for the corresponding m(0) on the opposite side. We have U²=N+2 m̂ and K²=N+2 p̂ using the unnormalized Walsh transform. Thus

    𝔼 U²=N+2e,  𝔼 K²=N−2e,  𝔼 V²=M+2f,  𝔼 L²=M−2f.
    𝔼(U⁴+K⁴)=2(3N²−2N),       𝔼(U²V²+K²L²)=2NM.                 (1)

Indeed the two halves of each character sum give the true character average on ker a. In the first identity true quadruples summing to zero are just the three pairings with the all-equal case corrected; in the second no distinct pair of E shares a true sum with a distinct pair on the other side.

## 2. Inverse signs and the exact error budget

Define α=(−1)^((U−2)/4) and β=(−1)^(K/4). Both exponents are quadratic with polar form A: the first differs by a constant from half the projected weight modulo two; their difference is (1−∑_{λ=1}(−1)^(z·y))/2 modulo two, affine since the number of terms is odd. Put s=α(0), equal to +1,−1,+1 respectively for N=34,38,42.

Let J,J′ be the normalized inverse transforms of α,β, and W=im A, t=2^(r/2). Each inverse vanishes outside a coset of W and takes values ±1/t throughout that coset. Restricted to the support, its sign exponent has a nonsingular polar form B on W, the same for both. Indeed split X* into the radical and a nonsingular complement. The radical sum forces a single affine support condition. On the complement the square of the quadratic character sum is 2^r by differencing and orthogonality, and translating by the inverse polar map completes the square. This gives the same inverse polar form for the two signs. Translating E multiplies α by a character and leaves β unchanged (K changes only by a sign). Arrange supp J=W, and write supp J′=v+W.

Use the parameters

    n=∑_{x∈W} c(x),      j=t∑ c(x)J(x)≤n,      b=t J′(0)∈{−1,0,1}.

For nonprincipal sites, αU∈{2,−6,10}. Hence

    U⁴ = 88U² + 192αU − 720 + 1024 R_N 1_{z=0},
    K⁴ = 64K² − 768·1_{β=−1} + 12288·1_{|K|=12},

with the following constants. In order, R_N is the correction to the mean, D_N is the constant in the count Z of sites with |K|=12, and C_N is used below.

    N     R_N   D_N   C_N
    34    1200   128    14
    38    1920   160    18
    42    2880   188    21

By (1), 𝔼αU=j/t and 𝔼β=b/t, so

    Z=D_N−4e−16j/t−32b/t.
    N b/t + 2∑ J′p = 𝔼 β K² = N−2e−16(1−b/t)−Z/4.

In particular the exact nonnegative integer cost is

    T = ∑_{x∈v+W}(1+t J′(x)p(x))
      = t²−t C_N/2−(N−24)b/2−te/2+2j
      ≤ t²−t C_N/2−(N−24)b/2−te/2+2n =: F.                    (2)

Call a pair summing into v+W bad if its sign equals tJ′ at its projected sum. If there are P_v such pairs in total, including D bad ones, then

    T=t²−P_v+2D,      |P_v−t²|≤T.                              (3)

Each projected sum admits at most one good and at most one bad pair. At b≠0 the label v is zero and the zero projected sum contributes D₀=e·1_{b<0} bad pairs; hence P₀−D≤t²−1+e−D₀.

## 3. Rank zero

Here t=1 and n≤2. Equation (2) forces b=−1 for each N, so β≡−1 and K²≥16 everywhere. But L²≥4 everywhere, yielding

    𝔼 K²L² ≥ 16(M−2f)+4(N−2e−16) ≥ 16(M−2)+4(N−18) ≥ 608.

On the other hand U²,V²≥4 and at zero U²V²=N²M². The second cross identity in (1) gives

    𝔼 K²L² ≤ 2NM − 4(N+M−4) − (N²−4)(M²−4)/1024 ≤ 588.

This contradiction uses both sides.

## 4. Quotient census

Let R=1024/t². Among the R−1 nonzero characters annihilating W, write h,l,z for the counts of U=s·10,s·(−6),s·2, respectively. Indeed α is constant s there because J is supported on W. The part sizes n_u count projected entries in u+W. Walsh inversion of U and U² on this quotient gives

    R n = N+s(10h−6l+2z),
    2R P₀ = N²+100h+36l+4z−RN.                                (4)

In particular, for N=42,r=6 one gets n=9/2+(h−l)/2 and P₀=45+4h−2n. In general P₀=(N²−4+96h+32l)/(2R)−(N−4)/2; the diagonal subtraction is essential. Necessarily

    0≤n≤2t,       n(n−1)/2≤P₀≤2t²−2+e.

The first bound also follows by counting true pair sums of the n entries in the (r+1)-dimensional preimage of W. When b=0, the label v is nonzero. Among h,l,z choose h₊,l₊,z₊ positive characters on v, totaling R/2−1. With h_v=2h₊−h and analogously l_v,z_v,

    R n_v = N+s(10h_v−6l_v+2z_v),
    2R P_v = N²+100h_v+36l_v+4z_v.                             (5)

There is no diagonal term here.

For completeness the exact finite loop in check.py is specified below. The only candidate ranks above zero to check are r=2 for N=34; r=2,4,6 for N=38 and 42. All ranks are even.

* Take all h,l≥0 with h+l≤R−1, set z=R−1−h−l, require integers (4) within their bounds. Take all b∈{−1,0,1}, e∈{0,1}; discard F<0.
* If b≠0 put Dmax=⌊(P₀−t²+F)/2⌋. Require Dmax≥D₀ and P₀−Dmax≤t²−1+e−D₀. Record Bmax=Dmax−D₀ bounding bad pairs at nonzero sums.
* If b=0 take all three positive counts within their respective totals as in (5). Require nonnegative integral n_v and integral P_v with |P_v−t²|≤F.

Here is the complete output with b≠0; all have b=−1.

    N  r    n   h   l   P₀  e  F   Bmax
    34 2    3  70  42    3  0  1     0
    42 6    7   8   3   63  0  3     1
    42 6    8   8   1   61  0  5     1
    42 6    8   9   2   65  0  5     3
    42 6    9   9   0   63  0  7     3
    42 6    9   9   0   63  1  3     0
    42 6    9  10   1   67  0  7     5
    42 6   10  11   0   69  0  9     7

For b=0 exactly one row survives:

    N  r    n   h   l   P₀  e  F    n_v  P_v
    42 6   10  11   0   69  0  0     4    64

As a check on the N=38,r=6 calculation, l=2n−1+h so h+n≤8. For b≠0 this gives P₀=27+2n+4h≤59−2n and F≤2n−1, hence P₀+F<64. For b=0, F≤2n−8 forces n≥4, while h_v≤h and l_v≤14−l give P_v≤45+3h+14−l≤76−4n, again P_v+F<64.

## 5. The displaced support

In the unique b=0 row the cost is zero. Every one of the 10×4 pairs between the two specified parts is good by (3). Taking the product of the signs on any rectangle of two entries from each part cancels the four lift signs. The sign of J′ restricted to v+W is quadratic with nonsingular polar form B, so this product is (−1)^B(u,w) where u,w are the two within-part differences. Thus the two direction spaces in W are B-orthogonal.

The 10 entries have projected affine span of dimension at least five: in dimension at most four their lifts would have only 31 possible nonzero pair sums for 45 pairs. The four entries in the other part have projected affine span of dimension at least two because e=0. The sum of the dimensions exceeds six, impossible for orthogonal subspaces under this nonsingular form.

## 6. The coincident support

All the remaining cases have b=−1. The n entries projecting into W have distinct projections x_i: in the only e=1 row, a coincident pair there would force one bad pair at a nonzero sum with each of the n−2 other entries, exceeding Bmax=0.

Form the graph G of bad pairs on these n entries, with adjacency matrix G also denoted by G. Put −tJ′(x)=(−1)^Q(x) for x∈W, so Q(0)=0 and its polar form is B. With a_i=λ_i+Q(x_i),

    G_ij=a_i+a_j+B(x_i,x_j)   over F₂.                         (6)

This holds also on the diagonal. Let S be the span of the differences, of dimension d. The restriction of G to the even-weight subspace is the pullback of B on S by u↦∑ u_i x_i. Its rank is between 2d−r and d, and in full dimension it is r. Also, if two rows of G coincide, their difference vector x_i+x_j is in the radical of B on S, by subtracting two columns in (6). Thus at d=r the rows are pairwise distinct.

For N=34 the three distinct projections span dimension two affinely, but the graph is empty, impossible. From now on N=42, r=6, and G has at most 2n−13 edges.

### Proper direction spaces

Every doubled direction within these n projected entries costs one bad edge because the two true lifts have opposite signs. Thus at least binom(n,2)−(2^d−1) bad edges are needed. This excludes d≤4 throughout, and d=5 when n=10. For n=9,d=5 the budget forces exactly five doubled directions. Yet the number is divisible by three: two pairs sharing a sum involve four distinct entries since projections are distinct. Their four-set is determined uniquely by that sum since no third pair is possible. Each four-set with zero sum gives precisely three different doubled directions via its three pairings. This excludes five.

If n=7,d=5, the rank of the even restriction is at least four but a graph with at most one edge has rank at most two. If n=8,d=5, at most three edges are allowed. Three disjoint edges give rank six on the even subspace: one may use the differences against an isolated vertex as basis. Otherwise at least three vertices are isolated, so three distinct projections lie in an affine translate of the radical on S, of dimension at most one. Both options are impossible.

### Full dimension

Now all rows are distinct and the even restriction has rank six. In particular there is at most one isolated vertex. This is already impossible for n=7,8. For n=9,10 we give a graph proof in addition to the labelled checker.

Let m be the number of nonisolated vertices. If there is an isolate, the even restriction has the full rank of the nonisolated subgraph by taking differences against that isolate. Otherwise restriction to a hyperplane loses at most two ranks.

A component on two or three vertices has rank at least two. A component on four or five has rank at least four, since rank ≤2 permits only three distinct nonzero rows and the rank is even. No component is a three-vertex path, since its leaves would have identical rows. The following list gives all possible component sizes; it is obtained by partitioning m into parts ≥2 with the sum of (size−1) over parts, plus one per part of size three, at most 2n−13.

    n    m    component sizes
    9    9    none
    9    8    2+2+2+2, 4+2+2
    10  10    2+2+2+2+2, 4+2+2+2, 4+4+2, 6+2+2
    10   9    3+2+2+2, 3+4+2, 5+2+2, 5+4, 7+2

In particular rows with a part of size six or seven use all seven edges already at the tree minimum. Such a tree must have a matching of size three. Otherwise it has a vertex cover of size at most two (in a forest one can include a leaf edge in a maximum matching and the neighbor of that leaf in a minimum cover, then induct by deleting both). At least four vertices outside that cover would have distinct nonempty neighborhoods in at most two points, impossible. The principal matrix on the six matched endpoints is nonsingular: the induced forest has that perfect matching and cannot have another, so the determinant is one over F₂.

The table now gives rank at least eight for the even restriction in every case: when m=10 the full rank is at least ten, and in both rows with an isolate the nonisolated rank is at least eight. This contradicts rank six and completes the proof.

## Reproduction

Run in the supplied directory, with assertions enabled:

    sha256sum -c SHA256SUMS
    python3 -BS check.py > check.out && cmp check.out check.log
    g++ -O3 -std=c++17 graphs.cpp -o graphs
    ./graphs > graphs.out && cmp graphs.out graphs.log

The Python checker recomputes the moment constants, checks both forms of the quotient inversion with exact rationals and performs the complete integer loop in §4. Its b≠0 rows are (b,n,h,l,P₀,e,F,Bmax); the b=0 row ends instead in F,n_v,P_v. The C++ cross-check enumerates every labelled graph with the indicated edge ceilings and tests distinct rows and rank six on the even subspace. The graph check pertains only to full dimension, not the other cases handled above.

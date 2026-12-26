# Joint Fano/016 inventory independent of angle three or 026

Zhang, Yongxian

Fix a maximal marked extension. Let F be the number of eligible unoriented genuine 014 (Fano) lines and D the eligible unoriented genuine 016 count. **D+2F≤84**, regardless of which 018,026,337 or other markings exist. At rank 42 this applies to the entire graph. In particular D≤84 unconditionally (old 86), and F=28 forces D≤28. Combined with the [separate no-angle-three cap](https://github.com/mxym/math/commit/8ac5126cd1652482e2c387cf7dcc8466f22fac6d), the unrestricted rank-42 bound is D≤min(84−2F,42+T) for T genuine unoriented 026s. At ranks 38,40 this is a per-extension inequality, not a bound on the union. No entire rank or marking face is claimed excluded.

The four norm-two residue buckets split into two orthogonal pairs in the anisotropic plane. In either such pair, choose a,b of the 016 fields in the two buckets and f of the eligible Fanos. Each Fano residue vanishes in the anisotropic quotient (norm zero), and [every Fano×016 has real absolute product at most six](../../unpublished-neighbor-sieve/norm16-packing.md). Hence their real products divisible by seven are zero. The Fanos are pairwise orthogonal and [at most four are nonzero at each site, F≤28](../../maximal-marked-lattice). Within an oriented 016 bucket products are +2, by the unrestricted exclusion of five; all products between the two orthogonal buckets are zero, since seven is impossible. Thus the real Gram is block diagonal with blocks 14I_f, 14I_a+2J_a, 14I_b+2J_b. No cross-product between nonorthogonal 016 buckets is used.

It suffices to exclude f+a+b=43 for every selection: if a full orthogonal pair together with the Fanos had more than 42 members, one could select any 43. Every selected Gram is positive definite. As in the [prior codimension-one proof](https://github.com/mxym/math/commit/8ac5126cd1652482e2c387cf7dcc8466f22fac6d), the rational Euclidean determinant of the 44-dimensional eigenspace is a square and its site projector diagonal is 4/9. The determinant of this Gram is 14^41·4(a+7)(b+7), also when a bucket is empty. Thus its square class is μ=14(a+7)(b+7).

At a site let s,t be the signed sums in the two 016 buckets; they may be replaced with absolute values during the diagonal test. Write j,k,l for the numbers of nonzero Fanos, first-bucket and second-bucket 016s respectively, and h=j+k+l. We need 0≤j≤min(f,4), |s|≤k≤a, k≡s mod 2, and correspondingly for t,l,b. For the residual projector diagonal
```
r=4/9−(h−s²/(a+7)−t²/(b+7))/14,
```
μr must be a nonnegative rational square since the residual direction is rational. Put d=lcm(9,a+7,b+7), N₀=μ(14d)². Enumerate z=sqrt(N₀r) as a nonnegative integer; if all z vanish the residual projector cannot have trace one. Otherwise taking g=gcd(z) over all permitted local rows, g² must divide N₀ because Σ_p z_p²=N₀. Set N=N₀/g², y_p=±z_p/g with signs chosen from the residual line. We have Σy²=N. At all sites the joint column (1,j,k,l,s²,t²,y²) must total exactly (99,14f,16a,16b,a(14+2a),b(14+2b),N).

For 7 of the 442 multiplicity patterns with 0≤f≤28 and a≥b, additionally enforce the non-diagonal mixed-station identity
```
2/9 + s_p s_q/(a+7) + t_p t_q/(b+7) −14y_p y_q/N ∈ Z .
```
It follows by multiplying each off-diagonal entry of the projector by fourteen; the Fano block adds only an integral scalar product. The type (s,t,y) is enumerated with unrestricted signs, keeping *all* applicable (j,k,l) in each type. Every graph uses a subset of types in one maximal clique, including any repeated types. In such a clique append s,t,y,st,sy,ty to the moment column, with required total zero for all six. These follow from neutrality of the field space and orthogonality of the three directions.

Run `python3 -IB verify.py` next to `prices.json`. It enumerates all 442 populations: 292 have no admissible site, 52 fail the trace/divisibility test, 91 fail joint local moments, and the last seven require 296 exhaustive maximal-clique certificates. Each certificate assigns nonnegative integer price to all allowed rows but negative price to their forced total. Both orthogonal bucket-pairs therefore have at most 42 members after adding all Fanos to either. Summing these two bounds proves D+2F≤84.

Independent cold replay PASS: 442 populations, 292 empty, 52 trace failures, 91 exact local prices, 296 maximal-clique separations, zero remaining. Exit status 0.

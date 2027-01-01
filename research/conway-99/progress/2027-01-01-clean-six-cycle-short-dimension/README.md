# A clean induced six-cycle has at most seven real −4 dimensions on its 36 single contacts

**Zhang, Yongxian.** Suppose K is a physical induced six-cycle in an SRG(99,14,1,2), with every outside vertex touching it at most twice. Let D,L,B denote its double contacts, single contacts and misses. No field, palette, graph automorphism or modular rank is assumed for the geometric theorem:
```
 |D|=18, |L|=36, |B|=39,     e(D)≤14,      e(L)=54+4e(D)≤110,
 dim{f : Af=−4f, supp(f)⊆L} ≤ 7.
```
For the extreme genuine 339 paired fields of the six-cycle fiber result, this gives at most **eight unordered pairs per K at every rank**, even with genuine 016, 024 and 026 present. The more specialized absence bounds 6/4/1 still apply separately. It does not rule out all clean induced six-cycles or a whole palette.

## Fixed typed edge counts and the second neighbor budget on D

Each point of K has two neighbors in K, six in D and six in L: for its five cycle partners the remaining external codegree slots are 1,1 for the adjacent pair; 1,1 for distance two; and 2 for the opposite partner. Every double contact is counted twice in K and every single contact once. For an exterior site v write j=d_K(v) and u=d_D(v). The (v,K) sum of A²=12I−A+2J gives
```
 2u+d_L(v)=12−3j,          d_B(v)=2+2j+u.
```
In particular u≤3 on D. Write e=e(D). Summing first in D gives Σ_L u=108−4e, Σ_B u=108+2e, and then summing in L gives 2e(L)=108+8e. A priori e≤27. Define b(n,t)=min Σ binom(kᵢ,2) over n nonnegative integer parts summing to t; the minimizer splits t as evenly as possible. The 18 D sites have exactly 306−e common-neighbor slots in the full graph. The K part consumes six times binom(6,2)=90, and the other three parts give
```
 90+b(18,2e)+b(36,108−4e)+b(39,108+2e) ≤306−e.
```
This requires e≤14 (the slack is 2 at e=14 and negative from 15 to 27). In addition it gives the upper bound w≤w₀=306−e−90−b(18,2e)−b(39,108+2e) on w=Σ_L binom(u,2). With d=d_L(v)=9−2u on L, write m=e(L)=54+4e and S=Σ_L d². Direct expansion gives
```
 S ≤ S₀ = 81·36−36(108−4e)+4(108−4e+2w₀).
```

## Cubic moment of a physical projection

E=(27I−9A+J)/63 is the real orthogonal −4 projector (by the two nonprincipal eigenvalues 3 and −4). Its L-principal block H is positive semidefinite with eigenvalues at most one and trace 16. Any −4 eigenvector supported on L restricts to a 1-eigenvector. Write T=A[L] and n=36. Since tr T²=2m, tr JT²=S, and tr T³≥0,
```
       63³ tr H³ ≤ 938952 + 8262 m + 243 S₀.
```
Indeed for C=J−9T, tr C=36, tr C²=1296+126m and tr C³=36³−54·36m+243S−729 tr T³. Expand (27I+C)³. The use of an upper bound on S and omission of triangles are both relaxations.

Suppose eight orthonormal −4 eigenvectors supported on L exist. All are orthogonal to each of the six single-contact group indicators, since their neighbor sum at the corresponding K point vanishes. The six normalized group indicators have total H-Rayleigh mass
```
 t = Σᵢ (11−e(Lᵢ))/21 ≥ 16/7,
```
because each Lᵢ is a six-subset of a single 14-neighborhood, which is seven disjoint edges. In the group span the all-L constant unit vector has Rayleigh c=1−m/126. Split an orthonormal basis of L coordinates into the eight eigenvectors, the constant line, the five remaining group directions, and the 22-dimensional complement. For a unit vector z and positive semidefinite H, zᵀH³z≥(zᵀHz)³ by spectral Jensen. Applying Jensen again within each block gives
```
 tr H³ ≥ 8 + c³ + (t−c)³/25 + (8−t)³/484.
```
This is nondecreasing in t for t≥16/7 in the domain: (t−c)/5≥(8−t)/22 since c≤4/7. Substituting t=16/7, the lower bound is strictly above the preceding upper bound for **each** integer 0≤e≤14. The minimum strict difference occurs at 14; the verifier computes it as a rational number. This proves the rank assertion for the actual real subspace, not a finite-field computation.

## Why eight bounds the whole extreme-339 fiber, even without a missing shell

Use the previously proved six-cycle fiber description: choose one alternating positive side of K, so each paired pair yields just one 339 W. Write F=D_K−W. All W have common values on K,D,B, and in each of six groups of size six have exactly two exceptional coordinates (W-zero around a positive K root, W-negative around a zero K root). Let W_c be the fractional field **target** with the same fixed coordinates and uniform exception frequency 1/3 per singleton. Not asserted to be an actual field. The vectors u_i=W_i−W_c have norm squared 8. Distinct ones have inner product 8−s≤0: the actual genuine neutral difference W_i−W_j has norm 2s, and s≥8 by the nonzero neutral minimum and the six-site Fano incidence obstruction (each of its seven sites in one shore would hit K once but the six K sites can each see at most one). Their differences are real −4 eigenvectors on L; hence their affine span has dimension ≤7.

Here one really needs linear independence, not the false claim that arbitrary pairwise nonpositive vectors are linearly independent. We show the origin is not in the affine span of the u_i. Give K its alternating sign vector a, equal to +1 on the W positives and −1 on the W zeros, and zero outside K. Let g be supported on L with the sign of each point's unique K neighbor. Then 6(W_c−D_K/2)=3a−g. If W_c were an affine combination of the W_i, this last vector would be in the −4 eigenspace: all W_i and D_K/2 have the same charge three. Also (3I−A)a lies in that eigenspace since a has sum zero. But
```
 b=((3I−A)a−(3a−g))/2
```
is literally ±1 on K and on the six double contacts of like-signed K pairs, nowhere else. Each of the six like-signed pairs is at distance two on the cycle and has exactly one additional common neighbor, all distinct. At K the entry of (3I−A)a is 5a; at a double contact it is minus the sum of its two root signs. Thus b would be a nonzero integral neutral field of norm 12, contrary to the all-rank minimum 14.

Finally a linear dependence among the u_i with both signs splits into two nonnegative linear combinations with disjoint index sets, equal to each other. The squared norm of the common sum is their mutual scalar product, at most zero. This makes a nonempty nonnegative combination vanish, hence gives zero in their affine span after rescaling. A dependence with just one sign would already do the same. So the u_i are linearly independent, and their count is at most 1+7=8.

Run `python3 -IB verify.py` for the integer moment budget, exact cubic gap in all 15 cases, an entrywise trace-polynomial test, and the signed 12-site obstruction. No numerical optimizer is used.

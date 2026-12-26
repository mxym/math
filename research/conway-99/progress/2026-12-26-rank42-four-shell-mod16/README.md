# Rank-42 N412: four rotation-weighted shells determine each edge modulo sixteen

Zhang, Yongxian

Assume the [rank-42 determinant-49 selected no-Fano N333=412, (M,S)=(0,1) face](../2026-12-25-rank42-n412-022-333-sector-transfer/) with its other raw short-shell absences. This is a conditional graph-wide test at every pair, not an exclusion of that face. In particular it does not assume that any actual graph is available to sample.

For each shell (A,t) put g'=g+(A/9)1. On each nonzero norm circle in the residue plane start at the lexicographically smallest residue, and weight its j-th rotation by χ=(-1)^j, where R(u,v)=(2u−2v,2u+2v) mod 7; R^4=−I. Define the 99×99 real matrix ΔS_At=Σ_g χ(ρ(g))g'g'ᵀ. Neutral raw shells count both opposite directions, positive charge counts genuine fields only. Let a+b=55 be the 022 populations in the four physical projective sectors (a,b,b,a) in the established order (1,2),(1,5),(2,1),(2,6). Set d=a−b, necessarily odd and nonzero. Write P=(3I−A_graph+J/9)/7.

Then exactly, as operators,
```
3 ΔS022 − ΔS030 + 2 ΔS230 + 10 ΔS333 = 56 d P,
       ΔS032 = 11 ΔS022 + 5 ΔS030.
```
These are not the [unweighted five-shell tight frame or its signed 026 zero](../2026-12-25-rank42-five-shell-tight-frame/). In particular the former frame uses 026,028,339; the reconstruction here uses none of them.

**An adjacency test with no free parameter.** For two distinct vertices x,y let E_At=Σ_g χ(ρ(g))(g_x−g_y)^2. Centering disappears. For neutral 022,030,032 put U_At=E_At/2, i.e. take one representative per physical sign-pair. For 333 the squared difference is just the indicator that exactly one of x,y is in the actual equitable set. Compute
```
score(x,y)=3 U022 − U030 + E230 + 5 E333.
```
Its residue mod 16 **must be 0 for an edge and 8 for a nonedge**; any other value or mismatch rules out those actual inventories. This needs no scalar α, no quarter-center, no unique extra 123 and no arbitrary spectral tolerance once the stated face is assumed.

In fact three-shell alternatives always exist. If 5∤d, the score before halving gives
```
3 E022 − E030 + 2 E230 ≡ d(3+A_xy)  (mod 5).
```
If 5|d, then 13∤d since 0<|d|≤55. Eliminate E030 with the second tensor identity to get
```
−E032 + 10 E230 + 50 E333 ≡ 80d(3+A_xy)  (mod 13).
```
Both alternatives distinguish an edge from a nonedge. Unlike the uniform four-shell test, they use the actual signed imbalance d. Neither assertion estimates how many inventories pass.

## Exact proof

The signed physical-degree-two construction is the one used and derived in [alternate.py of the five-shell paper](../2026-12-25-rank42-five-shell-tight-frame/alternate.py). For same-norm physical directions u,v in the 44-dimensional −4 space, use the unknown Σ_g χ(ρ(g))[(u·g')²−(v·g')²] for each of 37 nonzero-residue shell species. Differentiating the genuine zonal harmonic shell equations twice in the physical test direction and subtracting the two equal norms cancels norm derivative terms. Weight all rotated gluing equations by the character; this is averaging valid lattice equations, not assuming a rotational graph automorphism. The checker reconstructs these exact rows from the pinned auxiliary archive. The selected independent-row counts for degrees 2,4,6,8,10,14 are 6,13,23,30,33,33. Modular pivots select genuine independent rows; direct rational elimination then checks the two displayed operator coefficient vectors in their span. Polarization makes the combinations scalar on the entire −4 space and zero on its perpendicular complement.

For the scalars, the [known unique signed population deviation at h=0](../2026-12-24-rank42-three-support-sector-prices/verify.py) has primitive multiples −1,11,44,0,−1 for 022,030,032,230,333 respectively. The four lexicographically canonical antipodes on each of these circles have character pattern +,−,−,+. Thus the five signed population differences, **counting both directions of neutral fields**, are 4d,−44d,−176d,0,4d. The centered norm squared is t−11A²/9. Consequently the trace of the first operator is (3·22·4 +30·44 +10·22·4)d=44·56d; the trace of the second difference is zero. Since P has rank 44, this proves the tensor equalities including their scalars.

Finally apply each operator to the quadratic form at e_x−e_y. Its projected square length is (6+2A_xy)/7. The first identity becomes 16d(3+A_xy) before halving; the score above is 8d(3+A_xy). Odd d proves the residue test. For the second three-shell formula, substitute 5E030=E032−11E022 into five times the first scalar equality: the 022 coefficient is 26, zero mod 13.

## Reproduction

Python 3.10+, NumPy and SymPy:
```sh
python -I -B verify.py ../2026-12-22-rank42-one-fano-rich/rank42-one-fano-rich.tar.gz
```
The checker pins the archive SHA-256, tests the two target vectors over the rationals, and checks both trace and residue formulas for all 56 a,b populations and both pair types.

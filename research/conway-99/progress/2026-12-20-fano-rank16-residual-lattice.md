# The 16-dimensional residual lattice in a hypothetical Conway–99 norm-14 Fano configuration

Research progress, 2026-12-20. Zhang, Yongxian.

Scope: no mod-seven rank assumption, no automorphism assumption. This does not rule out a graph, a Fano field, or a general global norm of 14 or 16. The norm exclusion below is for integer fields whose support lies wholly in the particular 70-set Y belonging to the chosen Fano field. Source for the general short-field geometry: [Beckmann, A proposed exclusion of Seidel rank 36, v1.0.1](https://github.com/ibenarb/conway99-research/blob/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1/rank36.pdf), §2, Lemmas 2.1–2.2; §2 does not assume Seidel rank 36. The algebra here can be checked directly, without a global completion. No literature-priority claim.

## Setup and exact real projection

The 14 signed vertices of a norm-14 integral (−4)-field are two independent seven-sets. Their bipartite adjacency is the 4-regular complement of a Fano plane; in binary labels 1 to 7 its 7 by 7 incidence B(p,n) is the parity of popcount(p AND n). There are 15 vertices Z with no signed neighbors, and 70 vertices Y adjacent to exactly one positive and one negative each. Each y has three Z neighbors and nine Y neighbors. The 15 by 70 incidence matrix T of Z versus Y is a simple twofold triple system, satisfying TTᵀ=12I+2J. The positive and negative labels of y are p_y,n_y. The same ordered label occurs exactly 2−B(p,n) times. The complete setup follows from the elementary common-neighbor counts in the [Fano setup note](2026-12-20-rank-free-m9.md).

For i,j in Y let K denote adjacency within Y, t_ij their number of shared Z neighbors (t_ii=3), d_ij=δ(p_i,p_j)+δ(n_i,n_j), and b_ij=B(p_i,n_j)+B(p_j,n_i). Define
  L_ij = 63δ_ij−21K_ij+12−7t_ij−9d_ij−3b_ij.
Then L is 147 times an orthogonal projection of rank 16. Its image on Y extended by zero on all 29 other vertices is exactly the space of full −4 eigenfields supported on Y. In particular positive semidefiniteness, vanishing of all order-17 minors, and diagonal 36 on double and 30 on single fibers are direct necessary tests for any partial Fano constellation.

Proof: decompose Y-space into constants, Z contrast rows of T (dimension 14), signed positive/negative contrast rows of their two incidence matrices S (dimension 12), and the orthogonal complement (dimension 43). These spaces are mutually orthogonal because each signed fiber sees each z twice. On the signed contrast subspace let B₀ be the symmetric 14 by 14 bipartite matrix formed from B; B₀²=2I on the contrasts. The signed Gram SSᵀ on the contrasts is 10I−B₀ (one label per sign, opposite multiplicities 2−B). The SRG mixed block equations give K on the four spaces as 9, −1, the operator (−I−B₀) intertwined with Sᵀ, and an operator whose eigenvalues can only be 3 or −4 (the full block matrix preserves this embedded space). Within the complement their multiplicities are 27 and 16: they sum to 43 and 3·27−4·16=17; the other trace contributions are 9−14−12=−17. Therefore subtract from 3I−K its actions on constants, T contrasts, and S contrasts to obtain seven times the wanted projector. These actions are respectively −6J/70, (TᵀT−3J/5)/3, and the signed centered Gram with coefficient (4I+B₀)(10I−B₀)⁻¹=(3I+B₀)/7. For centered signed labels the two dot products are d−2/7 and b−8/7. Collect and multiply by 21 to obtain L. The entire L has integral entries. Also K has 56 triangles (alternatively count triangle types around individual Y vertices); an additional check, not the main result.

## Minimal norm of the exact residual lattice

Let Λ=im(L)∩Z⁷⁰, extended by zero. It is primitive and even. If a nonzero integral field of squared norm 2r≤16 lay wholly in Y, the general short-field lemmas imply r=7 or 8, the support is signed into two independent r-sets with internal bipartite degree four. Any same-positive pair has two common neighbors in the graph; the r negative support members account in total for r·C(4,2). Thus outside the short support the total number of common neighbors over all distinct positive pairs, counted with multiplicity, is 2·C(r,2)−6r=r(r−7). But the r positives lie in Y, so across the 15 original Z they make 3r contacts. If a z has h contacts it accounts for C(h,2)≥h−1, yielding at least 3r−15 outside common neighbors. For r=7: 6>0; for r=8: 9>8. Hence min norm Λ≥18. At r=9 the analogous original Z bound is 12; each original signed shore also needs at least 9−7=2 pairs. Thus at most 18−12−2−2=2 same-positive pairs can share any of the remaining 52 Y points, counted with multiplicity. This also holds with signs reversed.

## Fixed modular ranks and a 7-adic endpoint obstruction

Modulo 3, L is −TᵀT. Any left kernel vector of T assigns values in F3 to the 15 Z; every block is monochromatic or rainbow. A nonconstant vector forces three nonempty color classes: any unlike pair lies in two rainbow blocks, forcing equality of the three products of class sizes and hence all classes have size five. But all same-class pairs appear twice in monochromatic blocks, giving 2·C(5,2)/3 blocks, not an integer. So the column space of T is exactly 1⊥ in F3¹⁵. Its restricted dot product has radical span(1) since 15=0 in F3; hence rank₃ L=13. Its regular discriminant is a square: removing a hyperbolic plane from the ambient determinant 1 gives the negative unit −1; negating a form of odd rank 13 changes that to +1.

Modulo 7 all K,T terms disappear, so rank₇ L equals the rank of the fixed 49-label matrix A((p,n),(q,m))=12−9(δ_pq+δ_nm)−3(B(p,m)+B(q,n)). All labels occur. Finite Gaussian elimination gives rank 5, independent pivot labels (1,1),(1,2),(1,3),(1,4),(1,5), regular determinant 2 modulo 7 (square). Standalone elimination code follows below.

Choose an integral basis matrix W for primitive Λ. Then L=147 W(WᵀW)⁻¹Wᵀ, and the primitive W can be extended to a unimodular basis, so the nonzero Smith factors of L are those of 147 times the inverse Gram. Write its 7-local Gram as U0 ⊥7U1 ⊥49U2 with unimodular blocks. The counts imply at 3 there are 13 order-3 elementary divisors; at 7 exactly five order-49, t order-7 and 11−t units. No other prime divides the determinant, which is 3¹³·7^(10+t). An even Gram with odd determinant and rank divisible by 4 has determinant 1 mod 4 (the 2-adic even unimodular two-dimensional blocks each have determinant −1 mod 4), hence t is odd. A direct Gauss-sum refinement rules out t=11:
* At 3 the determinant character of the 13-dimensional 3-modular unit block is +1, because the coefficient 147/3=49 is a square unit and the regular form L mod 3 has square discriminant. Its normalized group Gauss sum for q(x)=x²/2 is χ₃(2)^13·i^13=−i.
* At 7 the regular determinant of L mod 7 is square, and 147/49=3 is a nonsquare unit. Hence χ₇(det U2)=−1. If t=11, U0 is absent. The unit part of det Λ at 7 is 3¹³, a nonsquare. Thus χ₇(det U1)=+1. The order-49 blocks contribute 1 in the standard odd-prime quadratic Gauss sum, and the order-7 part contributes χ₇(2)^11 i^11=−i.
* The product is −1, but the Gauss–Milgram formula for an even positive-definite rank-16 lattice requires exp(2πi·16/8)=1. Contradiction. Hence t∈{1,3,5,7,9}. For general t the same computation gives χ₇(det U0)=χ₇(det U1)=(−1)^((t−1)/2). This is a genuine reduced-genus restriction, not an exclusion of all residual lattices.

The preliminary unrestricted global rank-44 corollary (no Fano at full mod-seven Gram rank) may already follow from the unconditional global bound, and is not a novelty claim; do not use it instead of the explicit residual-lattice result. Reconciling t with ambient rank 38 and improving norm-18 geometry are active.

```python
import itertools
pairs=[(p,n)for p in range(1,8)for n in range(1,8)];B=lambda p,n:(p&n).bit_count()%2
A=[[12-9*(int(p==q)+int(n==m))-3*(B(p,m)+B(q,n)) for q,m in pairs]for p,n in pairs]
def rref(U,p):
 X=[[x%p for x in r] for r in U];r=0;I=[]
 for j in range(len(X[0])):
  u=next((i for i in range(r,len(X))if X[i][j]),None)
  if u is None:continue
  X[r],X[u]=X[u],X[r];v=pow(X[r][j],-1,p);X[r]=[v*t%p for t in X[r]]
  for i in range(r+1,len(X)):
   if X[i][j]:
    a=X[i][j];X[i]=[(s-a*t)%p for s,t in zip(X[i],X[r])]
  r+=1;I.append(j)
 return r,I
r,I=rref(A,7);print(r,I,[pairs[j] for j in I]);M=[[A[i][j]for j in I]for i in I]
def det(U,p):
 M=[r[:]for r in U];t=1
 for k in range(len(M)):
  a=next(i for i in range(k,len(M)) if M[i][k]%p)
  if a!=k:M[k],M[a]=M[a],M[k];t=-t
  d=M[k][k]%p;t=t*d%p
  for i in range(k+1,len(M)):
   s=M[i][k]*pow(d,-1,p)%p
   for j in range(k,len(M)):M[i][j]=(M[i][j]-s*M[k][j])%p
 return t%p
print(det(M,7))
```


## Exact link to the full graph's Seidel rank and the chosen Fano vector

Let E be the full primitive integral −4 eigenspace, let r be the rank of its Seidel matrix over F7, and f=1_P−1_N the chosen Fano field. The full lattice discriminant is 9·7^r (Beckmann v1.0.1, proof of Lemma 3.1: the 3-group is cyclic of order 9, the 7-group elementary of rank r, and the proof of group orders is rank-independent). Then

  t = r−31−2ε,   ε=1 if 7 divides <f,v> for every v∈E, and ε=0 otherwise.

Proof. Take 28 coordinate forms Φ on E: all 14 signed coordinates, and the 14 differences v(z_i)−v(z_15). Their kernel is Λ since g=1_Z−3(1_P+1_N) is orthogonal to E (Dg=0 with D=63π, check on four vertex types). The rational coordinate Gram ΦπΦᵀ is nonsingular. On the fourteen Z differences, its numerator D gives 27(I+J_14). These contrasts are orthogonal to every signed coordinate. On the signed coordinates the numerator is H=27I−9B₀+J; on constants it gives eigenvalues 5 and 63 (the f line), and on the two signed contrast spaces the remaining product is (27²−2·9²)^6. Hence det(ΦπΦᵀ) = 15·27^14·5·63·567^6/63^28 = 3^13·5²/7^21. If I is the positive full-rank index of Φ(E) in Z^28, volumes give det Λ = det E · det(ΦπΦᵀ)/I²: in an integral basis first spanning the primitive kernel and then lifts of an image basis, block Gram and Schur complement give this identity. Comparison with the local elementary divisors gives I = 15·7^((r−31−t)/2). The factor 15 can be directly seen in the image identity Σ_i(v(z_i)−v(z_15)) ≡ 3 Σ_{signed}v(x) mod 15.

Over the 7-adics, Φ(E) contains the image of ΦD since D is integral. The fourteen Z contrasts of ΦD can be separated by unimodular operations at 7: use the original Z-difference columns of D, whose block 27(I+J14) has determinant prime to 7, and which vanish in the signed rows. One can choose complementary old columns (e.g. the sum of all original Z coordinates has determinant-change a divisor of 15, a 7-unit), so the residual signed map contains the fourteen columns of H and for every ordered pair (p,n) a Y column 1−9(e_p+e_n). The pairing of any left annihilator (a,b) with the latter columns is Σ(a+b)−9(a_p+b_n). Modulo 7, comparisons of labels force a constant α on one shore, β=−α on the other. Hence the annihilator is exactly the f line (check its pairing with every original column). The same difference argument over Z/49 forces a,b constant on each shore and −2(α+β)=0 mod49, hence (a,b)=α f. Its pairing with H's columns is ±63α, not divisible by 49 if α is a unit. Therefore ΦD has just one order-7 elementary divisor at 7 and no higher power; the larger Φ(E) has index valuation 0 or 1. The latter holds exactly when its f-coordinate vanishes mod 7. This proves the formula. In particular for r=38, t=5 or 7; for r=40, t=7 or 9; for r=42 the local Milgram obstruction to t=11 forces t=9 and 7 divides (f,E). The r=44 endpoint is not needed (likely already excluded globally by the full lattice). None of this resolves the remaining local genera.

# Rational-discriminant tests check both m=7 example double stars earlier

Research progress, 2026-12-20. Zhang, Yongxian.

No global Seidel-rank assumption for rejection of the specified partial geometries. Do not extrapolate from either individual partial graph to an entire class without the separate exhaustive finite-field branch enumerators. In particular only their full m=7 local-base searches at rank38 have been made.

## 46 old vertices, full rank attained in real −4 projector

For Γ's primitive eigenlattice E=ker(A+4I)∩Z⁹⁹, det(E)=9·7^r for r=rank₇(Seidel), per the elementary discriminant group calculation in [Beckmann v1.0.1](https://github.com/ibenarb/conway99-research/tree/4dc83ee323daec88a52cb9b5ec7c3be9cc73c589/results/rank36/2026-12-19-v1.0.1/) Lemma 3.1, which in this part is independent of r. Its Gram is even of odd determinant, rank 44 divisible by 4; an even Gram in dimension 2d with odd determinant always has determinant (−1)^d mod4 (split 2-adic two-dimensional even unimodular pieces or apply the integer alternating determinant identity). Hence det E≡1 mod4 ⇒ r even ⇒ det E is a positive integer square. For D=63π=27I−9A+J and any 44 indices I with D[I,I] invertible, those 44 projected coordinate vectors are a rational basis of E⊗Q. Their Gram is D[I,I]/63. Its determinant therefore differs from det(E) by a nonzero rational square. As 63^44 is also a square, det D[I,I] is a positive rational square, hence a positive integer square. This criterion in fact works on partial graphs without a Fano.

In both 47-point printed orderings of the two earlier case notes, choose zero-based I=0…27, 29…37, 39…45. These are 44 indices within the first 46 vertices. The exact determinants are:
* 33279: 669852148874467970278950007972921901564689693097640 = 2³·3⁸⁶·5·7⁶·1321.
* 33287: 602664102147846466825535264553987645730229901776340 = 2²·3⁸⁶·5·7⁶·2377.
Neither is square. No 47th let alone 48th vertex is needed to eliminate these physical patterns. This corroborates and does not replace the original rigorous next-cell tests.

## 45 old vertices, nonsaturated rank and elementary bad primes

Use the residual integral Gram L=147π_Y from the [residual lattice note](2026-12-20-fano-rank16-residual-lattice.md). The square class of det Λ is 21. For any prime p outside {2,3,7}, L on all Y is represented integrally in a rank-16 unimodular Z_p lattice of determinant square class 21 (scaling by 147^16 is square): π_Y e_i lies in the p-adic lattice because its denominator divides 147. Let fifteen of the projected Y rows have rationally nonsingular Gram G, determinant with p-adic valuation exactly one, and 14 by 14 unit principal minor E with determinant u. If the fifteen vectors become dependent modulo p, an invertible change of basis over Z_p makes the last vector divisible by p, and its squared Gram volume then has valuation at least 2, contradiction. Thus these 15 vectors are linearly independent in F_p^16. Their form has rank 14. Remove the nondegenerate 14-dimensional subspace given by E. The remaining binary ambient plane has discriminant 21/u and must contain a nonzero isotropic vector (the radical of the 15-dimensional partial span). That requires −21/u be square mod p. Therefore a nonresidue is an unconditional local exclusion, not a heuristic based on smaller numerical rank.

For each example take the first 16 of its 18 Y sites, omit Y position 9, zero-based in the explicit matrix ordering (global positions are 29 plus the local Y position). Thus 15 selected Y are positions 0,…,8,10,…,15 and only the first 45 old vertices are needed. The unit 14-minor omits the last selected position, Y15.
* 33279: p=11, det G=1078295624397417888, valuation 1. u=200926278450540216≡2. −21u≡2 mod11 is a nonsquare.
* 33287: p=5, det G=4697714051868806640, valuation 1. u=919547172778243548≡3. −21u≡2 mod5 is a nonsquare.

## 43-site subconfigurations: elementary 14-out-of-16 obstruction, no use of global rank

Two different 14-subsets of the Y sites (not always an initial prefix) already contradict the residual Gram. Each witness uses just the 29 fixed Fano/Z sites and 14 selected Ys, so 43 sites in total. This is a certificate using only an odd prime not equal to 3 or 7, no Hilbert-symbol assumption or floating calculation.

Lemma. Let a nonsingular 14 by 14 Gram G of proposed vectors in the rank-16 p-adic unimodular ambient space (det square class 21) have v_p(det G)=2, with a 12 by 12 principal minor of determinant u a p-unit, and rank(G mod p)=12. Orthogonally remove the unimodular 12-block. The two remaining vectors x,y live in a 4-dimensional unimodular space of determinant 21/u (up to squares). Their 2 by 2 residual Gram equals pR with R unimodular (a direct Schur complement, since rank mod p is 12 and det valuation is 2), det R ≡ det G/(p²u) up to squares. If −det R is nonsquare mod p, any combination ax+by whose coefficients are nonzero as a pair mod p has norm not divisible by p²; hence the two vectors are independent mod p. They thus span a totally isotropic plane modulo p, since pR vanishes there. A 4-dimensional nondegenerate form containing a totally isotropic plane has square determinant (pair the plane with a dual plane, determinant of [[0,I],[I,C]] is +1 up to squares). Therefore if 21/u is nonsquare as well, the 14-vector layout is impossible.

Label lists below are zero-based within Y (global vertex index = Y label +29). In each case the first twelve listed Y labels already give the indicated unit minor:
* #33279: 0,1,2,3,6,7,8,9,10,11,13,14,15,16. p=5. det G=482230841548188600, v=2; u=4327422153405057 ≡2. In F5, 21/u and −det G/(p²u) both equal 3, both nonsquares.
* #33287: 1,3,4,5,6,7,8,11,12,13,14,15,16,17. p=71. det G=762977911211935335, v=2; u=6033194892426156 ≡12. In F71 the two residues are 55 and 47; raising either to power 35 yields −1.

These are true rank-14 necessary obstructions as opposed to applying a full-rank determinant test to a smaller matrix. 

## Replay

Use the binary adjacency listings in the [33279 leaf](2026-12-20-rank38-33279-certified-leaf.md)
and [33287 leaf](2026-12-20-rank38-m7-33287-closed.md).
Save either as a text or Markdown file and pass the file and core number to the following Python/SymPy script 
(e.g. `python early.py 33279 leaf33279.md`). The scans select just the 47 binary rows, without re-running either branch enumeration.

```python
import sys, math
import sympy as s

n, name = int(sys.argv[1]), sys.argv[2]
rows = [l.strip() for l in open(name) if len(l.strip()) == 47 and set(l.strip()) <= set("01")]
assert len(rows) == 47
A = s.Matrix([[int(c) for c in l] for l in rows])
assert A == A.T and not any(A.diagonal())
P = 27*s.eye(47)-9*A+s.ones(47)
I = [*range(28), *range(29,38), *range(39,46)]
def minor(M, indices):
    return int(M.extract(indices, indices).to_DM().det())
d = minor(P, I)
assert d > 0 and math.isqrt(d)**2 != d
T, S, B, K = A[14:29,29:], A[:14,29:], A[:14,:14], A[29:,29:]
L = 63*s.eye(18)-21*K+12*s.ones(18)-7*T.T*T-9*S.T*S-3*S.T*B*S
J = [*range(9), *range(10,16)]
p = {33279: 11, 33287: 5}[n]
D, u = minor(L,J), minor(L,J[:-1])
assert D % p == 0 and D % p**2 != 0 and u % p
assert pow((-21*u) % p, (p-1)//2, p) == p-1
print("det44", d, "det15", D, "det14", u)
p, J = {
    33279: (5,  [0,1,2,3,6,7,8,9,10,11,13,14,15,16]),
    33287: (71, [1,3,4,5,6,7,8,11,12,13,14,15,16,17]),
}[n]
G = L.extract(J, J)
D, u = int(G.to_DM().det()), minor(G, list(range(12)))
assert D % p**2 == 0 and D % p**3 != 0 and u % p
X = G[:12,:12].inv()*G[:12,12:]
H = G[12:,12:] - G[12:,:12]*X
assert all(int(h.q) % p != 0 and int(h.p) % p == 0 for h in H)
r = 21*pow(u % p,-1,p) % p
t = -(D//p**2)*pow(u % p,-1,p) % p
assert all(pow(a,(p-1)//2,p) == p-1 for a in (r,t))
print("43 sites", D, u, r, t)
```

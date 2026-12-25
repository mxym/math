# A rank-two residual excludes an orthogonal pair of 42 norm-16 axes

Zhang, Yongxian

**There are at most 82 genuine unoriented 016 lines in the entire rank-42 case**, with no restriction on the other real fields. By the [rank-42 anisotropic plane](../../unpublished-neighbor-sieve/norm16-packing.md), choose coordinates with form diag(2,2). Its norm-two residue directions are (1,0),(0,1),(2,2),(2,−2), up to signs: they form two pairs of orthogonal directions. Orient every field consistently inside its bucket. Its real product with another member of that bucket is +2, since [ordinary angle five is now excluded](../2026-12-26-unrestricted-zero-edge-angular-five). For the two distinct orthogonal directions its real product is zero: seven was excluded at all ranks, and larger multiples of seven exceed the norm bound for distinct lines. If any orthogonal pair of buckets contained at least 42 fields, choose any 42 among them. We rule out all possible splits m+n=42 of that subset. The calculation does not need the independent earlier codimension-zero and codimension-one tests; nor does it assert existence at the remaining sizes.

Consider m+n=42 chosen fields in an orthogonal pair of buckets. Choose a common signed residue separately in each bucket. Write a=m+7, b=n+7, C=126ab, P=(3I−A+J/9)/7, and V for the 99-by-42 matrix of fields. Their Gram matrix is the direct sum of 14I+2J in the two buckets. The integral positive-semidefinite residual
```
X=C(P−V(VᵀV)⁻¹Vᵀ)
```
has rank two, two nonzero eigenvalues C,C, and X²=CX. It annihilates V and the all-ones vector. Each coordinate has signed bucket row sums s,t and nonzero counts h1,h2. Its diagonal v satisfies
```
0≤v≤C,   v=56ab−9ab(h1+h2)+9b s²+9a t².
X_ij ≡ 2ab+9b s_i s_j+9a t_i t_j (mod 9ab).
```
All nonzero principal two-minors of X have the same positive squarefree part q. Indeed, choose a nonsingular principal 2-by-2 Gram block; every row has rational coordinates in this basis since X is rational and of rank two. The squared area of each other pair is its basis determinant times a rational square. Their sum is C², the degree-two elementary symmetric polynomial of the eigenvalues. Hence q divides C. Vanishing minors are allowed for all q.

Select any anchor i with u=X_ii>0; unless zero is present in the candidate diagonal domain there must be one with 99u≤2C. If a zero diagonal is even locally possible we retain every positive anchor. Flipping the orientation of a whole bucket does not change X; the anchored sums S,T may therefore be nonnegative. Put c_j=X_ij. Then |c_j|≤sqrt(uv_j), and the off-diagonal congruence prescribes its residue modulo 9ab. Furthermore
```
uv_j−c_j²=qz_j².
```
The signs of the integers z_j can be chosen consistently: the matrix uX−ccᵀ is integral, PSD and rank one, with these exact diagonal values. Choosing a nonzero reference row gives uX_jk=c_j c_k+qz_j z_k. In particular any two actual signed types (s,t,c,z) satisfy the full compatibility relation
```
c_j c_k+qz_j z_k ≡ u(2ab+9b s_j s_k+9a t_j t_k) (mod 9abu).
```
The actual root type is (S,T,u,0). Vertex types in a single graph, with unrestricted multiplicity, must be contained in a maximal compatibility clique containing it. The verifier explicitly enumerates every such clique for each anchor and each q. Distinct h1,h2 options for one visible signature are all kept. This is a relaxation of full graph realization.

All required moments follow from VᵀV, neutrality, orthogonality to its column space, and X²=CX. Besides the bulk counts and masses for 1,s²,t²,h1,h2, we have Σc²=Cu and qΣz²=Cu. Indeed the first follows from the (i,i)-entry of X², and the second by tracing uX−ccᵀ. Also Σc=Σz=Σs=Σt=0, and all six off-diagonal inner products among the four vectors s,t,c,z vanish. In particular the first three are orthogonal to z because uX−ccᵀ annihilates s,t,c. This yields the 17 exact scalar features of the checker.

## Replay

    python3 -IBu verify.py

Python 3.10+ standard library only. For all 22 unordered size pairs m,n, it rebuilds all integer domains and every compatibility graph. Of 8,086 tested maximal cliques, 5,210 fail a single aggregate coordinate bound; the remaining 2,876 each fail a verified integer separating price. There are 1,781 different prices, compressed in prices.b64. A price may be reused on multiple cliques only after checking every vector in that clique and strictly negative cost at its required aggregate.

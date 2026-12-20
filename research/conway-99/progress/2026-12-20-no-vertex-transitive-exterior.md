# Every triangle exterior in a hypothetical Conway graph is non-vertex-transitive

Research progress, 2026-12-20. Zhang, Yongxian. Local exclusion with an exact closed-walk census.

Let F be the pointwise-unmarked 60-vertex far graph of any triangle. Even allowing automorphisms of F that do **not** extend to the whole putative 99-vertex graph, Aut(F) cannot be transitive. The proof below uses the [separate Cayley-exterior exclusion](2026-12-20-no-cayley-exterior.md) and includes two independently reproducible integer enumerations. It neither decides whether a Conway graph exists nor asserts all far vertices have distinct types.

## 1. Two shells left by the closed-walk records

Notation as in the fixed triangle: W is the cubic 36-site wing diagram, C its 36×60 far incidence, F is 8-regular and connected. Orientations or global symmetries are not assumed for W or C. In this section assume only that the numbers of j-step closed walks at a vertex in F are constant across vertices, for j≤12. This is true in particular under vertex transitivity. The exterior spectrum identity at [triangle-complement.md](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/triangle-complement.md) is equivalent, for each j≥0, to

tr(F^j)=8^j+18·3^j+7(−4)^j−2(−1)^j+tr((−I−W)^j).

For j=3 it yields t(F)=32−t(W). Every W triangle belongs to the two inter-wing perfect matchings at each of its three sites, so distinct W triangles are disjoint, and 0≤t(W)≤12. Constancy of the triangle count at each far point makes t(F) a multiple of 20, hence t(F)=20 and t(W)=12. The 36 wing sites are now twelve disjoint triangles, each containing one site of each wing. The remaining W edges are the three mate matchings. Contracting these triangles gives a properly three-edge-colored cubic multigraph P with twelve vertices. Parallel edges of different colors are permitted; loops are not.

More explicitly W is the line graph of the subdivision of P: a site of W is an incidence of a vertex of P with an edge; incidences at the same vertex make its triangle, and the two incidences of the same edge form a mate pair. Let U be the unsigned 12×18 vertex-edge matrix of P. Then UUᵗ=3I+P. The signless Laplacian of the subdivided graph in the two parts is [[3I,U],[Uᵗ,2I]]. Its characteristic determinant at t equals (t−2)^6 det(((t−3)(t−2)−3)I−P), by the Schur complement (and polynomial continuation at 2). The unsigned incidence of the subdivided graph has 30 rows and 36 columns, and its other order Gram is 2I+W. Their nonzero spectra coincide including multiplicities; account for 6 extra zero eigenvalues of the 36×36 Gram. Thus in addition to six 0 and six −2 eigenvalues of W, each P eigenvalue μ contributes the two roots of θ²−θ−(3+μ)=0, including multiplicities even in the singular cases. Consequently tr(F^j) is

8^j+18·3^j+7(−4)^j+4(−1)^j+6+tr(V_j(P)),

where V_0=2I, V_1=−3I and V_j=−3V_{j−1}+(P+I)V_{j−2}. This uses that the corresponding pair of far eigenvalues is ν=−1−θ, with ν²+3ν−(μ+1)=0.

We require tr(F^j)≡0 mod 60. For complete coverage, fix the first two colored perfect matchings up to simultaneous vertex relabeling: their alternating cycle sizes 2t (including a coincident edge interpreted as an alternating doubled 2-cycle) correspond exactly to the 11 partitions of 6. No automorphism of F or the unknown graph is being assumed in this reduction. For every such pair take all 11·9·7·5·3·1=10,395 third matchings. The standard-library program vt_wing_trace.py checks all 114,345 indexed triples, treating possible repetitions modulo refinements of this normalization simply as repeated candidates. It uses integer closed-walk dot products and exact Newton identities; no numerical spectral tolerances. Number surviving through j=4,6,8,10,12: 17,866, 9,157, 1,377, 513, 21. Of the 21 final indexed triples:
* One gives P as six disjoint vertex pairs, each with all three parallel colors. W is six triangular prisms. Its characteristic polynomial for P is (x²−9)^6. The actual matched triple has all three mate maps equal.
* Twenty give char_P=x⁴(x²−9)(x²−5)³. The eigenvalue 3 is simple, so P is connected. The twenty triples need not be declared nonisomorphic for this proof. No other spectrum survives this finite necessary test.

## 2. Connected shell: the automorphism representation on three real dimensions

In the second case F has the four roots of f(x)=(x²+3x−1)²−5, each with multiplicity exactly 3. No other P eigenvalue and no extra spectral term can contribute these four roots. Each root α generates a nonnormal degree-four extension of Q: put K=Q(√5), d_±=13±4√5, so d_+d_−=89. A d_± is not a square in K, because its rational norm 89 is not a rational square. Nor is d_−/d_+ a square in K, since that would give √89∈K. Thus adjoining √d_+ does not also adjoin √d_−, and conjugation of √5 does not stay in Q(α)=K(√d_±). In particular α is outside every cyclotomic field, since any subfield of a finite abelian Galois extension is Galois over Q.

Assume F vertex transitive under a finite group G of graph automorphisms, with point stabilizer H. Each α eigenspace V is a real three-dimensional orthogonal G-representation. Its complexification cannot contain any one-dimensional character χ: in the transitive permutation module a linear character has multiplicity ≤1 by Frobenius reciprocity, so adjacency acts scalarly on its entire isotypic space. The trace of adjacency times its character projector (1/|G|)Σχ(g⁻¹)P_g is then that scalar, in Q(ζ_|G|), not α. A reducible representation in complex dimension three has a one-dimensional summand. Thus V is irreducible even over C.

If the character of V were rational-valued, its four Galois conjugates on the four distinct eigenspaces would be equivalent, giving multiplicity ≥4. This contradicts dim(V^H)≤3 in the transitive module. (The characteristic projector of an eigenvalue can itself be defined over an algebraic closure; applying a field automorphism commutes with the integer permutation matrices.) Therefore the character has a nonrational value. The image J in O(3) has an irreducible rotation projection J→SO(3), M↦det(M)M; its kernel lies in {±I}. By the elementary classification of finite SO(3)-subgroups, the cyclic and dihedral cases preserve a line. For the tetrahedral and octahedral cases all rotations have order 1,2,3 or 4, giving real trace 1+2cos(φ) an integer; scalar sign changes preserve rationality, contrary to the preceding conclusion. Thus the rotation projection is the icosahedral A5. The image is either the rotation A5 itself or ±A5: with trivial kernel, the determinant sign is a character of A5 and hence trivial; otherwise both lifts of every rotation occur.

Galois conjugation gives at least two copies of V in the permutation module: choose a field automorphism fixing all character values (indeed fixing Q(ζ_|G|)) but moving α, which is outside this field. Consequently dim(V^H)≥2 by Frobenius reciprocity. The image of H thus fixes a plane pointwise in O(3); it is trivial or generated by one plane reflection. The A5 of rotations meets this image trivially. If |J|=60, the image of H is trivial; if |J|=120, the orbit index [J:image(H)]≤[G:H]=60 forces it to have order two. Either way the index equals 60, so ker(G→J)⊂H and, being normal, fixes every far point. The represented action is faithful. Its rotation A5 acts freely and transitively on the 60 vertices, so F is a Cayley graph on A5. The independent no-Cayley-exterior theorem above excludes it. This argument only excludes vertex transitivity, not all occurrences of this wing shell with an asymmetric exterior.

## 3. Six prisms: reduction to a distance-invariant orthogonal array

On each of the six prism components label its two triangle faces with signs + and −. Every far point contacts exactly one site of each prism: the balance lemma gives one in each six-point component, as can also be seen from the zero-sum kernel on components. Hence its complete sign vector is a word in {±1}⁶. Let S be the 60×6 matrix of these sign vectors. The six sign functions are mutually orthogonal and orthogonal to the global constant, have squared norm 60, and form the full −2 eigenspace of F. These facts are also derived in the pre-existing [six-prism-far-five-rank.md](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/conway-99/unpublished-neighbor-sieve/six-prism-far-five-rank.md): each sign on the six sites is a centered W eigenvector of eigenvalue 1, and its Cᵗ-image is precisely the far sign. On these orthogonal shell vectors CCᵗ=12I−W−W² acts by 10, so SᵗS=60I. Reading the complete exterior spectrum gives multiplicity six at −2.

It follows that the canonical spectral projector E_{−2}=SSᵗ/60 determines all pairwise Hamming distances of these words, including equality. No assumption that F automorphisms preserve a chosen contact bank or the six original sign axes is needed. A transitive F preserves this flattened distance table. If d distinct words occur, every word occurs m=60/d times and the d **distinct** words have identical distance distributions around each of them. Since the six sign columns and the constant are mutually orthogonal, the d×6 array has strength two: each coordinate pair shows each of its four values d/4 times. Thus 4|d, d|60, and d≥7. The only options are 12,20,60. At d=60 the four missing cube words also have all six sign columns orthogonal to each other and to the constant (subtract from the strength-two full cube), contradicting dimension four. 

A short proof eliminates both sizes without computation. In fact no simple binary orthogonal array of strength two and length six with d≡4 (mod 8) words is distance-invariant. For a coordinate set B define h_B=Σ_{y∈X}∏_{i∈B}y_i and B_j(x)=Σ_{|B|=j} h_B∏_{i∈B}x_i. This last expression is the sum over y∈X of the degree-j binary Krawtchouk polynomial evaluated at the Hamming distance from x to y (coefficient of t^j in ∏_i(1+t x_i y_i)); hence each B_j is constant on X under distance invariance. Then d B_j=Σ_{|B|=j}h_B² and B_1=0.

The existence of a complement word at distance 6 must then hold at all words or at none. In the former case take the half of X with first bit +. Every remaining sign is balanced there by strength two. Each remaining pair has zero correlation there, since the pair product is even under whole-word negation and has zero sum on X. The half slice is itself strength two, forcing 4|(d/2) contrary to d≡4 mod8. Thus the complement of every word is absent. The products ∏(1±x_i y_i), summed over y, now give Σ_j B_j=64 and Σ_j(−1)^j B_j=0, since precisely one word is x and none is −x. Thus B_3+B_5=32.

Write h_i=h_{[6]∖{i}}. Then B_5(x)=(∏_j x_j)Σ_i h_i x_i. Squaring and averaging on X gives B_5²=Σ_i h_i²=d B_5, since distinct sign columns are orthogonal. Thus B_5=0 or d, and d B_3 equals 32d or d(32−d), respectively 0 or 112 modulo 128 since d≡4 mod8. On the other hand strength two gives h_B=8 times the number of +++ cells on these three coordinates, minus d, for every |B|=3. Hence h_B≡4 mod8, so h_B²≡16 mod128. Summing over the twenty triples yields d B_3≡64 mod128, a contradiction. This argument needs only distance invariance, not a group acting on the coordinate axes.

As independent finite validation for d=12 or 20, every strength-two subset of the labeled six-cube is examined in vt_six_prism_words.py, using exact integer arithmetic. At h coordinates let r_u count the projection onto prefix u. The next bit marks b_u of these copies. Enumerate all integral 0≤b_u≤r_u with Σb=d/2 and Σ_{u_i=1} b=d/4 for each past coordinate i. Require each new count ≤2^(6−h−1), the number of unused suffixes. The root is r=(d). Equivalent prefix count tables under signed permutations of their h coordinates have equivalent extensions, so keep one per orbit through h=5. For final continuations the converse count follows by multiplying by the exact orbit size of each 5-prefix table: the last coordinate remains fixed and every final support has exactly one labeled 5-prefix profile. Check the Hamming distance histogram around **every** word, which is necessary for transitivity even if no automorphism acts by a signed permutation of the six axes. The latter group was used only for a safe partial deduplication in enumeration.

| d | h=5 prefix orbits | final representatives with fixed canonical prefixes | labeled distinct subsets | distance-invariant subsets |
|:-:|--:|--:|--:|--:|
|12|2|24|2,688|0|
|20|10|1,188|585,984|0|

Combining both branches with the known fixed-triangle spectra and the separate Cayley exclusion proves the stated result. It is not an exclusion of general walk-regular far graphs: Section 1 only leaves two possible W spectra for them, and the remainder uses actual vertex transitivity.


## Reproduction sources

Save each following block as its named Python 3 file. Neither script needs external data or nonstandard libraries.

### `vt_wing_trace.py`

```python
"""Exact powers test for the three mate matchings when W has twelve triangles."""
from itertools import combinations
from collections import Counter
from functools import reduce
def partitions(n,atleast=1):
 if not n:yield ();return
 for s in range(atleast,n+1):
  for t in partitions(n-s,s):yield (s,)+t
def match(U):
 if not U:yield ();return
 for j in U[1:]:
  for m in match(tuple(x for x in U[1:]if x!=j)):yield ((U[0],j),)+m
def perm(md):
 a=[None]*12
 for i,j in md:a[i]=j;a[j]=i
 return a
def plus(a,b):return [x+y for x,y in zip(a+[0]*len(b),b+[0]*len(a))][:max(len(a),len(b))]
def prod(a,b):
 u=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):u[i+j]+=x*y
 return u
V=[[2],[-3]]
for _ in range(2,13):V.append(plus(prod([-3],V[-1]),prod([1,1],V[-2])))
def ok(m,tr):
 v=pow(8,m,60)+18*pow(3,m,60)+7*pow(-4,m,60)+4*pow(-1,m,60)+6+sum(x*y for x,y in zip(V[m],tr))
 return v%60==0
def walk(A,b):return [Counter(t for v,n in row.items() for t in A[v]for _ in range(n))for row in b]
def dot(a,b):return sum(x*b[i].get(k,0)for i,r in enumerate(a)for k,x in r.items())
def charpoly(A):
 # coefficient array in ascending degree, via exact Newton identities
 E=[Counter({i:1})for i in range(12)];ts=[]
 for j in range(1,13):
  E=[{k:sum(row.get(x,0)for x in A[k])for k in range(12)}for row in E];ts.append(sum(row[i]for i,row in enumerate(E)))
 c=[1]
 for j in range(1,13):
  z=-sum(c[j-i]*ts[i-1]for i in range(1,j+1));assert z%j==0;c.append(z//j)
 return tuple(c[::-1])
def run():
 M=[perm(a)for a in match(tuple(range(12)))];okcount=Counter();types=Counter()
 for T in partitions(6):
  m1=[];m2=[];z=0
  for q in T:
   for j in range(q):
    m1.append((z+2*j,z+2*j+1));m2.append((z+2*j+1,z+2*((j+1)%q)))
   z+=2*q
  u,v=perm(m1),perm(m2)
  for w in M:
   okcount[0]+=1
   A=list(zip(u,v,w));T1=[Counter(r)for r in A];tr=[12,0,dot(T1,T1)]
   if not all(ok(j,tr) for j in [2,3,4,5]):continue
   okcount[4]+=1;T2=walk(A,T1);tr.append(dot(T1,T2))
   if not all(ok(j,tr)for j in (6,7)):continue
   okcount[6]+=1;tr.append(dot(T2,T2))
   if not all(ok(j,tr)for j in (8,9)):continue
   okcount[8]+=1;T3=walk(A,T2);tr.append(dot(T2,T3))
   if not all(ok(j,tr)for j in (10,11)):continue
   okcount[10]+=1;tr.append(dot(T3,T3))
   if not ok(12,tr):continue
   okcount[12]+=1;types[charpoly(A)]+=1
 polyA=reduce(prod,[[-9,0,1]]*6);polyB=reduce(prod,[[0]*4+[1],[-9,0,1]]+[[-5,0,1]]*3)
 assert okcount=={0:114345,4:17866,6:9157,8:1377,10:513,12:21}
 assert types=={tuple(polyA):1,tuple(polyB):20}
 print('through trace j=0,4,6,8,10,12:',sorted(okcount.items()))
 print('contracted P types: six triple edges = 1; connected irrational spectrum = 20.')
run()

```

### `vt_six_prism_words.py`

```python
"""Exact 6-bit strength-two simple arrays at sizes 12 and 20. No external packages."""
from itertools import permutations
from collections import Counter
from functools import lru_cache
@lru_cache(None)
def maps(h):
    return [tuple(sum(((j>>k)&1)<<i for i,k in enumerate(perm))^s for j in range(1<<h))
            for perm in permutations(range(h)) for s in range(1<<h)]
def orbit(r,h):
    return {tuple(r[i] for i in perm) for perm in maps(h)}
def extend(r,n):
    h=(len(r)).bit_length()-1;cap=1<<(5-h)
    support=[i for i,v in enumerate(r) if v];m=len(support)
    checks=[(0,)+tuple(k+1 for k in range(h) if (i>>k)&1) for i in support]
    need=[n//2]+[n//4]*h;suffix=[[0]*(h+1)for _ in range(m+1)]
    for j in range(m-1,-1,-1):
        suffix[j]=suffix[j+1][:]
        for k in checks[j]:suffix[j][k]+=r[support[j]]
    one=[0]*len(r)
    def rec(j):
        if any(need[k]<0 or need[k]>suffix[j][k] for k in range(h+1)):return
        if j==m:
            yield tuple(x-y for x,y in zip(r,one))+tuple(one)
            return
        i=support[j]
        for b in range(max(0,r[i]-cap),min(r[i],cap)+1):
            for k in checks[j]:need[k]-=b
            one[i]=b
            yield from rec(j+1)
            for k in checks[j]:need[k]+=b
    yield from rec(0)
def check(n):
    R=[(n,)];prefix=[]
    for h in range(1,6):
        seen=set();out=[]
        for old in R:
            for v in extend(old,n):
                if v not in seen:
                    out.append(v);seen.update(orbit(v,h))
        R=out;prefix.append((len(R),len(seen)))
    total=rep=accepted=0
    for old in R:
        m=len(orbit(old,5))
        for v in extend(old,n):
            x=[i for i,t in enumerate(v)if t];assert sum(v)==len(x)==n
            assert all(sum((i>>j)&1 for i in x)==n//2 for j in range(6))
            assert all(sum(((i>>j)&1)*((i>>k)&1) for i in x)==n//4 for j in range(6)for k in range(j))
            rep+=1;total+=m
            distributions={tuple(sorted((a^b).bit_count() for b in x))for a in x}
            if len(distributions)==1:accepted+=m
    print(n,prefix,'representative extensions',rep,'all labeled',total,'distance-invariant',accepted)
    assert (total,accepted)=={12:(2688,0),20:(585984,0)}[n]
check(12);check(20)

```

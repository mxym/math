# Every Fano split on the last seven-palette supports at most eight 020 pairs of real product 13
All ordinary physical pairs, not merely pairs touching a minimum 020 or after removing other high angles. On the last rank38 seven-family face let d=G014/2∈{0,1,2} count actual Fano lines. Then M13≤224 d≤448; in particular their total direct-plus-cubical high tariff is at most 150528 d≤301056 (the per-pair 672 bound, with zero shared cubes, is 4b20bc3f78c90b011ae49754683bb7012f88e5b0). This does not bound four-line prices, exclude the face, or remove any other angle.

Use the exact orientation / 28-bin result of fb7fe8291ab29c5b71b4c4dec827cfdf729aefdc (the original first step on all 13-pairs, not its later extra assumption suppressing other high angles). Each oriented source f,g has f−g=v for fixed oriented Fano v, f·v=7 and f·g=13. Orient so the smaller common shore of six is positive; the four private positives/three private negatives of f in supp(v) and the complementary seven for g are fixed within that bin. Off supp(v), on a blind only positive is allowed; the nonblind negatives must see their two parents in Xr,Yr, the nonblind positives in their disjoint complements. Hence for two distinct sources in the same bin, the f_i coincide on their seven private sites, have no oppositely signed overlaps elsewhere, and any physical f_i identifies its g_i. In particular a=f_i·f_j≥7. Nonzero neutral minimum 14 gives a≤13. Product 7 gives a **true unit** 026 since there are no opposite signs; 8 and 11 likewise give the absent true 024 and 018. Product13 would give a true Fano f_i−f_j disjoint from v since both f's agree everywhere on supp(v); distinct physical Fano supports intersect by research/conway-99/progress/2026-12-20-norm14-all-intersect-orthogonal-ten.md. Thus a∈{9,10,12} with NO physical code assumption.

At rank38 the residual space of ordinary neutral fields is the nondegenerate minus-type six-space over F7 with inherited ordinary dot products (simultaneous scalar rescaling removed, equivalently identify the residual with the ordinary neutral −4 space modulo its radical). See the rank38 original site/auxiliary geometry. The isotropic residual ̅v is nonzero: this is the original, zero-class C014=0 theorem at [9d9704cdd8a0e809188577562d8a000da4e3e079](https://github.com/mxym/math/blob/9d9704cdd8a0e809188577562d8a000da4e3e079/research/conway-99/progress/2026-12-20-rank38-original-fano/README.md), not absence of ordinary Fanos. Since f_i·v=7, the projection of every f_i to ̅v⊥/⟨̅v⟩ has norm 20≡6; the product between different projections is 2,3 or5 (respectively 9,10,12). Their norm6 precludes duplicate projected vectors. Removing a hyperbolic plane from the six-space gives a four-dimensional minus space, hence Gram diag(1,1,1,3) up to F7 isometry: determinant nonsquare for a four-dimensional minus space. Note that replacing the six-dimensional form by an auxiliary scalar multiple DOES NOT change the four-dimensional isometry type, and one can use the displayed normalization of the physical product without changing this orbit argument.

The finite graph on 350 oriented norm-6 vectors, adjacent precisely at signed field products 2,3,5, has clique number eight, as follows: by Witt extension nonzero vectors of a given nonzero norm are transitive, so retain one first vertex and its 154 neighbors. The deterministic enumeration below uses a proper greedy coloring of the remaining candidate graph for every branch. In reverse color order the current color bounds the size of a clique in the remaining prefix; the recursion enumerates all larger cliques until the certified maximum. The emitted length-eight clique is just a finite-geometry control, not eight graph fields. No numerical methods. Consequently ≤8 sources per bin and ≤224 per physical Fano line.

There is a complimentary direct aggregate: with m_{v,b} the actual number of 13-pairs in each bin, 2 Σ_{v,b} binom(m_{v,b},2) ≤ d (M9+M10+M12). Indeed every two distinct sources in the same bin give the two distinct physical pairs (f_i,f_j),(g_i,g_j) of their common type 9/10/12; the private source blocks guaranteed in fb7fe829 ensure each contains at least one common alternating square. For each original physical 020 line l, a fixed Fano v has at most one absolute product13 partner differing from it along this line: if ||l±v||²=20, its sign is selected uniquely since ||v||²=14. Hence for fixed v each image intermediate pair determines its partner pair and its unique source bin when the two came from the same bin. This rules out all duplicate charges within v. No price from angles 7, and the right side is not cumulative over ordered orientations.

```python
from itertools import product
from collections import Counter
def solve(n,delta,tag):
 d=[1]*(n-1)+[delta]
 dot=lambda a,b:sum(x*y*z for x,y,z in zip(a,b,d))%7
 V=[a for a in product(range(7),repeat=n)if dot(a,a)==6]
 x=V[0];L=[a for a in V if dot(a,x)in (2,3,5)];print(n,delta,len(V),x,len(L),flush=True)
 E=[sum(1<<j for j,b in enumerate(L)if dot(a,b)in (2,3,5))for a in L]
 best=1;calls=0;w=[]
 def expand(P,sel):
  nonlocal best,calls,w
  calls+=1
  if not P:
   if len(sel)+1>best:best=1+len(sel);w=sel.copy()
   return
  order=[];color=[];rem=P;k=0
  while rem:
   k+=1;av=rem
   while av:
    b=av&-av;i=b.bit_length()-1;order.append(i);color.append(k);rem^=b;av&=~(b|E[i])
  for i,c in zip(order[::-1],color[::-1]):
   if len(sel)+1+c<=best:return
   expand(P&E[i],sel+[i]);P^=1<<i
 expand((1<<len(L))-1,[])
 assert best==8 and len(x)==4 and len(V)==350 and len(L)==154 and calls==1411
 print('RESULT',n,delta,best,calls,[x]+[L[i]for i in w],flush=True)
solve(4,3,'4minus')

```

Independent finite-field clique replay using a separate JavaScript BigInt implementation yielded 350 norm-6 vectors, 154 neighbors, 1,411 branch nodes and maximum clique 8. The prior 28-bin, original-Fano exclusion and Fano intersection statements were checked against their published proofs.

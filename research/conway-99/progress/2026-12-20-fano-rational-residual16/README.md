# The rational form of the norm-14 Fano residual lattice, independent of any modular ranks

Research progress, 2026-12-20. Zhang, Yongxian.

Retain any norm-14 Fano field. Let Y be its 70-site one-positive/one-negative set and let Λ be the integral −4 fields supported in Y, viewed with the ordinary coordinate inner product. As a *rational* space,
   Λ⊗Q ≅ I_14 ⊥ ⟨3,7⟩.
For the integral 70×70 projection L=147·π_Y, its regular rational class is
   I_14 ⊥ ⟨2,42⟩.
The number 147 refers to the previously established explicit integral residual matrix; this result does not say the integral lattice is diagonal or classify its integral genus. It does not require a Baker partition, binary rank 14, an isometry group, or a specific 7-adic rank.

Proof: take the 29 old sites as signed P (7), signed N (7), and Z (15). Its induced adjacency consists just of Fano-complement edges B_{pn}=popcount(p AND n) mod2 for p,n in 1..7. In the negative scaled projector D=27I−9A+J, their span F has rank 28, and its orthogonal complement within its [globally fixed 44-space](../2026-12-20-global-rational-projection-models/README.md) is 63 times the ambient form on Λ⊗Q (the condition is exactly vanishing of all 29 old coordinates). From the displayed finite matrix, the first 28 sites are a regular basis. Its positive principal minor has determinant class 21 and Hasse symbol negative exactly at 3 and 7, positive elsewhere. The replay below builds the 29 matrices directly from the stated binary dot, certifies rank and diagonalization, and computes every potentially nontrivial local symbol. At odd primes not dividing the determinant the integral old form is unimodular, so no others are omitted. The old 44-space has square determinant and Hasse negative exactly at 2 and 7. Hence for the complement C, det C=21 and ε_p(C)=ε_p(D)·ε_p(F)·(21,21)_p. Since (21,21)=(21,−1) is negative exactly at 3 and 7, ε(C) is negative precisely at 2 and 7. Dividing by 63 preserves these signs: in dimension 16 the only surviving scaling factor is (63,21)=(7,21)=(7,−3), trivial at every place. (This last symbol is + at 2,3,7 and real; units elsewhere.) The model I_14⊥⟨3,7⟩ has squareclass 21 and Hasse (3,7) negative at 2 and 7. Conversely scaling by 147 changes the Hasse signs by (147,21)=(3,−7), negative at 3 and 7, giving 2 and 3 as the two remaining negative places. The model I_14⊥⟨2,42⟩ realizes these signs since (2,42)=(2,−21); Hasse–Minkowski proves both rational isometries.

Thus fifteen independent residual Y footprints need no additional completion to test their rational codimension-one embedding in L. For any supplied integral 15-point L matrix, test positive definiteness, take its determinant d and Hasse ε(F), then append a line ⟨21d⟩. Its local Hasse ε(F)(d,21d) must agree with the L model (negative exactly at 2 and 3). This is sufficient only for a rational embedding of that positive 15-form; it is not sufficient for a graph. The same statement with target sites of lower rank needs the corresponding higher-dimensional complement, not this one-line test.

## Reproduction

```python
from fractions import Fraction as F
def hilbert(a,b,p):
 if a==0 or b==0:raise ValueError('diagonal form must be nonsingular')
 def val(x):
  x=F(x);n,d=x.numerator,x.denominator
  v=0
  while n%p==0:n//=p;v+=1
  while d%p==0:d//=p;v-=1
  return v,(n*pow(d,-1,8 if p==2 else p))%(8 if p==2 else p)
 va,ua=val(a);vb,ub=val(b)
 if p==2:return (-1)**(((ua-1)//2*((ub-1)//2)+va*((ub*ub-1)//8)+vb*((ua*ua-1)//8))%2)
 leg=lambda u:1 if pow(u,(p-1)//2,p)==1 else -1
 return (-1 if p%4==3 and va%2 and vb%2 else 1)*(leg(ua) if vb%2 else 1)*(leg(ub)if va%2 else 1)
import sympy as s,itertools,math
old=s.Matrix(29,29,lambda i,j:27*int(i==j)+1-9*(int((i+1)&(j-6)).bit_count()%2 if i<7 and 7<=j<14 else int((j+1)&(i-6)).bit_count()%2 if j<7 and 7<=i<14 else 0))
ids=old.rref()[1];a=old.extract(ids,ids);assert len(ids)==28;M=[list(map(int,r))for r in a.tolist()];d=1;diag=[]
for k in range(28):
 v=M[k][k];diag.append(F(v,d));assert v>0
 for i in range(k+1,28):
  for j in range(k+1,28):M[i][j]=(v*M[i][j]-M[i][k]*M[k][j])//d
 d=v
sf=lambda x:math.prod(p for p,e in s.factorint(x).items()if e%2)
d0=sf(d);print('det',d0, 'regular indices',ids)
def hs(diag,p):
 ep=1;d=1
 for a in diag:ep*=hilbert(d,a,p);d*=a
 return ep
primes=sorted(set([2,3,7])|set(s.factorint(d)))
eta={p:(-1 if p in(2,7)else 1)*hs(diag,p)*hilbert(d0,d0,p) for p in primes}
# 63-scaled residual and ambient unscaled both have rank16; scale down changes Hess by (63,d0), as 16*15/2 even.
scaled=sorted(p for p,e in eta.items()if e==-1)
ambient=sorted(p for p,e in eta.items()if e*hilbert(63,d0,p)==-1)
print('r16 63*ambient Hasse neg',scaled,'true ambient Hasse neg',ambient)
for pars in(ambient,scaled):
 for a in range(1,500):
  if sf(a)!=a:continue
  pp=set(primes)|set(s.factorint(a))
  if sorted(p for p in pp if hilbert(a,-d0,p)<0)==pars:
   print('model',pars,'I_14 plus',a,a*d0);break

print('147-scaled integral projection, Hasse negative:',[p for p in primes if (p in ambient)!=(hilbert(147,21,p)<0)])
assert d0==21 and scaled==ambient==[2,7]
assert all((hilbert(2,-21,p)<0)==(p in (2,3)) for p in set(primes)|{2,3,7})
```

## When rational containment can constrain a core

Let a positive rational target have dimension N, and a positive candidate core C have dimension m ≤ N−3. In the difference form V⊥(−C), split off m hyperbolic planes via Meyer's theorem. Just before the final split the remaining real signature is (N−m+1,1), hence it is indefinite of dimension N−m+2≥5. The residue is positive definite; Witt cancellation gives an isometric embedding of C in V. Thus positive rational cores of rank at most 13 cannot be excluded by rational containment alone in this 16-space. For the [global 44- and 54-dimensional projectors](../2026-12-20-global-rational-projection-models/README.md), the corresponding limits are 41 and 51. Integer or graph-incidence conditions are not subject to this limitation.

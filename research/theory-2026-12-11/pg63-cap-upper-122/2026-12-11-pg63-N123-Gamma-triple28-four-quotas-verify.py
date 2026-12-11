#!/usr/bin/env python3
"""N=123 exact Gamma cap proof component. Four deletion-quota triples, no external solver."""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 135
V = list(product(range(3), repeat=5))
S6 = list(product(range(3), repeat=6))
def scale(a, u): return tuple(a*x % 3 for x in u)
def add(u, v, a=1): return tuple((x+a*y) % 3 for x,y in zip(u,v))
def dot(u, v): return sum(x*y for x,y in zip(u,v)) % 3
def norm(u): return scale(next(x for x in u if x), u)
def projective(s): return [a for a in s if any(a) and next(x for x in a if x)==1]
def cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(
        norm(add(a,b,s)) in Z for a,b in combinations(X,2) for s in (1,2))
def affine_cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(scale(2,add(a,b)) in Z for a,b in combinations(X,2))
def rank3(rows):
    A=[list(v) for v in rows]; k=0
    for j in range(len(A[0])):
        r=next((l for l in range(k,len(A)) if A[l][j]),None)
        if r is None: continue
        A[r],A[k]=A[k],A[r]
        A[k]=scale(A[k][j],A[k])
        for l in range(k+1,len(A)):
            if A[l][j]: A[l]=add(A[l],A[k],-A[l][j])
        k+=1
    return k
def quadratic_rows(X):
    return [tuple(a[i]*a[j]%3 for i in range(5) for j in range(i,5)) for a in X]
T=set("123 124 245 345 135 146 156 236 256 346".split())
def supp(a):return ''.join(str(i+1) for i,x in enumerate(a) if x)
P6=projective(S6)
Hill=[a for a in P6 if supp(a) in T or all(a) and a.count(1)%2==0]
assert len(Hill)==56 and cap(Hill) and all(dot(a,a)==0 for a in Hill)


# Normalize a quadric with the literal q restriction; V coordinates omit p's first nonzero index.
def model(p):
 j=next(i for i,a in enumerate(p) if a)
 strip=lambda a:a[:j]+a[j+1:]
 ins=lambda y,t:y[:j]+((t-dot(p[:j]+p[j+1:],y))%3,)+y[j:]
 X=sorted({norm(strip(a)) for a in Hill if not dot(p,a)})
 A=sorted({strip(scale(dot(p,a),a)) for a in Hill if dot(p,a)})
 U=sorted(u for u in V if not dot(ins(u,1),ins(u,1)))
 assert len(X)==20 and len(A)==36 and set(A)<=set(U)
 return X,A,U
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1



from itertools import permutations
p=(0,0,0,1,1,1);X,A,U=model(p); I={a:i for i,a in enumerate(A)};IV={v:i for i,v in enumerate(V)}
M=set()
for perm in permutations(range(5)):
 for s in product((1,2),repeat=5):
  f=lambda v:tuple(v[j]*t%3 for j,t in zip(perm,s))
  if {f(a) for a in A}==set(A) and {norm(f(x)) for x in X}==set(X):
   M.add(tuple(IV[f(v)] for v in V))
assert len(M)==8
seen=set(); reps=[]
for j in range(243):
 if j in seen:continue
 U={f[j] for f in M};assert not seen&U and j in U
 seen|=U;reps.append((j,len(U)))
assert len(seen)==243


# For any T that hits every edge, weights m_e and quotas c_i imply
# sum m_e <= sum_{v in T} w_v <= sum_i c_i lambda_i + sum_v (w_v-lambda_i)_+.
# Inputs here are integers, so a positive difference is a Farkas certificate.
import base64,zlib,struct,hashlib
def source_data(name):
 from pathlib import Path
 return Path(__file__).with_name(name).read_text().strip()
BLOB = ''.join(source_data("2026-12-11-pg63-N123-Gamma-triple28-weights-part"+str(i)+".b64") for i in (1,2))
b=zlib.decompress(base64.b64decode(BLOB,validate=True))
assert hashlib.sha256(b).hexdigest()== "a3132fc31d3c334c9a492b606a2e83f9582e38ad5ce53b4f2ec2e0e03660446c"
capslist=[(12,8,8),(11,9,8),(10,10,8),(10,9,9)]
want={(q,sg,j) for q,w in reps for sg in (1,2) for j in range(4)}
assert len(want)==384
skip=set()
seen=set();n=0;minmargin=10**9
while n<len(b):
 q,sg,j,a,c,d,rees=struct.unpack_from('<HBB4H',b,n);n+=12
 key=(q,sg,j)
 assert key in want-skip and key not in seen
 seen.add(key);g=(a,c,d);caps=capslist[j]
 L=[(x,y,I[z]) for x,u in enumerate(A) for y,v in enumerate(A) if (z:=scale(sg,add(add(u,v),V[q],-1))) in I]
 dg=[0]*108;wt=0;edges=set()
 for t in range(rees):
  i,w=struct.unpack_from('<2H',b,n);n+=4
  assert 0<=i<len(L) and i not in edges and w>0
  edges.add(i);wt+=w
  for p,x in enumerate(L[i]):dg[36*p+x]+=w
 margin=wt-sum(g[i]*caps[i] for i in range(3))-sum(max(0,d-g[i//36]) for i,d in enumerate(dg))
 assert margin>0
 minmargin=min(minmargin,margin)
assert n==len(b) and seen==want-skip
print('N123 Gamma four physical quota triples: exact Farkas',len(seen),'minimum integer gap',minmargin,'plus exact branch',len(skip),flush=True)

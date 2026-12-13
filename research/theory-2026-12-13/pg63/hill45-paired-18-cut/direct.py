"""Check every clique by projective lines, not by signed-affine edge rules."""
from verify import *
from pathlib import Path
from functools import lru_cache
import json
assert __debug__
def line(x,y):
 return tuple(norm(tuple((a+t*b)%3 for a,b in zip(x,y)))for t in [1,2])
@lru_cache(None)
def ray(x,d):
 return norm(x+d)
def project(t,v):
 i=t.index(1)
 z=tuple((x-y*v[i])%3 for x,y in zip(v,t))
 w=z[:i]+z[i+1:]
 assert any(w)
 return norm(w)
def check():
 text=Path('cliques.json').read_bytes()
 assert sha256(text).hexdigest()=='a6c1bd4217577171827b43640e25b1ca5b0ac8989651fdd5b53cfcf7a7310c32'
 rows=json.loads(text);assert len(rows)==652
 it=iter(rows)
 shifts=list(product(range(3),repeat=5))
 allrays=[[ray(v,d)for v in shifts]for d in [(1,1),(1,2)]]
 targets=[]
 for s in Path('verify.log').read_text().splitlines():
  if s.startswith('ROW '):targets.append((int(s.split()[1]),s.split()[3]))
  if not s.startswith('REP '):continue
  j,i,k=key=list(map(int,s.split()[1:4]))
  p=P[j];a=p.index(1)
  def strip(x):return x[:a]+x[a+1:]
  cuts={norm(strip(x)+(0,0))for h,x in enumerate(Hill)if h not in [i,k] and not dot(x,p)}
  assert len(cuts)==18
  banks=[]
  for L,u in targets:
   A=[x for b,x in enumerate(Hill)if not (L>>b&1)]
   U=[tuple(dot(p,x)*q%3 for q in strip(x))for x in A if dot(x,p)]
   assert len(U)==27
   banks.append(U)
   if u!='-':
    t=tuple(map(int,u))
    assert t in A
    F=[p for p in P if sum(not dot(p,x)for x in A)==18]
    assert len(F)==44 and all(not dot(t,p) for p in F)
    q0={project(t,x) for x in A if x!=t}
    q1={project(t,x) for x in Hill if x not in A}
    assert len(q0)==44 and len(q1)==11 and not q0&q1
    for y in shifts:
     if not any(y)or y!=norm(y):continue
     r=t.index(1);v=y[:r]+(0,)+y[r:]
     assert sum(not dot(n,v)for n in F)==(17 if y in q0 else 8 if y in q1 else 14)
  hist=Counter()
  for r,A in enumerate(banks):
   for t,B in enumerate(banks):
    cur,a1,b1,n,m,_,cover=next(it)
    assert (a1,b1,cur)==(r,t,key)
    lhs={ray(x,(1,0))for x in A}
    rhs={ray(x,(0,1))for x in B}
    base=cuts|lhs|rhs
    assert len(base)==72
    blocked={z for x in lhs for y in rhs for z in line(x,y)}
    C,Z=([v for v in R if v not in blocked]for R in allrays)
    assert (len(C),len(Z))==(n,m)
    both=C+Z
    assert sorted(v for c in cover for v in c)==list(range(len(both)))
    assert len(cover)<=42
    for clique in cover:
     for q,w in combinations(clique,2):
      assert any(v in base for v in line(both[q],both[w]))
    hist[len(cover)]+=1
  print('DIRECT',key,sorted(hist.items()))
  targets=[]
 assert not targets and not list(it)
 print('PASS 652 DIRECT, 80 RANK-ONE PROJECTIONS')
if __name__=='__main__':check()

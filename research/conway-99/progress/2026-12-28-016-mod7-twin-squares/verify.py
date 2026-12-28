from fractions import Fraction as Q
from itertools import combinations
from functools import lru_cache
from pathlib import Path
from collections import Counter
import runpy,json,hashlib
D=Path(__file__).resolve().parent;g=runpy.run_path(str(D/'red.py'));S=g['S'];sq=g['sq'];ed=g['ed']
def proj(ends,J):
 return tuple(sum(1<<i for i in s if i not in ends)for s in S if tuple(k for k,v in enumerate(ends)if v in s)==J)
@lru_cache(None)
def packs(M):
 ans=[]
 def visit(i,B,t):
  if i==len(M):ans.append(t);return
  visit(i+1,B,t)
  if not B&M[i]:visit(i+1,B|M[i],t+(i,))
 visit(0,0,());return ans
def main():
 assert len(S)==20 and {sum(v in a for a in S)for v in range(16)}=={5}
 assert all(sum(i in a and j in a for a in S)in(2,3) for i,j in combinations(range(16),2)if ed(i,j))
 assert all(len(a&b)<=2 and (len(a&b)<2 or ed(*sorted(a&b)))for a,b in combinations(S,2))
 F=g['cases']();assert len(F)==10
 red=Counter();ct=Counter()
 from itertools import permutations
 for c,x,y in F:
  for d,u,v in F:
   if ed(x,y)!=ed(u,v):continue
   for a in permutations(d[:2]):
    for b in permutations(d[2:]):
     A=g['typefam'](c,x,y);B=g['typefam'](a+b,u,v)
     z=2+sum(min(len(A[k])*g['cap'](B[k]),len(B[k])*g['cap'](A[k]))for k in range(15))
     ct[ed(x,y)]+=1;red[ed(x,y)]=max(red[ed(x,y)],z)
 assert (ct[1],ct[0],red[1],red[0])==(144,64,24,17)
 print('explicit red incidence templates',dict(ct),'upper by opposition edge',dict(red),flush=True)
 P=json.loads((D/'clean-prices.json').read_text());U={};cc=0;ct=Counter()
 for a in range(8,16):
  for b in range(a,16):
   e=ed(0,a)
   if e!=ed(0,b):continue
   k=0;rows=P[str((a,b))];assert len(rows)==4
   for J,raw in zip([(),(0,),(1,),(0,1)],rows):
    A=proj((0,a),J);B=proj((0,b),J);n=len(A);m=len(B)
    if not n or not m:assert raw is None;continue
    r=tuple(Q(*s)for s in raw);assert len(r)==n+m+n*m
    for i in range(n):
     for T in packs(B):
      assert r[i]+sum(r[n+m+i*m+j]for j in T)>=len(T);cc+=1
    for j in range(m):
     for T in packs(A):
      assert r[n+j]-sum(r[n+m+i*m+j]for i in T)>=0;cc+=1
    z=sum(r[:n+m]);k+=z.numerator//z.denominator
   ct[e]+=1;U[e]=max(U.get(e,0),k)
 assert len(P)==sum(ct.values())==20 and U=={1:50,0:44}
 print('clean',dict(ct),'equalities with all choice columns checked',cc,'upper',U)
 print('PASS')
if __name__=='__main__':main()

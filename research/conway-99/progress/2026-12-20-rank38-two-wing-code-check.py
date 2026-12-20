from itertools import combinations,product,permutations,combinations_with_replacement as cwr
from collections import Counter,defaultdict
from fractions import Fraction
import json,math
def parts(n,m=1):
 if not n:yield ()
 for i in range(m,n+1):
  for v in parts(n-i,i):yield (i,)+v
def profile(P,color):
 return Counter(tuple(sorted((color[a],color[b]))) for a,b in combinations(range(12),2) if P[a]!=b)
def mbyte(c):return tuple(sorted((k,v) for k,v in c.items() if v))
def decomp(M,S):
 A=[];B=[];P=[];Q=[];o=0
 for m,(a,b) in zip(M,S):
  seq=[a,b]
  for i in range(2,4*m):seq.append((3*seq[-1]-seq[-2])%7)
  if m%2 and (a or b):raise AssertionError('cycle')
  assert (3*seq[-1]-seq[-2])%7==a and (3*a-seq[-1])%7==b
  A+=sum(([seq[4*i],seq[4*i+1]] for i in range(m)),[]);bb=[0]*(2*m);p=[0]*(2*m);q=p[:]
  for i in range(m):
   u=2*i+1;v=2*((i+1)%m);bb[u]=seq[4*i+2];bb[v]=seq[4*i+3];q[u]=o+v;q[v]=o+u;p[u]=o+2*i;p[2*i]=o+u
  B+=bb;P+=p;Q+=q;o+=2*m
 return A,B,P,Q
def prep(M,S):
 a,b,P,Q=decomp(M,S);aC=Counter(a);bC=Counter(b)
 if Counter((-x)%7 for x in a)!=bC:return None
 u=profile(P,a);v=profile(Q,b)
 if Counter({h:sum(t for (c,d),t in u.items() if (c+d)%7==h) for h in range(7)})!=Counter({h:sum(t for (c,d),t in v.items() if (-c-d)%7==h) for h in range(7)}):return None
 need=Counter({(x,y):2*m*n for x,m in aC.items() for y,n in bC.items()})
 for i in range(12):
  for j in (i,P[i],Q[i]):need[a[i],b[j]]-=1
  need[a[i],(-a[i])%7]-=1
 if min(need.values())<0:return None
 return a,b,P,Q,u,v,need
def canonical(M,S):
 return min(tuple(sorted((m,min((z*a%7,z*b%7),(z*b%7,z*a%7),(-z*a%7,-z*b%7),(-z*b%7,-z*a%7))) for m,(a,b) in zip(M,S))) for z in range(1,7))

def ixdesign(U):
 a,b,P,Q,u,v,c=U
 rs=[('p',p) for p in u]+[('q',q) for q in v]+[('b',i) for i in sorted(c)]
 ix={x:j for j,x in enumerate(rs)};Y=[({'p':u,'q':v,'b':c}[k])[h] for k,h in rs];cols=[]
 for p in u:
  for q in v:
   if (sum(p)+sum(q))%7:continue
   cols.append([ix['p',p],ix['q',q]]+[ix['b',(x,y)] for x in p for y in q])
 return cols,Y
def audit(certs):
 tab={canonical(M,S):w for M,S,w in certs};assert len(tab)==len(certs)
 site=sorted(set(min((a,b),(b,a),(-a%7,-b%7),(-b%7,-a%7)) for a,b in product(range(7),repeat=2)))
 good={canonical([2,2,2],s) for s in (((0,1),(1,3),(2,4)),((1,2),(1,4),(2,4)))}
 seen=set();histchecked=0;done=set();passed=set()
 for M in parts(6):
  if all(i%2 for i in M):continue
  for S in product(*[[(0,0)] if i%2 else site for i in M]):
   if not any(a or b for a,b in S):continue
   k=canonical(M,S)
   if k in seen:continue
   seen.add(k);U=prep(M,S)
   if U is None:continue
   histchecked+=1
   if k in good:
    passed.add(k);a,b,P,Q,*_=U
    assert M==(2,2,2) and sum(int(x!=0) for x in a+b) in (20,24)
    assert all((a[i]+a[P[i]])%7 and (a[i]-a[P[i]])%7 and (b[i]+b[Q[i]])%7 and (b[i]-b[Q[i]])%7 for i in range(12))
    continue
   v=tab[k];X,y=ixdesign(U);assert len(y)==len(v) and all(type(j)==int for j in v)
   assert sum(a*b for a,b in zip(v,y))<0 and all(sum(v[j] for j in x)>=0 for x in X)
   done.add(k)
 assert len(seen)==425 and histchecked==29 and len(done)==27 and done==set(tab) and passed==good
 print('425 nonzero gauges; 29 pass elementary histograms; 27 exact integer duals; two necessary patterns.')
if __name__=='__main__':
 import os
 fn=os.path.join(os.path.dirname(os.path.abspath(__file__)),'2026-12-20-rank38-two-wing-code-certificates.json')
 audit(json.load(open(fn)))

"""Enumerate all two-ray dark/wing diagrams, SRG common-neighbor upper bounds only.
Positive and negative signs are physical on each C6; absent edges never certify a rejection.
"""
from itertools import combinations,permutations,product
from functools import lru_cache
from collections import Counter
def match(a):
 if not a: yield (); return
 for j in range(1,len(a)):
  for z in match(a[1:j]+a[j+1:]):yield ((a[0],a[j]),)+z
M=list(match(tuple(range(6))))
def pairs(M,w,sgn):return tuple(tuple(2*i+(sgn^((w>>i)&1)) for i in e) for e in M)
def edges(a,b):
 for z in permutations(b):
  yield frozenset(tuple(sorted((i,j))) for i,k in zip(a,z) for j in b if j!=k)
def check(rows,allB=False):
 cnt=Counter();surv=Counter();example={};D=set()
 A=M[0]; Bs=M if allB else list({len(set(A)&set(B)):B for B in M}.values())
 for B in Bs:
  p,n=pairs(A,0,0),pairs(B,0,1);left=set(p+n);C=list(edges(p,n))
  for w in range(64):
   d=w.bit_count()
   for H,T in product(M,repeat=2):
    q,l=pairs(H,w,0),pairs(T,w,1);comp=[len(set(x)&set(y)) for x in [p,n] for y in [q,l]]
    I=comp[0]+comp[3];J=comp[1]+comp[2];r=3-d+I-J
    if r not in rows or not 1<=J<=2 or (I>0 and max(comp)>1):continue
    if not (comp[1]<=1 and comp[2]<=1):continue # same-sign doubles forbidden
    key=(r,d,I,J); cnt[('word',key)]+=1
    right=set(q+l);common=left&right;nodes=sorted(left|right);di={x:j+12 for j,x in enumerate(nodes)};allnum=12+len(nodes)
    pos=set(q)&set(n);neg=set(l)&set(p)
    opp=pos|neg
    E2=list(edges(q,l));G=[0]*allnum
    for t in range(12):G[t]|=1<<(t^1)
    for a in nodes:
     for t in a:G[t]|=1<<di[a];G[di[a]]|=1<<t
    for c,v in product(C,E2):
     if {e for e in c if set(e)<=common}!={e for e in v if set(e)<=common}:continue
     full=c|v
     if J==2 and tuple(sorted(opp)) not in full:continue
     cnt['cycles',key]+=1
     h=G.copy()
     for a,b in full:i,j=di[a],di[b];h[i]|=1<<j;h[j]|=1<<i
     bad=False
     for i in range(12):
      for j in range(12,allnum):
       if (h[i]&h[j]).bit_count()> 2-((h[i]>>j)&1):
        bad=True;break
      if bad:break
     if bad:continue
     if any((h[i]&h[j]).bit_count()>2-((h[i]>>j)&1) for i in range(12,allnum) for j in range(i)):continue
     surv[key]+=1;example.setdefault(key,(p,n,q,l))
 print('allB',allB, 'rows',rows)
 for k in sorted({k for s,k in cnt}):print(k,cnt['word',k],cnt['cycles',k],surv[k])
 return cnt,surv
if __name__=='__main__':
 import sys
 rows=list(map(int,sys.argv[1:])) or [0,1,2,3,4,5]
 cnt,surv=check(rows)
 assert {k for k,n in surv.items() if n}=={k for k in [(0,2,0,1),(0,3,1,1),(0,3,2,2),(1,2,1,1)] if k[0] in rows}
 if 2 in rows:assert cnt['cycles',(2,2,2,1)]==160
 if 1 in rows:assert cnt['cycles',(1,3,2,1)]==416 and surv[(1,2,1,1)]==108
 print('PASS: physical dark/wing necessary domains')


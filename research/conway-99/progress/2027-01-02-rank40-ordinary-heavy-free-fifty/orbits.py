from pathlib import Path as P
from itertools import combinations
from collections import Counter,deque,defaultdict
import sys,time,os
sys.path.insert(0,str(P(__file__).resolve().parent))
from frameiso import same
e=int(sys.argv[1]);os.chdir(sys.argv[2]);S=(1,1,1,e)
def dot(v,w):return sum(x*y*z for x,y,z in zip(v,w,S))%7
def canon(v):return tuple((-x)%7 for x in v)if next(x for x in v if x)>3 else tuple(v)
allv=[tuple((k//(7**i))%7 for i in range(4))for k in range(2401)]
v=[x for x in allv if dot(x,x)==2 and canon(x)==x];ids={x:i for i,x in enumerate(v)};n=len(v);t=v[0]
def gen(a):
 s=2*pow(dot(a,a),-1,7)%7
 L=[]
 for x in v:L.append(ids[canon(tuple((y-s*dot(a,x)*z)%7 for y,z in zip(x,a)))])
 return tuple(L)
def group(gs):
 st=tuple(range(n));seen={st};q=[st]
 for a in q:
  for p in gs:
   k=tuple(p[x]for x in a)
   if k not in seen:seen.add(k);q.append(k)
 return seen
gs=[];G=group(gs)
for a in allv:
 if not dot(a,a)or dot(t,a)or canon(a)!=a:continue
 p=gen(a);assert p[0]==0
 if p not in G:gs.append(p);G=group(gs)
print('generators',e,len(gs),'group',len(G),flush=True)
A=[[([0,1,2,None,None,-2,-1][dot(x,y)])for y in v]for x in v]
def inert(m):
 M=[[A[i][j]for j in m]for i in m];n=len(M);prev=1;neg=pos=0
 for k in range(n):
  pivot=next((i for i in range(k,n)if M[i][i]),None)
  if pivot is None:
   pair=next(((i,j)for i in range(k,n)for j in range(i+1,n)if M[i][j]),None)
   if pair is None:break
   i,j=pair
   for s in range(k,n):M[i][s]+=M[j][s]
   for s in range(k,n):M[s][i]+=M[s][j]
   pivot=i
  if k!=pivot:
   M[k],M[pivot]=M[pivot],M[k]
   for z in M:z[k],z[pivot]=z[pivot],z[k]
  a=M[k][k];assert a
  if a*prev<0:neg+=1
  else:pos+=1
  for i in range(k+1,n):
   for j in range(i,n):
    u=a*M[i][j]-M[k][i]*M[k][j];assert u%prev==0
    M[i][j]=M[j][i]=u//prev
  prev=a
 return neg,pos,n-neg-pos
def enc(L):return sum(1<<i for i in L)
def dec(w):
 a=[]
 while w:i=(w&-w).bit_length()-1;w^=1<<i;a.append(i)
 return a
def pm(p,w):return enc(p[i]for i in dec(w))

raw=P(f'all{e}.raw');remaining={enc(map(int,l.split())) for l in raw.open()}
# Direct fallback for the square form: the front may stop on a
# zero-diagonal tail. Its choice of pivots need not be orbit-invariant.
if e==1:
 residual={w for w in remaining if w.bit_count()<=11}
 hist=Counter((w.bit_count(),inert(dec(w))[0]) for w in residual)
 print('square small fallback (size, negative index)',sorted(hist.items()),flush=True)
 assert all(i<=5 for m,i in hist)
 remaining-=residual
assert all(w.bit_count()>=(8 if e==1 else 9) for w in remaining)
stats=Counter();mem=Counter();maxneg=0
while remaining:
 r=remaining.pop();q=[r];orbit={r}
 for w in q:
  for p in gs:
   z=pm(p,w)
   if z not in orbit:
    assert z in remaining
    remaining.remove(z);orbit.add(z);q.append(z)
 m=dec(r);sig=inert(m)
 if sig[0]>=7:
  assert e==3 and len(m)==25
  assert sig[0]==9 and same([[A[i][j]for j in m]for i in m]); print('same twenty-five',flush=True)
 else: assert sig[0]<=(5 if e==1 else 6)
 stats[len(m),sig]+=1;mem[len(m),sig]+=len(q);maxneg=max(maxneg,sig[0])
out=Counter()
for (size,sig),ct in mem.items():out[size]+=ct
print('exact long cliques', sorted(out.items()))
print('orbits',sum(stats.values()),'maximum negative index',maxneg)
assert maxneg=={1:5,3:9}[e]
expect={1:{12:107870,13:22204,16:896,21:8},3:{12:25488,13:36400,14:16472,15:15120,16:7616,20:4032,25:50}}
assert {k:v for k,v in out.items() if k>=12}==expect[e]

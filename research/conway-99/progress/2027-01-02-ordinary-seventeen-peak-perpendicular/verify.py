"""Zhang, Yongxian. Singleton centre of the 17-ordinary (1,27) cut: exact mark and price audit."""
from itertools import combinations,product,permutations
from functools import lru_cache
from collections import Counter
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from geometry import data,glob,total,row,tar
D=Path(__file__).resolve().parent
def ran():
 S,flags=data((1,27));K=27;L=1;H=(6237-18*K+L*L)*24-8064*17;J=11*K-L*L
 P=list(range(3,8));out=Counter();kept=[];doms={}
 for mc in (1,):
  pats=[(3,)]
  for mark in pats:
   # source signs and (known) adjacency
   e=[1,-1,-1]+[1]*5
   m=[mc]+[(5 if i in mark else 4)if e[i]==-1 else(1 if i in mark else 2)for i in range(1,8)]
   ds=[m[i]+6-(-1 if i==0 else 1)*e[i] for i in range(8)]
   T=list(zip(m,ds,e))
   if any(x not in S for x in T):continue
   def edge(i,j):return int((min(i,j)==0 and (mc==0 or max(i,j)!=mark[0]))or(mc==0 and tuple(sorted((i,j)))==mark))
   for uv in(0,1):
    a=(1<<m[1])-1;b=((1<<(m[2]-uv))-1)<<m[1]|uv;U=(1<<(m[1]+m[2]-uv))-1
    for c in ([0]if not mc else[1<<i for i in range(U.bit_length()+1)]):
     grid=[c,a,b];deg=[(a>>i&1)+(b>>i&1)+(c>>i&1)for i in range((c|U).bit_length())]
     def compat(grid,k):
      for j in range(k):
       if (edge(k,j),(grid[j]&grid[k]).bit_count())not in flags(T[k],T[j]):return False
      return True
     if not all(compat(grid,k)for k in range(3)):continue
     def rr(i):
      if i==8:
       assert not any(deg);out['full']+=1;kept.append([mc,mark,grid[:]]);return
      for st in combinations([j for j,v in enumerate(deg)if v],m[i]):
       s=sum(1<<j for j in st)
       if i>3 and (i in mark)==(i-1 in mark)and s<grid[-1]:continue
       grid.append(s)
       if compat(grid,i):
        out['prefix%d'%i]+=1
        for t in st:deg[t]-=1
        rr(i+1)
        for t in st:deg[t]+=1
       grid.pop()
     rr(3)
 return out,kept

from itertools import permutations
from collections import Counter
import json
def canon(mc,mark,G):
 r=[]
 for a in permutations((1,2)):
  for b in permutations(range(3,8)):
   p=(0,)+a+b
   if set(p[j]for j in mark)!=set(mark):continue
   r.append(tuple(sorted(sum((G[t]>>q&1)<<i for i,t in enumerate(p))for q in range(17))))
 return min(r)

G=[256,15,240,256,24,36,66,129]
e0=[1,-1,-1]+[1]*5;m0=[g.bit_count()for g in G]
T=[(m,m+6-(-1 if i==0 else 1)*e,e)for i,(m,e)in enumerate(zip(m0,e0))]
E=[int(i!=3)if i else sum(1<<j for j in(1,2,4,5,6,7))for i in range(8)]
F=[[(int(E[i]>>j&1),(G[i]&G[j]).bit_count())for j in range(8)]for i in range(8)]
p0s={i:dict(p)for i,p in enumerate(json.loads((D/'prices.json').read_text()))}
assert all(type(c)is int for p in p0s.values()for c in p.values())
def f8(x,p,M,fs):
 vals=dict(enumerate(glob(x)))
 for k in (1,2):vals.update(dict(enumerate(row(T[k],x,*fs[k]),10+12*k)))
 a,i=fs[1];b,j=fs[2];f=x[2]
 vals.update(dict(enumerate([a*b,i*j,f*i*j,a*f*j,b*f*i],141)))
 return vals
def gp(x,p,M,sg):
 m,d,e=x;return dict(enumerate([abs(sg),sg,e*sg]+[e*sg*(p>>j&1)for j in range(9)]+[sg*((M>>j)&1)for j in range(8)],507))
def each(pins,bcol):
 ph=[int(v==0)-int(v in pins)for v in range(8)];pr=p0s[len(set(pins)&{1,2})];u={}
 for o,v in enumerate(total((1,27))):u[o]=v
 for k in(1,2):
  rr=[a+b for a,b in zip(tar((1,27),T[k]),row(T[k],T[k],0,m0[k]))];u.update(dict(enumerate(rr,10+12*k)))
 h,l=F[1][2];u.update(dict(enumerate([2-h,14*l+2*m0[1]*m0[2],0,-4*e0[1]*l,-4*e0[2]*l],141)))
 u.update(dict(enumerate([16,0,2]+[0]*9+[-4*g for g in ph],507)))
 for i in range(8):
  yy=f8(T[i],G[i],E[i],F[i]);yy.update(gp(T[i],G[i],E[i],ph[i]))
  for j in pr:u[j]-=yy[j]
 target=sum(u[j]*v for j,v in pr.items());mn=1000;neg=0;ncol=0
 for x,p,M,F0 in bcol:
  if M&1:sgs=(0,)
  else:sgs=(0,1,-1)
  k=sum((M>>j)&1 for j in pins);yy=f8(x,p,M,F0)
  for sg in sgs:
   if sg==0 and k>2 or sg<0 and k:continue
   yy.update(gp(x,p,M,sg));q=sum(yy[j]*v for j,v in pr.items());mn=min(mn,q);neg+=(q<0);ncol+=1
 return ncol,neg,mn,target
def cols():
 S,fl=data((1,27));B=[]
 pairs=list(combinations(range(8),2));Z=[x for x in S if x[0]+6==x[1]and x[0]<=6]
 for x in Z:
  n,d,e=x
  for p in range(512):
   if not p.bit_count()<=n<=p.bit_count()+8:continue
   L=[(p&g).bit_count()for g in G];H=[set(fl(t,x))for t in T]
   for M in range(256):
    if (M>>1).bit_count()-(M&1)!=1+(3-n)*e:continue
    if any((M&E[j]).bit_count()>2-(M>>j&1)for j in range(8)):continue
    if any((M>>a&M>>b&1)+(E[a]&E[b]).bit_count()>2-(E[a]>>b&1)for a,b in pairs):continue
    fs=[((M>>j)&1,l)for j,l in enumerate(L)]
    if all(v in h for v,h in zip(fs,H)):B.append((x,p,M,fs))
 return B
if __name__=='__main__':
 st,records=ran();assert len(records)==24 and {canon(m,tuple(mark),g) for m,mark,g in records}=={canon(1,(3,),G)}
 b=cols();assert len(b)==3224;print('physical single-centre lifts',len(records),'core orbit 1','other-site columns',len(b),flush=True)
 for pins,ref in zip(((3,4,5,6,7),(1,3,4,5,6),(1,2,3,4,5)),((5596,0,0,-126),(5678,0,0,-6),(5764,0,0,-6))):
  v=each(pins,b);assert v==ref;print(pins,'columns, violations, minimum, target',v)
 print('PASS every perpendicular ordinary avoids the cut centre and balances its coherent signs; two perpendicular top cuts are impossible')

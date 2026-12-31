"""Exact bookkeeping. Optional argument: published twelve-word-atlas directory."""
from itertools import combinations,product
from collections import Counter
from pathlib import Path
import sys
def tri(n):return n*(n+1)//2
def main():
 for t in range(2,7):
  for k in range(8):
   D=t*t-3*t+6-3*k
   q=8-t;x2=76-3*t+2*t*t-14*k
   assert D==(x2-11*q)//2+t-(8*t-12-4*k)
   for z in range(-9,10):
    for s in (-1,0,1):assert tri(z+s)==tri(z)+s*z+(s==1)
 L={-2,0,1,2};R={-2:-1,2:1,1:-2,0:0}
 n=0;detail=Counter()
 for t,k in ((4,3),(5,5)):
  for delta,ell,h,tau in product((1,-1),sorted(L),range(t+1),range(4)):
   w=R[ell];I=int(w==-2)
   if not(h<=min(2*tau,t-int(w==1)) and 2*tau-h<=12-t-int(w==-1)):continue
   if h-tau-I!=(1 if delta==1 else -2):continue
   d=4+2*w+h-tau
   if not 0<=d<=14:continue
   others=14-h-d if delta==1 else 2*tau; bad=ell-2*delta not in L
   assert others>=3 and(not bad or others>=4)
   if delta==1 and bad:assert w in (-1,-2) and others>=7
   if delta==-1:assert others>=4
   detail[t,delta,bad,others]+=1;n+=1
  for d1,d2 in product((1,-1), repeat=2):
   assert (100-13*t+2*d1==100-13*t+2*d2)==(d1==d2)
 # If roots x,y both explain an ineligible set S, their common-neighbor lower bound:
 for size in range(3,17):
  for xin,yin in product(range(2),repeat=2):
   if size-xin<3+xin or size-yin<3+yin:continue
   assert size-xin-yin>=3
 print('CENTER',n,'profiles; binary weights',[(t,100-13*t-2,100-13*t+2)for t in(4,5)],'and t3:61')
 if len(sys.argv)==1:return
 sys.path.insert(0,str(Path(sys.argv[1]).resolve()));import atlas
 C=Counter();pools={};ns=Counter();to=[];cases=[]
 graphs=list(atlas.enum());assert len(graphs)==392
 for i,(e,_,_,_,a)in enumerate(graphs):
  deg=[v.bit_count()for v in a]
  for t,k in [(3,2),(4,3),(5,5)]:
   for ids in combinations(range(12),t):
    p=sum(1<<v for v in ids);h=[(v&p).bit_count()for v in a];u=sum(h[v] for v in ids)//2;am=sum(deg[v] for v in ids)-2*u
    if 4*t-12+e//2-am!=2*k:continue
    C[t,0]+=1;z=[hh-dd//2 for hh,dd in zip(h,deg)];sig=[2*(p>>v&1)-1 for v in range(12)];X=[a-b for a,b in zip(z,sig)];D=t*t-3*t+6-3*k;Din=sum(tri(a)for a in z)
    if Din>D:continue
    C[t,1]+=1
    # A -3 or +2 is impossible for t=5 by a single minimal station shift / empty raw 224;
    # for t=4 only the -3 is excluded; t=3 needs no additional shell assumption.
    if (t in(4,5)and min(X)<-2)or(t==5 and max(X)>1):continue
    C[t,2]+=1
    if t==5:
     cost=sum(tri(x)for x in X);b=X.count(-2);c=X.count(1)
     if b>2 or b+c>4:continue
     ds=sum(1<<v for v,x in enumerate(X)if x==-2)
     if any(a[v]&ds for v,x in enumerate(X) if x==-2):continue
     # After peeling already visible exceptional sites, at most the whole defect left
     # can supply additional positives.  At every negative double AV=2.
     if any(sum(X[j] for j in range(12)if a[v]>>j&1)+4-cost<2 for v,x in enumerate(X)if x==-2):continue
    if t==4 and max(X)==2:
     y=X.index(2);dd=sum(1<<v for v,x in enumerate(X)if x==-2)
     # X-d_y is nonpositive; every neighbor of y is negative in X.
     if any(x>0 for v,x in enumerate(X) if v!=y)or any(X[v]>=0 for v in range(12)if a[y]>>v&1):continue
     if dd.bit_count()!=2 or a[y]&dd!=dd:continue
    C[t,3]+=1;ns[t,e]+=1;pools.setdefault(t,set()).add((e,u,am,k))
    mats=[sum(1<<b for b,j in enumerate(ids)if a[i]>>j&1)for i in ids];res=[2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()for it0,i in enumerate(ids)for j in ids[:it0]]
    to.append(' '.join(map(str,[len(to),t,k,*mats,*res])));cases.append((t,e,u,am,k,i,p))
 import tempfile,subprocess
 with tempfile.TemporaryDirectory()as tmp:
  exe=Path(tmp)/'match';subprocess.run(['c++','-O3','-std=c++17',str(Path(__file__).resolve().parent/'match.cc'),'-o',str(exe)],check=True)
  r=subprocess.run([str(exe)],input='\n'.join(to)+'\n',text=True,capture_output=True,check=True)
 print(r.stderr.strip());out=[list(map(int,l.split()))for l in r.stdout.splitlines()];assert len(out)==len(to)and all(v[0]==j for j,v in enumerate(out))
 groups=Counter();proj={}
 for (_,f),(t,e,u,am,k,ii,p)in zip(out,cases):
  groups[t,f]+=1
  if f:proj.setdefault(t,set()).add((e,u,am,k))
 assert groups=={(3,0):426,(3,1):341,(4,0):3673,(4,1):31989,(5,0):209,(5,1):14297,(5,3):950} and [(t,len(proj[t]))for t in (3,4,5)]==[(3,4),(4,12),(5,12)]
 assert C[3,0]==10740 and C[4,0]==54081 and C[5,0]==53113
 print('ACTUAL-I-GRAPH',sorted(groups.items()),'profile counts',sorted((t,len(ps))for t,ps in proj.items()),flush=True)
 print('COLORED INITIAL/INSIDE-DEFECT/IMMEDIATE-SHIFTS/EXCEPTION-NEIGHBORS',sorted(C.items()))
 print('before I-edges (candidate graph index,positive subset), by e',sorted(ns.items()))
 print('before I-edges numerical profiles',[(t,len(v),sorted(v))for t,v in pools.items()])
if __name__=='__main__':main()

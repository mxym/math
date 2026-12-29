from HtMixMom import *
from itertools import combinations
from collections import Counter
import os
def domains(d):
 ix,n,L,H,fs,it=d;f=fs[0]-fs[1]
 P=np.flatnonzero(f==1);N=np.flatnonzero(f==-1);S=np.r_[P,N];X=np.arange(n)
 assert len(P)==len(N)==9
 # All non-X sites in the common negative shore see one or zero private positives of either high field.
 cm=np.flatnonzero((fs[0]<0)&(fs[1]<0));hh=L[cm,:n]@(f[:n]==1)
 if np.any(hh>1):return 'negdouble',[]
 # Unique h3 site belongs to common T. Its six neighbors in S form a matching (since each of the 3+3 sees at most 1 edge into the other 3 by lambda if adjacent to the h3 root; see direct count).
 h3=[x for x in range(n)if f[x]==0 and sum(L[x,P])==3];assert len(h3)==1;x=h3[0];H3P=set(np.flatnonzero(L[x,P]));H3N=set(np.flatnonzero(L[x,N]))
 poss=[]
 for k,p in enumerate(P):
  rr=[]
  for q in combinations(np.flatnonzero(H[p,N]),4):
   if any(L[p,N[y]] and y not in q for y in range(9)):continue
   # if h3 adj to p, its full 6-site neighborhood must have one opposite partner
   if k in H3P and len(set(q)&H3N)!=1:continue
   rr.append(sum(1<<int(j)for j in q))
  poss.append(rr)
 perm=sorted(range(9),key=lambda k:len(poss[k]));start=sorted(set([*map(int,X),*map(int,np.flatnonzero(np.any(fs[:2]!=0,axis=0)))]));I=np.array(start)
 # ext high neg-sets have no internal edges, full core complete after choosing those 9x9 bits
 base=L[I[:,None],I].copy();ip=[start.index(int(p))for p in P];im=[start.index(int(m))for m in N];T=np.full(9,0,int);done=[];valid=[]
 def rec(tab,mask,dep):
  if dep==9:
   B=base.copy()
   for i,s in enumerate(tab):
    for j in range(9):B[ip[i],im[j]]=B[im[j],ip[i]]=(s>>j)&1
   xx=B@B;np.fill_diagonal(xx,0)
   if not (xx<=2-B).all():return
   valid.append(list(map(int,tab)));return
  # Test full column capacities and pairwise common neighbor counts (with mandatory X outside S).
  k=perm[dep]
  for s in poss[k]:
   if s&mask:continue
   if any((s&t).bit_count()+int(L[P[k],X[f[X]==0]].astype(int)@L[P[a],X[f[X]==0]])>2 for a,t in done):continue
   q=[j for j in range(9)if s>>j&1];T[q]+=1
   if (T.min()>=4-(8-dep))and all(T[j]<=1+3 for j in q):
    if k not in H3P or all(sum(bool(t>>j&1)for a,t in done if a in H3P)==0 for j in q if j in H3N):
     tab[k]=s;done.append((k,s));rec(tab,mask|sum((1<<j)for j in q if T[j]==4),dep+1);done.pop()
   T[q]-=1
 rec([0]*9,0,0)
 return 'ok',valid
if __name__=='__main__':
 old=set(map(int,open('front.lst').read().split()))
 for q in open('HtMixOut.txt'):
  d=read(q); ix=d[0];fs=d[4]
  if ix not in old or int(fs[0].astype(int)@fs[1])!=12:continue
  a,r=domains(d);print(ix,a,len(r),flush=True)
  if r:open('Ht18board%d.json'%ix,'w').write(json.dumps(r))

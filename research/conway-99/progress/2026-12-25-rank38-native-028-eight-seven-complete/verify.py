"""Exact integer replay. No optimizer, floating point or third-party package."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,product
from pathlib import Path
from math import comb
import json
SE=((0,1),(1,2),(3,4),(4,5));TE=((0,1),(1,2),(3,4),(5,6))
def cases(k,mode):
 seen=set();si=int(mode=='s');co=int(mode=='c')
 for ps in combinations(range(6),co):
  for ns in combinations(sorted(set(range(6))-set(ps)),3+co):
   S=[int(i in ps)-int(i in ns)for i in range(6)]+[1]*si+[-1]*(1+si)+[0]*(7-2*si)
   for eta in (0,1):
    B=k-3-eta
    if not 0<=B<=3:continue
    for pt in combinations(range(7),3+eta):
     if any(i in pt and j in pt for i,j in TE):continue
     for nt in combinations(sorted(set(range(7))-set(pt)),eta):
      T=[int(i in pt)-int(i in nt)for i in range(7)]+[1]*B+[-1]*B+[0]*(7-2*B)
      neg=sum(S[i]==S[j]==-1 for i,j in SE)+sum(T[i]==T[j]==-1 for i,j in TE)
      if neg>1:continue
      tp=[]
      for F,lab,edges in ((0,S,SE),(1,T,TE)):
       for i,z in enumerate(lab):
        nsig=tuple(sorted(lab[v]for e in edges if i in e for v in e if v!=i))
        if F==0 and z==1 and any(t!=-1 for t in nsig):break
        d=(z+(4 if nsig else 1))if F==0 else((4 if nsig else 1)-z)
        tp.append((F,z,nsig,d))
       else:continue
       break
      if len(tp)!=28:continue
      tab=tuple(sorted(Counter(tp).items()))
      if tab not in seen:seen.add(tab);yield k,neg,tab
@lru_cache(None)
def comp(cap,n):
 if len(cap)==1:return [(n,)] if 0<=n<=cap[0]else []
 return [(x,)+p for x in range(min(n,cap[0])+1)for p in comp(cap[1:],n-x)]
@lru_cache(None)
def pool(cell,cap,n):
 return [(v,sum(t for t,(iso,z)in zip(v,cell)if iso),sum(t for t,(_,z)in zip(v,cell)if z==1),sum(t for t,(_,z)in zip(v,cell)if z==-1))for v in comp(cap,n)]
def check(case,price):
 k,neg,tab=case;tab=list(tab);pre=Counter()
 for (F,z,ns,d),n in tab:pre[z]+=n
 tab += [((2,z,(),-1),t-pre[z])for z,t in ((1,6),(-1,17),(0,76))if t>pre[z]]
 counts=Counter()
 for(F,z,ns,d),n in tab:counts[F,F<2 and not ns,z]+=n
 cells=sorted(counts);C=len(cells);cols=0;empty=0;srcs=[n for _,n in tab]
 groups=[[i for i,t in enumerate(cells)if t[0]==F]for F in (0,1,2)]
 hit=any(F==0 and z==1 for F,_,z in cells)
 cellsign=[tuple((cells[i][1],cells[i][2])for i in g)for g in groups]
 if price is not None:
  yi=iter(price[len(tab):]);d1=[[0]*C for _ in range(C)];d2=[[0]*C for _ in range(C)]
  rhs=sum(a*b for a,b in zip(price,srcs))
  for i in range(C):
   for j in range(i,C):
    if i!=j:v=next(yi);d1[i][j]+=v;d1[j][i]-=v
    v=next(yi);d2[i][j]=v;d1[i][j]+=v
    rhs+=v*(2*counts[cells[i]]*counts[cells[j]]+(12*counts[cells[i]]if i==j else 0))
  assert next(yi,None)is None and rhs<0
 for l,((F,z,ns,d),size)in enumerate(tab):
  src=cells.index((F,F<2 and not ns,z));cap=[tuple(counts[cells[i]]-(i==src)for i in g)for g in groups];atstart=cols
  for h in ([len(ns)]if F<2 else range(8)):
   amounts=(h,h+4,10-2*h)if F==0 else(h+4,h,10-2*h)if F==1 else(h,h,14-2*h)
   if min(amounts)<0:continue
   A,B,V=[pool(cell,c,n)for cell,c,n in zip(cellsign,cap,amounts)]
   if F<2:
    v=tuple(0 if iso else ns.count(w)for iso,w in cellsign[F])
    if F==0:A=[x for x in A if x[0]==v];B=[x for x in B if x[1]==d]
    else:B=[x for x in B if x[0]==v];A=[x for x in A if x[1]==d]
    if not ns and F==0:B=[x for x in B if all(not n for n,(iso,w)in zip(x[0],cellsign[1])if iso and w==1)]
    if not ns and F==1:A=[x for x in A if all(not n for n,(iso,w)in zip(x[0],cellsign[0])if iso and w==-1)]
   for av,ai,ap,an in A:
    for bv,bi,bp,bn in B:
     if F==2 and bi-ai!=z:continue
     if F==0 and z==1 and bn!=k-3:continue
     if F==1 and z==-1 and hit and ap!=1:continue
     for vv,vi,vp,vn in V:
      pp=ap+bp+vp;nn=an+bn+vn
      if pp-nn!=-4*z-2 or(z==1 and pp)or(z==-1 and nn not in(0,1))or(z==0 and pp>4):continue
      if neg and z==-1 and nn!=ns.count(-1):continue
      cols+=1
      if price is not None:
       v=av+bv+vv;vals=[(i,a)for i,a in enumerate(v)if a];cost=price[l]+sum(d1[src][i]*a for i,a in vals)
       for pos,(i,a)in enumerate(vals):cost+=a*sum(d2[i][j]*b for j,b in vals[pos:])
       assert cost>=0,(l,v,cost)
  if cols==atstart:empty+=1
 assert (price is None)==(empty>0)
 return cols,rhs if price is not None else 0
def main():
 root=Path(__file__).resolve().parent;prices=json.loads((root/'prices.json').read_text());total=0;empty=0;boards=0
 for k in (3,4):
  for mode in ('no','s','c'):
   fam=list(cases(k,mode));block=prices[str(k)+mode];assert len(block)==len(fam)
   cc=0;ee=0
   for c,p in zip(fam,block):
    n,r=check(c,p);cc+=n;ee+=p is None
   print(k,mode,'boards',len(fam),'empty',ee,'exact columns',cc,flush=True);boards+=len(fam);total+=cc;empty+=ee
 print('PASS: all',boards,'footprints;',empty,'have an empty required class;',total,'actual-profile columns checked; no terminal native (8,7) E7.')
if __name__=='__main__':main()

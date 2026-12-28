"""Enumerate all product-one native charts and both choices of wedge center; compute marked matching upper tables."""
import argparse,runpy
from collections import Counter
from pathlib import Path
from itertools import combinations
from functools import lru_cache
P=Path(__file__).resolve().parent
def charts(native):
 G=runpy.run_path(str(native));A,Z,R=G['A'],G['zz'],G['row'];sg=[1]*8+[-1]*8;turn=(1,0,2,6,5,4,3,8,7,9)
 chart=Counter();arms=Counter();summary=[]
 for u,v in G['orbs']:
  for original in G['boards'](u,v,(1,)):
   dk=[i for i,k in enumerate(original)if k in (7,8)]
   if any(Z[original[i]]!=2*sg[i]for i in dk):continue
   chart[len(dk)]+=1
   for d in (1,-1):
    roles=[k if d>0 else turn[k]for k in original];ff=[d*s for s in sg];p,q=roles.index(0),roles.index(1)
    assert ff[p]==1 and ff[q]==-1 and sum(ff[i]*Z[roles[i]]for i in range(16))==2
    ds=lambda i,j:3 if i==j else -(A[i]>>j&1)
    F=[(ds(p,i)-ds(q,i)+Z[roles[i]])//2-ff[i]for i in range(16)];assert max(map(abs,F))==1
    L=[i for i in range(16)if A[p]>>i&1 and F[i]>0];M=[i for i in range(16)if A[q]>>i&1 and F[i]<0]
    assert len(L)+len(M)==2+len(dk)and min(len(L),len(M))>=1 and max(len(L),len(M))<=2
    # Every marked root's own-neighbors have no second neighbor on their own shore:
    # check all named adjacencies, and the F value for all unoccupied center roles.
    for root,sg0,ls in [(p,1,L),(q,-1,M)]:
     for j in ls:
      assert roles[j]==(3 if sg0>0 else 6) and ff[j]==-sg0
      assert [h for h in range(16)if A[j]>>h&1 and F[h]==sg0]==[root]
      for k in range(2,10):
       val=((-1 if k in (3,4)else 1 if k in (5,6)else 0)+Z[k])//2
       assert not(val==sg0 and R[roles[j]][k])
    if len(L)!=2:continue
    arms[len(dk)]+=1
    assert F[p]==1 and F[q]==-1 and all(ff[i]==-1 and roles[i]==3 for i in L)
    S=[i for i in range(16)if i!=p and A[L[0]]&A[L[1]]&(1<<i)]
    assert len(S)==1;z=S[0];assert ff[z]==1 and roles[z]==9 and F[z]==-1
    assert [i for i in range(16)if A[p]>>i&1 and F[i]<0]==[q]
    assert all(ff[i]==1 and roles[i]==6 and i!=z for i in M)
    # If a neighbor of a negative-sign p-wing tip has F=-1, it must be a native generic positive.
    for i in range(16):
     if F[i]==-1 and R[4][roles[i]]:assert roles[i]==9 and ff[i]==1
    for k in range(2,10):
     ds0=(-1 if k in(3,4)else 1 if k in(5,6)else 0);w=(ds0+Z[k])//2
     if w==-1:assert not R[4][k]
    summary.append((len(dk),len(M),tuple(L),z,tuple(M)))
 assert set(chart)=={0,1,2}and arms=={1:8,2:10}
 print('aligned canonical charts by occupied darks',dict(sorted(chart.items())),'oriented degree-two arms',dict(sorted(arms.items())))
def shore(e,w):
 v=[]
 for j in range(w):
  a,b=1<<(2*j),1<<(2*j+1);v.extend((a,a|b,b))
 for j in range(2*w,e):v.extend((1<<j,1<<j))
 return v
def front(xs):return tuple(sorted(a for a in xs if not any(b!=a and all(x<=y for x,y in zip(a,b))for b in xs)))
def table(e,w,z):
 # No leaf of a P3 component is a paid endpoint. Remaining positions retain their original labels/degrees.
 l=[s for s in shore(e,w)if s.bit_count()==2 or not s&((1<<(2*w))-1)]
 r=[s for s in shore(e,z)if s.bit_count()==2 or not s&((1<<(2*z))-1)]
 if e==4:return ((min(sum(s.bit_count()==1 for s in l),sum(s.bit_count()==1 for s in r)),0,0),)
 rect=[[sum(1<<(a*e+b)for a in range(e)if x>>a&1 for b in range(e)if y>>b&1)for y in r]for x in l]
 @lru_cache(None)
 def match(i,used,y):
  if i==len(l):return ((0,0,0),)
  s=set(match(i+1,used,y))
  for j,t in enumerate(r):
   k=l[i].bit_count()+t.bit_count()-2
   if used>>j&1 or y&rect[i][j]:continue
   if k==1 and (e not in(2,3)or e==2 and w+z!=1)or k==2 and e!=3:continue
   for h in match(i+1,used|(1<<j),y|rect[i][j]):s.add(tuple(v+(b==k)for b,v in enumerate(h)))
  return front(s)
 return match(0,0,0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--native',type=Path,default=P.parent/'2026-12-28-single121-occupied-dark-026-125-invoice'/'native.py');z=p.parse_args();charts(z.native.resolve())
 for e in range(5):
  for p in range(e//2+1):
   for q in range(p,e//2+1):
    if p+q>(0,0,2,2,1)[e]:continue
    S=table(e,p,q);print(e,p,q,S)
    assert all(a+b+c<=2*e-3*max(p,q) and b+2*c<=p+q and 2*a+b<=4*e-4*(p+q)and a+2*b+4*c<=e**2 for a,b,c in S)
if __name__=='__main__':main()

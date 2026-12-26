"""Necessary signed native Y matrices in the unique two-heavy eight-Fano mother; no external packages."""
from itertools import product
from collections import Counter
W="bbbbbbaaaaaaaaaaaaaacaaaacaa"
I=range(8);F=[[14*int(i==j)for j in I]for i in I];it=iter(W)
for i in I:
 for j in range(i):F[i][j]=F[j][i]=(2,-2,4,-4)["abcd".index(next(it))]
def test(vis,ep,G,y,a,w,why):
 s=len(vis);P=[[7*int(i>=4 or i==u)for i in I]for u in vis]
 c=[sum(yy*P[j][i]for j,yy in enumerate(y))-sum(v*F[j][i]for j,v in enumerate(a))for i in I]
 b=[sum(yy*G[h][j]for h,yy in enumerate(y))-sum(v*P[j][i]for i,v in enumerate(a))for j in range(s)]
 n=sum(yy*z for yy,z in zip(y,b))-sum(x*z for x,z in zip(a,c));q=abs(sum(yy*e for yy,e in zip(y,ep)))
 assert n==w,(n,w)
 if why=="floor":assert q and n<max(11*q,21 if q==1 else 0)
 elif why=="018":assert q==0 and n==18
 else:assert q==0 and n==14 and not any(c==[sign*v for v in f]for f in F for sign in (1,-1))
def pair():
 for i,j in [(0,0),(0,1)]:
  for sign,t in product((1,-1),(-5,2,9)):
   if sign==1 and t==9 or sign==-1 and t==-5 and i!=j:continue
   if sign==1 and t==-5:   a=[0,0,0,0,0,0,1,1];w=12;e="floor"
   elif sign==1 and t==2 and i==j:a=[1,0,0,0,0,0,1,1];w=20;e="floor"
   elif sign==1 and t==2: a=[0,0,-1,-1,1,1,1,1];w=18;e="floor"
   elif sign==-1 and t==2:a=[0,0,0,0,0,0,1,1];w=18;e="018"
   elif sign==-1 and t==9:a=[0,0,0,0,0,0,0,1];w=14;e="Fano"
   else:a=[0,-1,-1,-1,1,1,1,1];w=14;e="Fano"
   test([i,j],[1,sign],[[23,sign*t],[sign*t,23]],[1,1],a,w,e)
def quads():
 cnt=Counter()
 for v in [(0,0,1,1),(0,0,1,2),(0,1,2,3)]:
  for e in product((1,-1),repeat=3):
   ep=(1,)+e
   if any(v[i]==v[j]and ep[i]!=ep[j] for i in range(4)for j in range(i)):continue
   g=[[23 if i==j else (9 if ep[i]==ep[j]else 5)for j in range(4)]for i in range(4)]
   if len(set(v))<4 and min(ep)<0:
    # Choose two equal-special rows and one opposite-sign row, by global reversal assume equal-special rows positive. All repeated rows are initially positive in this canonical order.
    if v[2]==v[3]:y=[0,1,1,1];a=[0,0,-1,-1,1,1,1,1]
    elif ep[2]<0:y=[1,1,1,0];a=[0,0,-1,-1,1,1,1,1]
    else:y=[1,1,0,1];a=[0,-1,0,-1,1,1,1,1]
    test(v,ep,g,y,a,19,'floor')
   else:cnt[v]+=1
 assert list(cnt.values())==[1,1,8],cnt
 return cnt
pair();print("PASS signed pair witnesses; quartet counts",quads())

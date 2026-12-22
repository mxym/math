"""Exact, Python 3 standard library. Each literal 45-site template is checked separately.
Nothing here claims these six are an exhaustive list at ranks 40/42."""
from fractions import Fraction as F
from itertools import combinations
from math import lcm,isqrt
GR={"114":[[11,[[0,3],[0,4],[0,6],[6,5],[1,7],[7,3],[1,8],[8,4],[1,5],[2,9],[9,3],[2,10],[10,4],[2,5]],[1,1,1,2,2,2,0,0,0,0,0]],[12,[[0,4],[4,5],[5,1],[0,6],[6,7],[7,1],[0,2],[0,8],[8,3],[1,9],[9,2],[1,3],[2,10],[10,11],[11,3]],[3,3,1,2,0,0,0,0,0,0,0,0]],[12,[[0,5],[0,6],[0,8],[8,7],[1,4],[1,9],[9,6],[1,7],[2,3],[2,10],[10,5],[2,7],[3,11],[11,4],[3,6],[4,5]],[2,2,1,1,1,1,2,2,0,0,0,0]]],"311":[[11,[[0,3],[0,4],[0,6],[6,5],[1,7],[7,3],[1,8],[8,4],[1,5],[2,9],[9,3],[2,10],[10,4],[2,5]],[1,1,2,1,2,2,0,0,0,0,0]],[12,[[0,4],[4,5],[5,1],[0,6],[6,7],[7,1],[0,2],[0,8],[8,3],[1,9],[9,2],[1,3],[2,10],[10,11],[11,3]],[3,3,1,2,0,0,0,0,0,0,0,0]],[12,[[0,5],[0,6],[0,8],[8,7],[1,4],[1,9],[9,6],[1,7],[2,3],[2,10],[10,5],[2,7],[3,11],[11,4],[3,6],[4,5]],[1,1,1,1,2,2,2,2,0,0,0,0]]],"312":[[11,[[0,3],[0,4],[0,6],[6,5],[1,7],[7,3],[1,8],[8,4],[1,5],[2,9],[9,3],[2,10],[10,4],[2,5]],[1,1,2,1,2,2,0,0,0,0,0]],[12,[[0,4],[4,5],[5,1],[0,6],[6,7],[7,1],[0,2],[0,8],[8,3],[1,9],[9,2],[1,3],[2,10],[10,11],[11,3]],[3,3,1,2,0,0,0,0,0,0,0,0]],[12,[[0,5],[0,6],[0,8],[8,7],[1,4],[1,9],[9,6],[1,7],[2,3],[2,10],[10,5],[2,7],[3,11],[11,4],[3,6],[4,5]],[1,1,2,1,1,2,2,2,0,0,0,0]]]}
def getgs(ix):return GR[''.join(str(x) for x in ix)]
def skeleton(gs,fans):
 ne=[0]*45;off=0
 def edge(a,b):
  ne[a]|=1<<b;ne[b]|=1<<a
 for n,es,labs in gs:
  for a,b in es:edge(off+a,off+b)
  for i,x in enumerate(labs):
   if x&1:edge(i+off,35)
   if x&2:edge(i+off,36)
  off+=n
 for j,fs in enumerate(fans):
  for i,s in enumerate(fs):
   y=37+4*j+i;edge(35+j,y)
   for x in bits(s):edge(x,y)

 return ne

from fractions import Fraction
from functools import lru_cache
import math
def bareiss_diag(a):
    a=[r[:] for r in a]; n=len(a); prev=1; ds=[1]
    for k in range(n):
        p=a[k][k];ds.append(p)
        if p==0:raise ValueError('Leading block singular')
        for i in range(k+1,n):
            for j in range(k+1,i+1):
                z=(p*a[i][j]-a[i][k]*a[j][k])//prev
                a[i][j]=z;a[j][i]=z
        prev=p
    return ds
def rref(M):
 M=[[int(x)%7 for x in row] for row in M];n=len(M);w=len(M[0]);pivs=[];r=0
 for j in range(w):
  t=next((i for i in range(r,n) if M[i][j]),None)
  if t is None:continue
  M[r],M[t]=M[t],M[r];inv=pow(M[r][j],-1,7);M[r]=[(a*inv)%7 for a in M[r]]
  for i in range(n):
   if i!=r and M[i][j]:
    v=M[i][j];M[i]=[(a-v*b)%7 for a,b in zip(M[i],M[r])]
  pivs.append(j);r+=1
  if r==n:break
 return pivs,M
def bits(v):
 while v:
  low=v&(-v);yield low.bit_length()-1;v^=low

def test_one(fs):
 gs=getgs((3,1,2)); ne=skeleton(gs,fs)
 Q=[[27*int(i==j)+1-9*((ne[i]>>j)&1) for j in range(45)] for i in range(45)]
 I=list(range(40))+list(range(41,44))
 G=[[Q[i][j] for j in I] for i in I];ds=bareiss_diag(G)
 assert min(ds)>0
 # All eight zero-near columns lie in their first three per root modulo the initial 37:
 # on every known coordinate, each near-deck sum lies in the span of the initial block by Q A = -4 Q.
 for root,deck in [(35,range(37,41)),(36,range(41,45))]:
  N0=ne[root]&((1<<35)-1)
  assert all(sum(Q[i][j] for j in deck)+sum(Q[i][j] for j in bits(N0))+4*Q[i][root]==0 for i in range(45))
 r=len(rref([[x%7 for x in z] for z in Q])[0])
 n=43;M=[[F(x) for x in t]+[F(int(j==i)) for j in range(n)] for i,t in enumerate(G)]
 for j in range(n):
  d=M[j][j];M[j]=[x/d for x in M[j]]
  for i in range(n):
   if i!=j and M[i][j]:
    t=M[i][j];M[i]=[x-t*y for x,y in zip(M[i],M[j])]
 D=lcm(*(x.denominator for t in M for x in t[n:]));R=[[int(x*D) for x in t[n:]] for t in M]
 assert all(sum(G[i][j]*R[j][k] for j in range(n))==D*(i==k) for i in range(n) for k in range(n))
 det=ds[-1];assert det%D==0;fac=det//D
 sums=[sum(t) for t in R];h0=28*D-sum(sums);hh=[0]*45;tt=[[0]*45 for i in range(45)]
 for i,ix in enumerate(I):
  hh[ix]=18*sums[i]-81*R[i][i]
  for j,jx in enumerate(I):tt[ix][jx]=-162*R[i][j]
 n=45;can=[0]*45
 for i,j in combinations(range(n),2):
  rem=2-((ne[i]>>j)&1)-(ne[i]&ne[j]).bit_count()
  assert rem>=0
  if rem>0:can[i]|=1<<j;can[j]|=1<<i
 geom=pos=zeros=stock=H=0;nb=0
 low=(1<<35)-1;L=15<<37;Rmask=15<<41
 def test(z):
  nonlocal geom,pos,zeros,stock,H
  if any((v&z).bit_count()>2-((z>>i)&1) for i,v in enumerate(ne)):return
  geom+=1;t=list(bits(z));h=h0+sum(hh[i] for i in t)+sum(tt[i][j] for q,i in enumerate(t) for j in t[:q])
  if h<0:return
  pos+=1
  if h==0:zeros+=1
  d=h*fac;k=isqrt(d)
  if k*k==d and k%(3**43*7)==0:stock+=1;H+=h
 def tails(z,cp,l,r):
  if l<0 or r<0 or l>2 or r>2:return
  if not l and not r:test(z);return
  opts=cp&(L if l else Rmask)
  while opts:
   b=opts&-opts;opts^=b;i=b.bit_length()-1
   tails(z|b,can[i]&((opts|Rmask) if l else opts)&cp,l-int(l>0),r-int(l==0))
 def rec(z,pc,ext,k):
  nonlocal nb
  if not k:
   nb+=1;tails(z,ext,2-(z&ne[35]).bit_count(),2-(z&ne[36]).bit_count());return
  while pc.bit_count()>=k:
   b=pc&-pc;pc^=b;i=b.bit_length()-1;rec(z|b,pc&can[i],ext&can[i],k-1)
 rec(0,low,L|Rmask,6)
 return r,geom,pos,zeros,stock,F(H,D)
examples=[((46203204, 6446781472, 8659190800, 9664463366), (271712387, 556040264, 19465767296, 21474910744))]+[[[8628469778, 15032521760, 10536004, 1145111300], [2283929752, 21480081928, 285286848, 17719132163]], [[8628469778, 15032521760, 10536004, 1145111300], [2283872400, 21480081672, 285507784, 17718968835]], [[8628469778, 15032521760, 10536004, 1145111300], [21480087576, 2283866496, 285507784, 17718968835]], [[8628469778, 15032521760, 10536004, 1145111300], [4431577112, 19331614856, 286269888, 17718968835]], [[8628469778, 15032521760, 10536004, 1145111300], [4431413784, 19331614856, 286269888, 17719132163]]]
exp=[(38,68363,646,0,5,F(7634268,811573)),(42,68642,617,0,0,0),(42,73124,929,0,0,0),(42,61469,338,0,0,0),(42,64520,479,0,0,0),(42,63116,785,0,0,0)]
if __name__=='__main__':
 for i,(ex,e) in enumerate(zip(examples,exp)):
  v=test_one(ex);assert v==e,(v,e)
  print(i,'rank_F7, geometric rows, PSD rows, zero-height, allowed square rows, total height:',*v,flush=True)

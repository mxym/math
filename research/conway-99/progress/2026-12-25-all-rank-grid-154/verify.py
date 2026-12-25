from fractions import Fraction as Q
from itertools import combinations, permutations,product
from collections import Counter
from pathlib import Path
import json
C=range(3);L=range(3,39)
Y=[[0]*39 for _ in range(39)]
def add(a,b):Y[a][b]=Y[b][a]=1
for a,b in combinations(C,2):add(a,b)
for h in range(6):
 for a in range(6):
  i=3+6*h+a;add(a//2,i)
  for b in range(a):
   if a//2==b//2 or a%2==b%2:add(i,3+6*h+b)
W=[[27*(a==b)+1-9*Y[a][b]for b in range(39)]for a in range(39)]
def make_solver():
 n=len(W);M=[[Q(t)for t in r]+[Q(i==j)for j in range(n)]for i,r in enumerate(W)]
 idx=[];r=0
 for col in range(n):
  v=next((j for j in range(r,n)if M[j][col]),None)
  if v is None:continue
  M[v],M[r]=M[r],M[v];z=M[r][col];M[r]=[x/z for x in M[r]]
  for j in range(n):
   if j!=r and M[j][col]:
    t=M[j][col];M[j]=[a-t*b for a,b in zip(M[j],M[r])]
  idx.append(col);r+=1
 assert r==31
 def solve(b):
  c=[sum(u*v for u,v in zip(row[n:],b))for row in M];assert not any(c[r:]);x=[Q(0)]*n
  for i,k in enumerate(idx):x[k]=c[i]
  assert all(sum(t*u for t,u in zip(row,x))==w for row,w in zip(W,b))
  return x
 return solve
SOL=make_solver()
def invdata(AA):
 S={3+6*i+t for i,A in enumerate(AA)for t in A};b=[3-9*(i in S)for i in range(39)]
 z=SOL(b);rho=Q(7,9)*(36-sum(v*w for v,w in zip(z,b)))
 return S,z,rho
EV=({0,2,4},)*4;mix=[set(p)for p in combinations(range(6),3)if len({x%2 for x in p})==2]
PATS=Counter()
for a,b in product(mix,repeat=2):
 if any(sum(x//2==i for A in (a,b)for x in A)!=2 for i in range(3)):continue
 S,z,rho=invdata(EV+(a,b));u=tuple(sorted(sum(x//2==i for x in a)for i in range(3)));PATS[u,rho]+=1
assert PATS=={((0,1,2),Q(-91,60)):24,((1,1,1),Q(7,20)):36}
# All true sites of R with all six labels and feasible values. Never use just one representative root for an asymmetric row.
def check(same,y):
 a={2*i+int(i==0)for i in range(3)};b={2*i+int(i==(0 if same else 1))for i in range(3)};S,z,rho=invdata(EV+(a,b));assert rho==Q(7,20)
 tar=[18,39,3,140];xid={};pid={}
 for l in L:
  xid[l]=len(tar)
  tar.extend([int(l in S),6-3*int(l in S)-sum(Y[l][j]for j in S),10,0])
 for i,j in combinations(L,2):
  if (i-3)//6==(j-3)//6:continue
  pid[i,j]=len(tar);tar.append(2-int((i-3)%6//2==(j-3)%6//2))
 assert len(tar)==len(y)==688
 mstar=min;cnt=Counter();low=None
 for labs in sorted(set(permutations((0,0,1,1,2,2)))):
  for bits in product(range(2),repeat=6):
   ix=[3+6*i+2*h+t for i,(h,t)in enumerate(zip(labs,bits))];hit=sum(i in S for i in ix)
   pred=(sum(z)-9*sum(z[i]for i in ix))/9
   for d in (-1,0,1):
    if d==1 and hit!=6 or d==-1 and hit>3:continue
    v=20*(d+Q(1,3)-pred);assert v.denominator==1;v=int(v)
    if Q(v*v,400)>Q(13,60)*rho:continue
    n=y[d+1]+y[3]*v*v
    for l in ix:
     j=xid[l];n+=y[j]*(d==1)+y[j+1]*(d==-1)+y[j+2]+y[j+3]*v
    n+=sum(y[pid[i,j]]for i,j in combinations(ix,2))
    assert n>=0;(cnt.update([d]));low=n if low is None else min(low,n)
 fee=sum(x*z for x,z in zip(tar,y));assert fee==(-212 if same else -53)
 assert cnt==({0:2220,-1:1110,1:90}if same else{0:2340,-1:1170,1:90})
 print('same minority label' if same else'distinct minority labels','full columns',sum(cnt.values()),'minimum price',low,'required sum',fee)
Y0=json.loads(Path(__file__).with_name('prices.json').read_text())
for b in (0,1):check(b,Y0[str(b)])
assert 20*3+12*2==84 and 84//2==42
# u isolated, v pairs, w triple components as in the packing proof. A shared ordinary neighbour of a matched full pair has g>=1.
for u,v,w in product(range(18),range(11),range(8)):
 if 13*u+23*v+33*w>231:continue
 n=u+2*v+3*w;d=6*u+13*v+30*w
 assert 924+2*n-d==924-4*u-9*v-24*w
 assert (924+2*n-d)//6<=(153 if n else 154)
print('PASS 4 same-side prisms cannot occur; all grids <=154, equality requires exactly four through every triangle.')

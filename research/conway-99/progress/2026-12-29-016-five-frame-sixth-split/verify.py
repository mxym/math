from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from math import lcm
from itertools import product,permutations,combinations
from functools import lru_cache
import sys,runpy,json,base64,gzip
p=Path(__file__).resolve().parent
pred=Path(sys.argv[1]) if len(sys.argv)==2 else p.parent/'2026-12-29-016-split-orthogonal'/'verify.py'
d=runpy.run_path(str(pred));G=d['G'];psd=d['psd'];inv=d['inv'];IV=d['I'];ss0=d['S'];S=sorted(ss0)
idx=[ss0.index(s)for s in S];assert d['ee'][idx[0]]==12
L=[[d['L'][i][j]for j in idx]for i in idx];A=[0,1,4,5,8];B=[0,2,3,6,7]
ix={s:i for i,s in enumerate(S)}
def image(m,h):
 return sum((1<<j)for i,j in enumerate(h) if m>>i&1)
U=[]
for flip in range(2):
 for h in permutations(range(8*flip,8+8*flip)):
  h=tuple(h);pN=[image(G[8+i],h)for i in range(8)]
  if not set(pN).issubset(G):continue
  H=h+tuple(G.index(q)for q in pN)
  assert len(set(H))==16
  src=[image(m,H)for m in S]
  if any(x not in ix and (x^65535)not in ix for x in src):continue
  trans=[(ix[x],1)if x in ix else(ix[x^65535],-1)for x in src]
  if set(trans[i][0]for i in A)==set(A) or set(trans[i][0]for i in A)==set(B):U.append((H,trans))
Uautos=U.copy()
V=[[1-2*(s>>i&1)for i in range(16)]for s in S]

def inn(a,b):return sum(x*y for x,y in zip(a,b))
def mult(M,v):return [inn(x,v)for x in M]
VI=[mult(IV,v)for v in V]
U=[[1<<i|1<<j for i,j in combinations(g,2)if (G[i]&G[j]).bit_count()==1]for g in (range(8),range(8,16))]
masks=sorted({0}|{1<<i|1<<j for i in range(8)for j in range(8,16)}|{x|y for x in U[0]for y in U[1]})
def ints(vals):
 dd=lcm(*(F(x).denominator for x in vals));return [int(x*dd)for x in vals],dd
def bvec(m):
 b=[1-9*((m>>i)&1)for i in range(16)]
 return [inn(vi,b)for vi in VI],(28-inn(b,mult(IV,b)))/63
BVS={m:bvec(m)for m in masks}
def physical(m,Fm):
 q,b=BVS[m];offs=[q[t]for t in Fm];R=[[56*(i==j)-4*L[t][s]for j,s in enumerate(Fm)]for i,t in enumerate(Fm)];I=inv(R)
 poss=[]
 for z in product(*[([0,2,-2]if not m else [0,2]if m&S[t]==m else[0,-2]if not(m&S[t])else[0])for t in Fm]):
  v=[x-y for x,y in zip(z,offs)]
  if inn(v,mult(I,v))<=b:poss.append(z)
 return poss

def planar(Fm,t,row):
 ts=Fm+[t]
 return [[4*((14*(i==j) if i<5 and j<5 or i==j==5 else row[i] if j==5 else row[j])-L[z1][z2])for j,z2 in enumerate(ts)] for i,z1 in enumerate(ts)]
def representatives(Fm):
 un=set()
 for t in range(9):
  for a in ((3,) if t in Fm else (1,2,3)):
   allowed={1:(-6,-1,1,6),2:(-2,2),3:(-4,-3,3,4)}[a]
   for row in product(*[((4,)if i==t else allowed)for i in Fm]):
    if psd(planar(Fm,t,row)):un.add((t,row))
 assert len(un)==1064
 autos=[tf for h,tf in Uautos if {tf[i][0]for i in Fm}==set(Fm)]
 rep=[]
 while un:
  key=min(un);t,row=key;orb=set()
  for tf in autos:
   rs=[0]*5
   for i,x in enumerate(Fm):
    y,sg=tf[x];rs[Fm.index(y)]=row[i]*sg*tf[t][1]
   orb.add((tf[t][0],tuple(rs)))
  assert orb<=un;un-=orb;rep.append((key,len(orb)))
 assert len(rep)==77;return rep
def cols(Fm,t):
 ts=Fm+[t];D={}
 for m in masks:
  w0=physical(m,Fm);qs=[0,2,-2]if not m else [0,2]if m&S[t]==m else[0,-2]if not (m&S[t]) else[0];oc,b=BVS[m];oc,dd=ints([oc[j]for j in ts])
  D[m]=[(u:=tuple((*w,z)),tuple(uc*dd-v for uc,v in zip(u,oc)),dd,b)for w in w0 for z in qs if t not in Fm or not(w[Fm.index(t)] and z)]
 return D
def target(ts,row):
 n=len(ts);T=[[0]*23 for _ in range(23)];T[0][0]=83
 for i in range(16):
  T[0][1+i]=10
  for j in range(i,16):T[1+i][1+j]=10 if i==j else 2-((G[i]>>j)&1)-(G[i]&G[j]).bit_count()
  for a,t in enumerate(ts):T[1+i][17+a]=-4*V[t][i]-sum(V[t][k]for k in range(16)if G[i]>>k&1)
 for i,x in enumerate(ts):
  for j in range(i,n):
   gr=14*(i==j)if i<5 and j<5 or i==j==5 else row[i]
   T[17+i][17+j]=4*gr-inn(V[x],V[ts[j]])
 return T
tri=[(i,j)for i in range(23)for j in range(i,23)]
pack=json.loads(gzip.decompress(base64.b64decode((p/'prices.b64').read_bytes())))
tot=nc=0;gapmin=1<<60
for Fm,prices in zip([A,B],pack):
 rep=representatives(Fm);prev=None;opened=[]
 assert len(rep)==len(prices)
 for ((t,row),orb),tar in zip(rep,prices):
  if tar is None:
   assert t not in Fm and all(abs(w) in (3,4)for w in row)
   opened.append((t,row));continue
  if t!=prev:arr=cols(Fm,t);prev=t
  R=planar(Fm,t,row);Iset=[]
  for i in range(6):
   take=Iset+[i]
   try:J=inv([[R[a][b] for b in take]for a in take])
   except AssertionError:continue
   Iset=take;RI=J
  d=len(Iset);other=[j for j in range(6) if j not in Iset]
  null=[(j,*ints([inn([R[j][i]for i in Iset],col)for col in zip(*RI)]))for j in other]
  for j,c,ds in null:assert all(ds*R[j][a]==sum(x*R[i][a]for x,i in zip(c,Iset))for a in range(6))
  q,den=ints([x for rr in RI for x in rr]);Q=[q[i*d:i*d+d]for i in range(d)]
  T=target(Fm+[t],row);W=[[0]*23 for _ in range(23)];assert len(dict(tar))==len(tar)
  for j,x in tar:i,k=tri[j];W[i][k]=int(x)
  gap=-sum(W[i][j]*T[i][j]for i,j in tri);assert gap>0;gapmin=min(gapmin,gap);nc+=1
  for m in masks:
   bits=[(m>>i)&1 for i in range(16)]
   for z,full,dd,b in arr[m]:
    v=tuple(full[i]for i in Iset)
    if any(inn(c,v)!=ds*full[j]for j,c,ds in null):continue
    if sum(a*inn(rr,v)for a,rr in zip(v,Q))>(b.numerator*dd*dd*den)//b.denominator:continue
    col=[(i,a)for i,a in enumerate([1,*bits,*z]) if a];tot+=1
    assert sum(a*b*W[i][j]for k,(i,a)in enumerate(col)for j,b in col[k:])>=0
 print('five group',Fm,'unclosed mixed-product representatives',len(opened))
assert (nc,tot,gapmin)==(133, 61041, 2)
print('PASS 2 x 1064 PSD labels -> 2 x 77 orbits;',nc,'strict integer prices verified,',tot,'full station columns, minimum gap',gapmin,'; 21 unresolved nonrepeat product-3/4 rows')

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
def test(X,Y):
 ry=[[14*(a==b)-L[a][b]for b in Y]for a in Y];iy=inv(ry);rx=[[14*(a==b)-L[a][b]for b in X]for a in X];kx=len(X);ky=len(Y)
 den=lcm(*(x.denominator for rr in iy for x in rr),*(x.denominator for rr in L for x in rr));iy=[[int(a*den)for a in rr]for rr in iy];rx=[[int(a*den**3)for a in rr]for rr in rx]
 def inner(a,b):return sum(x*y for x,y in zip(a,b))
 def mul(m,v):return [inner(a,v)for a in m]
 def positive(C): # integer Schur, Bareiss
  if not C:return True
  if C[0][0]==0:
   if any(C[0]):return False
   return positive([r[1:]for r in C[1:]])
  if C[0][0]<0:return False
  return positive([[C[i][j]*C[0][0]-C[i][0]*C[0][j]for j in range(1,len(C))]for i in range(1,len(C))])
 cx=Counter();oset=set();out=[]
 for beta0 in product((-1,1),repeat=ky-1):
  beta=(1,*beta0);opts=[]
  for ii,x in enumerate(X):
   oo=[]
   for alpha in (-1,1):
    for mask in range(1<<ky):
     m=tuple(alpha*beta[j]*(-4 if mask>>j&1 else 3)for j in range(ky))
     if any(x==y and w!=4 for w,y in zip(m,Y)):continue
     h=[int(den*(w-L[x][y])) for w,y in zip(m,Y)];hv=mul(iy,h);diag=rx[ii][ii]-inner(hv,h)
     if diag>=0:oo.append((mask.bit_count(),m,h,hv,diag))
   opts.append(oo)
  def rec(uu=(),C=(),cost=0):
   d=len(uu)
   if d==kx:
    m=tuple(w[1]for w in uu)
    assert m not in oset;oset.add(m);cx[cost]+=1;out.append(m)
    return
   for v in opts[d]:
    add=tuple(rx[d][j]-inner(v[2],z[3])for j,z in enumerate(uu))
    nC=tuple(r+(w,)for r,w in zip(C,add))+(add+(v[-1],),)
    if positive(nC):rec(uu+(v,),nC,cost+v[0])
  rec()
 print('X/Y',X,Y,len(out),sorted(cx.items()),flush=True)
 return set(out)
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
def orbit(M):
 sig=set();m=[list(z)for z in M]
 for H,t in U:
  out=[[-99]*5 for i in range(5)];sw=t[A[1]][0]not in A
  for i,x in enumerate(A):
   for j,y in enumerate(B):
    a,s=t[x];b,h=t[y]
    if sw:out[A.index(b)][B.index(a)]=s*h*m[i][j]
    else:out[A.index(a)][B.index(b)]=s*h*m[i][j]
  sig.add(tuple(tuple(x)for x in out))
 return sig
assert len(U)==16
assert not test(A,A) and not test(B,B)
dom=test(A,B);assert len(dom)==2688
res=[]
while dom:
 key=min(dom);o=orbit(key);assert o<=dom and len(o)==16;dom-=o;res.append(key)
assert len(res)==168
V=[[1-2*(s>>i&1)for i in range(16)]for s in S]

def inn(a,b):return sum(x*y for x,y in zip(a,b))
def mult(M,v):return [inn(x,v)for x in M]
VI=[mult(IV,v)for v in V]
U=[[1<<i|1<<j for i,j in combinations(g,2)if (G[i]&G[j]).bit_count()==1]for g in (range(8),range(8,16))]
masks=sorted({0}|{1<<i|1<<j for i in range(8)for j in range(8,16)}|{x|y for x in U[0]for y in U[1]})
def Rmat(M):
 XY=A+B
 return [[4*((14*(i==j)if (i<5)==(j<5)else M[i][j-5]if i<5 else M[j][i-5])-L[x][y])for j,y in enumerate(XY)]for i,x in enumerate(XY)]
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

@lru_cache(None)
def candidates(m):
 ps,qs=physical(m,A),physical(m,B)
 offs,bnd=BVS[m];oc,dd=ints([offs[t]for t in A+B])
 ks=[(m>>i)&1 for i in range(16)]
 rows=[]
 for z,x in product(ps,qs):
  if z[0] and x[0]:continue
  w=z+x;v=tuple(u*dd-v for u,v in zip(w,oc))
  feat=[1,*ks,*w]
  sparse=tuple((i,y)for i,y in enumerate(feat) if y)
  rows.append((v,sparse))
 return rows,dd,bnd
def total(M):
 XY=A+B;T=[[0]*27 for _ in range(27)];T[0][0]=83
 for i in range(16):
  T[0][i+1]=10
  for j in range(i,16):T[i+1][j+1]=10 if i==j else 2-((G[i]>>j)&1)-(G[i]&G[j]).bit_count()
  for a,t in enumerate(XY):T[i+1][17+a]=-4*V[t][i]-sum(V[t][k]for k in range(16)if G[i]>>k&1)
 for a,x in enumerate(XY):
  for b in range(a,10):
   gr=14*(a==b)if (a<5)==(b<5)else M[a][b-5]
   T[17+a][17+b]=4*gr-inn(V[x],V[XY[b]])
 return T
tri=[(i,j)for i in range(27)for j in range(i,27)]
prices=json.loads(gzip.decompress(base64.b64decode((p/'prices.b64').read_bytes(),validate=False)))
assert len(prices)==len(res);gaps=[];counts=[]
for M,tar in zip(res,prices):
 R=Rmat(M);Iset=[]
 for i in range(10):
  take=Iset+[i]
  try:J=inv([[R[a][b] for b in take]for a in take])
  except AssertionError:continue
  Iset=take;RI=J
 d=len(Iset);other=[j for j in range(10) if j not in Iset]
 null=[(j,*ints([inn([R[j][i]for i in Iset],col) for col in zip(*RI)])) for j in other]
 for j,coef,deno in null:
  assert all(deno*R[j][a]==sum(c*R[i][a]for c,i in zip(coef,Iset)) for a in range(10))
 nums,den=ints([v for row in RI for v in row]);Q=[nums[d*i:d*i+d]for i in range(d)]
 T=total(M);cost=[[0]*27 for _ in range(27)];assert len(dict(tar))==len(tar)
 for k,w in tar:
  i,j=tri[k];cost[i][j]=w
 gap=-sum(cost[i][j]*T[i][j]for i,j in tri);assert gap>0;cnt=0
 for m in masks:
  rows,dd,bnd=candidates(m)
  rhs=(bnd.numerator*dd*dd*den)//bnd.denominator
  for full,col in rows:
   v=tuple(full[i]for i in Iset)
   if any(inn(c,v)!=deno*full[j] for j,c,deno in null):continue
   if sum(a*sum(x*y for x,y in zip(row,v))for a,row in zip(v,Q))>rhs:continue
   cnt+=1
   assert sum(y*z*cost[i][j]for a,(i,y)in enumerate(col)for j,z in col[a:])>=0
 counts.append(cnt);gaps.append(gap)
assert sum(counts)==54473
print('PASS: two same-family five-frame rectangles have 0 matrices; mixed 2688 matrices in 168 freely acting 16-element orbits; all 168 integer prices certified on',sum(counts),'station columns, minimum strict gap',min(gaps))

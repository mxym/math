"""Standalone integer/Fraction verification on one fixed 99-vertex graph problem."""
from itertools import combinations,product,permutations,combinations_with_replacement
from collections import Counter
from functools import lru_cache
from fractions import Fraction as F
from math import comb,lcm
from pathlib import Path
import json,gzip,base64,sys
here=Path(__file__).resolve().parent
pops=('01121220211111112111111111111112','01122111211102202111111111111112','01212102210211202111022011111112')
edges=list(combinations(range(4),2))
@lru_cache(None)
def viable(X):
 A=[[144*int(i==j)for i in range(4)]for j in range(4)]
 for (i,j),v in zip(edges,X):A[i][j]=A[j][i]=-21*v
 for v in product(range(-2,3),repeat=4):
  if sum(v)%2 or next((q for q in v if q),0)<=0:continue
  t=sum(A[i][j]*v[i]*v[j]for i in range(4)for j in range(4));assert t%4==0
  if t<0 or t//4 in (2,4,6,8,10,12,16,18,20,24):return False
 return True
def census(n):
 M=[]
 for p in permutations(range(5)):
  perm=[sum(1<<j for i,j in enumerate(p)if s>>i&1)for s in range(32)]
  for e in range(32):
   f=tuple(v^e for v in perm)
   if all(n[i]==n[v]for i,v in enumerate(f)):M.append(f)
 U=set();raw=0
 for h,sg in product(range(5),range(2)):
  J=[i for i in range(5)if i!=h];half=[u for u,N in enumerate(n)if u>>h&1==sg for _ in range(N)];assert len(half)==18
  for del6 in set(combinations(half,6)):
   if any(sum(u>>i&1 for u in del6)!=3 for i in J):continue
   cc=Counter(half);cc.subtract(del6);d=tuple(cc[u]for u in range(32));assert sum(d)==12
   X=tuple(sum(d[u]*(1-2*((u>>i^u>>j)&1))for u in range(32))for i,j in combinations(J,2))
   if max(map(abs,X))>4:continue
   raw+=1
   if viable(X):U.add(d)
 count=len(U);rs=[]
 while U:
  v=min(U);orb={tuple(v[i]for i in f)for f in M};assert orb<=U;U-=orb;rs.append(v)
 return raw,count,rs
def invQ(A):
 t=len(A);B=[[F(a)for a in r]+[F(int(i==j))for j in range(t)]for i,r in enumerate(A)]
 for i in range(t):
  p=B[i][i];assert p>0 # Schur diagonal = positive pivot
  B[i]=[v/p for v in B[i]]
  for j in range(t):
   if j!=i:
    a=B[j][i];B[j]=[u-a*v for u,v in zip(B[j],B[i])]
 den=lcm(*(v.denominator for r in B for v in r[t:]))
 return den,[[int(v*den)for v in r[t:]]for r in B]
def make(n,c):
 d=[[1-2*((u>>i)&1)for i in range(5)]for u in range(32)]+[[0]*5 for _ in range(4)]+[[2*(1 if j<5 else -1)*int(j%5==i)for i in range(5)]for j in range(10)]
 z=[-1]*32+[2,-2,0,0]+[0]*10;ss=[sum(v*x[i]for v,x in zip(c,d))for i in range(5)]
 h=next(i for i,s in enumerate(ss)if abs(s)==12);sg=ss[h]//12;pv=36+h+5*(sg<0)
 for x in d:x[h]*=sg
 K=list(c)+[0,2,7,0]+[int(i==pv)for i in range(36,46)];NN=list(n)+[3,7,43,0]+[1]*10
 C=[u for u in range(46)if K[u]];types=[v for v in range(46)if NN[v]>K[v]]
 D=[[z[u],*d[u]]for u in range(46)];q=[4,0,0,0,0,0];S=[sum(K[u]*D[u][i]for u in C)-3*q[i]for i in range(6)];assert all(a%7==0 for a in S)
 Q=[[9*int(i==j)*(76 if i==0 else 44)-21*sum(K[u]*D[u][i]*D[u][j]for u in C)+3*(S[i]*S[j]-42*q[i]*q[j])//7 for j in range(6)]for i in range(6)]
 den,IQ=invQ(Q);L=[s//7 for s in S];y0=[(z[v]-d[v][h])//2 for v in range(46)]
 axes=[];sh=[]
 for i,j in combinations(range(5),2):
  for a,b in product((-1,1),repeat=2):
   y=tuple((a*r[i]+b*r[j])//2 for r in d);axes.append((y,y))
   if Q[i+1][i+1]+Q[j+1][j+1]+2*a*b*Q[i+1][j+1]==120:sh.append((i+1,j+1,a,b))
 for s in (1,-1):axes.append((tuple(s*(x+1)for x in y0),tuple(s*x for x in y0)))
 orth=[(ii,jj)for ii,(i,j,a,b)in enumerate(sh)for jj,(k,l,s,t)in enumerate(sh)if ii<jj and(i,j)!=(k,l)and a*(s*Q[i][k]+t*Q[i][l])+b*(s*Q[j][k]+t*Q[j][l])==0]
 low=[i for i in range(5)if i!=h];corr={(i,j)for i,j in combinations(low,2)if Q[i+1][j+1]}
 p3=any(sum(((i,j)in corr)for i,j in combinations(T,2))==2 for T in combinations(low,3))
 return d,z,K,NN,C,types,D,L,den,IQ,axes,sh,orth,p3
def verify(dat,pp):
 d,z,K,NN,C,types,D,L,den,M,axes,sh,orth,p3=dat;rhs=[];uk={}
 def new(v):rhs.append(v);return len(rhs)-1
 typ={v:new(NN[v]-K[v])for v in types}
 for i,u in enumerate(C):
  uk[u]=[new(14*K[u]),new((-4*z[u]-8)*K[u]),*[new(-4*d[u][j]*K[u])for j in range(5)],*[new(2*K[u]*K[v])for v in C[:i]]]
  if K[u]>1:uk[u].append(new(K[u]*(K[u]-1)))
 st=len(rhs);ur={u:[(no,new(K[u]))for no,(a,y)in enumerate(axes)if a[u]==1]for u in C}
 axscore=[new(2)for y in axes];shscore=[new(1)for s in sh];w=[0]*len(rhs)
 assert len({i for i,x in pp})==len(pp)
 for i,x in pp:
  assert type(i)==type(x)==int and 0<=i<len(rhs)and x and(i<st or x>0);w[i]=x
 gap=-sum(a*b for a,b in zip(w,rhs));assert gap>0
 cum=0
 for B in combinations_with_replacement(C,4):
  nc=Counter(B)
  if any(t>K[u]for u,t in nc.items()):continue
  bs=[sum(D[u][i]for u in B)-L[i]for i in range(6)]
  MMbs=[sum(r[i]*bs[i]for i in range(6))for r in M];bsq=sum(x*y for x,y in zip(MMbs,bs))
  # Separate native-block quadratic once from the type-specific part. All integers exact.
  flags=[sum(a[u]==1 for u in B)for a,y in axes]
  qsc=sum(w[uk[u][0]]*e for u,e in nc.items())
  for u,eb in nc.items():
   i=C.index(u);qsc+=sum(eb*nc[v]*w[uk[u][7+j]]for j,v in enumerate(C[:i])if v in nc)
   if K[u]>1:qsc+=(eb*(eb-1)//2)*w[uk[u][-1]]
  dsc=[sum(w[uk[u][k]]for u in B)for k in range(1,7)]
  zneg=[j for j,v in enumerate(flags)if v>1]
  for v in types:
   if any(v<32 and u<32 and (v^u).bit_count()<=1 for u in B):continue
   if any(axes[j][1][v]==1 for j in zneg):continue
   g=tuple(3*t+x for t,x in zip(D[v],bs))
   if 7*sum(g[i]*sum(M[i][j]*g[j]for j in range(6))for i in range(6))>2*den:continue
   sg=[a*g[i]+b*g[j]for i,j,a,b in sh]
   if any(t>4 for t in sg)or any(sg[i]==sg[j]==4 for i,j in orth):continue
   cst=w[typ[v]]+qsc+sum(a*b for a,b in zip(dsc,D[v]))
   cst+=sum(w[idx]for u in B for no,idx in ur[u]if axes[no][1][v]==1)
   cst+=sum(w[i]*t for (a,y),t,i in zip(axes,flags,axscore)if y[v]==1)
   cst+=sum(w[i]for i,t in zip(shscore,sg)if t==4);assert cst>=0,(v,B,cst)
   cum+=1
 return cum,gap
if __name__=='__main__':
 src=here;files=sorted(src.glob('prices-*.b64'))
 if files:prices=json.loads(gzip.decompress(base64.b64decode(b''.join(p.read_bytes()for p in files),validate=True)))
 else:
  src=Path(sys.argv[1]);prices={s.stem[10:]:json.loads(s.read_text())for s in src.glob('high12ext-*.json')}
 count=cost=p3s=0;minGap=None;opens=[];row=[]; hist=Counter()
 for j,pop in enumerate(pops,1):
  n=list(map(int,pop));raw,nl,rs=census(n);assert(raw,nl,len(rs))==[(1060,550,74),(886,499,83),(510,265,30)][j-1]
  for k,c in enumerate(rs):
   a=make(n,c);p3s+=a[-1];key=f'{j}-{k}'
   high=next(i for i in range(5) if abs(sum(v*(1-2*(u>>i&1)) for u,v in enumerate(c)))==12)
   low=[i for i in range(5) if i!=high]; deg={i:0 for i in low}
   for i,l in combinations(low,2):
    X=sum(v*(1-2*((u>>i^u>>l)&1)) for u,v in enumerate(c))
    if X:deg[i]+=1;deg[l]+=1
   hist[''.join(map(str,sorted(deg.values()))),key in prices]+=1
   if key not in prices:
    assert not a[-1],('no closed P3',key);opens.append(key);continue
   cnt,g=verify(a,prices.pop(key));count+=1;cost+=cnt;minGap=g if minGap is None else min(g,minGap)
   print(j,k,cnt,g,flush=True)
 assert hist=={('0000',False):11,('0011',False):41,('0011',True):3,('0112',True):58,('0222',False):16,('1111',False):20,('1111',True):11,('1223',True):21,('2222',True):6}
 assert not prices and (count,p3s,len(opens))==(99,85,88) and tuple(sum(k.startswith(str(j)+'-')for k in opens)for j in (1,2,3))==(40,37,11);print('PASS base:',count,cost,minGap,'induced-P3:',p3s,'retained:',len(opens),flush=True)

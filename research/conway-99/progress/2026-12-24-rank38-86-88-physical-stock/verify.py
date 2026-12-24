"""Exact mixed grade-two census and the 84-plane box surcharge (standard Python)."""
from fractions import Fraction as F
from itertools import product,combinations_with_replacement
from collections import Counter
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def add(x,i,w):
 x[i]=x.get(i,0)+w
 if not x[i]:del x[i]
def rem(x,basis,insert=False):
 x={k:F(v) for k,v in x.items() if v}
 while x:
  k=min(x);w=x[k]
  if k not in basis:
   if insert:basis[k]={i:v/w for i,v in x.items()}
   return False
  for i,v in basis[k].items():add(x,i,-w*v)
 return True
def anti(x):return min(x,tuple(-v%7 for v in x))
G=((2,1,0,0),(1,4,0,0),(0,0,2,1),(0,0,1,4))
D=((4,-1,0,0),(-1,2,0,0),(0,0,4,-1),(0,0,-1,2))
O=[((i,j),(-sg*j%7,sg*i%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for sg in (1,-1)]
pts=[]
for g in product(range(-4,5),repeat=4):
 delta=28-dot(g,[dot(row,g)for row in D])
 if delta<0:continue
 for a in (0,3):
  n=delta+11*a*a//9
  if n<11*a or (n-11*a)%2 or a==0 and 0<n<14 or (a,n)in[(0,16),(0,26),(3,37)]:continue
  c=tuple((g[i]+5*g[i+1])%7 for i in (0,2))
  pts.append((a,n,g,c))
K={t:sorted({anti(tuple(dot(row,c)%7 for row in o))for a,n,g,c in pts for o in O if a==0 and n==t})for t in(18,20,22,24)}
assert list(map(len,K.values()))==[4]*4
L=[[-5,5,4,4,7,0,0,7,4,1,4,-1],[5,4,5,4,0,7,7,0,-4,1,-1,4],
   [4,5,-4,-5,0,-7,7,0,1,4,4,1],[-4,-4,5,-5,-7,0,0,7,-1,4,1,4]]
mixed={};scalar={}
for o in O:
 for j in range(4):
  r={}
  for a,n,g,c in pts:
   d=tuple(dot(u,c)%7 for u in o);v=anti(d)
   if v==(0,0):continue
   k=100*a+n,v;add(r,k,(1 if d==v else -1)*(2 if a else 1)*g[j])
  rem(r,mixed,True)
 for i,j in combinations_with_replacement(range(4),2):
  r={};harm=lambda g:2*g[i]*g[j]-G[i][j]*g[0]*g[0]
  for a,n,g,c in pts:
   v=anti(tuple(dot(u,c)%7 for u in o));t=n-11 if a==3 else n
   # Every nonzero projective field sign and its opposite are counted; for
   # positive charge, averaging O and -O before projectivizing cancels this 2.
   if v==(0,0):
    if (a,n)not in[(0,0),(0,14)]:assert harm(g)==0
    if(a,n)==(0,0):add(r,'C',harm(g))
    if(a,n)==(0,14):add(r,'F',2*harm(g))
   elif a==0: add(r,str(t)+'-'+str(K[t].index(v)),harm(g))
  add(r,'C',96*(harm(G[0])+harm(G[2])));rem(r,scalar,True)
assert len(mixed)==4 and len(scalar)==6
Bkeys=[(t,v)for t in(20,22,24)for v in K[t]]
for i in range(4):
 r={(18,K[18][i]):14}
 for j,(t,v) in enumerate(Bkeys):
  add(r,(t,v),L[i][j])
  if t in (22,24):add(r,(311+t,v),2*L[i][j])
 assert rem(r,mixed)
def scall(A,S,U,V,f=0,c=0):
 r={('18','20','22','24')[i]+'-'+str(j):y for i,L in enumerate([A,S,U,V])for j,y in enumerate(L)if y}
 add(r,'F',f);add(r,'C',c);return r
assert rem(scall([-3,3,-3,3],[0]*4,[-10,10,-10,10],[0,0,-8,8]),scalar)
Vrows=[[-3,-13,-13,-6,1,1,-6,-6],[-6,-13,-13,-3,-6,-6,1,1],[-13,-3,-6,-13,-6,1,-6,1],[-13,-6,-3,-13,1,-6,1,-6]]
for i,r in enumerate(Vrows):assert rem(scall([-20]*4,[-z for z in r[:4]],[-z for z in r[4:]],[5*(i==j)for j in range(4)],70,1645),scalar)
assert rem(scall([3,0,0,-3],[0]*4,[0,-10,10,0],[4,-4,4,-4]),scalar)
# A2+A3 (zero-indexed) formulation with sum(A) removed
assert rem(scall([-3,-3,3,3],[0]*4,[10,10,-10,-10],[-8,8,0,0]),scalar)
print('PASS: 64 unshifted mixed rows, rank 4; 160 scalar rows, rank 6; four vector identities and every-H parity.')
def comp(n):
 for a in range(n+1):
  for b in range(n-a+1):
   for c in range(n-a-b+1):yield(a,b,c,n-a-b-c)
NS=[i for i,v in Bkeys];VS=[v for i,v in Bkeys];Gram=[[sum(r[i]*r[j]for r in L)for j in range(12)]for i in range(12)]
W=[[max(Gram[i][j]*p for p in range(-28,29) if (p-3*dot(VS[i],VS[j]))%7==0 and min(NS[i]+NS[j]-2*p,NS[i]+NS[j]+2*p)>=18 and NS[i]+NS[j]-2*p!=26 and NS[i]+NS[j]+2*p!=26)for j in range(12)]for i in range(12)]
orth=[1,3,2,0];pairs=[(2,3),(3,1),(0,2),(1,0)]
assert all(dot(K[20][i],K[24][o])%7==0 for i,o in enumerate(orth))
assert all((3*dot(K[18][p],K[18][q]))%7 in (1,6) for p,q in pairs)
for i,(p,q) in enumerate(pairs):
 for t,j in [(20,i),(24,orth[i])]:
  poss=set()
  for e in range(4):
   for d in range(e):
    for u,ss in product((-1,1),repeat=2):
     c=anti(tuple((u*v+ss*w)%7 for v,w in zip(K[18][e],K[18][d])))
     if c==K[t][j]:poss.add(tuple(sorted((d,e))))
  assert poss=={tuple(sorted((p,q)))},(t,j,poss)
a=84;hist=Counter();best={};tot=0
for s in range(5):
 for u in range((28-7*s)//2+1):
  for S,U in product(comp(s),comp(u)):
   L0=[dot(row,(*S,*U))+20*a-1645 for row in Vrows]
   if any(v<0 or v%5 for v in L0):continue
   V=tuple(y//5 for y in L0)
   I,J,K1,L1=U;M,N,P,Q=V
   d=10*(J-K1)-4*(M-N+P-Q);b=5*(I-J+K1-L1)+4*(P-Q);c=-5*(I+J-K1-L1)+4*(M-N)
   if any(v%3 for v in (d,b,c)):continue
   d//=3;b=a//2+b//3;c=a//2+c//3
   if max(0,-d)>min(b,c):continue
   o=dot(S,[V[j]for j in orth]);hist[o]+=1
   n=(*S,*U,*V);up=sum(n[i]*(NS[i]*Gram[i][i]-W[i][i])for i in range(12))+sum(n[i]*n[j]*W[i][j]for i in range(12)for j in range(12))
   for h in range(max(0,-d),min(b,c)+1):
    A=(h+d,b-h,c-h,h);X=A[0]+A[3];Y=a-X
    e6=sum(min(7,A[p],A[q])*V[j]for (p,q),j in zip(pairs,orth))
    low=X*Y-7*e6
    if up<0 or low>0 and up*up<2*(196*low)**2:continue
    tot+=1;best[o]=min(best.get(o,1000),max(X,Y))
assert hist=={0:61,2:8,4:4} and best=={0:42,2:80,4:78} and tot==923,(hist,best,tot)
w=F(182255500,2160231);p0=F(2239139,2160231);p1=F(162274,2160231)
assert w*(3-F(99,70))*72**2/56 > 1075*p0*4
assert w*F(437,396)*36/14>239
print('PASS: 84-line 73 inventory arrays; 923 surviving angle assignments. O=2 / O=4 -> max block >=80 / 78. Actual 84-plane contribution never positive.')

from math import isqrt
from itertools import combinations
from pathlib import Path
import json
KL=[v for z in (18,20,22,24) for v in K[z]]; NN=[18]*4+NS
ij=list(combinations_with_replacement(range(12),2))
Dmap=[[-z for z in r]for r in L]+[[14*(i==j) for j in range(12)]for i in range(12)]
def co(i,j):return [Dmap[i][a]*Dmap[j][b]+(a!=b)*Dmap[i][b]*Dmap[j][a] for a,b in ij]+[0]*12
cs0=[[co(i,j)for j in range(16)]for i in range(16)]
def lin(*terms):return [sum(w*r[i]for w,r in terms)for i in range(90)]
def entries(i,j):
 res=3*dot(KL[i],KL[j])
 return [p for p in range(-28,29)if(p-res)%7==0 and all(v>=18 and v!=26 for v in [NN[i]+NN[j]-2*p,NN[i]+NN[j]+2*p])]
def model(S,U,V,aa):
 n=[*aa,*S,*U,*V];eq=[];ir=[]
 def ins(x,lo,hi):
  if lo==hi:eq.append((x,196*lo))
  else:
   if lo is not None:ir.append(([-v for v in x],-196*lo))
   if hi is not None:ir.append((x,196*hi))
 phi=[[196*(i==78+j)for i in range(90)] for j in range(12)]
 for i,j in combinations_with_replacement(range(16),2):
  vals=entries(i,j);lo=n[i]*(n[j]-(i==j))*min(vals)+(i==j)*n[i]*NN[i];hi=n[i]*(n[j]-(i==j))*max(vals)+(i==j)*n[i]*NN[i]
  ins(cs0[i][j],max(0,lo)if i==j else lo,hi)
 for g,((p,q),vq)in enumerate(zip(pairs,orth)):
  a8,a6,qi=phi[g],phi[4+g],phi[8+g];mh=min(n[p],n[q]);s=S[g];v=V[vq]
  s8=min(mh,14,(1+isqrt(1+8*v))//2);s6=min(mh,7,(1+isqrt(1+8*s))//2)
  ins(a8,0,s8*s);ins(a6,0,s6*v);ins(qi,0,s*v)
  # (smax-1)/2 times a split count is integral-coefficient after 196 scaling.
  ins(lin((1,qi),(-F(max(0,s8-1),2),a8)),None,0);ins(lin((1,qi),(-F(max(0,s6-1),2),a6)),None,0)
  ins(lin((1,a8),(1,a6)),0,n[p]*n[q]);sg=1 if 3*dot(KL[p],KL[q])%7==1 else -1
  ins(lin((sg,cs0[p][q]),(-7,a8),(7,a6)),n[p]*n[q],n[p]*n[q])
  for i in(p,q):
   for x,cost,hit in[(4+g,10,a8),(12+vq,12,a6)]:
    res=3*dot(KL[i],KL[x])%7;sg=1 if res==cost%7 else -1
    assert sg*res%7==cost%7
    vals=[sg*z for z in entries(i,x)if sg*z!=cost];lo,hi=min(vals),max(vals);N=n[i]*n[x]
    ins(lin((sg,cs0[i][x]),(lo-cost,hit)),lo*N,None);ins(lin((sg,cs0[i][x]),(hi-cost,hit)),None,hi*N)
 if globals().get('targetVisible',0):ins(lin(*[(1,phi[8+i])for i in range(4)]),targetVisible,None)
 active=[t for t,(g,h)in enumerate(ij)if n[4+g]and n[4+h]]+list(range(78,90))
 return active,ir+eq+[([-v for v in x],-y)for x,y in eq]
def allA(a,f):
 from collections import defaultdict
 rmax=16*a-1316-56*f
 tabs=[]
 for u in range(rmax//2+1):
  tab=defaultdict(list)
  for U in comp(u):
   i,j,k,l=U;tab[((i+j-6*k-6*l)%5,(-6*i+j-6*k+l)%5)].append(U)
  tabs.append(tab)
 for s in range(rmax//7+1):
  for S in comp(s):
   D=[20*a-1645-70*f+dot(row[:4],S)for row in Vrows]
   if (D[0]+D[1])%5 or(D[2]+D[3])%5:continue
   for u in range((rmax-7*s)//2+1):
    for U in tabs[u][(-D[0]%5,-D[2]%5)]:
     L0=[v+dot(row[4:],U) for v,row in zip(D,Vrows)]
     assert not any(x%5 for x in L0)
     if min(L0)<0:continue
     V=tuple(y//5 for y in L0);I,J,K1,L1=U;M,N,P,Q=V
     d=10*(J-K1)-4*(M-N+P-Q);b=5*(I-J+K1-L1)+4*(P-Q);c=-5*(I+J-K1-L1)+4*(M-N)
     if any(v%3 for v in(d,b,c)):continue
     d//=3;b=a//2+b//3;c=a//2+c//3
     o=dot(S,[V[j]for j in orth])
     if o< (33 if a==86 else 70):continue
     for h in range(max(0,-d),min(b,c)+1):
      A=(h+d,b-h,c-h,h);yield o,S,U,V,A
import base64,zlib
PP=[]
for O0 in O:
 p=[[vs.index(anti(tuple(dot(u,c)%7 for u in O0)))for c in vs]for vs in (K[20],K[22],K[24],K[18])]
 if p not in PP:PP.append(p)
assert len(PP)==8
def canon(*args):return min(tuple(tuple(v[i]for i in q)for v,q in zip(args,p))for p in PP)
for a,targetVisible,limit,expected,key in [(86,0,33,205,'prices-86.b64'),(88,70,70,53,'prices-88.b64')]:
 # F>=1 at 86 or 88 forces s*v <= 36**2/28 <70 at 88; s=0 at 86.
 assert 36**2<28*70
 group=set();cnt=0
 for o,S,U,V,A in allA(a,0):
  if o<limit:continue
  u=0
  for i,(p,q) in enumerate(pairs):
   v=V[orth[i]];n8=min(A[p],A[q],14,(1+isqrt(1+8*v))//2);n6=min(A[p],A[q],7,(1+isqrt(1+8*S[i]))//2)
   u+=min(S[i]*n8*(n8-1)//2,v*n6*(n6-1)//2)
  if targetVisible and u<targetVisible:continue
  cnt+=1;group.add(canon(S,U,V,A))
 assert len(group)==expected
 cert=json.loads(zlib.decompress(base64.b64decode(Path(__file__).with_name(key).read_text())))
 assert len(cert)==len(group)
 for r,(S,U,V,A)in zip(cert,sorted(group)):
  active,rows=model(S,U,V,A)
  assert len({i for i,w in r})==len(r)and all(0<=i<len(rows)and type(w)is int and w>0 for i,w in r)
  assert all(sum(w*rows[i][0][j]for i,w in r)==0 for j in active)
  assert sum(w*rows[i][1]for i,w in r)<0
 print('PASS:',a,'lines;',cnt,'raw charts;',len(group),'strict integer certificates.')

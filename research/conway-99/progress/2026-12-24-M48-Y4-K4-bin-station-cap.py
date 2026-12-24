from itertools import product,combinations,combinations_with_replacement
from collections import Counter,defaultdict
from functools import cache
pairs=list(combinations(range(4),2))
def occ(b,k):return b>>k&1
def info(z):
 h,L,p,S,Q,X,Z,O=z;i=sum(S)+p;l=4-L.bit_count();return h,l,i,p,54-7*(2*l+i+p),Q.bit_count()
@cache
def named():
 Z=[]
 for h,L,p in product((0,2),range(16),range(2)):
  l=4-L.bit_count()
  for S in product(range(4),repeat=4):
   i=sum(S)+p;sc=54-7*(2*l+i+p)
   if sc not in (-2,5,12,19) or sc==19 and h!=0 or sc==-2 and (h,l)!=(0,4):continue
   o=i+(4 if h==0 else -3)
   if not 0<=o<=22-i:continue
   for Q in range(64):
    if any(occ(L,k)*occ(L,j)and not 3<=i-S[k]-S[j]+occ(Q,ki)<=4 for ki,(k,j)in enumerate(pairs)):continue
    X=tuple((8 if occ(L,k)else 1)-i+S[k]-sum(occ(Q,t)for t,jk in enumerate(pairs)if k in jk)for k in range(4))
    if min(X)<0 or max(X)>9:continue
    z=22-i-o-Q.bit_count()-sum(X)
    if 0<=z<=20 and (not p or z<=12):Z.append((h,L,p,S,Q,X,z,o))
 return Z

from fractions import Fraction as F
from math import lcm
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(A,x):return [dot(r,x)for r in A]
def inv(M):
 n=len(M);A=[[F(t)for t in r]+[F(i==j)for j in range(n)]for i,r in enumerate(M)]
 for i in range(n):
  d=A[i][i];assert d>0;A[i]=[v/d for v in A[i]]
  for j in range(n):
   if j!=i and A[j][i]:
    t=A[j][i];A[j]=[q-t*v for q,v in zip(A[j],A[i])]
 return [z[n:]for z in A]
def gram(e):
 T=[set(range(4))]+[set(range(4))-{j}for j in range(4)for t in range(3)]+[set(x)for x in pairs]
 A=[[0]*25 for i in range(25)]
 def put(i,j,x):A[i][j]=A[j][i]=x
 for j,h in enumerate([-9,1,2,2,2,2]+[1]*19):put(0,j,-11*h)
 put(1,1,37)
 for j in range(4):
  put(1,2+j,-10)
  for k in range(j,4):put(2+j,2+k,22 if j==k else 8)
 for i,t in enumerate(T):
  put(1,6+i,9 if i<13 else 2)
  for j in range(4):put(2+j,6+i,4-7*(j in t))
  for j in range(i,len(T)):
   if i==j:v=23
   elif t&T[j]:v=2
   else:
    U=t if 0 in t else T[j];v=2-7*occ(e,next(x for x in U if x)-1)
   put(i+6,j+6,v)
 return A
def vector(z):
 h,L,p,S,Q,X,Z,O=z
 return [-22,4 if not h else -3,*[8 if occ(L,j)else 1 for j in range(4)],4-7*p,*[4-F(7*k,3)for k in S for _ in range(3)],*[4-7*occ(Q,j)for j in range(6)]]
def combined(e):
 # 25 disjoint indicator cells, then the 19 actual (3I-A) station vectors
 sz=[1]*19+[9]*4+[20,24]
 W=[r[6:] for r in gram(e)[6:]]
 K=[[0]*25 for k in range(19)]
 for k in range(19):K[k][k]=3
 K[0][23:]=[-8,-6]
 for j in range(4):
  for t in range(3):
   k=1+3*j+t;K[k][19+j]=-4;K[k][23:]=[-4,-6]
 for k,ab0 in enumerate(pairs):
  ab=set(ab0);cd=set(range(4))-ab;q=ab if 0 in ab else cd
  ebit=occ(e,next(i for i in q if i)-1);row=K[13+k]
  row[13+pairs.index(tuple(sorted(cd)))]=-ebit
  for j in cd:row[19+j]=-(4-ebit)
  row[23:]=[-4-ebit,-2]
 assert all(sum(row)==-11 for row in K)
 H=[[int(i==j)*sz[i]for j in range(25)]+[K[k][i]for k in range(19)]for i in range(25)]+[K[k]+W[k]for k in range(19)]
 return inv(H)
def vals(z,chosen=None):
 h,L,p,S,Q,X,E,O=z
 if chosen is None:chosen=[[F(s,3)]*3 for s in S]
 b=[p,*[k for row in chosen for k in row],*[occ(Q,t)for t in range(6)]]
 return [-k for k in b]+[-k for k in (*X,E,O)]+[4-7*k for k in b]
def matrix(Q,T):
 V=[vals(z)for z in T];U=[mv(Q,v)for v in V]
 return [[dot(v,u)for v in V]for u in U]
def cost(G,T,ix):
 S=[sum(T[k][3][j]for k in ix)for j in range(4)]
 return sum(G[i][j]for i in ix for j in ix)+F(14,9)*sum(s%3!=0 for s in S)
def run():
 T=sorted(z for z in named()if z[1]==1);B=sorted(z for z in named()if z[1]==3)
 assert len(T)==21 and len(B)==1
 # Every pair within a fixed label pair (respectively sole large label) has product 8.
 for group in (T,B):
  for z,w in combinations_with_replacement(group,2):
   base=(z[4]&w[4]).bit_count()+sum(max(0,v+x-9)for v,x in zip(z[5],w[5]))
   assert base>=2
 for e in range(8):
  Q=combined(e);G=matrix(Q,T);nc=0;mx=None
  for ix in combinations_with_replacement(range(21),3):
   v=114-cost(G,T,ix);assert v<0
   mx=v if mx is None or mx<v else mx;nc+=1
  assert nc==1771
  J=matrix(Q,B);r4=184-cost(J,B,(0,)*4);r5=270-cost(J,B,(0,)*5)
  assert r5<0 and (r4>=0)==(e in(0,1))
  if e==0:
   assert r4==0
   # Four copies of the one averaged signature with integral balanced S loads.
   z=B[0];D=[(4*s//3,4*s%3)for s in z[3]]
   vv=[4*t for t in vals(z)]
   for j,(a,r)in enumerate(D):
    for k in range(3):
     u=a+int(k<r)-F(4*z[3][j],3)
     w=1+3*j+k;vv[w]-=u;vv[25+w]-=7*u
   coeff=mv(Q,vv);assert dot(coeff,vv)==184
   j=0;ds=[k for k,pair in enumerate(pairs)if j not in pair]
   Y=[coeff[25+1+3*j+k]for k in range(3)]+[coeff[25+13+k]for k in ds];ok=set()
   for bits in product(range(2),repeat=6):
    if sum(bits[:3])>2:continue
    proj=coeff[19+j]-dot(bits,Y)
    for m in range(5):
     if proj==-m:ok.add(m)
   assert ok=={3} and 9*3!=4*B[0][5][0]
  print('double mask',e,'max three-l3 residual',mx,'four-l2 residual',r4,'five-l2 residual',r5)
 print('PASS: l3 <= 8; l2 <= 20 (<= 18 unless exactly one complementary edge).')
if __name__=='__main__':run()

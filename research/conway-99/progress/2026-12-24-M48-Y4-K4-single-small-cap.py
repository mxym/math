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
def evaluate(e,ix,T,Y,rem,price):
 # Y is the actual balanced-profile projection in the real 25 axes.
 lo=F(0)
 for j,L in enumerate(price):
  X=sum(T[k][5][j]for k in ix);ds=[k for k,p in enumerate(pairs)if j not in p]
  def opp(p):
   q=p if 0 in p else set(range(4))-set(p)
   return occ(e,next(z for z in q if z)-1)
  total=[9,4,4,4,*[4-opp(pairs[k])for k in ds],X]
  c0=Y[0]-Y[2+j];b=[Y[7+3*j+t]for t in range(3)]+[Y[19+t]for t in ds]
  slack=None
  for mask in product(range(2),repeat=6):
   if sum(mask[:3])>2:continue
   q=c0-dot(b,mask)
   for m in range(5):
    x=[1,*mask,m];gap=(q+m)**2-F(dot(L,x),100000)
    if slack is None or gap<slack:slack=gap
  lo+=F(dot(L,total),100000)+9*min(F(0),slack)
 assert lo>rem,(e,ix,lo,rem)
 return lo
def check():
 prices={(e,tuple(ix)):L for e,ix,L in [[1,[3,3,4,24],[[6858,-4907,-4907,-4907,-792,-2617,-1693,1825],[6858,-4907,-4907,-4907,-792,-2617,-1693,1825],[2158,-690,0,0,-94,-867,-867,-170],[686,-522,-327,-327,-21,0,0,0]]],[2,[3,3,8,24],[[6858,-4907,-4907,-4907,-792,-1693,-2617,1825],[2158,-690,0,0,-94,-867,-867,-170],[6858,-4907,-4907,-4907,-792,-2617,-1693,1825],[686,-522,-327,-327,0,-21,0,0]]],[3,[3,3,4,24],[[778,3889,3889,3889,-2667,1889,222,-2889],[20444,-15111,-15111,-15111,4000,-9778,-8444,4889],[0,506,0,0,66,0,82,16],[309,111,-111,-111,407,-519,519,0]]],[3,[3,3,8,24],[[778,3889,3889,3889,-2667,222,1889,-2889],[0,506,0,0,66,0,82,16],[20444,-15111,-15111,-15111,4000,-9778,-8444,4889],[309,111,-111,-111,-519,407,519,0]]],[4,[3,3,12,24],[[2158,-690,0,0,-94,-867,-867,-170],[6858,-4907,-4907,-4907,-792,-1693,-2617,1825],[6858,-4907,-4907,-4907,-792,-1693,-2617,1825],[686,-522,-327,-327,0,0,-21,0]]],[5,[3,3,4,24],[[20444,-15111,-15111,-15111,4000,-9778,-8444,4889],[778,3889,3889,3889,-2667,1889,222,-2889],[0,506,0,0,66,82,0,16],[309,111,-111,-111,407,519,-519,0]]],[5,[3,3,12,24],[[0,506,0,0,66,0,82,16],[778,3889,3889,3889,-2667,222,1889,-2889],[20444,-15111,-15111,-15111,4000,-8444,-9778,4889],[309,111,-111,-111,-519,519,407,0]]],[6,[3,3,8,24],[[20444,-15111,-15111,-15111,4000,-8444,-9778,4889],[0,506,0,0,66,82,0,16],[778,3889,3889,3889,-2667,1889,222,-2889],[309,111,-111,-111,519,407,-519,0]]],[6,[3,3,12,24],[[0,506,0,0,66,82,0,16],[20444,-15111,-15111,-15111,4000,-8444,-9778,4889],[778,3889,3889,3889,-2667,222,1889,-2889],[309,111,-111,-111,519,-519,407,0]]]]}
 T=sorted(z for z in named()if z[1]==7);assert len(T)==25 and all(z[2]+z[3][3]>=3 for z in T)
 V=[vector(z)for z in T];M=list(combinations_with_replacement(range(25),4))
 M=[ix for ix in M if sum(info(T[k])[4]==19 for k in ix)<=1];assert len(M)==18722
 checked={};occs=[]
 for ix in M:
  S=[sum(T[k][3][j]for k in ix)for j in range(4)];occs.append(S)
 for e in range(8):
  A=gram(e);Q=inv(A);U=[mv(Q,z)for z in V];G=[[dot(v,w)for v in V]for w in U]
  z=lcm(9,*(a.denominator for r in G for a in r))
  B=[[int(k*z)for k in r]for r in G];aa=[]
  for ix,S in zip(M,occs):
   u=sum(B[k][k]for k in ix)+2*sum(B[k][j]for k,j in combinations(ix,2))+14*(z//9)*sum(v%3!=0 for v in S)
   if u>184*z:continue
   rem=184-F(u,z);assert rem<F(14,3)
   coeff=[sum(U[k][j]for k in ix)for j in range(25)]
   for j,n in enumerate(S):
    d,h=divmod(n,3)
    for k in range(3):coeff[7+3*j+k]-=F(d+int(k<h),3)-F(n,9)
   lb=evaluate(e,ix,T,coeff,rem,prices[e,ix]);checked[e,ix]=(lb,rem);aa.append((str(lb),str(rem)))
  print('mask',e,'survivors before 36 real coordinates',len(aa),aa)
 assert set(checked)==set(prices)and len(checked)==9
 print('PASS: no four hosts share a small old label; total l=1 is at most twelve.')
if __name__=='__main__':check()

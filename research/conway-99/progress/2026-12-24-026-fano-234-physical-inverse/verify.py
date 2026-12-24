from itertools import product,combinations
from fractions import Fraction as Q
from collections import Counter
def cb(a):return a*(a-1)//2
def panel():
 m=10;rs=(6,12,10);L=(-32,-55,10,19,1,4,2,-3,2,3,1,3,2)
 rhs=(cb(m),28,6*m,12*m,0,0,0,65,8*m,3*m,0,0,0)
 assert sum(a*b for a,b in zip(L,rhs))==-45
 counts=[]
 for (t,u,z),w in zip(((1,3,3),(2,2,2),(4,0,0),(4,2,5)),(1,2,0,0)):
  T=((t,u,14-t-u),(u,z,15-u-z),(14-t-u,15-u-z,35+t+2*u+z))
  n=0
  for a,b,c,d in product(range(t+1),range(u+1),range(u+1),range(z+1)):
   P=((a,b,6-a-b),(c,d,12-c-d),(6-a-c,12-b-d,-8+a+b+c+d))
   Z=[[x-y for x,y in zip(i,j)] for i,j in zip(T,P)]
   if min(min(r) for mat in (P,Z) for r in mat)<0:continue
   q=L[0]+sum(L[st]*mat[0][0]+L[st+1]*mat[1][1]+L[st+2]*(mat[0][1]+mat[1][0]) for st,mat in ((4,P),(10,Z)))
   assert q<=-7*w;n+=1
  counts.append(n)
 for st in (1,7):
  for s in range(m+1):
   for z in range(m+1-s):
    assert sum(a*b for a,b in zip(L[st:st+6],(1,s,z,-cb(s),-cb(z),-s*z)))<=0
 assert sum(counts)==92 and counts[2]==0
 print('panel counts',counts,'m=10 weighted bad upper 45/7')
def mother():
 N=[[((i&j).bit_count()&1) for j in range(1,8)] for i in range(1,8)]
 out=Counter()
 for P in combinations(range(7),3):
  for T in combinations(range(7),4):
   e=sum(N[i][j] for i in P for j in T);out[e]+=1
 assert out=={5:84,6:420,7:336,8:357,9:28}
 # Projection: for S 14 support, v=(1_P,-1_T). K=3I-A+J/9;
 # K*S-coeff=v. a_p=(3v_p+sum_N v)/7+c and a_n=(3v_n+sum_P v)/7+d;
 # c,d follow below directly from K constraints. For exact proof use Fraction elimination.
 def solve(A):
  M=[list(map(Q,r)) for r in A];n=len(M)
  for j in range(n):
   i=next(i for i in range(j,n) if M[i][j]!=0);M[i],M[j]=M[j],M[i]
   z=M[j][j];M[j]=[q/z for q in M[j]]
   for i in range(n):
    if i!=j:
     z=M[i][j];M[i]=[x-z*y for x,y in zip(M[i],M[j])]
  return [r[n:] for r in M]
 K=[[Q(3*(i==j)-(N[i][j-7] if i<7<=j else N[j][i-7] if j<7<=i else 0))+Q(1,9) for j in range(14)] for i in range(14)]
 I=solve([r+[int(j==i) for j in range(14)] for i,r in enumerate(K)])
 # P_E=K/7, Z mean comes from As=2s-2z+2*1, and traceless blind norm adds 7/3*(occ−3/5).
 for P in combinations(range(7),3):
  for T in combinations(range(7),4):
   ss=P+tuple(7+i for i in T);vs=(1,1,1,-1,-1,-1,-1);e=sum(N[i][j] for i in P for j in T)
   c=7*sum(k*l*I[i][j] for i,k in zip(ss,vs) for j,l in zip(ss,vs));assert c==Q(142,5)-2*e
   assert 26-c-Q(7,3)*(3-Q(3,5))==2*e-8
 print('S patterns',sorted(out.items()))
F=[v for v in product(range(7),repeat=5) if sum(k*x*x for k,x in zip((1,1,1,1,3),v))%7==0 and v<tuple((-x)%7 for x in v)]
assert len(F)==1200
def dot(x,y):return (x[0]*y[0]+x[1]*y[1]+x[2]*y[2]+x[3]*y[3]+3*x[4]*y[4])%7
D=[bytes(dot(x,y) for y in F) for x in F]
wc=(99,1,2,0,0,2,1)
W=[bytes(wc[i] for i in row) for row in D]
def root(C,B,k,statistics):
 statistics[k]+=1
 if k==0:return True
 if len(C)<k:return False
 vals=sorted(v for _,v in C)
 if sum(vals[:k])>B:return False
 cheap=[(a,c) for a,c in C if c*k<=B]
 blocked=set()
 for i,v in cheap:
  blocked.add(i)
  b=B-v;w=W[i]
  C1=[(t,c+w[t]) for t,c in C if t not in blocked and c+w[t]<=b]
  if root(C1,b,k-1,statistics):return True
 return False
i=0;j=next(j for j,w in enumerate(W[i]) if w==0)
def anchored(n,cap,ksize):
 for sign in (1,6):
  t=next(t for t,q in enumerate(W[i]) if q==W[j][t]==0 and D[i][j]*D[i][t]*D[j][t]%7==sign)
  ks=[(i,j,t)]
  while len(ks[0])<ksize:
   ks=[k+(q,) for k in ks for q in range(len(F)) if (len(k)==3 or q>k[-1]) and all(W[a][q]==0 for a in k)]
  assert len(ks)==({1:96,6:128}[sign])
  cnt=Counter();n0=0
  for k in ks:
   C=[(b,sum(W[a][b] for a in k)) for b in range(len(F))]
   if root([(a,c) for a,c in C if c<=cap],cap,n-ksize,cnt):
    print('POSSIBLE',n,sign,k,flush=True);return True
   n0+=1
  print('closed',n,sign,n0,sorted(cnt.items()),flush=True)
 return False

if __name__=='__main__':
 panel();mother();assert not anchored(10,6,5);print('PASS all ten-invoice configurations excluded')

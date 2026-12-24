import itertools,math
from fractions import Fraction as Q
from functools import lru_cache

V=99;degree=14
def parts(n):
 p=[()]
 for v in range(n):p=[k+(j,)for k in p for j in range(max(k,default=-1)+2)]
 return p
def edges(n):return list(itertools.combinations(range(n),2))
@lru_cache(None)
def hom(n,E):
 if n==0:return 1
 dg=[sum(v in e for e in E)for v in range(n)]
 p=min(range(n),key=dg.__getitem__)
 if dg[p]<=1:
  rem=tuple(tuple(i-(i>p) for i in e)for e in E if p not in e)
  return (99 if dg[p]==0 else 14)*hom(n-1,rem)
 if n==3 and len(E)==3:return 99*14
 if n==4:
  if len(E)==4:return 99*(14**2+14+84*4)
  if len(E)==5:return 99*14
  if len(E)==6:return 0
 raise ValueError(n,E)
@lru_cache(None)
def inj(n,E):
 out=0
 for pi in parts(n):
  np=max(pi)+1
  hit=tuple(sorted(set(tuple(sorted((pi[a],pi[b])))for a,b in E)))
  if any(a==b for a,b in hit):continue
  z=math.prod((-1)**(pi.count(a)-1)*math.factorial(pi.count(a)-1)for a in range(np))
  out+=z*hom(np,hit)
 return out
@lru_cache(None)
def ind(n,E):
 no=[e for e in edges(n)if e not in E]
 return sum((-1)**k*inj(n,tuple(sorted((*ss,*E)))) for k in range(len(no)+1)for ss in itertools.combinations(no,k))
# vertex, then ordered edge sum/diff, ordered nonedge sum/diff.
typ=[(-1,[1]),(1,[1,1]),(1,[1,-1]),(0,[1,1]),(0,[1,-1])]
@lru_cache(None)
def inner(i,j):
 ai,wi=typ[i];aj,wj=typ[j]
 ua=len(wi);ub=len(wj);f={}
 for pp in parts(ua+ub):
  p=pp[:ua];q=pp[ua:]
  if len(set(p))!=ua or len(set(q))!=ub:continue
  n=max(pp)+1;ed=edges(n)
  for k in range(1<<len(ed)):
   E=tuple(e for i,e in enumerate(ed)if k>>i&1)
   if ua==2 and (tuple(sorted(p)) in E)!=ai:continue
   if ub==2 and (tuple(sorted(q)) in E)!=aj:continue
   cnt=ind(n,E)
   if not cnt:continue
   z=sum(x*y*(28 if a==b else -8 if tuple(sorted((a,b))) in E else 1)for a,x in zip(p,wi)for b,y in zip(q,wj))
   f[Q(z,63)]=f.get(Q(z,63),0)+cnt
 return f
L=[99,1386,1386,8316,8316]
ab=[Q(4,9),Q(40,63),Q(72,63),Q(58,63),Q(54,63)]
def hh(k,t,A,B):
 a=1;b=t
 for j in range(2,k+1):
  c=Q((j-1)*(44+j-4),(44+2*j-4)*(44+2*j-6))
  a,b=b,t*b-c*A*B*a
 return b if k else a
def yval(k,s,i):
 t=L[i]
 if i==0: m1=s;m2=0
 elif i<3:
  m1=20*s;m2=4*s if i==2 else 0
 else:
  m1=2*s*(99-s)-20*s
  m2=(s*(s-2)//2 if i==3 else s*s//2-4*s)
 return sum(a*hh(k,x,s,ab[i]) for x,a in [(0,t-m1-m2),(1,m1),(2,m2)])
def tricross(k):
 F=Q; norm=F(4,7);g=[F(4,21),F(-2,21),F(1,21)];ns=[3,36,60];M=[[2,12,0],[1,3,10],[0,6,8]]
 out=[231*sum(n*hh(k,zz,norm,ab[0])for n,zz in zip(ns,g))]
 for i in range(1,5):
  edge=(i<3);sign=1 if i in [1,3]else -1
  out.append(231*sum(ns[a]*(M[a][b] if edge else ns[b]-(a==b)-M[a][b])*hh(k,g[a]+sign*g[b],norm,ab[i]) for a in range(3)for b in range(3)))
 def dia(p):return 231*(hh(k,norm,norm,norm)+18*hh(k,0,norm,norm)+sum(n*hh(k,F(1-l,7),norm,norm)for l,n in enumerate([32-p,144+3*p,36-3*p,p])))
 return out,max(dia(0),dia(12))

def gauss(H,y):
 A=[[Q(v)for v in rr]+[Q(b)] for rr,b in zip(H,y)]
 for i in range(len(A)):
  assert A[i][i]>0
  sc=A[i][i];A[i]=[v/sc for v in A[i]]
  for j in range(len(A)):
   if i!=j:
    w=A[j][i];A[j]=[v-w*z for v,z in zip(A[j],A[i])]
 return [r[-1]for r in A]
def matrix(k):
 H=[[sum(n*hh(k,u,ab[i],ab[j])for u,n in inner(i,j).items())for j in range(5)]for i in range(5)]
 assert all(sum(inner(i,j).values())==L[i]*L[j]for i in range(5)for j in range(5))
 z,D=tricross(k)
 H=[[*row,z[i]] for i,row in enumerate(H)]+[[*z,D]]
 def ys(s,i):return yval(k,s,i) if i<5 else 3*s*hh(k,1,s,Q(4,7))+(231-3*s)*hh(k,0,s,Q(4,7))
 J={4:[0,1,5],6:[0,1,2,3,5]}[k]
 G=[[H[i][j]for j in J]for i in J];y=[[ys(s,i)for i in J]for s in [16,18]]
 U=[gauss(G,v) for v in y]
 return [[sum(x*z for x,z in zip(q,w))for w in U]for q in y]
B={k:matrix(k)for k in (4,6)}
assert B[4][0][0]==Q(1295168,32085)
assert B[6][0][0]==Q(423542755071451456,631780263058373)
print('exact residual lower matrices for 016 and 018:',B)
prices=[Q(116864817719748662421,1625810254384923496600),Q(257620551882495021,32516205087698469932),Q(58755564464428689,325162050876984699320)]
ts=(0,1,2,3,4,5,6,8);rr=[];rhs=[]
for k in [2,4,6]:
 c=0 if k==2 else B[k][0][0]
 rr.append([2*(c-hh(k,t,16,16))for t in ts]);rhs.append(hh(k,16,16,16)-c)
coef=[sum(p*aa[t]for aa,p in zip(rr,prices))for t in range(len(ts))]
assert all(u>=1 for u in coef[:6])and all(p>0 for p in prices)
U=1+2*(sum(p*b for p,b in zip(prices,rhs))+14*max(1-coef[6],0)+max(1-coef[7],0))
assert U==Q(45488146719409440022977,8129051271924617483) and 5595<U<5596
print('PASS: rank-free unoriented 016 population <=',int(U),'exact relaxation bound',U)


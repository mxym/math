"""Independent rational certificate, standard library only. Assertions required."""
from fractions import Fraction as Q
from itertools import product
from math import comb,ceil
from functools import lru_cache
assert __debug__
def qm(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def ad(x,y):return x[0]+y[0],x[1]+y[1]
def scale(k,x):return k*x[0],k*x[1]
def v(a=0,b=0):return Q(a),Q(b)
S={'I':[(1,0)]*9,'m3':list(map(v,[1,1,0,Q(1,48),Q(-1,48),0,0,Q(-1,48),Q(1,48)])),
   'B':list(map(v,[1,-1,0,Q(-1,24),Q(1,48),0,0,Q(-1,48),Q(1,24)]))}
for sign in [-1,1]:
 S['m4' if sign==1 else 'm5']=[v(1),v(-1),v(),v(),v(Q(-1,50)),v(0,Q(sign,50)),v(0,Q(-sign,50)),v(Q(1,50)),v()]
def d(x,y):return sum(a*b for a,b in zip(x,y))%7
def rel(x,y):return 0 if x==y else 1 if all((a+b)%7==0 for a,b in zip(x,y)) else 2+d(x,y)
sphere=[x for x in product(range(7),repeat=6)if d(x,x)==5];x=sphere[0]
rx=[rel(x,y)for y in sphere];counts=[rx.count(i)for i in range(9)]
assert counts==[1,1,2450,2352,2400,2450,2450,2400,2352]
P=[]
for k in range(9):
 y=sphere[rx.index(k)];tt=[[0]*9 for _ in range(9)]
 for i,z in zip(rx,sphere):tt[i][rel(y,z)]+=1
 assert list(map(sum,tt))==counts;P.append(tt)
for name,w in S.items():
 sq=[]
 for tt in P:
  val=v()
  for i,j in product(range(9),repeat=2):val=ad(val,scale(tt[i][j],qm(w[i],w[j])))
  sq.append(val)
 assert sq[0][0]>0 and not sq[0][1] and sq==[qm(sq[0],z)for z in w]
 print(name,'all nine relations, square multiplier',sq[0][0])
s2=Q(1414213562373095,10**15);assert 0<s2*s2<2
K={n:[a+s2*b for a,b in row]for n,row in S.items()}
@lru_cache(None)
def H(x,l): # unit harmonics in dimension 44
 h,g=Q(1),x
 if l==0:return h
 for m in range(2,l+1):h,g=g,((2*m+40)*x*g-(m-1)*h)/(m+41)
 return g
@lru_cache(None)
def station(l,a,s):
 w=Q(26);n=99;t2=Q(9,104);T=Q(1);prev=Q(1)
 for m in range(2,l+1):prev,T=T,((2*m+40)*(1 if m%2 else t2)*T-(m-1)*prev)/(m+41)
 x=H(Q(a,26),l);E=H(Q(-2,7),l);N=H(Q(1,28),l);z=H(Q(0),l)
 eig0=1+14*E+84*N;eigp=1+3*E-4*N;eigm=1-4*E+3*N
 assert min(eig0,eigp,eigm)>0
 if l%2:return x-t2*T*T*a/eigm
 g=T-z;mu=g*w/n+z
 return x-n*mu*mu/eig0-g*g*(s-w*w/n)/max(eigp,eigm)
def choose(n,j):return comb(n,j)if n>=j>=0 else 0
@lru_cache(None)
def john(n,k,j,s):
 return sum((-1)**i*comb(j,i)*Q(choose(s,j-i)*choose(k-s,i),comb(k,j-i)*comb(n-k,i))for i in range(j+1))
@lru_cache(None)
def sj(a,s,i,j):
 if s<i:return Q(0)
 e=(s-a)//2;assert s-a==2*e and e>=0
 v=sum((-1)**k*choose(e,k)*choose(s-e,i-k)for k in range(i+1))
 return Q(v,comb(26,i))*john(99-i,26-i,j,s-i)
terms=[
 ('k',0,'I',0,1,'0.00015741691361'),
 ('k',0,'m3',0,0,'0.00074668705952'),
 ('k',0,'m4',1,0,'0.00113813398477'),
 ('k',0,'m5',1,0,'0.02610891391632'),
 ('k',1,'m4',0,1,'0.02281582949278'),
 ('k',1,'m4',2,0,'0.77355038348823'),
 ('k',2,'m3',0,0,'1.35654371538398'),
 ('st',3,'B',0,0,'4.89516655603785'),
 ('st',3,'I',1,0,'0.74112281528126'),
 ('st',4,'I',0,0,'0.57687990090835'),
 ('st',6,'I',0,0,'6.46692395258247')]
def kernel(a,c,s):
 val=Q(0)
 for typ,l,n,i,j,coeff in terms:
  assert K[n][1]==(-1)**(l+i) and Q(coeff)>0
  h=H(Q(a,26),l) if typ=='k' else station(l,a,s)/station(l,26,26)
  val+=Q(coeff)*h*K[n][c]*sj(a,s,i,j)
 return val
def maxopp(r):
 return min(26,2*max(k for k in range(14)if all(2*r>=18*t-2*t*t for t in range(1,k+1))))
tab={}
for a in range(20):
 r=26-a
 for c in [2+a%7]+([0] if a%7==5 and a!=19 else [1]if a%7==2 else []):
  for e in range(maxopp(r)+1):
   s=a+2*e
   if s>26 or a+e>maxopp(52-r):continue
   tab[a,c,s]=int(r<=16)-kernel(a,c,s)
slope=min(tab.values());diag=kernel(26,0,26)
assert diag==sum(Q(x[-1])for x in terms) and len(tab)==176 and slope>0
print('cells',len(tab),'slope',slope,'diagonal',diag)
def lower(m):return ceil((slope*m*(m-1)-diag*m)/2)
print('smallest M forcing an actual pair',int(diag/slope)+2)
for m in (69080,74912,84912,89912,93565,100000):print('M',m,'E[7..16] >=',lower(m))
assert lower(74912)==23924 and lower(84912)==114964
assert ceil(Q(2371974971,19820)-(Q(354889,39640)-2)*5000)==84912
print('PASS')

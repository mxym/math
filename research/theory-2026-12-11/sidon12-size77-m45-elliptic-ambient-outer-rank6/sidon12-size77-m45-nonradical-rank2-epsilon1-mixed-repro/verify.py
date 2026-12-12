from itertools import product
from math import lcm
from fractions import Fraction
import json,sys
N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def model(kind,epsilon,lo=448,hi=576):

 e=3 if kind=='R' else 2;hb=1<<e;S=2*hb;n=N//S
 def qB(x):
  z=x&(hb-1)
  return ((z&1)*((z>>1)&1)) ^ (((z&1)^((z>>1)&1)) if kind=='E' else (z>>2) if kind=='R' else 0)
 def transfer(f,y):return sum(((y&f[1<<j]).bit_count()&1)<<j for j in range(e+1))
 GF=[];GP=[]
 for vec in product(range(1,hb),repeat=e):
  f=[0]*hb
  for x in range(1,hb):
   t=x&-x;f[x]=f[x^t]^vec[t.bit_length()-1]
  if len(set(f))!=hb or any(qB(x)!=qB(f[x]) for x in range(hb)):continue
  L=tuple((x&hb)^f[x&(hb-1)] for x in range(S))
  inv=[0]*S
  for z,y in enumerate(L):inv[y]=z
  GF.append(L);GP.append(tuple(transfer(inv,x) for x in range(S)))
 assert len(GF)=={'H':2,'E':6,'R':6}[kind]
 def parts(H):
  seen=set();p={}
  for j in range(S):
   if j in seen:continue
   x=sorted({g[j] for g in H});assert j in x and not set(x)&seen
   p[j]=x;seen.update(x)
  return p
 O=parts(GF);P=parts(GP);G=list(O);X=list(P);D=len(X)
 FT={k:[sum(sg(k,j) for j in P[l]) for l in X] for k in G}
 XT={k:[sum(sg(k,j) for j in O[l]) for l in G] for k in X}
 V=[]
 for k in G:
  q0=qB(k);h=int(bool(k&hb))
  for b in (([0,8,-8] if not q0 else [4,-4,12,-12]) if not h else ([6,-2,-10] if not q0 else [-6,2,10])):
   for a in range(-11,14,4):
    if abs(a)+abs(b)<=13 :V.append((k,a,b))
 L=len(V);J=L+8*D;zero=[0]*J
 def moment(k,pa,pb,kind):
  return [((XT[k][G.index(z)] if kind=='x' else int(z==k))*a**pa*b**pb) for z,a,b in V]+[0]*(J-L)
 def target(k,t):return L+t*D+X.index(k)
 M=[];rhs=[]
 def ub(a,b):M.append(a);rhs.append(b)
 def eq(a,b):ub(a,b);ub([-x for x in a],-b)
 for k in G:
  x=k;eq(moment(k,0,0,'f'),n-(x==0))
  for e,n0 in ((0,45),(1,32)):
   for power in range(1,5):
    v=moment(k,power if e==0 else 0,power if e==1 else 0,'f')
    for j,b in zip(X,FT[k]):
     if power==1:v[target(j,e)]=-n*b
     if power==2:v[target(j,e+2)]=-2*n*b
     if power==3:v[target(j,e)]=-(3*n0-2)*n*b;v[target(j,e+4)]=-6*n*b
     if power==4:v[target(j,e+2)]=-(12*n0-16)*n*b;v[target(j,e+6)]=-24*n*b
    cons=n0 if power==2 else 3*n0*n0-2*n0 if power==4 else 0
    eq(v,n*cons-(n0**power if x==0 else 0))
 for k in X:
  x=k
  v=moment(k,2,2,'x')
  ub(v,N*1440-45**2*32**2);ub([-a for a in v],45**2*32**2-N*(832 if x else 1440))
  for e,d0 in ((0,32),(1,45)):
   v=moment(k,1 if e==0 else 2,2 if e==0 else 1,'x')
   p0=45*32**2 if not e else 45**2*32
   ub(v,N*d0-p0)
   v=[-a for a in v];v[target(k,e)]=N*d0;ub(v,p0)
   v=v[:];v[target(k,e)]=N*(d0-2);v[target(k,e+4)]=-2*N;ub(v,p0-2*N)
   v=zero[:];v[target(k,e)]=(45 if not e else 32)//3;v[target(k,e+4)]=1;ub(v,(45 if not e else 32)//3)
   v=zero[:];v[target(k,e+2)]=2*((45 if not e else 32)-2);v[target(k,e+6)]=6;ub(v,990 if not e else 496)
  v=zero[:];v[target(k,2)]=v[target(k,3)]=1;ub(v,0 if x==0 else 1)
  if x==0:
   for i in (6,7):
    v=zero[:];v[target(k,i)]=1;ub(v,0)
 for k in X:
  for e in (0,1):
   v=zero[:];v[target(k,e)]=1;ub(v,1)

 p=[len(O[z])*int(((a%8==1)^qB(z)) and not z&hb) for z,a,b in V]+[0]*(J-L)
 ub(p,hi);ub([-v for v in p],-lo)
 assert P[hb]==[hb]
 v=zero[:];v[target(hb,3)]=1;eq(v,epsilon)
 return len(GF),len(G),len(X),M,rhs,[len(O[z]) for z,a,w in V]+[len(P[z]) for _ in range(8) for z in X],V,O,P


CERT={"R":[95970221,[[0,2299389],[3,24613],[4,11512],[6,794],[9,198],[12,47240],[17,794],[18,6898178],[21,73838],[22,34537],[24,2382],[27,595],[30,141721],[35,2382],[36,4194312],[39,73838],[41,3573],[42,2382],[45,595],[48,303687],[53,2382],[54,1398104],[57,24613],[59,1191],[60,794],[63,198],[66,101229],[71,794],[72,481],[73,400351],[74,56371],[76,27391],[79,794],[81,198],[84,88526],[89,794],[90,1544],[91,1201053],[92,169112],[94,82174],[97,2382],[99,595],[102,265577],[107,2382],[108,1544],[109,1201053],[110,169112],[112,82174],[115,2382],[117,595],[120,265577],[125,2382],[126,481],[127,400351],[128,56371],[130,27391],[133,794],[135,198],[138,88526],[143,794],[145,1985],[146,794],[165,2048],[171,267520],[184,19512195],[197,27642276],[200,4764],[203,9756672],[210,69],[223,256],[236,19512195],[249,27642276],[250,32520325],[267,2286585],[269,29268293]]],"E":[99155852,[[0,1255410],[3,3152],[4,6061],[6,242],[9,97],[11,388],[13,3324],[17,2],[18,5441957],[21,52450],[23,50931],[24,1051],[27,291],[31,46567],[35,6],[36,511],[37,24633],[38,13900],[40,9698],[43,323],[45,97],[47,194],[48,469],[53,2],[54,217],[55,73899],[56,41701],[58,29094],[61,970],[63,291],[64,582],[66,1406],[71,6],[73,129],[74,1711],[79,97],[99,35386610],[102,1872],[105,3972304],[120,291],[125,35386610],[135,1256862],[137,26504096]]]}
def verify():
 for k,lo,hi in [('E',448,576),('R',528,576)]:
  nm,nF,nX,M,b,*_=model(k,1,lo,hi)
  gap,rows=CERT[k];sum0=0;x=[0]*len(M[0]);seen=set()
  assert gap>0
  for i,z in rows:
   assert 0<=i<len(b) and i not in seen and z>0
   seen.add(i);sum0+=z*b[i]
   for j,c in enumerate(M[i]):x[j]+=c*z
  assert sum0==-gap and min(x)>=0
  print('M45_ACTUAL_B32_RANK2_EPS1',k,lo,hi,nF,nX,len(M),len(M[0]),len(rows),gap)
if __name__=='__main__':verify()

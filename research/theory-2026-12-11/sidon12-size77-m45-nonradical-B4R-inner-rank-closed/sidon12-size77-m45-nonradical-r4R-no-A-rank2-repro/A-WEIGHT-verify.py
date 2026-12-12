#!/usr/bin/env python3
"""Strict p_A>448 when B has restricted rank-four nonzero radical phase."""
N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def model(ell_B,reqA=None,reqT=None,lo=448,upperA=448):
 e=max(5,ell_B.bit_length());hb=1<<e;S=2*hb;n=N//S
 def qB(x):return qR(x&31)^(((x&ell_B).bit_count()&1) if x&hb else 0)
 def transfer(f,y):
  return sum(((y&f[1<<i]).bit_count()&1)<<i for i in range(e+1))
 GF=[];GP=[]
 for g in grpR():
   L=tuple((x&~31)^g[x&31] for x in range(S))
   if transfer(L,ell_B)!=ell_B:continue
   inv=[0]*S
   for z,y in enumerate(L):inv[y]=z
   D=tuple(transfer(inv,x) for x in range(S))
   assert all(qB(L[x])==qB(x) for x in range(S))
   GF.append(L);GP.append(D)
 assert GF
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
 if reqA is not None:
  eq([len(O[z])*int(a%8==1 and not z&hb) for z,a,b in V]+[0]*(J-L),reqA)
 if reqT is not None:
  eq([len(O[z])*int(((a%8==1)^qB(z)) and not z&hb) for z,a,b in V]+[0]*(J-L),reqT)
 ub([len(O[z])*int(a%8==1 and not z&hb) for z,a,b in V]+[0]*(J-L),upperA)
 ub([-len(O[z])*int(((a%8==1)^qB(z)) and not z&hb) for z,a,b in V]+[0]*(J-L),-lo)
 return len(GF),len(G),len(X),M,rhs


from itertools import product
q=lambda x: ((x&1)*(x>>1&1)+(x>>2&1)*(x>>3&1)+(x>>2&1)+(x>>3&1))&1
def grp():
 GF=[];GP=[]
 for a in product(range(1,16),repeat=4):
  f=[0]*16
  for x in range(1,16):
   b=x&-x;f[x]=f[x^b]^a[b.bit_length()-1]
  if len(set(f))!=16 or any(q(x)!=q(f[x]) for x in range(16)):continue
  g=tuple(next(z for z in range(16) if all(sg(z,a[k])==sg(y,1<<k) for k in range(4))) for y in range(16))
  assert all(sg(f[x],g[y])==sg(x,y) for x in range(16) for y in range(16))
  GF.append(tuple(f));GP.append(g)
 assert len(GF)==120
 return GF,GP
from functools import lru_cache
qH=lambda x: ((x&1)*(x>>1&1)+(x>>2&1)*(x>>3&1))&1
qR=lambda x:qH(x)^int(bool(x&16))
@lru_cache(maxsize=None)
def grpR():
 GF=[]
 for a in product(range(1,16),repeat=4):
  if any(qH(a[i]^a[j])^qH(a[i])^qH(a[j])!=int((i,j) in ((0,1),(2,3))) for i in range(4) for j in range(i+1,4)):continue
  f=[0]*16
  for x in range(1,16):
   b=x&-x;f[x]=f[x^b]^a[b.bit_length()-1]
  assert len(set(f))==16
  g=tuple(f[x&15]^((qH(f[x&15])^qH(x&15)^int(bool(x&16)))<<4) for x in range(32))
  assert len(set(g))==32 and all(qR(g[x])==qR(x) for x in range(32))
  GF.append(g)
 assert len(GF)==720
 return GF


CERT=[2764800,[[0,1173120],[3,65280],[5,1920],[11,88320],[12,520],[17,115],[30,110400],[35,1725],[36,6138000],[38,295200],[41,212400],[48,161700],[53,1725],[54,624240],[56,33120],[59,12240],[64,88320],[66,17620],[71,115],[73,82800],[83,22080],[84,10120],[89,115],[91,1242000],[101,331200],[102,151800],[107,1725],[109,1242000],[118,331200],[120,151800],[125,1725],[127,82800],[136,22080],[138,10120],[143,115],[146,135],[149,561152],[184,33792000],[187,405],[200,135],[236,33792000],[239,405],[258,8417280],[266,339840],[267,339840]]]
if __name__=="__main__":
 _,_,_,M,b=model(0,upperA=448)
 gap,ls=CERT
 res=[0]*len(M[0]);v=0
 for i,co in ls:
  assert type(co)==int and co>0 and 0<=i<len(b)
  v+=co*b[i];res=[x+co*y for x,y in zip(res,M[i])]
 assert v==-gap<0 and min(res)>=0
 print("p_A <=448 gives exact negative RHS",v,"using",len(ls),"rows")

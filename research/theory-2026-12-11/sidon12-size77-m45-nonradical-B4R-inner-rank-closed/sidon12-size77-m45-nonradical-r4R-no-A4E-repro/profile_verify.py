#!/usr/bin/env python3
"""Coarser integer check for two difficult outside-coupling cases."""
N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def profile_model(ell_B,reqA=None,reqT=None,profile=None):
 e=max(5,ell_B.bit_length());hb=1<<e;S=2*hb;n=N//S
 def qB(x):return qR(x&31)^(((x&ell_B).bit_count()&1) if x&hb else 0)
 def transfer(f,y):
  return sum(((y&f[1<<i]).bit_count()&1)<<i for i in range(e+1))
 GF=[];GP=[]
 for g in grpR():
   L=tuple((x&~31)^g[x&31] for x in range(S))
   if transfer(L,ell_B)!=ell_B or (profile is not None and any(profile[x]!=profile[g[x]] for x in range(32))):continue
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
 if profile is not None:
  assert ell_B==0
  for x in G:
   if not x&hb:
    eq([int(x==z and a%8==1) for z,a,b in V]+[0]*(J-L),profile[x])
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


CERT={27:[[8,24,8,24,24,24,24,24,8,24,8,24,24,24,24,24,8,24,8,24,24,24,24,24,8,24,8,24,24,24,24,24],[15955968,[[0,85605],[3,69336],[4,11418],[9,39],[11,7680],[12,10],[17,10],[18,5420844],[21,58032],[22,27144],[24,1872],[27,468],[30,120],[35,120],[37,5265],[39,135432],[40,30222],[45,117],[48,30],[53,30],[54,44460],[57,147888],[58,19080],[60,1872],[63,468],[66,120],[71,120],[72,1068549],[74,79848],[77,43014],[81,39],[82,7680],[85,22514],[89,10],[90,3099087],[92,222264],[95,125010],[99,117],[103,67542],[107,30],[109,19719],[110,8580],[112,4134],[115,156],[117,39],[119,1920],[120,1114],[125,10],[127,236628],[128,102960],[130,49608],[133,1872],[135,468],[137,23040],[138,13368],[143,120],[145,59157],[146,25740],[148,12402],[151,468],[153,117],[155,5760],[156,3342],[161,30],[163,236628],[164,102960],[166,49608],[169,1872],[171,468],[172,23040],[174,13368],[179,120],[181,19719],[182,8580],[184,4134],[187,156],[189,39],[190,1920],[192,1114],[197,10],[199,59157],[200,25740],[202,12402],[205,468],[207,117],[208,5760],[210,3342],[215,30],[217,78],[218,276],[269,53673984],[282,2064384],[298,432],[301,1677312],[347,53673984],[360,2064384],[398,33792],[401,5391360],[402,110592],[404,1465344],[406,2345472],[408,6879744]]]],32:[[8,24,8,24,24,24,24,24,24,24,24,24,8,24,8,24,8,24,8,24,24,24,24,24,24,24,24,24,8,24,8,24],[15955968,[[0,85605],[3,69336],[4,11418],[9,39],[11,7680],[12,10],[17,10],[18,5420844],[21,58032],[22,27144],[24,1872],[27,468],[30,120],[35,120],[37,5265],[39,135432],[40,30222],[45,117],[48,30],[53,30],[54,44460],[57,147888],[58,19080],[60,1872],[63,468],[66,120],[71,120],[72,3099087],[74,222264],[77,125010],[81,117],[85,67542],[89,30],[90,1068549],[92,79848],[95,43014],[99,39],[100,7680],[103,22514],[107,10],[109,19719],[110,8580],[112,4134],[115,156],[117,39],[119,1920],[120,1114],[125,10],[127,236628],[128,102960],[130,49608],[133,1872],[135,468],[137,23040],[138,13368],[143,120],[145,59157],[146,25740],[148,12402],[151,468],[153,117],[155,5760],[156,3342],[161,30],[163,236628],[164,102960],[166,49608],[169,1872],[171,468],[172,23040],[174,13368],[179,120],[181,59157],[182,25740],[184,12402],[187,468],[189,117],[190,5760],[192,3342],[197,30],[199,19719],[200,8580],[202,4134],[205,156],[207,39],[208,1920],[210,1114],[215,10],[217,78],[218,276],[269,2064384],[295,53673984],[298,432],[301,1677312],[347,2064384],[373,53673984],[398,33792],[401,5391360],[402,110592],[404,1465344],[406,6879744],[408,2345472]]]]}
def actual_profile(k):
    tA,tB,LA,LB,cB,out=k
    assert (tA,tB,cB,out)==(1,0,0,1) and len(LA)==len(LB)==2
    def tr(x,F):return tuple((x&l).bit_count()&1 for l in F)
    return [8*sum(q(a) for a in range(16) if tr(a,LA)==tr(b,LB)) for b in range(32)]
def projected_check(j,k):
    p,(gap,ls)=CERT[j]
    assert p==actual_profile(k) and sum(p)==640
    group,nf,nx,rows,rhs=profile_model(0,profile=p)
    assert (group,nf,nx)==(48,12,12)
    assert len({i for i,c in ls})==len(ls) and all(0<=i<len(rows) and type(c)==int and c>0 for i,c in ls)
    rev=[0]*len(rows[0]);v=0
    for i,c in ls:
        v+=c*rhs[i];rev=[a+c*b for a,b in zip(rev,rows[i])]
    assert v==-gap<0 and min(rev)>=0
    return len(rows),len(rev),len(ls),gap
if __name__=="__main__":
    for j,LB in ((27,(1,4)),(32,(1,12))):
        print(j,projected_check(j,(1,0,(3,5),LB,0,1)))

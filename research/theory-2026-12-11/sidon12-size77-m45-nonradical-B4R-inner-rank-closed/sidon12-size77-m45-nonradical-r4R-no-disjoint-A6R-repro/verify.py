from math import lcm
from fractions import Fraction
import json,sys
N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def model(ell_B,reqA=None,reqT=None,profile=None,odd=None,full=False):
 e=max(5,ell_B.bit_length());hb=1<<e;S=2*hb;n=N//S
 def qB(x):return qR(x&31)^(((x&ell_B).bit_count()&1) if x&hb else 0)
 def transfer(f,y):
  return sum(((y&f[1<<i]).bit_count()&1)<<i for i in range(e+1))
 GF=[];GP=[]
 for g in grpR():
   L=tuple((x&~31)^g[x&31] for x in range(S))
   if odd is not None and full and any(odd[x]!=odd[g[x]] for x in range(32)):continue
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
   elif odd is not None:
    eq([len(O[x])*int(x==z and a%8==1) for z,a,b in V]+[0]*(J-L),sum(odd[t&31] for t in O[x]))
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
def unused_grpR0():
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


@lru_cache(maxsize=None)
def grpH(which):
 fQ=q if which==2 else qH
 G=[]
 for a in product(range(1,16),repeat=4):
  f=[0]*16
  for x in range(1,16):
   b=x&-x;f[x]=f[x^b]^a[b.bit_length()-1]
  if len(set(f))==16 and all(fQ(x)==fQ(f[x]) for x in range(16)):G.append(tuple(f))
 return G



def lt(g,v):
 return sum(((v&g[1<<i]).bit_count()&1)<<i for i in range(4))
def subrep(t,i):
 seen=set()
 A=grpH(2 if t else 0)
 for v in product(range(1,16),repeat=i):
  if len(set(v))!=i:continue
  if v in seen:continue
  seen.update(tuple(lt(g,x) for x in v) for g in A)
  yield v
def make_cases(tA,i):
 for LA in subrep(tA,i):
  S={0}
  for a in LA:S|={x^a for x in list(S)}
  P=[g for g in grpH(2 if tA else 0) if tuple(lt(g,x) for x in LA)==LA]
  seen=set(S);C=[]
  for l in range(1,16):
   if l in seen:continue
   seen.update(lt(g,l) for g in P)
   C.append(l)
  for LB in subrep(0,i):yield tA,0,LA,LB,0,1
  for tB in (0,1):
   for LB in subrep(tB,i):
    for cB in C:yield tA,tB,LA,LB,cB,0

from itertools import permutations
def symp(a,b):
 x=((a&5)<<1)|((a&10)>>1)
 return (x&b).bit_count()&1
@lru_cache(maxsize=None)
def canon_bank(t,LL,cc):
 return min((tuple(lt(g,z) for z in LL),lt(g,cc)) for g in grpH(2 if t else 0))
def rebuild(LL,a,b):
 v=LL+(LL[0]^LL[1],)
 return v[a],v[b]
def canonical(k):
 ta,tb,LA,LB,cB,out=k
 if len(LA)==1:return k
 out0=[]
 for m,n in permutations(range(3),2):
  la,cc=canon_bank(ta,rebuild(LA,m,n),cB)
  lb,_=canon_bank(tb,rebuild(LB,m,n),0)
  out0.append((ta,tb,la,lb,cc,out))
 return min(out0)
def canon_cases(t,i):
 raw=set(make_cases(t,i))
 ans=sorted({canonical(k) for k in raw if i!=2 or symp(*k[2])!=symp(*k[3])})
 assert set(ans)<=raw
 return ans

def reps_inside(t,LL):
 S={0}
 for l in LL:S|={x^l for x in list(S)}
 seen=set(S);ans=[]
 O=[g for g in grpH(2 if t else 0) if tuple(lt(g,x) for x in LL)==LL]
 for l in range(1,16):
  if l not in seen:
   seen.update(lt(g,l) for g in O);ans.append(l)
 return ans
def rawR(i):
 S=[list(subrep(t,i)) for t in (0,1)]
 for a,b in product(range(2),repeat=2):
  for LA,LB in product(S[a],S[b]):
   if i==2 and symp(*LA)==symp(*LB):continue
   AA=reps_inside(a,LA);BB=reps_inside(b,LB)
   if not a and not b:yield a,b,LA,LB,0,0,1,2
   if not a:
    for c in AA:yield a,b,LA,LB,0,c,1,0
   if not b:
    for c in BB:yield a,b,LA,LB,c,0,0,1
    for c in [0,*BB]:yield a,b,LA,LB,c,0,1,1
   for x,y in product(BB,AA):yield a,b,LA,LB,x,y,0,0
def minR(k):
 a,b,LA,LB,ca,cb,xa,xb=k
 if len(LA)!=2:return k
 out=[]
 for m,n in permutations(range(3),2):
  LA0,cb0=canon_bank(a,rebuild(LA,m,n),cb)
  LB0,ca0=canon_bank(b,rebuild(LB,m,n),ca)
  out.append((a,b,LA0,LB0,ca0,cb0,xa,xb))
 return min(out)
def allR(i):
 raw=set(rawR(i));out=sorted({minR(k) for k in raw});assert set(out)<=raw;return out

def make_profile(k):
 ta,tb,LA,LB,ca,cb,xa,xb=k
 i=len(LA);base=8-i;e=base+max(xa.bit_length(),xb.bit_length())
 def rank_ind(L):
  v={0}
  for x in L:
   if x in v:return False
   v|={y^x for y in list(v)}
  return True
 C=list(LA)
 for x in (1,2,4,8):
  if rank_ind(C+[x]):C.append(x)
 def ev(x,L):return sum(((x&z).bit_count()&1)<<j for j,z in enumerate(L))
 IA={ev(x,C):x for x in range(16)}
 P=[0]*32;W=[0]*32
 for x in range(1<<e):
  b=x&15;a=IA[ev(b,LB)^(((x>>4)&((1<<(4-i))-1))<<i)];aux=x>>base
  bit=((a&cb).bit_count()^(aux&xb).bit_count())&1
  if tb:bit^=((b>>2)^(b>>3))&1
  v=b+(bit<<4);W[v]+=1
  ax=(q(a) if ta else qH(a))^(((b&ca).bit_count()^(aux&xa).bit_count())&1)
  P[v]+=ax<<(10-e)
 assert sum(P)==512 and all(w==1<<(e-5) for w in W)
 return tuple(P)
def profile_family(i):
 R=allR(i);GRP=grpR();ka={}
 for j,k in enumerate(R):
  p=make_profile(k)
  p0=ka.get(p)
  if p0 is None:
   s={tuple(p[g[x]] for x in range(32)) for g in GRP};p0=min(s)
   ka.update((v,p0) for v in s)
  yield j,k,p0




from collections import defaultdict
def qgen(z,r,t):
 return (sum(((z>>i)&1)*((z>>(i+1))&1) for i in range(0,r,2))+t*(((z>>(r-2))&1)+((z>>(r-1))&1)))&1
rpA=lambda t:[1,3] if not t else [1,16]
rpB=lambda t:[1,3] if not t else [1,4]
def prof(a,b,c,d):
 v=[0]*32
 for x,y in product(range(64),range(16)):
  u=qgen(x,6,a)^((y&c).bit_count()&1)
  z=y+16*(qgen(y,4,b)^qH(y)^((x&d).bit_count()&1))
  v[z]+=u
 return v
def family():
 G=grpR();P=defaultdict(set)
 for a,b in product((0,1),repeat=2):
  for c,d in product(rpB(b),rpA(a)):
   p=prof(a,b,c,d)
   p0=min(tuple(p[g[x]] for x in range(32)) for g in G)
   GS=[g for g in G if tuple(p[g[x]] for x in range(32))==p0]
   Qs=set()
   for ell,e in product(range(16),range(2)):
    oo=tuple(32-p[x] if ((ell&x&15).bit_count()&1)^e else p[x] for x in range(32))
    Qs.add(min(tuple(oo[g[x]] for x in range(32)) for g in GS))
   P[p0]|=Qs
 assert len(P)==16 and sum(len(T) for T in P.values())==184
 return [(p,sorted(P[p])) for p in sorted(P)]

from gzip import decompress
from base64 import b64decode
def run(get):
 P=family()
 C={};D={};count=0;mini=None
 for i,f in enumerate(('even','7','8','13')):
  for tm in get(i).splitlines():
   if not tm:continue
   u=tm.split();z=json.loads(decompress(b64decode(u[-1])).decode())
   if f=='even':
    assert u[0]=='EVEN_CERT';j,d=int(u[1]),int(u[2]);assert j not in C
    C[j]=(d,z)
   else:
    assert u[0]=='ODD_CERT';p,j,d=map(int,u[1:4]);assert p==int(f) and (p,j) not in D
    D[p,j]=(d,z)
 opens={7,8,13}
 assert set(C)==set(range(16))-opens
 assert set(D)=={(i,j) for i in opens for j in range(len(P[i][1]))}
 assert len(C)==13 and len(D)==34
 def chk(M,b,certificate):
  nonlocal count,mini
  d,z=certificate;gap,ls=z
  assert gap==d and gap>0
  r0=0;V=[0]*len(M[0]);seen=set()
  for j,v in ls:
   assert 0<=j<len(b) and j not in seen and v>0
   seen.add(j);r0+=v*b[j]
   for x,a in enumerate(M[j]):V[x]+=v*a
  assert min(V)>=0 and r0==-d
  count+=1;mini=d if mini is None else min(mini,d)
 for i,(p,Q) in enumerate(P):
  if i in C:
   _,a,b,M,rhs=model(0,profile=p);chk(M,rhs,C[i]);print('EVEN_EXACT',i,a,b,C[i][0],flush=True)
  else:
   for j,o in enumerate(Q):
    _,a,b,M,rhs=model(0,profile=p,odd=o,full=True);chk(M,rhs,D[i,j]);print('ODD_EXACT',i,j,a,b,D[i,j][0],flush=True)
 assert count==47
 print('M45_A6R_B4R_DISJOINT_EXACT',count,mini)

if __name__=='__main__':
 from pathlib import Path
 p=Path(__file__).resolve().parent
 run(lambda j:(p/f'certificates-{j}.txt').read_text())

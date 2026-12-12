from math import lcm
from fractions import Fraction
import json,sys
N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def model(tA,tB,LA,LB,cA,cB,xA,xB):
 i=len(LA);base=8-i;e=base+max(xA.bit_length(),xB.bit_length());hb=1<<e;S=2*hb;n=N//S;low=(1<<base)-1
 def independent(L):
  v={0}
  for a in L:
   if a in v:return False
   v|={x^a for x in list(v)}
  return True
 C=list(LA)
 for x in (1,2,4,8):
  if independent(C+[x]):C.append(x)
 assert len(C)==4
 def take(v,L):return sum(((v&l).bit_count()&1)<<j for j,l in enumerate(L))
 invA=[0]*16
 for x in range(16):invA[take(x,C)]=x
 def atag(x):return invA[take(x&15,LB)^(((x>>4)&((1<<(4-i))-1))<<i)]
 def qa(t):return q(t) if tA else qH(t)
 def qb(t):return q(t) if tB else qH(t)
 def qA(x):return qa(atag(x))^((x&(cA|(xA<<base))).bit_count()&1)
 def qB(x):return qb(x&15)^((atag(x)&cB).bit_count()&1)^((x&(xB<<base)).bit_count()&1)
 def transfer(f,y):
  return sum(((y&f[1<<j]).bit_count()&1)<<j for j in range(e+1))
 aort=[g for g in grpH(2 if tA else 0) if all(take(x,LA+(cB,))==take(g[x],LA+(cB,)) for x in range(16))]
 bort=[g for g in grpH(2 if tB else 0) if all(take(x,LB+(cA,))==take(g[x],LB+(cA,)) for x in range(16))]
 GF=[];GP=[]
 def enroll(L):
  inv=[0]*S
  for z,y in enumerate(L):inv[y]=z
  assert all(qA(L[x])==qA(x) and qB(L[x])==qB(x) for x in range(S))
  GF.append(L);GP.append(tuple(transfer(inv,x) for x in range(S)))
 for g in aort:
  enroll(tuple((x&~low)^(x&15)^((take(g[atag(x)],C)>>i)<<4) for x in range(S)))
 for g in bort:
  enroll(tuple((x&~15)^g[x&15] for x in range(S)))
 def pp(H):
  todo=set(range(S));O={}
  while todo:
   j=min(todo);o={j};Q=[j]
   while Q:
    f=Q.pop()
    for g in H:
     z=g[f]
     if z not in o:o.add(z);Q.append(z)
   assert o<=todo
   todo-=o;O[j]=sorted(o)
  return O
 # The physical q_T polar rank is computed before testing any relaxed model.
 def pol(x,y):return (qA(x)^qB(x))^(qA(y)^qB(y))^(qA(x^y)^qB(x^y))
 piv={}
 for j in range(e):
  z=sum(pol(1<<j,1<<jj)<<jj for jj in range(e))
  while z:
   a=z.bit_length()-1
   if a not in piv:piv[a]=z;break
   z^=piv[a]
 if len(piv)<6:return len(piv),0,0,[],[]
 O=pp(GF);P=pp(GP);G=list(O);X=list(P);D=len(X)
 FT={k:[sum(sg(k,j) for j in P[l]) for l in X] for k in G}
 XT={k:[sum(sg(k,j) for j in O[l]) for l in G] for k in X}
 V=[]
 for k in G:
  q0=qB(k);h=int(bool(k&hb))
  for b in (([0,8,-8] if not q0 else [4,-4,12,-12]) if not h else ([6,-2,-10] if not q0 else [-6,2,10])):
   for a in range(-11,14,4):
    if abs(a)+abs(b)<=13 and (h or (a%8==1)==qA(k)):V.append((k,a,b))

 M=[];rhs=[];ng=len(G)
 nV=len(V);const0=(0,[0]*nV)
 vrep=[G.index(z) for z,a,b in V]
 powers=[((1,a,a*a,a**3,a**4),(1,b,b*b,b**3,b**4)) for z,a,b in V]
 def ed(x,pa,pb):
  return ((45**pa)*(32**pb),[XT[x][j]*p[0][pa]*p[1][pb] for j,p in zip(vrep,powers)])
 def add(x,y,m=1):
  return (x[0]+m*y[0],[a+m*b for a,b in zip(x[1],y[1])])
 def shift(x,m):return (x[0]+m,x[1])
 def scale(x,m):return (m*x[0],[m*a for a in x[1]])
 def ub(x,c=0):M.append(x[1]);rhs.append(c-x[0])
 for x in G:
  v=(0,[int(z==x) for z,a,b in V]);c=n-(x==0)
  ub(v,c);ub(scale(v,-1),-c)

 def expand_basis(bs):
  Q={0}
  for z in bs:Q|={x^z for x in list(Q)}
  return Q
 LA0=[sum(((atag(1<<j)>>k)&1)<<j for j in range(e)) for k in range(4)]
 LB0=[1<<j for j in range(4)]
 AL=cA|(xA<<base)
 BL=sum(((atag(1<<j)&cB).bit_count()&1)<<j for j in range(e))^(xB<<base)
 UA=expand_basis(LA0+[AL,hb]);UB=expand_basis(LB0+[BL,hb])
 assert len(UA)==len(UB)==64
 Q=UA|UB
 for x in X:
  if x not in Q:
   assert not any(y in Q for y in P[x]);continue
  assert all(y in Q for y in P[x])
  eco=[];d=int(x==0)
  for side,n0,mate in ((0,45,32),(1,32,45)):
   def ep(e):
    return ed(x,e,0) if not side else ed(x,0,e)
   f=ep(1);eta=shift(ep(2),-N*n0*d);tau=add(ep(3),f,-(3*n0-2))
   quad=add(scale(shift(ep(4),-(3*n0*n0-2*n0)*N*d),2),eta,-(12*n0-16))
   for w in (f,eta,tau,quad):ub(scale(w,-1))
   ub(f,N)
   if x==0:ub(quad,0)
   ub(add(tau,f,6*(n0//3)),6*(n0//3)*N)
   ub(add(quad,eta,8*(n0-2)),8*N*(n0*(n0-1)//2))
   ii=ed(x,1,2) if not side else ed(x,2,1)
   ub(ii,N*mate);ub(add(scale(f,mate),ii,-1))
   ub(add(add(scale(ii,-3),tau,-1),f,3*(mate-2)),-6*N)
   eco.append(eta)
  ub(add(eco[0],eco[1]),0 if x==0 else 2*N)
  de=ed(x,2,2);ub(de,N*1440);ub(scale(de,-1),-N*(1440 if x==0 else 832))
 return len(piv),len(G),len(X),M,rhs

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
def grpR0():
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



from gzip import decompress
from base64 import b64decode
def run(body):
 R=allR(1);assert len(R)==333
 D={};mini=None
 for t in body.splitlines():
  if not t:continue
  z=t.split();assert z[0]=='DIRECT_CERT'
  i,j,rk,nF,nX,rows,columns,gap=map(int,z[1:9])
  assert i==1 and j not in D
  d,a=json.loads(decompress(b64decode(z[-1])).decode())
  assert d==gap and gap>0
  D[j]=(rk,nF,nX,rows,columns,gap,a)
 assert set(D)=={67,90,103,209,230,242,273}
 for j,v in sorted(D.items()):
  rk,nF,nX,rows,columns,gap,a=v;z0,f,x,M,b=model(*R[j])
  assert (z0,f,x,len(M),len(M[0]))==(rk,nF,nX,rows,columns)
  assert z0==6
  E=[0]*len(M[0]);rhs=0;used=set()
  for k,m in a:
   assert 0<=k<len(b) and k not in used and m>0
   used.add(k);rhs+=m*b[k]
   for p,i in enumerate(M[k]):E[p]+=m*i
  assert min(E)>=0 and rhs==-gap
  mini=gap if mini is None else min(mini,gap)
  print('M45_A4R_B4R_DIRECT_EXACT',j,R[j],rows,columns,len(used),gap,flush=True)
 print('M45_A4R_B4R_DIRECT_ALL',len(D),mini)

if __name__=='__main__':
 from pathlib import Path
 run(Path(__file__).with_name('dual-slice-certificates.txt').read_text())

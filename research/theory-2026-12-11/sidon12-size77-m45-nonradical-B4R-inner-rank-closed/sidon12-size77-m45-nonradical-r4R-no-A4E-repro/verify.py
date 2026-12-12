#!/usr/bin/env python3
"""Standard-library verification for the 100 physical A4E/B4R relative cases."""
import json
from pathlib import Path

N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def model(tA,tB,LA,LB,cB,outside):
 i=len(LA);base=8-i;e=base+outside;hb=1<<e;S=2*hb;n=N//S;low=(1<<base)-1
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
 def qA(x):return qa(atag(x))
 def qB(x):return qb(x&15)^((atag(x)&cB).bit_count()&1)^int(outside and bool(x&(1<<base)))
 def transfer(f,y):
  return sum(((y&f[1<<j]).bit_count()&1)<<j for j in range(e+1))
 aort=[g for g in grpH(2 if tA else 0) if all(take(x,LA+(cB,))==take(g[x],LA+(cB,)) for x in range(16))]
 bort=[g for g in grpH(2 if tB else 0) if all(take(x,LB)==take(g[x],LB) for x in range(16))]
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
 return len(piv),len(G),len(X),M,rhs


from itertools import product
q=lambda x: ((x&1)*(x>>1&1)+(x>>2&1)*(x>>3&1)+(x>>2&1)+(x>>3&1))&1
from functools import lru_cache
qH=lambda x: ((x&1)*(x>>1&1)+(x>>2&1)*(x>>3&1))&1
qR=lambda x:qH(x)^int(bool(x&16))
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

def to_tuple(x):
    return tuple(map(to_tuple,x)) if isinstance(x,list) else x
def model_keys(i):
    if i==0:
        # Matches the fixed order of the independent disjoint product model.
        return [(1,0,(),(),0,1)]+[(1,tB,(),(),c,0) for tB in (0,1) for c in (1,4)]
    return canon_cases(1,i)
shape_sources=[(0,0,5),(1,0,17),(1,17,32),(2,0,22),(2,22,43),(2,43,63)]
def certcheck(root=None,pull=None,projected=None,blocks=None):
    if projected is None:from profile_verify import projected_check as projected
    whole=blocks is None
    if blocks is None:blocks=shape_sources
    if pull is None:
        if root is None:root=Path(__file__).resolve().parent
        pull=lambda i,lo,hi:json.loads((root/f"certs-{i}-{lo}-{hi}.json").read_text())
    sizes=[len(model_keys(i)) for i in range(3)]
    assert sizes==[5,32,63]
    seen=set()
    for i,lo,hi in blocks:
        seq=model_keys(i)
        entries=pull(i,lo,hi)
        assert [x[0] for x in entries]==list(range(lo,hi))
        for j,raw,certificate in entries:
            k=seq[j]
            if i==0:
                ta,tb,cA,cB,eA,eB=raw
                assert cA==eA==0
                assert (ta,tb,(),(),cB,int(bool(eB)))==k
            else:assert to_tuple(raw)==k
            assert (i,j) not in seen
            seen.add((i,j))
            if certificate is None:
                assert (i,j) in ((2,27),(2,32))
                n_rows,n_vars,used,gap=projected(j,k)
                print('i',i,'j',j,'projected','rows',n_rows,'variables',n_vars,'USED',used,'GAP',gap)
                continue
            gap,cert=certificate
            rr,nf,nx,M,rhs=model(*k)
            assert rr==(8 if i==0 else 6)
            assert all(0<=t<len(rhs) and type(c)==int and c>0 for t,c in cert)
            assert len({t for t,c in cert})==len(cert)
            out=[0]*len(M[0]);val=0
            for t,c in cert:
                val+=c*rhs[t]
                out=[x+c*y for x,y in zip(out,M[t])]
            assert min(out)>=0 and val==-gap and gap>0
            print("i",i,"j",j,"rank",rr,"rows",len(M),"variables",len(out),"USED",len(cert),"GAP",gap)
    if whole:
        assert seen=={(i,j) for i,n in enumerate(sizes) for j in range(n)}
        print("All 100 real relative cases verified by strict integer certificates.")
    else:
        assert seen=={(i,j) for i,lo,hi in blocks for j in range(lo,hi)}
        print("Selected shapes verified:",len(seen))
if __name__=="__main__":certcheck()

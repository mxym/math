#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 135
V = list(product(range(3), repeat=5))
S6 = list(product(range(3), repeat=6))
def scale(a, u): return tuple(a*x % 3 for x in u)
def add(u, v, a=1): return tuple((x+a*y) % 3 for x,y in zip(u,v))
def dot(u, v): return sum(x*y for x,y in zip(u,v)) % 3
def norm(u): return scale(next(x for x in u if x), u)
def projective(s): return [a for a in s if any(a) and next(x for x in a if x)==1]
def cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(
        norm(add(a,b,s)) in Z for a,b in combinations(X,2) for s in (1,2))
def affine_cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(scale(2,add(a,b)) in Z for a,b in combinations(X,2))
def rank3(rows):
    A=[list(v) for v in rows]; k=0
    for j in range(len(A[0])):
        r=next((l for l in range(k,len(A)) if A[l][j]),None)
        if r is None: continue
        A[r],A[k]=A[k],A[r]
        A[k]=scale(A[k][j],A[k])
        for l in range(k+1,len(A)):
            if A[l][j]: A[l]=add(A[l],A[k],-A[l][j])
        k+=1
    return k
def quadratic_rows(X):
    return [tuple(a[i]*a[j]%3 for i in range(5) for j in range(i,5)) for a in X]
T=set("123 124 245 345 135 146 156 236 256 346".split())
def supp(a):return ''.join(str(i+1) for i,x in enumerate(a) if x)
P6=projective(S6)
Hill=[a for a in P6 if supp(a) in T or all(a) and a.count(1)%2==0]
assert len(Hill)==56 and cap(Hill) and all(dot(a,a)==0 for a in Hill)


# Normalize a quadric with the literal q restriction; V coordinates omit p's first nonzero index.
def model(p):
 j=next(i for i,a in enumerate(p) if a)
 strip=lambda a:a[:j]+a[j+1:]
 ins=lambda y,t:y[:j]+((t-dot(p[:j]+p[j+1:],y))%3,)+y[j:]
 X=sorted({norm(strip(a)) for a in Hill if not dot(p,a)})
 A=sorted({strip(scale(dot(p,a),a)) for a in Hill if dot(p,a)})
 U=sorted(u for u in V if not dot(ins(u,1),ins(u,1)))
 assert len(X)==20 and len(A)==36 and set(A)<=set(U)
 return X,A,U
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1


from itertools import permutations
import random
import sys
X,A,_=model((0,0,0,0,0,1));IV={a:i for i,a in enumerate(V)}
maps=set()
for p in permutations(range(5)):
 def f(v):return tuple(v[j] for j in p)
 for s in product((1,2),repeat=5):
  q=lambda v:tuple(z*w%3 for z,w in zip(f(v),s))
  if {q(v) for v in A}!=set(A):continue
  if {norm(q(x)) for x in X}!=set(X):continue
  maps.add(tuple(IV[q(v)] for v in V))
print('affine linear maps',len(maps),flush=True)
W=set();orb=[]
for u,v in product(range(243),repeat=2):
 if (u,v) in W:continue
 O={(z[u],z[v]) for z in maps}
 assert (u,v) in O and not W&O
 W|=O;orb.append((u,v,len(O)))
assert len(W)==243**2
print('pair-shift orbits',len(orb),flush=True)
D=[{s:[] for s in product((1,2),repeat=2)} for _ in V]
for i,a in enumerate(A):
 for j,b in enumerate(A):
  for k,c in enumerate(A):
   for u,v in product((1,2),repeat=2):
    z=IV[add(add(a,b,u),c,v)]
    D[z][u,v].append((i,j,k))
r=random.Random(20261211)
g=39
weights={tuple(map(int,e[1:5])):(int(e[5]),e[6]) for e in [["CERT39","0","13","2","1","2812","0017020z040h061r071q081009070a1h0b0e0d030e190f1m0g0z0h1d0i0h0j1d0l0w0m1r0n1o0o100r0z0t1i0u1f0v1q0w1r0x1n0y0z110k1e1h1w1f23012d0r2g1k2n042o0b2p112z033207330a35163e053o0e3u1a420b4b014g0i4u0l4v0b4z095007510d570959095n045o0g5q0b5x0w610162096f0s6j1r6q1a6t0c7j057r0l7s087t0v820885088b0a8c0i8i0e8k108l058p0a8u0t99039c079m099n1i9q0u9r0b9y0aa00ca10iaa0cai01av0qay04b50kbc0rbq1abu0vbz01c301cf07cj03cl0fcm02cn08co1dcx0icy02d205d303d806de05dg0sdk0edq0mds0bdt0ce40pep0aet0hew0iez09f205f31dfm04fr0afs0hfu0hfw15"],["CERT39","0","13","2","2","2817","001r01150205041r060t071r081r090h0a180d0e0e150f1c0g1b0h020i090j0e0k080l150m1r0o1r0p0f0q1a0r0r0s1b0t1r0u1a0v0l0w0u0x100y0n0z161404190h1e1a1q071s081w162d0m2f0k2n0h2o0c2p042z17350f3g073m0r3o0y3x0a3y13450h470m48154t014z085b0x5f0p5l015n0j5o0f5q045s01660b6f026g0j6j156y04720t73047i037p0f7r037s197t017w0r7x0j84058b058c0g8g0g8i0r8k0k8t018u108z0m9q109r0c9y0h9z0oa00aa308ad0ham16at0aav0ab50mbc1abu0hci0ocm0mcn0hco0uct0xcx18dc0gdg0ndk12dp01dt0kdx1de40ler0yet01ey0gf80mfc06fe04fm14fu0j"]]}
assert len(weights)==2
seenW=set();z36="0123456789abcdefghijklmnopqrstuvwxyz"
val=lambda t:int(t,36)

class TooMany(Exception):pass
def cover40(R,best,limit=20000,quota=13):
 P0=[sum(1<<(36*k+l) for k,l in zip(bb,U)) for bb,U in R]
 M=[sum(1<<(36*k+l) for k,l in zip(bb,U)) for bb,U in best]
 Q=[((1<<36)-1)<<(36*k) for k in range(4)]
 N=[(1<<a)|(1<<b) for e in M for a,b in combinations(tuple(bits(e)),2)]
 MO=sum(M)
 FULL=(1<<144)-1
 nodes=0
 def run(T,F,P,N,kQ):
  nonlocal nodes
  nodes+=1
  if nodes>limit:raise TooMany()
  while True:
   st=T,F
   if T&F:return None
   for q,qt in zip(Q,kQ):
    n=(T&q).bit_count()
    if n>qt:return None
    if n==qt:F|=q&~T
   a=b=0
   for W in P:
    if W&T:continue
    U=W&~F
    if not U:return None
    if U.bit_count()==1:T|=U
    elif not a or U.bit_count()<a.bit_count():a=U
   for W in N:
    if W&F:continue
    U=W&~T
    if not U:return None
    if U.bit_count()==1:F|=U
    elif not b or U.bit_count()<b.bit_count():b=U
   if st==(T,F):break
  if not a and not b:
   assert all(W&T for W in P) and not any(W&T==W for W in N)
   assert T.bit_count()==len(best) and all((T&q).bit_count()<=qt for q,qt in zip(Q,kQ))
   return T
  if not b or a and a.bit_count()<=b.bit_count():
   for j in bits(a):
    x=1<<j;r=run(T|x,F,P,N,kQ)
    if r is not None:return r
    F|=x
  else:
   for j in bits(b):
    x=1<<j;r=run(T,F|x,P,N,kQ)
    if r is not None:return r
    T|=x
  return None
 try:
  if len(best)==40:return run(0,FULL^MO,P0,N,[quota]*4),nodes
  assert len(best)==39
  for i in range(144):
   x=1<<i
   P=[W for W in P0 if not W&x]
   NN=N
   if MO&x:
    B=next(y for y in M if y&x)
    P.append(B^x)
    NN=[a for a in N if not a&x]
   kQ=[quota-(x&q!=0) for q in Q]
   r=run(0,(FULL^MO)|x,P,NN,kQ)
   if r is not None:return r|x,nodes
  return None,nodes
 except TooMany:return -1,nodes

lo,hi=map(int,sys.argv[1:]) if len(sys.argv)>1 else (0,len(orb))
M=Counter();bad=[];actual=Counter();nodes=0;worst=40
for t,(i,j,w) in enumerate(orb):
 if not lo<=t<hi:continue
 u,v=V[i],V[j]
 y=IV[scale(2,add(u,v))];z=IV[add(v,u,-1)]
 for sg,tg in product((1,2),repeat=2):
  a=3-sg;b=3-tg
  E=[]
  for bb,data in [((0,1,2),D[i][1,a]),((0,1,3),D[j][2,b]),((0,2,3),D[y][sg,tg]),((1,2,3),D[z][sg,b])]:
   for U in data:
    E.append((sum(1<<(36*k+l) for k,l in zip(bb,U)),bb,U))
  best=[];n=0
  for q in range(900):
   r.shuffle(E);s=0;L=[]
   for e,bb,U in E:
    if s&e:continue
    s|=e;L.append((bb,U))
   if len(L)>len(best):best=L
   if len(best)>=g:break
  if 39<=len(best)<=40:
   alt=random.Random(2398493+16*i+713*j+5679*sg+927395*tg)
   H=list(E)
   for z0 in range(100):
    alt.shuffle(H);S=0;L=[]
    for e,bb,U in H:
     if S&e:continue
     S|=e;L.append((bb,U))
    if len(L)>len(best):best=L
    if len(best)>=41:break
  n=len(best);M[n]+=1;worst=min(worst,n)
  R=[(bb,tuple(U)) for bb,data in [((0,1,2),D[i][1,a]),((0,1,3),D[j][2,b]),((0,2,3),D[y][sg,tg]),((1,2,3),D[z][sg,b])] for U in data]
  if n in (39,40):
   c,k=cover40(R,best);nodes+=k
   actual[str(c is None) if c!=-1 else 'timeout']+=1
   if c is not None:
    print('N124 4H balanced equality candidate',i,j,sg,tg,k,list(bits(c)) if c>=0 else [],flush=True)
    bad.append((i,j,sg,tg,c))
  if n<g:
   q=(i,j,sg,tg);assert q in weights and q not in seenW
   seenW.add(q);want,W=weights[q];assert len(W)%4==0
   cnt=Counter();total=0;vis=set()
   B0=[A,A,[add(u,x,sg) for x in A],[add(v,x,tg) for x in A]]
   # Recreate the same canonical order of all actual edges, before the shuffle.
   R=[(bb,tuple(U)) for bb,data in [((0,1,2),D[i][1,a]),((0,1,3),D[j][2,b]),((0,2,3),D[y][sg,tg]),((1,2,3),D[z][sg,b])] for U in data]
   for h in range(0,len(W),4):
    q0,m=val(W[h:h+2]),val(W[h+2:h+4]);assert q0<len(R) and q0 not in vis and 0<m<=64
    vis.add(q0);bb,U=R[q0]
    a0,a1,a2=[B0[k][l] for k,l in zip(bb,U)]
    assert ({(0,1,2):lambda:add(a0,a1)==a2,(0,1,3):lambda:add(a0,a1,-1)==a2,
             (0,2,3):lambda:add(add(a0,a1),a2)==(0,0,0,0,0),
             (1,2,3):lambda:add(a0,a1)==a2}[bb])()
    for e in zip(bb,U):cnt[e]+=m
    total+=m
   assert max(cnt.values())<=64 and total==want>40*64
  marks=set()
  B=[A,A,[add(u,x,sg) for x in A],[add(v,x,tg) for x in A]]
  for bb,U in best:
   H=list(zip(bb,U));assert len(H)==3 and not (set(H)&marks);marks.update(H)
   a0,a1,a2=[B[k][l] for k,l in H]
   assert ({(0,1,2):lambda:add(a0,a1)==a2,(0,1,3):lambda:add(a0,a1,-1)==a2,
             (0,2,3):lambda:add(add(a0,a1),a2)==(0,0,0,0,0),
             (1,2,3):lambda:add(a0,a1)==a2}[bb])()
 if t%100==99:print('4H progress',t+1,'worst',worst,'bad',len(bad),flush=True)
assert len(orb)==513 and sum(w for _,_,w in orb)==59049 and sum(M.values())==4*(hi-lo)
if lo==0 and hi==len(orb):assert seenW==set(weights)
assert not bad and actual.get("timeout",0)==0 and actual.get("True",0)==M[39]+M[40]
print('N124 4H quota13 balance41 exact',lo,hi,len(orb),M,worst,len(bad),actual,nodes,flush=True)

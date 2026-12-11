#!/usr/bin/env python3
"""Every no9 46/47-cap with a fixed intact Delta20 lies in a normalized Hill bank.
Python 3.10+ stdlib. Use python FILE 46 and python FILE 47. Do not use -O.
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

def solve(ty):
 p=(0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1)
 X,A0,U=model(p)
 K0=X
 Q=projective(V)
 z=next(p for p in Q if sum(dot(p,a)==0 for a in K0)==8)
 j=next(i for i,c in enumerate(z) if c)
 strip=lambda a:a[:j]+a[j+1:]
 J={norm(strip(a)) for a in K0 if not dot(z,a)}
 V4=list(product(range(3),repeat=4));N=len(V4);IX={a:i for i,a in enumerate(V4)}
 ADD=[[IX[add(a,b)] for b in V4] for a in V4]
 NEG=[IX[scale(2,a)] for a in V4]
 SUB=[[ADD[i][NEG[j]] for j in range(N)] for i in range(N)]
 THIRD=[[1<<NEG[ADD[i][j]] for j in range(N)] for i in range(N)]
 FULL=(1<<N)-1
 E=[FULL^((1<<i)|sum(1<<ADD[i][IX[d]]|1<<ADD[i][IX[scale(2,d)]] for d in J)) for i in range(N)]
 A=tuple(sorted(IX[strip(scale(dot(z,a),a))] for a in K0 if dot(z,a)))
 assert len(A)==12 and len(J)==8
 assert max(sum(dot(y,x)==0 for x in K0) for y in Q)==8
 C0={norm(a+(0,)) for a in J}|{norm(V4[a]+(1,)) for a in A}
 assert cap(list(C0)) and len(C0)==20
 p5=projective(list(product(range(3),repeat=5)))
 assert rank3(quadratic_rows(K0))==14
 j0=next(i for i,c in enumerate(p) if c)
 strip0=lambda x:x[:j0]+x[j0+1:]
 inv=lambda x:x[:j0]+((-dot(strip0(p),x))%3,)+x[j0:]
 units=[inv(tuple(int(i==j) for j in range(5))) for i in range(5)]
 assert rank3([[dot(x,y) for y in units] for x in units])==(5 if ty=='D' else 4)
 def color(P):
  ns=[];cs=[];k=0
  while P:
   k+=1;U=P
   while U:
    b=U&-U;j=b.bit_length()-1;P^=b;U&=~(b|E[j]);ns.append(j);cs.append(k)
  return ns,cs
 def affind(P,k,L,emit):
  if k==0:
   emit(L);return
  if P.bit_count()<k:return
  ns,cs=color(P)
  for i,c in zip(reversed(ns),reversed(cs)):
   if c<k:return
   P^=1<<i;bad=0
   for x in L:bad|=THIRD[x][i]
   affind(P&E[i]&~bad,k-1,L+[i],emit)
 def can(B):return min(tuple(sorted(ADD[NEG[x]][y] for y in B)) for x in B)
 B0={k:set() for k in (9,10,11,12)}
 for k in B0:affind(E[0],k-1,[0],lambda L:B0[k].add(can(L)))
 assert [len(B) for B in B0.values()]==[80832,26220,6272,984]
 print(ty,'fixed K20',sorted(C0),'B classes',[len(B) for B in B0.values()],flush=True)

 # Normalize B under the subgroup of the real Hill stabilizer fixing J⊂K.
 from itertools import permutations
 p=(0,0,0,0,0,1) if ty=="D" else (0,0,0,1,1,1)
 X,A0,U=model(p);S0=set(X);k=next(i for i,c in enumerate(p) if c)
 strip0=lambda a:a[:k]+a[k+1:]
 join=lambda y:y[:k]+(((-dot(strip0(p),y))%3),)+y[k:]
 z=next(p for p in projective(V) if sum(dot(p,a)==0 for a in X)==8)
 j=next(i for i,c in enumerate(z) if c)
 join2=lambda y:y[:j]+(((-dot(z[:j]+z[j+1:],y))%3),)+y[j:]
 V4=list(product(range(3),repeat=4))
 J={join(x) for x in X if not dot(z,x)}
 IV4={x:i for i,x in enumerate(V4)}
 Pvs=[join(join2(x)) for x in V4]
 n=0;M=set()
 for per in permutations(range(6)):
  if tuple(i for i,y in enumerate(per) if p[y])!=tuple(i for i,y in enumerate(p) if y):continue
  def g(a):return tuple(a[i] for i in per)
  if any(supp(g(x)) not in T for x in Hill if not all(x)):continue
  for s in product((1,2),repeat=6):
   if s.count(2)%2 or len(set(s[i] for i,c in enumerate(p) if c))>1:continue
   def f(x):return tuple(a*b%3 for a,b in zip(s,g(x)))
   if {norm(f(x)) for x in J}!=J:continue
   Q=tuple(strip0(f(x)) for x in Pvs)
   assert all(not dot(z,y) for y in Q)
   M.add(tuple(IV4[y[:j]+y[j+1:]] for y in Q));n+=1
 assert len(M)==(32 if ty=='D' else 16)
 selected={}
 for r,Members in B0.items():
  W=[];coverage=set()
  for B in sorted(Members):
   if B in coverage:continue
   W.append(B);O={can(tuple(g[j] for j in B)) for g in M}
   assert O<=Members and not O&coverage
   coverage|=O
  assert coverage==Members;selected[r]=W
 B0=selected
 assert [len(w) for w in B0.values()]==[3228,1213,299,71]
 print('left-translation-plus-stabilizer classes',ty,[len(w) for w in B0.values()],flush=True)
 from collections import Counter
 from itertools import combinations_with_replacement
 V5=[v+(s,) for v in V4 for s in range(3)];I5={v:i for i,v in enumerate(V5)}
 cut=[]
 for y in projective(V5):
  nn=19-sum(dot(y,a)==0 for a in C0)
  if nn>19:continue
  Z=[0,0,0]
  for q,a in enumerate(V5):Z[dot(y,a)]|=1<<q
  cut.extend((v,nn) for v in Z)
 cut=[] # allow arbitrary other 20-hyperplanes
 U5=projective(V5);IX0={a:i for i,a in enumerate(U5)};SS=[]
 for i,a in enumerate(U5):
  for j in range(i+1,len(U5)):
   b=U5[j]
   if j>=min(IX0[norm(add(a,b))],IX0[norm(add(a,b,-1))]):continue
   nn=8-sum(dot(a,v)==0 and dot(b,v)==0 for v in C0)
   H=[0]*9
   for r,y in enumerate(V5):H[3*dot(a,y)+dot(b,y)]|=1<<r
   SS.extend((v,nn) for v in H)
 SS.sort(key=lambda p:p[1])
 assert len(SS)==10890
 print('solid masks',len(SS),flush=True)
 Base=[strip(a)+(dot(z,a),) for a in A0]
 HH=set()
 for s0 in (1,2):
  for x in V5:
   HH.add(sum(1<<I5[add(x,a,s0)] for a in Base))
 HH=sorted(HH);Hcov=[0]*243
 for j,H in enumerate(HH):
  for x in bits(H):Hcov[x]|=1<<j
 print('all possible translated +/- Hill',len(HH),flush=True)
 def cover(W):
  R=(1<<len(HH))-1
  for i in bits(W):
   R&=Hcov[i]
   if not R:return 0
  return R
 F=set();ct=Counter();lit0=0
 for r,W in B0.items():
  for B in sorted(W):
   lit0+=1
   if not lo<=lit0<=hi:continue
   if lit0%2000==0:print(ty,'B progress',lit0,'tail',len(F),'raw',ct['tail exact'],flush=True)
   WB=sum(1<<(3*x) for x in B);HB=cover(WB)
   X0,Y0=FULL,FULL
   for a in A:
    for b in B:
     X0&=~(1<<ADD[a][b]);Y0&=~(1<<SUB[a][b])
   dban=[sum(1<<v for v in {NEG[ADD[a][u]] for a in A}|{ADD[b][u] for b in B}) for u in range(N)]
   for s in range((bsize+1-r)//2,min(r,bsize-r)+1):
    t=bsize-r-s
    if t<0:continue
    def both(P,D,k,C):
     ct['nodes']+=1
     if D.bit_count()<t:return
     if not k:
      ct['near']+=1
      W0=WB|sum(1<<(3*x+1) for x in C)
      HC=HB
      for x in C:
       HC&=Hcov[3*x+1]
       if not HC:break
      AD=sum(1<<(3*NEG[x]+2) for x in bits(D))
      if any((AD&~HH[i])==0 for i in bits(HC)):
       ct['whole D domain inside Hill']+=1
       return
      def found(L):
       ct['tail exact']+=1
       HD=HC;WD=0
       for x in L:
        i=3*NEG[x]+2
        WD|=1<<i;HD&=Hcov[i]
       if HD:return
       W=W0|WD
       if all((W&v).bit_count()<=q for v,q in cut) and all((W&v).bit_count()<=q for v,q in SS):
        F.add(W)
        Y=[norm(a+(0,)) for a in C0]+[norm(V5[i]+(1,)) for i in bits(W)]
        fm=rank3([tuple(a[i]*a[j]%3 for i in range(6) for j in range(i,6)) for a in Y])
        print("N131 actual non-Hill no9 with Delta20",ty,len(F),"quadratic rank",fm,"bank",sorted(bits(W)),flush=True)
        raise AssertionError('unexpected non-Hill cap')
      affind(D,t,[],found)
      return
     if P.bit_count()<k:return
     ns,cs=color(P)
     for i,e in zip(reversed(ns),reversed(cs)):
      if e<k:return
      P^=1<<i;db=D&~dban[i]
      if db.bit_count()<t:continue
      bad=0
      for x in C:bad|=THIRD[i][x]
      both(P&E[i]&~bad,db,k-1,C+[i])
    both(X0,Y0,s,[])
 print(ty,'exact tails for cap size',bsize+20,len(F),ct,flush=True)
 expected={26:(493486,419472,59234,54325),27:(308367,99911,35417,34721)}
 assert tuple(ct[x] for x in ('nodes','tail exact','near','whole D domain inside Hill'))==expected[bsize]

 assert lit0==sum(map(len,B0.values())) and not F
 print('N131 non-Hill exhaustive FINISH',ty,(lo,min(lit0,hi)),len(F),ct,flush=True)
import sys
assert sys.argv[1] in ('46','47')
bsize=int(sys.argv[1])-20
lo,hi=1,4811
solve('D')

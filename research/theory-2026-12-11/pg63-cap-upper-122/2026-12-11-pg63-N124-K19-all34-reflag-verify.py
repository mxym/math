#!/usr/bin/env python3
"""Exact local h46 check for the standalone local h46 structural theorem, N129 continuation. Python 3.10+ and GNU C++17.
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
V4=list(product(range(3),repeat=4));N=81;P=projective(V4);IO={x:i for i,x in enumerate(V4)}
ADD=[[IO[add(a,b)] for b in V4] for a in V4];NEG=[IO[scale(2,a)] for a in V4]
THIRD=[[1<<NEG[ADD[i][j]] for j in range(N)] for i in range(N)]
FULL=(1<<N)-1
J0=[(0,1,4,8,13,17,23,25),(0,1,4,8,13,17,23,27),(0,1,4,8,13,17,24,28)]
V5=list(product(range(3),repeat=5));P5=projective(V5)
def find(hole,K,n):
 H=tuple(sorted(hole));L={w:i for i,w in enumerate(H)}
 adj=[sum(1<<j for j,y in enumerate(H) if i!=j and norm(add(x,y,-1)) not in K) for i,x in enumerate(H)]
 th=[[1<<L[z] if (z:=scale(2,add(x,y))) in L else 0 for y in H] for x in H]
 def color(P):
  out=[];k=0
  while P:
   U=P;k+=1
   while U:
    b=U&-U;i=b.bit_length()-1;P^=b;U&=~(b|adj[i]);out.append((i,k))
  return out
 def v(P,S,n):
  if not n:return True
  if P.bit_count()<n:return False
  for i,c in reversed(color(P)):
   if c<n:return False
   P^=1<<i
   U=P&adj[i]
   for j in S:U&=~th[i][j]
   if v(U,S+[i],n-1):return True
  return False
 return v((1<<len(H))-1,[],n)


J9=[a for a in V4 if any(a) and next(x for x in a if x)==1 and (a[0]*a[1]+a[2]**2+a[3]**2)%3==0 and a!=(1,0,0,0)]
assert len(J9)==9
flag={0:[0,1,3,4,11,14,15,16,26,53],1:[0,1,3,4,11,14,15,16,26,62],2:[0,1,3,4,11,14,15,16,53,62],3:[0,1,3,4,11,14,15,26,33,53],4:[0,1,3,4,11,14,15,26,33,62],5:[0,1,3,4,11,14,15,26,33,71],6:[0,1,3,4,11,14,15,26,53,62],7:[0,1,3,4,11,14,15,26,53,71],8:[0,1,3,4,11,14,15,33,53,62],9:[0,1,3,4,11,14,15,33,53,71],10:[0,1,3,4,11,14,26,33,34,53],11:[0,1,3,4,11,14,26,33,34,62],12:[0,1,3,4,11,14,26,33,34,71],13:[0,1,3,4,11,14,26,33,53,62],14:[0,1,3,4,11,14,26,33,53,71],15:[0,1,3,4,11,14,33,34,53,62],16:[0,1,3,4,11,14,33,34,53,71],17:[0,1,3,4,11,15,26,29,53,62],18:[0,1,3,4,11,15,26,29,53,71],19:[0,1,3,4,11,17,23,30,31,53],20:[0,1,3,4,11,17,30,31,53,56],21:[0,1,3,4,11,23,30,31,54,55],22:[0,1,3,4,11,26,29,33,34,53],23:[0,1,3,4,11,26,29,33,34,62],24:[0,1,3,4,11,29,30,31,53,56],25:[0,1,3,4,11,30,31,33,34,53],26:[0,1,3,4,17,35,56,59,60,61],27:[0,1,3,4,17,35,56,59,60,71],28:[0,1,3,11,14,15,26,33,36,53],29:[0,1,3,11,14,15,26,33,36,62],30:[0,1,3,11,14,15,26,33,53,62],31:[0,1,3,11,14,15,26,33,53,71],32:[0,1,3,11,16,26,34,36,53,71],33:[0,1,11,14,21,22,38,50,56,68]}
cuts={i:tuple(sorted({norm(x+(0,)) for x in J9}|{norm(V4[i]+(1,)) for i in A})) for i,A in flag.items()}
def pairdata(X):
 H={u:sum(dot(u,v)==0 for v in X) for u in P5}
 HH={u:[i for i,v in enumerate(X) if dot(u,v)==0] for u in P5}
 F=[[] for v in X];C=[[[] for v in X] for w in X]
 for u,L in HH.items():
  r=H[u]
  for i in L:F[i].append(r)
  for i,j in combinations(L,2):C[i][j].append(r);C[j][i].append(r)
 F=[tuple(sorted(a)) for a in F]
 C=[[tuple(sorted(a)) for a in row] for row in C]
 Q=[(a,tuple(sorted((F[j],C[i][j]) for j in range(len(X)) if j!=i))) for i,a in enumerate(F)]
 W=tuple(sorted(Q))
 return W,Q,C
def combine(V,L):
 return tuple(sum(v[i]*c for v,c in zip(V,L))%3 for i in range(5))
def iso(S,T,D,E):
 W,F,C=D;W1,G,B=E
 if W!=W1:return
 count=Counter(F)
 cand=sorted(range(len(S)),key=lambda i:(count[F[i]], F[i],i));q=[]
 for i in cand:
  if rank3([S[j] for j in q]+[S[i]])==len(q)+1:q.append(i)
  if len(q)==5:break
 assert len(q)==5
 U=[S[j] for j in q]
 tab={combine(U,coords):coords for coords in V5}
 assert len(tab)==243
 codes=[tab[v] for v in S]
 # Includes an explicit identity test if the candidate lists are equal.
 candidates=[[j for j,u in enumerate(G) if u==F[i]] for i in q]
 T0=set(T);ct=0
 def rec(L):
  nonlocal ct
  d=len(L)
  if d==5:
   P=[T[j] for j in L]
   for a in product((1,2),repeat=4):
    Q=[P[0]]+[scale(c,v) for c,v in zip(a,P[1:])]
    ct+=1
    if all(norm(combine(Q,r)) in T0 for r in codes):
     mat=tuple(combine(Q,tab[tuple(int(i==j) for j in range(5))]) for i in range(5))
     return mat
   return
  for j in candidates[d]:
   if j in L or any(C[q[d]][q[k]]!=B[j][u] for k,u in enumerate(L)):continue
   if rank3([T[u] for u in L]+[T[j]])<d+1:continue
   y=rec(L+[j])
   if y is not None:return y
 q=rec([])
 return q
M9=[i for i,X in cuts.items() if max(sum(dot(u,v)==0 for v in X) for u in P5)==9]
assert all(max(sum(dot(u,v)==0 for v in X) for u in P5) in (9,10) for X in cuts.values())
data={i:pairdata(cuts[i]) for i in M9}
Q=[];maps={}
for i in M9:
 X=cuts[i]
 for j in Q:
  M=iso(X,cuts[j],data[i],data[j])
  if M is not None:
   assert rank3(M)==5 and {norm(combine(M,v)) for v in X}==set(cuts[j])
   maps[i]=(j,''.join(str(a) for w in M for a in w))
   break
 else:Q.append(i)
print("N124 all K19 flagged -> absolute reps",len(cuts),M9,Q,flush=True)
print("N124 complete literal map certificate",sorted(maps.items()),flush=True)
assert len(Q)==8 and len(maps)==len(M9)-8

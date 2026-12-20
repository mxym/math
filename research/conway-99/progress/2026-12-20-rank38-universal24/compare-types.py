"""Intrinsic closure of equal left/right transported mate involutions; no group action on full graph assumed."""
from itertools import permutations,product,combinations
from collections import Counter,defaultdict
from math import prod
def comp(a,b):return tuple(a[x]for x in b)
def inv(a):return tuple(a.index(i)for i in range(len(a)))
def twists(lam,flip):
 n=len(lam);off=[sum(2*l for l in lam[:j])for j in range(n)]
 out=[]
 for a in permutations(range(n)):
  if any(l!=lam[a[j]] for j,l in enumerate(lam)):continue
  for data in product(*[[(s,t) for s in (1,-1)for t in range(2*l) if t%2==((s<0)^bool(flip))] for l in lam]):
   out.append(tuple(off[a[j]]+(s*i+t)%(2*lam[j]) for j,(s,t)in enumerate(data) for i in range(2*lam[j])))
 return out
def primitive(S,xs,P=7):
 n=len(S)
 for j in range(n):
  v=next((k for k in range(j,n)if S[k][j]%P),None)
  if v is None:return 0
  if v!=j:S[v],S[j]=S[j],S[v];xs=-xs
  z=S[j][j]%P;xs=xs*z%P;w=pow(z,-1,P)
  for k in range(j+1,n):t=S[k][j]*w%P;S[k]=[(a-t*b)%P for a,b in zip(S[k],S[j])]
 return xs%P
def rk7(S,p=7):
 T=[q.copy()for q in S];t=0;ids=[]
 for i in range(len(S)):
  j=next((v for v in range(t,len(S))if T[v][i]%p),None)
  if j is None:continue
  T[j],T[t]=T[t],T[j];r=[b*pow(T[t][i]%p,-1,p)%p for b in T[t]];T[t]=r
  for k in range(t+1,len(S)):
   w=T[k][i]%p
   if w:T[k]=[(u-w*z)%p for u,z in zip(T[k],r)]
  t+=1;ids.append(i)
 return t,primitive([[S[i][j]for j in ids]for i in ids],1,p)
def coh(lam):
 # All roots are labelled/ordered initially, with consecutive pairs as physical mates.
 n=12;ns=list(range(n));gr=twists(lam,0);X=twists(lam,1)
 assert len(X)==len(gr)
 assert len(X)==len(set(X)) and len(gr)==len(set(gr))
 Z=tuple(sum(2*l for l in lam[:j])+(i+1)%(2*ll)for j,ll in enumerate(lam)for i in range(2*ll))
 G=[(a,inv(a))for a in gr];reps=[];und={x for x in X if all(i!=j for i,j in enumerate(x))}
 allcount=len(und)
 while und:
  pi=min(und);orb={comp(comp(a,pi),b)for a,b in G};assert orb<=und;und-=orb
  t=comp(pi,inv(comp(Z,Z)));maps=[Z,Z,t];A=[set()for i in range(39)]
  def E(i,j):A[i].add(j);A[j].add(i)
  for c in range(3):
   E(c,(c+1)%3)
   for i,j in enumerate(maps[c]):E(c,3+12*c+i);E(3+12*c+i,3+12*c+(i^1));E(3+12*c+i,3+12*((c+1)%3)+j)
  assert all(len(A[i]&A[j])<=2-int(j in A[i]) for i,j in combinations(range(39),2))
  TR=[p for p in combinations(range(39),3)if p[1]in A[p[0]] and p[2]in A[p[0]]&A[p[1]]]
  assert len(TR)==19 and not any(set(u).isdisjoint(v)and sum(y in A[x]for x in u for y in v)==3 for u,v in combinations(TR,2))
  components=[];left=set(range(3,39))
  while left:
   v=min(left);st=[v];got={v}
   while st:
    i=st.pop()
    for j in A[i]:
     if j>=3 and j not in got:got.add(j);st.append(j)
   left-=got;components.append(len(got))
  W=[[4-4*(i==j)-int(j in A[i])for j in range(39)]for i in range(39)]
  r,d=rk7(W);reps.append((pi,len(orb),tuple(sorted(components)),r,d))
 return gr,allcount,reps

def comps(lam,pi):
 s=tuple(sum(2*l for l in lam[:j])+(i+1)%(2*ll)for j,ll in enumerate(lam)for i in range(2*ll));maps=[s,s,comp(pi,inv(comp(s,s)))];A=[set()for _ in range(36)]
 for c in range(3):
  for i,j in enumerate(maps[c]):
   k=12*c+i
   for h in [12*c+(i^1),12*((c+1)%3)+j]:A[k].add(h);A[h].add(k)
 X=set(range(36));Y=[]
 while X:
  k=min(X);V={k};st=[k]
  while st:
   i=st.pop()
   for j in A[i]:
    if j not in V:V.add(j);st.append(j)
  X-=V;Y.append(sorted(V))
 return A,Y


INPUT=["HIGH 28 4 02265dd 04c1de5 0bc8794","HIGH 28 4 02265dd 04c1de5 0f48794","HIGH 39 4 04c1de5 021ab3e 09af08b","HIGH 53 4 04c1de5 09af08b 0f74650","HIGH 54 4 04c1de5 09bd0ca 0bf4458","HIGH 56 4 05063dd 021ab3e 0af9c22","HIGH 56 4 05063dd 021ab3e 0be1cc2","HIGH 62 4 05063dd 022c6be 0779c14","HIGH 81 4 05063dd 0af9c22 0de54c1","HIGH 82 4 05063dd 0bbc60a 07cd584","HIGH 83 4 05063dd 0de54c1 07af08c"]
def fromhex(row):
 def dec(h):
  a=int(h,16);return tuple((a>>(3*(7-j)))&7 for j in range(8))
 _,b0,d,p1,p2,pp=row.split();p=tuple(i^1 for i in range(8));q,r,pi=map(dec,[p1,p2,pp]);a=[set()for j in range(24)]
 def E(i,j):a[i].add(j);a[j].add(i)
 for j in range(8):
  for c,m in enumerate([p,q,r]):E(8*c+j,8*c+m[j])
  E(j,8+j);E(8+j,16+j);E(16+j,pi[j])
 return a
def iso(A,B):
 C=tuple(i//8 for i in range(24));out=[]
 for p in permutations(range(3)):
  for z in range(8*p[0],8*p[0]+8):
   f={0:z};st=[0];ok=True
   while st and ok:
    i=st.pop();j=f[i]
    for a in A[i]:
     y,=[b for b in B[j]if C[b]==p[C[a]]]
     if a in f:
      if f[a]!=y:ok=False;break
     else:f[a]=y;st.append(a)
   if ok:
    assert len(set(f.values()))==24;out.append(tuple(f[i]for i in range(24)))
 return out
W=[fromhex(x)for x in INPUT];cc=[]
for i,a in enumerate(W):
 B=next((g for g in cc if iso(a,W[g[0]])),None)
 if B is None:cc.append([i])
 else:B.append(i)
print('COLORCLASSES',cc)
for j,ix in enumerate(cc):
 a=W[ix[0]];print('CLASS',j,'size',len(ix),'aut',len(iso(a,a)),'indices',ix,'W',[(L,next((z for z in [len(iso(a,A))]if z),0)) for L in []])
for L in [(4,2),(2,2,2)]:
 pi=coh(L)[2][1][0];g,com=comps(L,pi);V=next(s for s in com if len(s)==24);a=[{V.index(q)for q in g[i]}for i in V];print('COHERENT',L,[(j,len(iso(a,W[ii[0]])))for j,ii in enumerate(cc)])

for jj,c0 in enumerate(cc):
 a=W[c0[0]];G=[set([j for j in range(3)if j!=i])for i in range(3)]+[{3+j for j in w}|{i//8}for i,w in enumerate(a)]
 for i in range(24):G[i//8].add(3+i)
 tr=[(i,j,k)for i,j,k in combinations(range(27),3)if j in G[i]and k in G[i]&G[j]];p=[(t,u)for t,u in combinations(tr,2)if set(t).isdisjoint(u)and sum(j in G[i]for i in t for j in u)==3]
 print('PRISMS',jj,'all',len(p),'t',sum(1 for t,u in p if t==(0,1,2)or u==(0,1,2)))

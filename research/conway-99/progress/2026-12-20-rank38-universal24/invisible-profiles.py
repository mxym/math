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

import numpy as np,itertools as I
def ker7(M):
 A=np.array(M,dtype=np.int64)%7;p=[];k=0
 for i in range(A.shape[1]):
  t=next((v for v in range(k,len(A))if A[v,i]),None)
  if t is None:continue
  A[[t,k]]=A[[k,t]];A[k]=A[k]*pow(int(A[k,i]),-1,7)%7
  for l in range(len(A)):
   if l!=k:A[l]=(A[l]-A[l,i]*A[k])%7
  p.append(i);k+=1
 f=[i for i in range(A.shape[1])if i not in p];B=np.zeros((len(f),A.shape[1]),int);B[:,f]=np.eye(len(f),dtype=int);B[:,p]=-A[:k,f].T%7
 assert np.all(B@np.array(M).T%7==0);return B
def domain(lam,choice):
 pi=coh(lam)[2][choice][0];W,co=comps(lam,pi);V=next(S for S in co if len(S)==24);n=len(V)
 A=np.array([[int(j in W[i])for j in V]for i in V],dtype=np.int64);color=np.array(V)//12
 Q=2-A-A@A-(color[:,None]==color[None,:]);np.fill_diagonal(Q,10);assert Q.min()==0
 H=ker7(np.vstack([3*np.eye(24,dtype=int)-A,np.ones(24,dtype=int)]));assert len(H)==4
 words=[]
 for v in I.combinations(range(24),4):
  if any(sum(color[i]==k for i in v)>2 for k in range(3)):continue
  if any(not Q[i,j]for i,j in I.combinations(v,2)):continue
  u=np.zeros(24,int);u[list(v)]=1
  if max(u+A@u)>2:continue
  words.append(v)
 C=np.array(words);X=np.zeros((len(C),24),np.int8);X[np.arange(len(C))[:,None],C]=1
 pairs=[(i,j)for i in range(24)for j in range(i)if Q[i,j]>0]
 F=np.array([(X[:,i]&X[:,j])for i,j in pairs]);R=np.array([Q[i,j]for i,j in pairs])
 # all pairs imply each vertex degree 10 and 60 rows since each row has four sites.
 assert all(sum(Q[i,j]for j in range(24)if i!=j)==30 for i in range(24))
 return V,H,C,X,pairs,F,R

def automorphisms(A,V):
 co=np.array(V)//12;Adj=[list(np.flatnonzero(A[i]))for i in range(len(V))];loc=[]
 for perm in I.permutations(range(3)):
  for s in range(len(V)):
   if co[s]!=perm[co[0]]:continue
   m={0:s};st=[0];ok=True
   while st and ok:
    a=st.pop();b=m[a]
    for v in Adj[a]:
     vv=[g for g in Adj[b]if co[g]==perm[co[v]]];assert len(vv)==1;t=vv[0]
     if v in m:
      if m[v]!=t:ok=False;break
     else:m[v]=t;st.append(v)
   if ok:
    vv=tuple(m[j]for j in range(len(V)));assert sorted(vv)==list(range(len(V)));loc.append(vv)
 return loc
def projective(h):
 z=np.asarray(h)%7
 return tuple(map(int,z*pow(int(z[np.flatnonzero(z)[0]]),-1,7)%7))
def dirorbits(lam,rep,H):
 pi=coh(lam)[2][rep][0];Adj,co=comps(lam,pi);V=next(S for S in co if len(S)==24);A=np.array([[int(j in Adj[i])for j in V]for i in V]);gg=automorphisms(A,V)
 hh=[u for u in I.product(range(7),repeat=4)if next((z for z in u if z),0)==1];v=[np.array(x)@H%7 for x in hh]
 mp={projective(k):i for i,k in enumerate(v)};rem=set(mp.values());out=[]
 while rem:
  i=min(rem);ob=sorted({mp[projective(v[i][list(g)])]for g in gg});assert set(ob)<=rem;rem-=set(ob);out.append((i,hh[i],ob))
 assert sum(len(a)for i,h,a in out)==400
 return gg,out

import sympy as sp
Z=sorted((t for t in I.combinations_with_replacement(range(7),4)if sum(t)%7==0),key=lambda t:(max(Counter(t).values()),len(set(t)),-int(0 in t),t))
BP=list(I.combinations_with_replacement(range(7),2));from functools import lru_cache
F0=sp.Matrix([[sum(v==p for v in I.combinations(q,2))for q in Z]for p in BP])
PI=list(F0.rref()[1]);FR=sorted(set(range(30))-set(PI));SL=list(F0.T.rref()[1]);II=F0.extract(SL,PI).inv();DEN=int(sp.ilcm(*(x.q for x in II)))
CON=np.array(DEN*II,dtype=np.int64);F0=np.array(F0,dtype=np.int64);mu=-CON@F0[np.ix_(SL,FR)]
def profiles(lam,k):
 V,H,C,X,pp,F,R=domain(lam,k);gg,O=dirorbits(lam,k,H);n0=0;states=[];max0=0;alive=set()
 for j,h,ob in O:
  vv=np.array(h)@H%7;A=np.array([sum(w for (i,j),w in zip(pp,R)if tuple(sorted((vv[i],vv[j])))==p)for p in BP]);ids=np.flatnonzero(X@vv%7==0);ct=Counter(tuple(sorted(vv[t]))for t in C[ids]);lim=np.array([min([ct[t]]+[int(a)//int(u)for a,u in zip(A,F0[:,i])if u])for i,t in enumerate(Z)])
  cand=np.array(list(I.product(*(range(int(lim[t])+1)for t in FR))),dtype=int);const=CON@A[SL];res=const[:,None]+mu@cand.T
  good=np.flatnonzero(((res%DEN==0)&(res>=0)&(res<=DEN*lim[PI,None])).all(0));n=0
  if len(good):
   sols=np.zeros((len(good),30),int);sols[:,FR]=cand[good];sols[:,PI]=res[:,good].T//DEN
   n=int((F0@sols.T==A[:,None]).all(0).sum())
  if n:n0+=len(ob);states.append((j,n,len(ob)));alive.update(ob)
  max0=max(max0,n)
 hh=[u for u in I.product(range(7),repeat=4)if next((z for z in u if z),0)==1];mp={h0:i for i,h0 in enumerate(hh)};planes=set()
 for i,j in I.combinations(sorted(alive),2):
  a=np.array(hh[i]);b=np.array(hh[j]);v={i}|{mp[projective(s*a+b)]for s in range(7)}
  if v<=alive:planes.add(tuple(sorted(v)))
 print('PROFPLANES',lam,len(planes),list(planes)[:2],flush=True)
 print('PROFILE',lam,'open lines',n0,'total400','openorbits',len(states),'max profile count',max0,states,flush=True)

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

UU=[0,1,2,3,4,6,10]
def domain(cls0,rep):
 n=24;V=list(range(n));Adj=fromhex(INPUT[UU[cls0]]);A=np.array([[int(j in Adj[i])for j in V]for i in V],int);color=np.array(V)//8
 Q=2-A-A@A-(color[:,None]==color[None,:]);np.fill_diagonal(Q,10);assert Q.min()==0
 H=ker7(np.vstack([3*np.eye(24,dtype=int)-A,np.ones(24,dtype=int)]));assert len(H)==4
 C=[]
 for t in I.combinations(V,4):
  if max(Counter(color[list(t)]).values())>2:continue
  if any(not Q[i,j]for i,j in I.combinations(t,2)):continue
  v=np.zeros(24,int);v[list(t)]=1
  if max(v+A@v)<=2:C.append(t)
 C=np.array(C);X=np.zeros((len(C),24),int);X[np.arange(len(X))[:,None],C]=1
 pp=[(i,j)for i in V for j in range(i)if Q[i,j]>0];F=np.array([X[:,i]&X[:,j]for i,j in pp]);R=np.array([Q[i,j]for i,j in pp]);return V,H,C,X,pp,F,R
def dirorbits(cls0,rep,H):
 C=tuple(j//8 for j in range(24));A=fromhex(INPUT[UU[cls0]]);gg=[]
 for sig in I.permutations(range(3)):
  for z in range(8*sig[0],8*sig[0]+8):
   f={0:z};pile=[0];ok=True
   while pile and ok:
    i=pile.pop();b=f[i]
    for y in A[i]:
     v,=[x for x in A[b]if C[x]==sig[C[y]]]
     if y in f:
      if f[y]!=v:ok=False;break
     else:f[y]=v;pile.append(y)
   if ok:gg.append(tuple(f[i]for i in range(24)))
 hh=[h for h in I.product(range(7),repeat=4)if next((u for u in h if u),0)==1];v=[np.array(q)@H%7 for q in hh];mp={projective(q):i for i,q in enumerate(v)};todo=set(mp.values());out=[]
 while todo:
  g=min(todo);orb=sorted({mp[projective(v[g][list(w)])]for w in gg});assert set(orb)<=todo;todo-=set(orb);out.append((g,hh[g],orb))
 return gg,out
for g in range(7):profiles(g,0)

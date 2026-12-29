from itertools import combinations,permutations,product,combinations_with_replacement
from fractions import Fraction as F
from collections import defaultdict
import json
from pathlib import Path
pp=Path(__file__).resolve().parent;pair=list(combinations(range(13),2));trip=list(combinations(range(13),3))
def adj(L):
 g,x,a,b,c,t,u,v,k=map(int,L.split());A=[0]*13
 def put(i,j,e):
  if e:A[i]|=1<<j;A[j]|=1<<i
 for j in range(9):
  for i in range(j):put(i,j,g>>(j*(j-1)//2+i)&1)
 for j,w in enumerate([x,a,b,c],9):
  for i in range(min(10,j)):put(i,j,w>>i&1)
 for (i,j),e in zip(combinations(range(10,13),2),(t,u,v)):put(i,j,e)
 return A
def inverse(H):
 n=len(H);T=[r[:]+[int(j==i)for j in range(n)]for i,r in enumerate(H)];old=1
 for j in range(n):
  p=T[j][j];assert p>0
  for i in range(n):
   if i!=j:
    c=T[i][j];T[i]=[(x*p-c*y)//old if k!=j else 0 for k,(x,y) in enumerate(zip(T[i],T[j]))]
  old=p
 return [r[n:]for r in T],old
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def marks(L):
 A=adj(L);H=[[22 if i==j else (-5 if A[i]>>j&1 else 4)for j in range(13)]for i in range(13)];J=[[(7*x+44)//9 for x in r]for r in H];inv,d=inverse([r[:10]for r in H[:10]])
 X=[[dot(r,H[j][:10])for r in inv]for j in range(10,13)];assert all(dot(X[i],H[j][:10])==d*H[i+10][j]for i in range(3)for j in range(10,13))
 low=[(sum(1<<i for i in c),[sum(J[i][j]for i in c)for j in range(13)])for c in trip if all(J[i][j]==1 for i,j in combinations(c,2))]
 B=[];q=[];E=[];ws=[];vw=[]
 for m in range(1024):
  w=[7 if m>>i&1 else -2 for i in range(10)];z=[dot(r,w)+2*d for r in X]
  if any(t not in(0,9*d)for t in z):continue
  m+=sum((t//(9*d))<<(10+i)for i,t in enumerate(z));wm=[dot(r,w)for r in inv];e=dot(wm,w)
  if e>28*d:continue
  good=True
  for t,r in low:
   if (m&t)!=t:continue
   if e!=28*d:good=False;break
   nums=[18+7*(m>>j&1)-r[j]for j in range(13)]
   if not all(x in(1,8)for x in nums)and nums not in J:good=False;break
  if good:B.append(m);E.append(e);ws.append(w);vw.append(wm);q.append(99 if e<=d else min(99,27*d//(e-d)))
 return H,J,B,q,(d,E,ws,vw)
def profile(J,B,q,pin=None):
 n=len(B);X=[(99,[1]*n)]+[(22,[m>>i&1 for m in B])for i in range(13)]+[(J[i][j],[(m>>i)&(m>>j)&1 for m in B])for i,j in pair];U=[]
 C=[(i,j,k)for i,j,k in trip if J[i][j]==J[j][k]==J[i][k]==8]
 flags=[[(m>>i)&(m>>j)&(m>>k)&1 for m in B]for i,j,k in C]
 if pin is not None:X.append((1,[int(m==pin)for m in B]))
 U=[(4,row)for row in flags]+[(-3,[-b for b in row])for row in flags]+[(v,[int(i==j)for j in range(n)])for i,v in enumerate(q)]
 return X,U
def cube(H,B,ef,d):
 pos=defaultdict(list)
 for c in trip:pos[tuple(sum(H[i][k]for i in c)for k in range(13))].append(c)
 groups=[t for t in pos.values()if len(t)>1];assert len(groups)==4 and all(len(t)==2 for t in groups)
 full=[b for b,e in zip(B,ef)if e==28*d];assert len(full)==4;pin=full[0];gg=[t for t in groups if not all(pin>>i&1 for i in t[0])];assert len(gg)==3
 V=[c for t in groups for c in t];edges=[tuple(k for k,s in enumerate(V)if i in s)for i in range(13)];assert edges.count(())==1 and all(len(e) in(0,2)for e in edges);A=[set(k for k,v in enumerate(V)if k!=i and set(v)&set(V[i]))for i in range(8)];assert all(len(a)==3 for a in A)
 dd=lambda i,k:0 if i==k else 1 if k in A[i] else 2 if A[i]&A[k] else 3
 t0=[0,*sorted(A[0])];pos=[tuple(dd(i,k)for k in t0)for i in range(8)];G=[]
 for u in range(8):
  for tr in permutations(sorted(A[u])):
   mask=[tuple(dd(i,k)for k in (u,)+tr)for i in range(8)];pm=[mask.index(z)for z in pos];p=[edges.index(tuple(sorted(pm[i]for i in E0)))for E0 in edges];assert all(H[a][b]==H[p[a]][p[b]]for a,b in pair);G.append(p)
 def pmask(b,p):return sum((b>>p[i]&1)<<i for i in range(13))
 assert {pmask(pin,p)for p in G}==set(full)
 col=edges.index(());assert all(b>>col&1 for b in full) and all(any((b&pin)>>i&1 for i in range(13)if i!=col)for b in full)
 good=[j for j,b in enumerate(B) if b==pin or not any(H[i][k]==-5 and (b&pin)>>i&1 and(b&pin)>>k&1 for i,k in pair)]
 D=set()
 for ch in product(permutations(range(3)),repeat=3):
  ix=[]
  for j in good:
   b=B[j];works=True
   for (s,t),pi in zip(gg,ch):
    a=[b>>k&1 for k in s];c=[b>>k&1 for k in t]
    if max(sum(a),sum(c))==3 or any((sum(a)==2 and not a[k])!=(sum(c)==2 and not c[l])for k,l in enumerate(pi)):works=False;break
   if works:ix.append(j)
  D.add(tuple(ix))
 return sorted(D),pin,G,pmask
def cube_model(L,j,deep,stored):
 H,J,B,q,real=marks(L);d,E,ws,vw=real;dom,pin,G,pmask=cube(H,B,E,d);S=dom[j];B=[B[i]for i in S];q=[q[i]for i in S];X,U=profile(J,B,q,pin);t=len(B)
 if not deep:return X,U,None
 def edge(i,j):
  a,b=S[i],S[j];s=dot(ws[a],vw[b]);return B[i]&B[j]==0 and (s+8*d)**2<=(28*d-E[a])*(28*d-E[b])
 K=[p for p in combinations_with_replacement(range(t),3) if all(edge(a,b)for a,b in combinations(p,2))and all(p.count(i)<=q[i]for i in set(p))]
 X=[(d0,r+[0]*len(K))for d0,r in X];U=[(d0,r+[0]*len(K))for d0,r in U]
 for i in range(t):
  mult=[p.count(i)for p in K]
  X.append((0,[-7*int(k==i)for k in range(t)]+mult))
  for a in range(13):
   bit=lambda b:b>>a&1
   X.append((0,[-4*int(k==i)*(1-bit(B[i]))for k in range(t)]+[c*(sum(bit(B[h])for h in p)-bit(B[i]))for p,c in zip(K,mult)]))
 for z,c in stored:
  v=[0]*t;s=0;assert len(c)==t and all(type(x)is int for x in c)
  for sg,i in z:
   assert sg in (-1,1)and 0<=i<78;a,b=pair[i];s+=sg*J[a][b];v=[x+sg*((m>>a)&(m>>b)&1) for x,m in zip(v,B)]
  r=[-u*(u+1)-12*x*x for x,u in zip(v,c)]+[sum((2*c[h]+1+v[h])*v[h0]for a,h in enumerate(p)for b,h0 in enumerate(p)if a!=b)for p in K];U.append((2*s*s,r))
 maps=[];bmap={b:i for i,b in enumerate(B)};kmap={p:i for i,p in enumerate(K)}
 for p in G:
  if not all(pmask(b,p)in bmap for b in B):continue
  pm=[bmap[pmask(b,p)]for b in B];assert all(q[i]==q[h]for i,h in enumerate(pm))and pmask(pin,p)==pin
  maps.append(pm+[t+kmap[tuple(sorted(pm[i]for i in tr))]for tr in K])
 return X,U,[min(a[k]for a in maps)for k in range(t+len(K))]

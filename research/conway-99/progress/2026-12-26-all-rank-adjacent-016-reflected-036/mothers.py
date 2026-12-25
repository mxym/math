from itertools import product
import sys
from functools import lru_cache
from itertools import combinations,permutations
from collections import Counter,defaultdict
from time import time
R=(53,77,83,106,154,166,169,212);L,H=255,65280
nb=[x<<8 for x in R]+[sum(1<<i for i,q in enumerate(R)if q>>j&1)for j in range(8)]
bits=lambda m:[i for i in range(16)if m>>i&1]
mask=lambda seq:sum(1<<j for j in seq)

def autom():
 out=[]
 cy=[0]
 while len(cy)<8:cy.append(min(i for i in range(8)if i not in cy and int.bit_count(nb[i]&nb[cy[-1]])==1))
 for k in range(8):
  for s in [-1,1]:
   a={i:cy[(k+s*t)%8] for t,i in enumerate(cy)}
   for j in range(8,16):a[j]=next((w for w in range(8,16)if nb[w]==mask(a[i]for i in bits(nb[j]))),-1)
   if min(a.values())>=0:out.append(tuple(a[i]for i in range(16)))
 return out
aut=autom()
for p in aut:
 assert sorted(p)==list(range(16)) and all((x<8)==(p[x]<8) for x in range(16))
 assert all(mask(p[j] for j in bits(nb[i]))==nb[p[i]]for i in range(16))

assert {p[0] for p in aut}==set(range(8))
def build(T,i,j,c,d,pp):
 line=(i,j,c,d);g=[0]*42;f=[[0]*42 for _ in range(4)];mp=[];nextsite=2
 for u in range(4):
  e,x,y=T[line[u]]
  m=[None]*16;m[0]=0;m[e]=1
  if u>=2:
   for v in (0,1):
    z=T[line[v]][1 if u==2 else 2];im=pp[v+2*(u-2)]
    for l,r in zip(bits(z),im):m[r]=mp[v][l]
  for l in range(16):
   if m[l] is None:m[l]=nextsite;nextsite+=1
   f[u][m[l]]=1 if l<8 else -1
  mp.append(m)
 assert nextsite==42
 for m in mp:
  for v,t in enumerate(m):g[t]|=mask(m[z] for z in bits(nb[v]))
 assert g[0].bit_count()==13 and g[1].bit_count()==13 and not g[0]&g[1]
 return g,f,mp

@lru_cache(None)
def newmap(e,t,u,v):
 if t.bit_count()!=v.bit_count() or (t&255).bit_count()!=(v>>8).bit_count():return ()
 X,Y=[0,e]+bits(t),[0,u]+bits(v)
 used={0,u};m={0:0,e:u};a=mask(X);out=[]
 def rec(i):
  if i==len(X):out.append(tuple(m[p]for p in X[2:]));return
  p=X[i]
  for q in Y[2:]:
   if q in used or (p<8)==(q<8): continue
   ok=True
   for l,s in m.items():
    e1=nb[p]>>l&1
    if e1!=(nb[q]>>s&1) or (nb[p]&nb[l]).bit_count()+(nb[q]&nb[s]).bit_count()-(nb[p]&nb[l]&a).bit_count()>2-e1:ok=False;break
   if ok:
    m[p]=q;used.add(q);rec(i+1);del m[p];used.remove(q)
 rec(2)
 return tuple(out)
def design0(h):
 T=[]
 for e in bits(nb[0]):
  u=65535&~(nb[0]|nb[e])
  for s in sorted({h,8-h}):
   for w in combinations(bits(u),s):
    b=mask(w);T.append((e,b,u^b))
 inv={k:i for i,k in enumerate(T)};swap=[inv[e,y,x]for e,x,y in T]
 C={}
 for i,(e,x,_)in enumerate(T):
  for j,(g,y,_)in enumerate(T):
   z=newmap(e,x,g,y)
   if z:C[i,j]=z
 I=[sum(1<<j for j in range(len(T)) if (i,j)in C)for i in range(len(T))]
 J=[sum(1<<j for j in range(len(T)) if (i,swap[j])in C)for i in range(len(T))]
 def each(z):
  while z:b=z&-z;yield b.bit_length()-1;z^=b
 n=u=v=0;rows=[]
 for i,(_,x,_)in enumerate(T):
  if x.bit_count()!=h:continue
  for j,(_,x1,_)in enumerate(T):
   if x1.bit_count()!=8-h:continue
   l=I[i]&J[j];r=I[swap[i]]&J[swap[j]]
   for k in each(l):
    for s in each(r):
     n+=1;rr=(C[i,k],C[j,swap[k]],C[swap[i],s],C[swap[j],swap[s]]);ct=1
     for p in rr:ct*=len(p)
     rows.append((i,j,k,s,rr));v+=ct
 print('overlap',h,'partition sides',len(T),'compatible side matchings',len(C),'whole kinds',n,'glues',v,file=sys.stderr,flush=True)
 assert (len(T),len(C),n,v)==[(8,16,0,0),(64,512,0,0),(224,2152,0,0),(448,608,0,0),(280,210,110,8996)][h]
 return T,rows
def main(h,emit):
 T,r=design0(h)
 if not emit:return
 for i,j,c,d,arr in r:
  for num,P in enumerate(product(*arr)):
   G,F,mp=build(T,i,j,c,d,P);print(i,j,c,d,num,*(y for m in mp for y in m))

if __name__=="__main__":
 for h in range(5):main(h,True)

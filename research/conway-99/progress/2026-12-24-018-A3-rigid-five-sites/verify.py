from itertools import combinations,product,permutations
from functools import lru_cache
from collections import Counter
I=range(4);E=list(combinations(I,2));SIG=range(1,15);subs=lambda t,i:bool(t>>i&1)
def mask(z):return sum(1<<i for i in z)
def perm(t,p):return mask([p[i]for i in I if subs(t,i)])
relabel=[[perm(t,p)^b for t in SIG] for p in permutations(I) for b in (0,15)]
def aux(c):
 out={}
 for y in product(range(10-c),repeat=3):
  B={};a=9-c
  for k,val in enumerate(y,1):B[1+(1<<k)]=val;B[15^ (1+(1<<k))]=a-val
  vals=[B[mask([0,j])] for j in range(1,4)]
  for n0 in range(c+1):
   d=2*n0+sum(vals);N=B.copy()
   for i in I:
    w=d-sum(B[mask([i,j])]for j in I if i!=j)
    if w%2 or not(0<=w//2<=c):break
    N[1<<i]=w//2;N[15^(1<<i)]=c-w//2
   else:
    if any(N[1<<i]+N[mask([i,j])] not in (4,5) for i in I for j in I if i!=j):continue
    q=min(tuple(N[t]for t in z) for z in relabel)
    out[q]=1
 return sorted(out)




import sys,time
from functools import lru_cache
from collections import defaultdict
@lru_cache(None)
def permsN(N):
 n=[0,*N]
 return [ [0,*z] for z in relabel if tuple(n[t] for t in z)==N ]
def analyze(c,N):
 tic=time.monotonic();n=[72-c,*N];used=[x for x in range(15)if n[x]];sig=used[1:]
 # Orbits under simultaneous endpoint permutations and global sign
 G=[list(range(15))]
 ku=sorted(set(min(p[x]for p in G)for x in used))
 pairs=[(i,j)for i in I for j in I if i!=j];isd=lambda Y,i,j:int(subs(Y,i) and not subs(Y,j))
 Yp={Y:[t for t,(i,j) in enumerate(pairs) if isd(Y,i,j)] for Y in range(15)}
 idp={(i,j):k for k,(i,j) in enumerate(pairs)}
 DX=list(combinations(I,2))
 opts=[];forms=[];rowidx={};names=[]
 def rc(nm):
  if nm not in rowidx:rowidx[nm]=len(rowidx);names.append(nm)
  return rowidx[nm]
 # Generate group-averaged equalities on a canonical vertex signature type and every aggregated physical adjacency/second moment row.
 for i in used:rc(('n',min(p[i] for p in G)))
 for i,j in combinations(used,2):
  q=min((p[i],p[j])for p in G);r=min((p[j],p[i])for p in G)
  if q!=r:rc(('e',min(q,r)))
 for i in sig:
  for j in sig:
   if i>j:continue
   rc(('w',min(tuple(sorted((p[i],p[j])))for p in G)))
 # All six height constraints, safely aggregate to <=6.
 ni=len(rowidx);rc(('h',))
 def var(X,V,L,H):
  ss=defaultdict(int);ss[('n',min(p[X]for p in G))]+=1
  for jj in used:
   if X==jj or not V[jj]:continue
   q=ordr[X,jj];r=ordr[jj,X]
   if q!=r:ss[('e',min(q,r))]+=(1 if q<r else -1)*V[jj]
  for (i,j),key in second.items():
   ss[key]+=2*V[i]*(V[j]-(i==j))+(int(X==i)*V[j]+int(X==j)*V[i])
  ss[('h',)]=sum(L[idp[i,j]]==3 and subs(X,i)==subs(X,j)for i,j in DX)
  opts.append([ss[k]for k in names]);forms.append((X,tuple(V)))
 ordr={(i,j):min((p[i],p[j])for p in G)for i in used for j in used}
 second={(i,j):('w',min(tuple(sorted((p[i],p[j])))for p in G))for i in sig for j in sig if i<=j}
 rhs=defaultdict(int)
 for i in used:rhs[('n',min(p[i]for p in G))]+=n[i]
 for (i,j),key in second.items():rhs[key]+=4*n[i]*(n[j]-int(i==j))
 rhs[('h',)]=6
 for X in ku:
  UB=[0 if isd(X,i,j) else 4 if isd(X,j,i) else 3 for i,j in pairs]
  L=[0]*12;V=[0]*15
  inds=sorted([t for t in sig if all(UB[k]>0 for k in Yp[t])],key=lambda t:(-len(Yp[t]),n[t]))
  panels=[]
  for trio in combinations(I,3):
   bitX=[subs(X,i)for i in trio]
   if len(set(bitX))<2:continue
   aa=[i for i in trio if bitX.count(subs(X,i))==1][0];J=[i for i in trio if i!=aa]
   maskY=[Y for Y in sig if subs(Y,aa)!=subs(X,aa) and subs(Y,J[0])==subs(Y,J[1])==subs(X,aa)]
   panels.append(maskY)
  def rec(h,total):
   if h==len(inds):
    if any(L[idp[i,j]]-L[idp[j,i]]!=-4*(int(subs(X,i))-int(subs(X,j))) for i,j in DX):return
    if any(not 2<=sum(V[t]for t in m)<=3 for m in panels):return
    V[0]=14-total;var(X,V,L,None);return
   Y=inds[h];m=min(n[Y]-int(X==Y),14-total,*[UB[k]-L[k]for k in Yp[Y]]); 
   for z in range(m+1):
    V[Y]=z
    rec(h+1,total+z)
    for k in Yp[Y]:L[k]+=1
   for k in Yp[Y]:L[k]-=m+1
   V[Y]=0
  rec(0,0)
 return names,opts,[rhs[k]for k in names],forms
from itertools import combinations_with_replacement

def refined(c,N,k,e0,raw):
 names,A,b,forms=analyze(c,N);del A; n=[72-c,*N]
 P,Q=1<<k,15^(1<<k)

 if n[P]>n[Q]:P,Q=Q,P
 np0,nq=n[P],n[Q]
 # signed common domino: X0~Y0,Y1,Y2, X1~Y0,Y1, X2~Y0,Y2
 core=[P]*np0+[Q]*nq;cs=len(core)
 adj=[set()for i in core]
 def edge(i,j):adj[i].add(j);adj[j].add(i)
 for i,m in enumerate(e0):
  for j in range(nq):
   if m>>j&1:edge(i,np0+j)
 hpair={(i,j):2-(j in adj[i])-len(adj[i]&adj[j])for i,j in combinations(range(cs),2)}
 if min(hpair.values())<0:return
 masks=defaultdict(list)
 for m in range(1<<cs):
  ids=tuple(i for i in range(cs)if m>>i&1)
  if all(hpair[x,y]>=1 for x,y in combinations(ids,2)):
   masks[(sum(core[i]==P for i in ids),sum(core[i]==Q for i in ids))].append(ids)
 other=[i for i in range(15)if n[i] and i not in (P,Q)];labels=core+other
 pop=[1]*cs+[n[X]for X in other];nlab=len(labels);ed=[(i,j)for i,j in combinations(range(nlab),2)]
 sec=[(i,j)for i,j in combinations_with_replacement(range(nlab),2) if labels[i] and labels[j]]
 rkeys=[('n',i) for i in range(nlab)]+[('e',i,j)for i,j in ed]+[('w',i,j)for i,j in sec]+[('h',)]
 rhs=pop+[0]*len(ed)+[4*pop[i]*(pop[j]-(i==j))for i,j in sec]+[6];row={nm:i for i,nm in enumerate(rkeys)}
 # For each physical core vertex: A3 pairs whose two supporting root classes overlap this vertex must use a rooted-9 panel of degree 2..3.
 HH=I
 pairs=list(combinations(I,2))
 price=dict(raw);ncol=0;total=sum(price.get(i,0)*v for i,v in enumerate(rhs)); assert total<0 and price.get(len(rhs)-1,0)>=0
 def col(X,v,C,Z):
  nonlocal ncol
  ws=[int(i in Z)for i in range(cs)]+[v[x]for x in other];count={('n',C):1}
  for i,h in enumerate(ws):
   if not h or i==C:continue
   count[('e',min(C,i),max(C,i))]=h if C<i else -h
  for i,j in sec:
   a=2*ws[i]*(ws[j]-(i==j))+(C==i)*ws[j]+(C==j)*ws[i]
   if a:count[('w',i,j)]=a
  ht=sum(subs(X,i)==subs(X,j) and sum(v[Y]for Y in range(1,15)if subs(Y,i)and not subs(Y,j))==3 for i,j in pairs)
  if ht:count[('h',)]=ht
  assert sum(price.get(row[nm],0)*h for nm,h in count.items())>=0
  ncol+=1
 for X,V in forms:
  if X in (P,Q):
   for x in range(cs):
    if core[x]!=X:continue
    Z=adj[x]
    if (V[P],V[Q])==(sum(core[i]==P for i in Z),sum(core[i]==Q for i in Z)):col(X,V,x,Z)
  else:
   for Z in masks[V[P],V[Q]]:col(X,V,cs+other.index(X),Z)
 return ncol,total
TEMPL=[(3,7,25,28),(3,13,21,26),(3,13,22,28),(7,11,21,26)]
def minmat(T,nq):
 return min(tuple(sorted(sum(((m>>q)&1)<<j for j,q in enumerate(sig))for m in T))for sig in permutations(range(nq)))
def submats(np0,nq,sm):
 ans=set()
 for T in TEMPL:
  if not sm:U=[sum((m>>j&1)<<i for i,m in enumerate(T))for j in range(5)];v=4
  else:U=T;v=5
  for a in combinations(range(len(U)),np0):
   for d in combinations(range(v),nq):
    ans.add(minmat([sum((U[i]>>q &1)<<j for j,q in enumerate(d))for i in a],nq))
 return ans
def mother():
 for c,i in [(5,0),(6,0),(7,0),(7,1)]:
  N=aux(c)[i];n=[72-c,*N];G=permsN(N)
  ori=sorted({min(min(p[t],15^p[t]) for p in G) for t in [1,2,4,8]})
  for z in ori:
   t=z if z in (1,2,4,8)else 15^z;k=t.bit_length()-1
   P,Q=t,15^t
   if n[P]>n[Q]:P,Q=Q,P
   pa=[]
   for l in range(4):
    if k==l:continue
    extra=P^(1<<l)
    pa.append(submats(n[P],n[Q],n[P]+n[extra]==4))
   ngraphs=sorted(set.intersection(*pa))
   yield c,i,k,n[P],n[Q],ngraphs
def rich(c,N):

 names,A,b,forms=analyze(c,N);n=[72-c,*N]
 rows={nm:i for i,nm in enumerate(names)};ix=[];jx=[];v=[];tic=time.monotonic()
 def row(k):
  if k not in rows:rows[k]=len(b);b.append(0)
  return rows[k]
 def add(k,i,x):
  if not x:return
  ix.append(row(k));jx.append(i);v.append(x)
 for i,R in enumerate(A):
  for j,z in enumerate(R):
   if z:ix.append(j);jx.append(i);v.append(z)
 tags={};ncol=len(A)
 templates=[(3,7,25,28),(3,13,21,26),(3,13,22,28),(7,11,21,26)]
 for l in I:
  trio=[i for i in I if i!=l];pstart=ncol
  for p in trio:
   s=(p,l);P=[1<<p,(1<<p)|(1<<l)];Q=[15^X for X in P]
   if sum(n[X] for X in P)==5:P,Q=Q,P
   assert sum(n[X]for X in P)==4
   for i,(X,V) in enumerate(forms):
    out=Q if X in P else P if X in Q else None
    if out is not None:add(('shape',s,X,V[out[0]],V[out[1]]),i,1)
   norm=('mix',s);row(norm);b[rows[norm]]=1
   modes=set()
   for ib,T in enumerate(templates):
    F=tuple(tuple(bool(mask>>j&1)for j in range(5))for mask in T)
    for a in combinations(range(4),n[P[0]]):
     for d in combinations(range(5),n[Q[0]]):
      fp=Counter((P[int(x not in a)],sum(F[x][y]for y in d),sum(F[x][y]for y in range(5)if y not in d))for x in range(4))
      fq=Counter((Q[int(y not in d)],sum(F[x][y]for x in a),sum(F[x][y]for x in range(4)if x not in a))for y in range(5))
      modes.add((int(ib==3),tuple(sorted((fp+fq).items()))))
   for typ,m in sorted(modes):
    tags[ncol]=("e",l,typ);add(norm,ncol,1)
    for tup,z in m:add(('shape',s,*tup),ncol,-z)
    if typ:
     for q in trio[1:]:
      if p==q or p==trio[0]:add(('common-e',l,q),ncol,1 if p==q else -1)
    ncol+=1
 # all four common-site split auxiliaries must have an actual surviving core type, even when endpoint f_0 is changed.
 for k in I:
  P,Q=1<<k,15^(1<<k)
  if n[P]>n[Q]:P,Q=Q,P
  bp,bq=n[P],n[Q]
  modes={5:[(1,6),(3,3),(3,5)],7:[(3,5,14),(3,7,12)],6:([(3,13)]if bp==2 else [(1,3,6),(3,5,6)])}[c]
  for i,(X,V) in enumerate(forms):
   if X in (P,Q):
    opp=Q if X==P else P
    add(('coredeg',k,X,V[opp]),i,1)
  rk=('mcore',k);row(rk);b[rows[rk]]=1
  for T in modes:
   deg=[w.bit_count()for w in T];d2=[sum(w>>j&1 for w in T)for j in range(bq)]
   for left,right in [(deg,d2)]+([(d2,deg)]if bp==bq else []):
    tags[ncol]=("t",k,modes.index(T));add(rk,ncol,1)
    for X,dd in [(P,left),(Q,right)]:
     for d,n0 in Counter(dd).items():add(('coredeg',k,X,d),ncol,-n0)
    ncol+=1
 return ix,jx,v,b,rows,ncol,tags

import json,sys
from pathlib import Path
def loadp(c):
 return json.loads((Path(__file__).parent/('prices-c%d.json'%c)).read_text())
def verify(cs):
 prices={c:loadp(c)for c in cs}
 keep={5:[(1,6),(3,3),(3,5)],7:[(3,5,14),(3,7,12)]};ncore=0
 for c,i,k,a,b,mat in mother():
  if c not in cs:continue
  data=prices[c]['cores']
  allowed=[] if (c,i)==(7,1) else keep.get(c,[(3,13)] if a==2 else [(1,3,6),(3,5,6)])
  for j,M in enumerate(mat):
   if M not in allowed:
    p=data[f'{i},{k},{j}'];ncol,rhs=refined(c,aux(c)[i],k,M,p);ncore+=1
  assert set(allowed).issubset(mat)
 print('integer split-core prices passed:',ncore,flush=True)
 for c in cs:
  ix,jx,v,b,rows,ncol,tags=rich(c,aux(c)[0])
  ds=[list(range(3))]*4 if c==5 else [[0],[0,1],[0,1],[0,1]] if c==6 else [[0,1]]*4
  def canonical(t,e):
   u=tuple(zip(t,e));return u[int(c==6):]==tuple(sorted(u[int(c==6):]))
  cases={(t,e)for t in product(*ds)for e in product(range(2),repeat=4)if canonical(t,e)}
  for raw in prices[c]['joint']:
   aa=dict(raw);assert aa.get(rows[('h',)],0)>=0;rhs=sum(aa.get(j,0)*w for j,w in enumerate(b));assert rhs<0
   g=[0]*ncol
   for i,j,x in zip(ix,jx,v):g[j]+=aa.get(i,0)*x
   forb={tags[j]for j,v0 in enumerate(g)if v0<0}
   cases={(t,e)for t,e in cases if any((t if tag=='t' else e)[l]==k for tag,l,k in forb)}
  keep5={((0,0,0,0),(0,0,0,0)),((0,0,2,2),(1,1,0,0)),((1,1,2,2),(1,1,1,1)),((1,2,2,2),(1,1,1,1)),((2,2,2,2),(1,1,1,1))}
  assert cases==(keep5 if c==5 else set())
  print('c',c,'joint prices',len(prices[c]['joint']),'surviving joint templates',len(cases))
if __name__=='__main__':verify([int(z)for z in sys.argv[1:]] or [6,7])

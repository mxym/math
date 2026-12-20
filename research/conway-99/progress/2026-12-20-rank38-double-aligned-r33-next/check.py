import json,sys
from itertools import combinations,product
from collections import Counter
from functools import lru_cache
def shell(pi):
 def join(A,i,j): A[i].add(j);A[j].add(i)
 W=[set()for i in range(39)]
 for i,j in combinations(range(3),2):join(W,i,j)
 for i in range(36):
  join(W,3+i,i//12)
  if not i%2:join(W,3+i,4+i)
 for i,p in enumerate(pi):
  for a,b in [(3+i,15+i),(15+i,27+i),(27+i,3+p)]:join(W,a,b)
 A=[{j-3 for j in w if j>=3}for w in W[3:]]
 D=[[12*(i==j)+2-int(3+j in W[3+i])-len(W[3+i]&W[3+j])for j in range(36)]for i in range(36)]
 assert all(D[i][i]==10 for i in range(36))
 return A,D
@lru_cache(None)
def _rawmask(pi):
 A,D=shell(pi);out=[]
 L=[list((a,b)for a,b in combinations(range(12*j,12*j+12),2)if (a^1)!=b)for j in range(3)]
 for tri in product(*L):
  w=tri[0]+tri[1]+tri[2]; pairs=list(combinations(w,2))
  if any(D[i][j]==0 for i,j in pairs):continue
  sums=Counter(w)
  for i in w:sums.update(A[i])
  if max(sums.values())>2:continue
  out.append(w)
 return out
def rref(X):
 X=[[a%7 for a in row]for row in X]; piv=[]
 for j in range(len(X[0])):
  p=len(piv);i=next((i for i in range(p,len(X))if X[i][j]),None)
  if i is None:continue
  X[p],X[i]=X[i],X[p];iv=pow(X[p][j],-1,7);X[p]=[v*iv%7 for v in X[p]]
  for i,row in enumerate(X):
   if i!=p and row[j]:X[i]=[(a-row[j]*b)%7 for a,b in zip(row,X[p])]
  piv.append(j)
  if len(piv)==len(X):break
 return piv
def det(W):
 W=[row[:]for row in W];d=1
 for j in range(len(W)):
  k=next(i for i in range(j,len(W))if W[i][j]%7)
  if j!=k:W[j],W[k]=W[k],W[j];d=-d
  v=W[j][j]%7;d=d*v%7
  for i in range(j+1,len(W)):
   z=W[i][j]*pow(v,-1,7)
   W[i]=[(a-z*b)%7 for a,b in zip(W[i],W[j])]
 return d%7
def gj(v):return next(x for x in v if x%7)
def tau(w,K,b):
 x=sum(K[i]for i in w)-b
 assert x%7==0
 n=x//7
 return n*(n-1)//2
def quota(K,D,b):
 num=sum(K[i]*K[j]*D[i][j]for i in range(36)for j in range(36))-10*(2*b+7)*sum(K)+60*b*(b+7)
 assert num%98==0
 return num//98
def rays(data):
 p=tuple(data['pi']);W,D=shell(p)
 G=[[4+3*(i==j)-int((i<3 and j<3 and i!=j)or(i<3<=j and i==(j-3)//12)or(j<3<=i and j==(i-3)//12)or(min(i,j)>=3 and j-3 in W[i-3]))for j in range(39)]for i in range(39)]
 I=rref(G);disc=det([[G[i][j]for j in I]for i in I])
 H=[[3*(i==j)-int(j in W[i])for j in range(36)]for i in range(36)]+[[int(i//12==j)for i in range(36)]for j in range(3)]
 assert (len(I),disc,36-len(rref(H)))==(33,data['disc'],3),(len(I),disc,36-len(rref(H)))
 print('old regular rank / determinant / harmonic dimension',len(I),disc,3)
 seen=set()
 for i,data_i in enumerate(data['fibers']):
  h=data_i['h'];assert len(h)==36 and all(sum(x*y for x,y in zip(h,row))%7==0 for row in H)
  nh=tuple(x*pow(gj(h),-1,7)%7 for x in h);assert nh not in seen;seen.add(nh)
  L=[w for w in _rawmask(p)if sum(h[a]for a in w)%7==0];proof=data_i['proof'];kind=proof[0]
  print(i,kind,'bank',len(L),end=' ')
  if kind=='ROUND':
   d,b,K=proof[1];assert d==quota(K,D,b)<0
   assert all(tau(w,K,b)>=0 for w in L)
   print('negative exact cost',d)
  elif kind=='PART':
   initial=len(L);closed=False
   pools=[list(combinations(range(12*j,12*j+12),2))for j in range(3)]
   pools=[[p for p in v if p[0]^1!=p[1]]for v in pools];assert list(map(len,pools))==[60]*3
   for (K,b,c),j,record in proof[1]:
    assert not closed and c==quota(K,D,b)
    T=[tau(w,K,b)for w in L];keep=[z<=c for z in T]
    for a in (range(3)if j<0 else [j]):
     mn={pair:100 for pair in pools[a]}
     for w,val in zip(L,T):
      pair=w[2*a:2*a+2];mn[pair]=min(mn[pair],val)
     bound=sum(mn.values())
     if j>=0:assert bound==record>c;closed=True;break
     assert bound<=c
     if bound==c:keep=[ok and val==mn[w[2*a:2*a+2]]for w,val,ok in zip(L,T,keep)]
    if j<0:
     nr=len(L)-sum(keep);assert nr==record,(nr,record);L=[w for ok,w in zip(keep,L)if ok]
   assert closed
   print('final quota',bound,'>',c,'after deleting',initial-len(L))
  elif kind=='STAR':
   print('forward to star checker; expected',proof[1:])
  elif kind=='CERT':
   _,NP,value,upper,weights=proof
   def ctype(w):return tuple(tuple(sorted((h[a],h[b])))for a,b in zip(w[::2],w[1::2]))
   Z=Counter(ctype(w)for w in L)
   def indices(t):
    for k,(a,b)in enumerate(t):yield 49*k+7*a+b
    for k,(i,j) in enumerate(combinations(range(3),2),3):
     for a in t[i]:
      for b in t[j]:yield 49*k+7*a+b
   ts=Counter()
   for k in range(3):
    for a,b in combinations(range(12*k,12*k+12),2):
     if a^1!=b:
      u,v=sorted((h[a],h[b]));ts[49*k+7*u+v]+=1
   for k,(i,j)in enumerate(combinations(range(3),2),3):
    for a in range(12*i,12*i+12):
     for b in range(12*j,12*j+12):ts[49*k+7*h[a]+h[b]]+=D[a][b]
   wt=dict(weights);cost=sum(v*wt.get(k,0)for k,v in ts.items());mx=sum(n*max(0,sum(wt.get(j,0)for j in indices(t)))for t,n in Z.items())
   assert (len(Z),cost,mx)==(NP,value,upper)and cost>mx,(len(Z),cost,mx)
   print('patterns/required/upper',len(Z),cost,mx)
  else:raise ValueError(kind)


 def nz(v):
  f=pow(gj(v),-1,7)
  return tuple(x*f%7 for x in v)
 from itertools import permutations
 T=[nz(v)for v in data['all']]
 assert len(set(T))==57 and all(all(sum(x*y for x,y in zip(v,row))%7==0 for row in H)for v in T)
 N=[[next(y for y in W[i] if y//12==q)for q in range(3)]for i in range(36)]
 maps=[]
 for s in permutations(range(3)):
  for j in range(12):
   M={0:12*s[0]+j};queue=[0];ok=True
   for a in queue:
    for k in range(3):
     u=N[a][k];v=N[M[a]][s[k]]
     if u in M:
      if M[u]!=v:ok=False
     else:M[u]=v;queue.append(u)
   if ok:
    assert len(set(M.values()))==len(M)==36
    maps.append([M[i]for i in range(36)])
 assert list(range(36)) in maps
 assigned=set();blocked=set();stars=[]
 for obj in data['fibers']:
  i=obj['id'];v=nz(obj['h']);assert v==T[i]
  orbit={nz([v[j]for j in m])for m in maps};assert orbit<=set(T)and not(assigned&orbit);assigned|=orbit
  if obj['proof'][0]=='STAR':stars.append(i)
  else:blocked|=orbit
 assert assigned==set(T) and stars==[row[0]for row in data['basis']]
 def line(a,b):return frozenset({b}|{nz(tuple(x+k*y for x,y in zip(a,b)))for k in range(7)})
 planes={line(a,b)for a,b in combinations(T,2)}
 assert len(planes)==57
 # Exact absence of two independent lost directions is proved independently in the companion r33-true35 checker, including any planes not hit by these single directions.
 assert all(len(rref([T[ix]for ix in t]))==3 for t in data['basis']) and sorted(x[0]for x in data['basis'])==stars
 print('shell automorphisms, physical ray orbits, planes hit, star representatives:',len(maps),len(data['fibers']),sum(bool(plane&blocked)for plane in planes),stars)
if __name__=='__main__':rays(json.load(open(sys.argv[1])))

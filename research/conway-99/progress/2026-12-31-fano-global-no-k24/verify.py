from itertools import combinations,permutations,product
from collections import Counter,defaultdict
import sys
V=range(1,8)
sq=[frozenset([a,b]+[7+x for x in V if (x&a).bit_count()%2 and (x&b).bit_count()%2]) for a,b in combinations(V,2)]
edges=[(i,7+y) for i in V for y in V if (i&y).bit_count()%2]
assert len(sq)==21 and len(edges)==28
def normalize(S,cols,swap=False):
 n=len(S);I=[[len(s&t)for t in S]for s in S]
 # switched graph first
 g=[[int(i!=j and I[i][j]>0)^int(swap and (cols[i]>1)!=(cols[j]>1))for j in range(n)]for i in range(n)]
 sig=[(cols[i],tuple(sorted(cols[j]for j in range(n) if g[i][j])))for i in range(n)]
 co=sorted(set(sig));prs=[list(permutations([i for i in range(n)if sig[i]==c]))for c in co]
 key=None;orders=[]
 for pp in product(*prs):
  p=sum(pp,());h=tuple(g[p[j]][p[i]]for j in range(n)for i in range(j))
  if key is None or h<key:key=h;orders=[p]
  elif h==key:orders.append(p)
 return (tuple(sorted(cols)),key),orders
def sub(board,cent,j,sz):
 pool=[]
 for s in sq:
  x=s&cent;t=s&board
  if len(x)<2 and len(t)!=1 or len(x)==2 and t:continue
  if len(x)==1 and ((min(x)>7)!=(min(t)>7)):continue
  col=int(min(t)>7)if not x else 2 if len(x)==2 else (3+int(min(x)>7))
  pool.append((s,col))
 for a in combinations(pool,sz):
  S,C=zip(*a)
  if sum(c>1 for c in C)>(2 if j==1 else 4):continue
  if any(sum(1 for s in S if set(e)<=s)>2 for e in edges):continue
  yield S,C
def div(j):
 cent={1}if j==1 else {1,8}
 blind=[set(a)for a in combinations(range(2,8),3)]if j==1 else [{p,7+q}for p in range(2,8)for q in range(2,8)if not p&1 and not q&1 and not(p&q).bit_count()%2]
 return cent,blind
def rankdet(a):
 a=[list(x)for x in a];n=len(a);r=0;d=1
 for j in range(n):
  k=next((i for i in range(r,n)if a[i][j]%7),None)
  if k is None:continue
  if k!=r:a[r],a[k]=a[k],a[r];d=-d
  z=a[r][j]%7;v=pow(z,-1,7);d=d*z%7
  for i in range(r+1,n):
   t=a[i][j]*v%7
   if t:a[i]=[(x-t*y)%7 for x,y in zip(a[i],a[r])]
  r+=1
 return r,d%7
def pairdom(sa,sb,wa,wb,fixed):
 n=len(sa);cc=[1 if fixed&s else -1 for s in sa]
 D=[]
 for i in range(n):
  for j in range(i):
   a=sa[i]&sa[j];b=sb[i]&sb[j]
   if bool(a)!=(bool(b)^(cc[i]!=cc[j])):return
   # identify physical shared anchor points; all other 2 sides are disjoint.
   if (fixed&a)!=(fixed&b):return
   U=len(a)+len(b)-len(a&fixed)
   if U>2:return
   # if both points known in one axis light or blind, they must form an edge.
   if U==2:
    if len(a&wa)and len(b-fixed)or len(b&wb)and len(a-fixed):return
    if len(a)==2 and not (sum(z<=7 for z in a)==1):return
    if len(b)==2 and not (sum(z<=7 for z in b)==1):return
   D.append(([2]if U==2 else [1,2]) if a else([-2]if U==2 else[-1,-2]))
 return tuple(tuple(t)for t in D)
def private(S):
 a,b=sorted(s for s in S if s<=7);u,v=sorted(s-7 for s in S if s>7);return {a^b,7+(u^v)}
def rootcls(S,x,sg=1):
 if x in S:return int((x<=7)!=(sg>0))
 return 2 if x in private(S)else 3
def pop(j,s):
 a=s;b=s^(j<0);m=[[0]*4 for _ in range(4)]
 if abs(j)==4:
  m[0][int(j<0)]=2;m[1][int(j>0)]=2
  m[0][2]=m[1][2]=m[2][0]=m[2][1]=1;m[2][2]=5
 elif abs(j)==2:
  m[0][int(j<0)]=1;m[1][int(j>0)]=1
  m[0][2]=m[1][2]=m[2][0]=m[2][1]=1;m[2][2]=2
 else:m[a][b]=1;m[a][2]=m[2][b]=m[2][2]=3
 for u,t in enumerate([7,7,15]):m[u][3]=t-sum(m[u]);m[3][u]=t-sum(row[u]for row in m)
 m[3][3]=70-sum(m[3]);return m
def sized(A,B,j):
 c=Counter(zip(A,B))
 return any(all(v<=m[s][t]for (s,t),v in c.items())for m in [pop(j,0),pop(j,1)])
def joint(sa,sb,wa,wb,fixed,j,D):
 n=len(sa);ss=[1 if s&fixed else -1 for s in sa];x=range(1,15);xx=[p for p in x if p not in fixed]
 v=[tuple([rootcls(s,p)for p in x]+[rootcls(t,p,z)for p in xx])for s,t,z in zip(sa,sb,ss)]
 if any(any(rootcls(s,p)!=rootcls(t,p,z)for p in fixed)for s,t,z in zip(sa,sb,ss)):return
 F=[int(p>7)for p in x]+[2 if p in wb else 3 for p in xx];H=[int(p>7)if p in fixed else 2 if p in wa else 3 for p in x]+[int(p>7)for p in xx]
 if not sized(F,H,j):return
 if any(not sized(f,F,4)or not sized(f,H,4*z)for f,z in zip(v,ss)):return
 Q=[]
 for i in range(n):
  for k in range(i):
   q=tuple(jj for jj in D[i*(i-1)//2+k]if sized(v[k],v[i],jj))
   if not q:return
   Q.append(q)
 return tuple(Q)
def bb(x,y):
 return x<=7<y and (x&(y-7)).bit_count()%2==1 or y<=7<x and (y&(x-7)).bit_count()%2==1
cap=((0,4,0,10),(4,0,0,10),(0,0,0,14),(1,1,3,9))
def graphs(obj):
 ai,bi,w,wt,j,G=obj;w=set(w);wt=set(wt);a=[sq[i]for i in ai];b=[sq[i]for i in bi];fixed,B=div(j)
 xx=[i for i in range(1,15)if i not in fixed];L=14+len(xx);n=len(a)
 hidx={x:(x-1 if x in fixed else 14+xx.index(x))for x in range(1,15)}
 f=[int(x>7)for x in range(1,15)]+[2 if x in wt else 3 for x in xx];h=[int(x>7)if x in fixed else 2 if x in w else 3 for x in range(1,15)]+[int(x>7) for x in xx]
 z=[[rootcls(s,x)for x in range(1,15)]+[rootcls(t,x,1 if s&fixed else -1)for x in xx]for s,t in zip(a,b)]
 fields=[f,h]+z
 M0=[0]*L;must=[0]*L;no=[0]*L
 def put(B,x,y):B[x]|=1<<y;B[y]|=1<<x
 for x,y in combinations(range(1,15),2):
  for a0,b0 in [(x-1,y-1),(hidx[x],hidx[y])]:put(M0 if bb(x,y)else no,a0,b0)
 for x,y in combinations(range(L),2):
  if any(cap[C[x]][C[y]]==0 for C in fields):put(no,x,y)
 for i,C in enumerate(z):
  for k,P in enumerate(z[:i]):
   v=[ii for ii in range(L)if C[ii]<2 and P[ii]<2]
   if len(v)==2:put(must,*v)
 for i in range(L):
  if (M0[i]|must[i])&no[i]:return [],[],fields
  M0[i]|=must[i]
 cl=[[sum(1<<k for k,t in enumerate(C)if t==z)for z in range(4)]for C in fields]
 masks=[[((1<<L)-1)for s in range(x)]for x in range(L)]
 for x in range(L):
  for y in range(x):
   for C,cl0 in zip(fields,cl):
    if C[x]==C[y]and C[x]<2:masks[x][y]&=cl0[1-C[x]]
 rules=[[(m,u)for C,cs in zip(fields,cl) for m,u in zip(cs,cap[C[x]])if u<m.bit_count()]for x in range(L)]
 def ok(M):
  for x,B in enumerate(M):
   if any((m&B).bit_count()>u for m,u in rules[x]):return False
   for y,mask in enumerate(masks[x]):
    z=B&M[y]
    if z&~mask or z.bit_count()>2-(B>>y&1):return False
  return True
 if not ok(M0):return [],[],fields
 groups=[]
 for s,t in product(range(2),repeat=2):
  E=[x-1 for x in xx if f[x-1]==s and h[x-1]==3 and not any(M0[x-1]>>hidx[k]&1 for k in range(1,15)if int(k>7)==t)]
  T=[hidx[x]for x in xx if h[hidx[x]]==t and f[hidx[x]]==3 and not any(M0[hidx[x]]>>(k-1)&1 for k in range(1,15)if int(k>7)==s)]
  if len(E)!=len(T):return [],[],fields
  pp=[list(zip(E,p))for p in permutations(T)if all(not(no[x]>>y&1)for x,y in zip(E,p))]
  if not pp:return [],[],fields
  groups.append(pp)
 rooms=[]
 def rec(i,m):
  if i==len(groups):rooms.append(m);return
  for es in groups[i]:
   v=m[:]
   for x,y in es:put(v,x,y)
   if ok(v):rec(i+1,v)
 rec(0,M0)
 return [len(t)for t in groups],rooms,fields
def main(j,n):
 cent,B=div(j);A={};H=defaultdict(list);D=[]
 # configurations quotient binary automorphisms that fix central roots/shore. Avoid brute repeated isomorphic seven-systems by restricting blind configurations under the same group.
 Bsym=set(); L=range(1,8)
 for aa in permutations(L,3):
  if aa[0]^aa[1]==aa[2]:continue
  g=[(aa[0]if u&1 else 0)^(aa[1]if u&2 else 0)^(aa[2]if u&4 else 0)for u in range(8)]
  if g[1]!=1:continue
  h=[next(v for v in range(8)if all(((v&g[t]).bit_count()-(u&t).bit_count())%2==0 for t in (1,2,4)))for u in range(8)]
  if j==2 and h[1]!=1:continue
  Bsym.add(tuple(g[1:]+[7+t for t in h[1:]]))
 seen=set();cols=Counter()
 for w in B:
  for s,c in sub(w,cent,j,n):
   objects=(tuple(sorted(w)),tuple(sorted(sq.index(z)for z in s)))
   if objects in seen:continue
   for p in Bsym:
    wp=tuple(sorted(p[t-1]for t in w));sp=tuple(sorted(sq.index(frozenset(p[t-1]for t in z))for z in s))
    seen.add((wp,sp))
   (k,ps),(l,pp)=[normalize(s,c,t)for t in [False,True]]
   A.setdefault(k,[]).append((s,ps,w));H[l].append((s,pp,w))
   cols[tuple(sorted(c))]+=1
 common=set(A)&set(H);hist=Counter();ds=set();raw=final=0;unsigned=[]
 for K in common:
  for S,ps,w in A[K]:
   p=ps[0];sa=[S[i]for i in p]
   for T,pt,wt in H[K]:
    for q in pt:
     sb=[T[i]for i in q];d=pairdom(sa,sb,w,wt,cent);d=joint(sa,sb,w,wt,cent,j,d)if d else None;hist[d is not None]+=1
     if d is not None:
      sig=tuple(1 if s&cent else -1 for s in sa);ds.add((sig,d))
      obj=[[sq.index(s)for s in sa],[sq.index(t)for t in sb],sorted(w),sorted(wt),j,[]]
      _,rooms,_=graphs(obj);raw+=len(rooms)
      if not rooms:continue
      assert j==2
      # The union is a necessary physical board, not an existence claim. All its available signed Grams must still pass the six-dimensional F7 test.
      signed=0
      for v in product(*d):
       M=[[0]*n for i in range(n)]
       for i in range(n):
        M[i][i]=-32*sig[i]*pow(j,-1,7)%7
        for k0 in range(i):M[i][k0]=M[k0][i]=(v[i*(i-1)//2+k0]-16*(sig[i]+sig[k0])*pow(j,-1,7))%7
       r,det=rankdet(M)
       if r==n and det in (1,2,4):continue
       signed+=1
      unsigned.append((len(rooms),signed));final+=len(rooms)*signed
 counts=sum(map(len,A.values())),len(A),len(common),hist[False],hist[True],raw,final
 assert counts=={1:(402,39,39,12778,210,0,0),2:(647,189,75,2530,13,43,0)}[j],counts
 assert sorted(unsigned)==([] if j==1 else [(8,0),(35,0)])
 print("PASS",j,counts,"remaining purely physical boards and allowed finite assignments:",sorted(unsigned),flush=True)
if __name__=='__main__':
 main(1,4);main(2,4)
 print("PASS no K2,4 in the entire rank-38 Fano four-contact graph")

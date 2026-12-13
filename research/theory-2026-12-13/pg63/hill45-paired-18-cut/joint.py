"""Two 45-point subcaps along a common 18-cut, with actual chart gluing."""
from pathlib import Path
import json
import sys
from verify import *
pin={
 'verify.py':'f0161da4ef789d1b2bea61695044790461225a52f9ed06ba675f2ab9abfb8c32',
 'verify.log':'9c2e7028a26803e7de3524a1a410cd719ebec75af454dbbb527e0b755417a333',
 'delete.cpp':'dae95de9124503a62c5a7f1485eae31e508478b20c10097697b58742b5aa716a'}
for name,h in pin.items():assert sha256(Path(name).read_bytes()).hexdigest()==h
if sys.argv[1:]==['--full']:
 assert subprocess.check_output([sys.executable,'-B','-S','verify.py'])==Path('verify.log').read_bytes()
else:assert not sys.argv[1:]

V5=list(product(range(3),repeat=5))
def vadd(x,y,k=1):return tuple((a+k*b)%3 for a,b in zip(x,y))
def sc(k,x):return tuple(k*a%3 for a in x)
def chart(j):
 p=P[j];h=p.index(1); strip=lambda x:x[:h]+x[h+1:]
 D={norm(strip(x))for x in Hill if not dot(x,p)}
 A={strip(sc(dot(x,p),x))for x in Hill if dot(x,p)}
 N=[[x for x in D if not dot(x,y)]for y in V5 if any(y) and y==norm(y)]
 assert len(D)==20 and len(A)==36 and max(map(len,N))==8
 pairs=[tuple(x)for x in N if len(x)==2]
 mate={x:y for p in pairs for x,y in (p,p[::-1])}
 assert len(pairs)==10 and set(mate)==D
 return D,A,mate
def r5(A):return rank([x+(0,)for x in A])
def span(B):
 T={(0,)*5:()}
 for v in B:
  T={vadd(w,v,k):c+(k,)for w,c in T.items()for k in range(3)}
 return T
def lin(B,c):
 z=(0,)*5
 for v,i in zip(B,c):
  if i:z=vadd(z,v,i)
 return z
def order(D,mate):
 B=[];plan=[];seen=set()
 while len(B)<5:
  choices=[]
  for x in D-seen:
   T=span(B+[x]);inside=D&T.keys()
   choices.append((int(mate[x]in seen),len(inside),x))
  _,__,x=max(choices);B.append(x);T=span(B);inside=D&T.keys()
  plan.append((x,{z:T[z]for z in sorted(inside-seen)if z!=x}));seen=inside
 return B,plan
def maps(src,dst):
 D,A,mate=chart(src);E,C,pair=chart(dst)
 B,plan=order(D,mate)
 trials=[0]*5
 def extend(images,seen):
  l=len(images)
  if l==5:
   assert len(seen)==20 and set(seen.values())==E
   yield images
   return
  x,fresh=plan[l];used=set(seen.values())
  cand=[pair[seen[mate[x]]]]if mate[x]in seen else sorted(E-used)
  for y in cand:
   for sign in ([1,2]if l else [1]):
    trials[l]+=1
    S=images+[sc(sign,y)]
    hold=dict(seen);hold[x]=y
    for z,t in fresh.items():
     u=lin(S,t)
     if not any(u):break
     u=norm(u)
     if u not in E or u in hold.values()or (mate[z]in hold and pair[u]!=hold[mate[z]]):break
     hold[z]=u
    else:
     if r5(S)==len(S):yield from extend(S,hold)
 T=span(B)
 translates={frozenset(vadd(c,w,k)for w in C):(k,c)for c in V5 for k in (1,2)}
 tested=[]
 for S in extend([],{}):
  img=frozenset(lin(S,T[x])for x in A)
  M=tuple(zip(*(lin(S,T[x])for x in V5 if sum(x)==1)))
  M=tuple(v[::-1]for v in M)
  assert r5(M)==5 and {norm(matmul(M,x))for x in D}==E
  assert img==frozenset(matmul(M,x)for x in A)
  t,u=translates[img]
  assert img=={vadd(u,x,t)for x in C}
  tested.append((M,t,u))
 print('MAP',src,dst,trials,len(tested),sha256(repr(tested).encode()).hexdigest(),flush=True)
 assert len({M for M,t,u in tested})==len(tested)
 return tested

add=vadd
def physical(j,i,k,masks):
 p=P[j];r=p.index(1)
 strip=lambda x:x[:r]+x[r+1:]
 K={norm(strip(x))for h,x in enumerate(Hill)if h not in [i,k]and not dot(x,p)}
 D={norm(strip(x))for h,x in enumerate(Hill)if not dot(x,p)}
 A=[strip(sc(dot(x,p),x))if dot(x,p) else None for x in Hill]
 U=[[x for h,x in enumerate(A)if x and not (m>>h&1)]for m in masks]
 assert len(K)==18 and len(D)==20 and all(len(X)==27 for X in U)
 return K,D,U
def exact(X,K,goal):
 X=sorted(X);D={x:i for i,x in enumerate(X)}
 n=len(X);a=(1<<n)-1
 edges=[sum(1<<j for j,y in enumerate(X)if x!=y and norm(add(y,x,-1))in K)for x in X]
 thirds=[[1<<D.get(sc(2,add(x,y)),n)for y in X]for x in X]
 stats=[0]
 def search(pool,n,adj):
  if not n:return ()
  if pool.bit_count()<n:return None
  stats[0]+=1
  if stats[0]>50000:raise ValueError('limit',goal)
  pick=-1;deg=-1;c=0;left=pool
  while left:
   avail=left;c+=1
   while avail:
    b=avail&-avail;j=b.bit_length()-1
    left-=b;avail&=left&adj[j]
    val=(pool&adj[j]).bit_count()
    if val>deg:pick=j;deg=val
  if c<n:return None
  left=pool^(1<<pick)
  rest=left&~adj[pick]
  if rest.bit_count()>=n-1:
   u=rest;copy=adj[:]
   while u:
    b=u&-u;u-=b;i=b.bit_length()-1;copy[i]|=thirds[pick][i]
   res=search(rest,n-1,copy)
   if res!=None:return res+(pick,)
  return search(left,n,adj)
 ret=search(a,goal,edges)
 return ret,stats[0]
V=set(product(range(3),repeat=5))
def reps():
 M=[]
 for l in open('verify.log'):
  if l.startswith('ROW '):M.append(int(l.split()[1]))
  if l.startswith('REP '):
   j,i,k=map(int,l.split()[1:4]);yield (j,i,k),M
   M=[]

def graph(A,B,K):
 C=sorted(V-{add(a,b)for a in A for b in B});Z=sorted(V-{add(a,b,-1)for a in A for b in B})
 s,t=set(A),set(B);X=C+Z;n=len(X);k=len(C)
 edges=[0]*n
 for i,x in enumerate(X):
  for j in range(i):
   y=X[j]
   if (sc(2,add(x,y))in s or add(x,y,-1)in t)if j<k<=i else norm(add(x,y,-1))in K:
    edges[i]|=1<<j;edges[j]|=1<<i
 left=(1<<n)-1;cl=[]
 while left:
  q=left;cl.append([])
  while q:
   h=q&-q;cl[-1].append(h.bit_length()-1);left^=h;q&=left&edges[h.bit_length()-1]
 return C,Z,cl

def certify():
 rows=cover(G)
 inputrows=list(reps())
 assert [k for k,v in rows]==[key for key,M in inputrows]
 ids=sorted({k[0]for k,v in rows})
 assert ids==[0,2,8]
 tables={(i,j):maps(i,j)for i in ids for j in ids}
 assert [[len(tables[i,j])for j in ids]for i in ids]==[[160,160,0],[160,160,0],[0,0,720]]
 gluing={}
 for key,L in inputrows:
  K,D,U=physical(*key,L)
  pts={norm(x)for x in V if any(x)}
  blocked=K|{norm(add(x,y,k))for x,y in combinations(K,2)for k in (1,2)}
  normals=[p for p in pts if sum(dot(p,t)==0 for t in K)==8]
  spare={x for x in pts-blocked if all(dot(p,x)for p in normals)}
  assert spare==D-K and D==chart(key[0])[0]
  assert all(sum(dot(p,t)==0 for t in K)<=8 for p in pts)
  gl=[]
  for src,J in inputrows:
   K2,D2,U2=physical(*src,J)
   for M,t,u in tables[src[0],key[0]]:
    if {norm(matmul(M,x))for x in K2}!=K:continue
    perm=[]
    for A in U2:
     B={sc(t,vadd(matmul(M,x),u,-1))for x in A}
     idx,=[j for j,row in enumerate(U)if B==set(row)]
     perm.append(idx)
    assert sorted(perm)==list(range(len(U)))
    gl.append((src,perm))
  assert gl
  print('GLUE',key,len(gl),sha256(repr(gl).encode()).hexdigest())
  gluing[key]=gl
 return inputrows
def check_projection(A,B,K,C,Z,cl):
 assert sorted(i for Q in cl for i in Q)==list(range(len(C)+len(Z)))
 base={norm(v+(0,0))for v in K}|{norm(v+d)for x,d in [(A,(1,0)),(B,(0,1))]for v in x}
 rays=[(1,1),(1,2)]
 pool=[norm(x+d)for X,d in zip((C,Z),rays)for x in X]
 blocked={norm(add(x,y,i))for x,y in combinations(base,2)for i in (1,2)}
 assert len(base)==72 and not blocked&base
 target={norm(v+d)for d in rays for v in V}-blocked
 assert set(pool)==target and len(pool)==len(target)
 for Q in cl:
  for i,j in combinations(Q,2):
   assert any(norm(add(pool[i],pool[j],s))in base for s in (1,2))
def solve():
 inputs=certify()
 total=Counter();nodes=0;yes=Counter();rec=[];witness={}
 for key,M in inputs:
  K,D,U=physical(*key,M)
  sub=Counter()
  for i,A in enumerate(U):
   for j,B in enumerate(U):
    C,Z,cl=graph(A,B,K)
    assert len(cl)<=42
    if i==0 and j==0:check_projection(A,B,K,C,Z,cl)
    bits=[]
    for n in (17,18):
     pos,count=exact(C,K,n);nodes+=count;bits.append(pos!=None)
     if pos!=None:
      Y=[C[h]for h in pos]
      assert len(set(Y))==n and all(norm(add(x,y,-1))not in K for x,y in combinations(Y,2))
      assert all(any(add(add(x,y),z))for x,y,z in combinations(Y,3))
      if n not in witness:witness[n]=(key,i,j,Y)
    assert not bits[1]or bits[0]
    label=sum(bits);yes[label]+=1
    sub[len(cl)]+=1
    rec.append([key,i,j,len(C),len(Z),label,cl])
  total.update(sub)
  print('HIST',key,len(U)**2,sorted(sub.items()),flush=True)
 print('TOTAL',sum(total.values()),sorted(total.items()))
 print('SINGLE 17fail / 17only / 18pass',sorted(yes.items()),'NODES',nodes)
 for k,v in witness.items():print('WITNESS',k,*v)
 assert len(rec)==652 and max(total)<=42
 data=(json.dumps(rec,separators=(',',':'))+'\n').encode()
 Path('cliques.generated').write_bytes(data)
 print('CLIQUES',len(data),sha256(data).hexdigest())
 print('PASS')
if __name__=='__main__':solve()

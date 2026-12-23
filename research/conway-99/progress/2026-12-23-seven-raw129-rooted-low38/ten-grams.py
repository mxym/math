import itertools,collections
# canonical compact connected weighted simple graph, edge-weights positive ≤8
def enc(a):
 n=len(a)
 def refine(part):
  while True:
   new=[]
   for cell in part:
    d={}
    for v in cell:
     sig=tuple(tuple(sorted(a[v][w]for w in cc))for cc in part)
     d.setdefault(sig,[]).append(v)
    new+=list(map(list,(d[k]for k in sorted(d))))
   if len(new)==len(part):return new
   part=new
 def explore(pp):
  pp=refine(pp)
  if len(pp)==n:
   pi=[p[0]for p in pp];return tuple(a[pi[i]][pi[j]]for i in range(n)for j in range(i))
  k=min((i for i,v in enumerate(pp)if len(v)>1),key=lambda j:len(pp[j]));cc=pp[k];out=[];done=[]
  for v in cc:
   if any(all(a[v][i]==a[w][i] for i in range(n)if i not in (v,w))for w in done):continue
   done.append(v);out.append(explore(pp[:k]+[[v],[w for w in cc if w!=v]]+pp[k+1:]))
  return min(out)
 return explore([list(range(n))])
def dec(n,key):
 a=[[0]*n for i in range(n)];ii=iter(key)
 for i in range(n):
  for j in range(i):a[i][j]=a[j][i]=next(ii)
 return a
# Add one unit of weight to an existing pair or a new vertex attached to an existing vertex.
lev={(1,())};allc=[(1,0,())]
for e in range(1,9):
 out=set()
 for n,key in lev:
  a=dec(n,key)
  for v in range(n):
   for w in range(v):
    a[v][w]+=1;a[w][v]+=1;out.add((n,enc(a)));a[v][w]-=1;a[w][v]-=1
   z=[r+[0]for r in a]+[[0]*(n+1)];z[v][-1]=z[-1][v]=1;out.add((n+1,enc(z)))
 lev=out;allc+=[(n,e,k)for n,k in out];print('lev',e,len(out),flush=True)
def rk(a):
 b=[row[:]for row in a];n=len(b);m=len(b[0])if n else 0;r=0
 for i in range(m):
  zi=next((j for j in range(r,n)if b[j][i]%7),None)
  if zi is None:continue
  b[zi],b[r]=b[r],b[zi];v=pow(int(b[r][i])%7,-1,7);b[r]=[x*v%7 for x in b[r]]
  for j in range(r+1,n):
   w=b[j][i]%7
   if w:b[j]=[(x-w*y)%7 for x,y in zip(b[j],b[r])]
  r+=1
 return r
comps=[]
for n,e,ky in sorted(allc):
 a=dec(n,ky)
 for i in range(n):a[i][i]=1
 R=rk(a);tw=[(i,j)for i in range(n)for j in range(i)if all((a[i][v]-a[j][v])%7==0 for v in range(n))]
 comps.append((n,e,ky,R,tw))
stats=collections.Counter(); rank4=[];ct=0
def recur(ix,seq,n,e,r,t):
 if n==10:
  if r<=6:
   stats[r,len(t),e]+=1
   assert t
   assert all(w<=7 for c in seq for w in c[2])
   if r<=4:
    rank4.append([(c[0],c[2])for c in seq])
   else:assert r in (5,6)
  return
 for j in range(ix,len(comps)):
  c=comps[j];v,w,ky,R,tw=c
  if n+v>10:break
  if e+w<=8 and r+R<=6 and 10-n-v>=max(0,4-(n+v-r-R)):recur(j,seq+[c],n+v,e+w,r+R,t+tw)
recur(0,[],0,0,0,[])
print('rank cases',sorted((r,sum(v for (rr,t,e),v in stats.items()if rr==r)) for r in {q[0]for q in stats}))
assert rank4==[[(2,(1,)),(2,(1,)),(3,(1,1,1)),(3,(1,1,1))]]
print('PASS',sum(stats.values()),'all have a pair of identical Gram rows')

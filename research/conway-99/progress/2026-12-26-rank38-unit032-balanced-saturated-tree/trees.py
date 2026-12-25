def key(g):
 def code(r,p):return '('+''.join(sorted(code(i,r) for i in g[r]if i!=p))+')'
 return min(code(i,-1)for i in range(len(g)))
def gen():
 t=[((),)]
 for n in range(1,10):
  d={}
  for g in t:
   for i in range(n):
    h=list(g)+[(i,)];h[i]=g[i]+(n,);h=tuple(h);d[key(h)]=h
  t=[d[k] for k in sorted(d)]
 assert len(t)==106
 ans=[]
 for G in t:
  ds=[]
  for i in range(10):
   a=[-1]*10;a[i]=0;q=[i]
   for v in q:
    for x in G[v]:
     if a[x]<0:a[x]=a[v]+1;q.append(x)
   ds.append(a)
  if sum(x%2 for x in ds[0])!=5:continue
  E=[(p,q)for p in range(10)if ds[0][p]%2==0 for q in G[p]]
  assert len(E)==9
  T=[]
  for i,(p,q)in enumerate(E):
   T.append(sum(1<<j for j,(a,b)in enumerate(E)if j!=i and ds[p][a]<ds[p][b]))
  assert all(x.bit_count()==4 for x in T)
  ans.append((key(G),max(max(ds0) for ds0 in ds),T))
 return ans
if __name__=='__main__':
 A=gen();print(len(A))
 for k,d,t in A:print(k,d,*t)

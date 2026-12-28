import itertools,runpy
from pathlib import Path
g=runpy.run_path(str(Path(__file__).with_name('census.py')));G=g['G'];Z=g['Z'];R=g['R'];ids=g['ids']
def gen(c,h,A,st):
 B,ms,ps,rs,ret=st;N=28;Y=[[(2 if i==0 else -2 if i==1 else ((Z[t]-(t in(3,4))+(t in(5,6)))//2))-f[i]for i,t in enumerate(B)]for f in(c[2]+(0,)*12,h[2][:4]+(0,)*12+h[2][4:])]
 bad=[sum(1<<j for j in range(N)if i!=j and (A[i]&A[j]).bit_count()==2-(A[i]>>j&1))for i in range(N)]
 def pools(t,cap=3):
  s=1 if t==7 else -1
  ch=[]
  for u,m in ret:
   if u!=t or any(bad[i]&m for i in ids(m))or any((z&m).bit_count()>2-(m>>i&1)for i,z in enumerate(A)):continue
   # each Y already has two known same-arm own edges, so at most one extra is possible per direction/shore
   if any(sum(y[i]==s for i in ids(m))>cap-2 for y in Y):continue
   if any(B[i]!=9 and (A[i]&ms[t]).bit_count()==R[B[i]][t]for i in ids(m)):continue
   ch.append(m)
  req={i:R[v][t]-(z&ms[t]).bit_count()for i,(v,z)in enumerate(zip(B,A))if v!=9};out=[]
  for x,y in itertools.combinations_with_replacement(ch,2):
   if (x&y).bit_count()>2:continue
   if any(((x>>i)&1)+((y>>i)&1)!=n for i,n in req.items()):continue
   if any(x>>i&x>>j&y>>i&y>>j&1 and (A[i]&A[j]).bit_count()>=1-(A[i]>>j&1) for i,j in itertools.combinations(ids(x&y),2)):continue
   if any(sum((x>>i&1)+(y>>i&1)for i,z in enumerate(Yi)if z==s)>cap-2 for Yi in Y):continue
   out.append((x,y))
  return ch,out
 a,aa=pools(7);b,bb=pools(8);ct=0;out=[]
 for P,M,swap in itertools.product(aa,bb,(0,1)):
  masks=P+M;h1=list(A)+list(masks)
  for i,m in enumerate(masks):
   for v in ids(m):h1[v]|=1<<(28+i)
  for z in range(2):u=28+z;v=30+(z^swap);h1[u]|=1<<v;h1[v]|=1<<u
  if any((v&w).bit_count()>2-(v>>j&1)for i,v in enumerate(h1)for j,w in enumerate(h1)if j>i):continue
  ct+=1;out.append(h1)
 return (len(a),len(b),len(aa),len(bb),ct),out

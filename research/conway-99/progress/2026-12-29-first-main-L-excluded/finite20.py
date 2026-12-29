from itertools import combinations,permutations,product
from functools import reduce,lru_cache
from math import gcd,comb
def inv(m):
 r=len(m);Z=[[x%7 for x in a]+[int(i==j) for j in range(r)]for i,a in enumerate(m)];det=1
 for j in range(r):
  h=next((i for i in range(j,r) if Z[i][j]),None)
  if h is None:return None,0
  if h!=j:Z[j],Z[h]=Z[h],Z[j];det=-det
  v=Z[j][j];det=det*v%7;Z[j]=[x*pow(v,-1,7)%7 for x in Z[j]]
  for i in range(r):
   if i!=j and Z[i][j]:
    v=Z[i][j];Z[i]=[(x-v*y)%7 for x,y in zip(Z[i],Z[j])]
 return [x[r:]for x in Z],det
def dt(a,b):return sum(x*y for x,y in zip(a,b))
def boards(r):
 ps=list(combinations(range(r),2));perm=list(permutations(range(r)));seen=set()
 for lab in product(*[(2,3) if i==0 else (2,-2,3,-3)for i,j in ps]):
  if lab in seen:continue
  M=[[6*int(i==j) for j in range(r)]for i in range(r)]
  for (i,j),x in zip(ps,lab):M[i][j]=M[j][i]=x
  for pi in perm:
   s=[1]+[1 if M[pi[0]][k]>0 else -1 for k in pi[1:]]
   seen.add(tuple(s[i]*s[j]*M[pi[i]][pi[j]]for i,j in ps))
  B,d=inv(M)
  if d and (r<5 or d in (3,5,6)):yield B, M, sum(abs(x)==3 for x in lab)
@lru_cache(None)
def table():
 lo=[999]*26;hi=[-1]*26;lo[0]=hi[0]=0;ranks=[];counts=[]
 for r in range(1,6):
  top=0;num=0
  for B,M,h in boards(r):
   num+=1;rows=[]
   for v in product((2,3),*[(2,3,-2,-3)]*(r-1)):
    w=tuple(dt(a,v)%7 for a in B)
    if dt(v,w)%7==6:rows.append((v,w))
   N=len(rows);adj=[];bad=[];pbad=[]
   for v,w in rows:
    vals=[dt(w,q)%7 for q,_ in rows]
    adj.append(sum(1<<i for i,x in enumerate(vals)if x in (2,3,4,5)))
    bad.append(sum(1<<i for i,x in enumerate(vals)if x in (3,4)))
    pbad.append(sum(abs(x)==3 for x in v))
   def visit(n,b,t,accept):
    nonlocal top
    if n>top:top=n
    if b<lo[n]:lo[n]=b
    if b>hi[n]:hi[n]=b
    while accept:
     v=accept&-accept;i=v.bit_length()-1;accept-=v
     visit(n+1,b+pbad[i]+(bad[i]&t).bit_count(),t|v,accept&adj[i])
   visit(r,h,0,(1<<N)-1)
  counts.append(num);ranks.append(top)
 assert counts==[1,2,7,40,275] and ranks==[1,3,7,12,20]
 assert lo[:21]==[0,0,0,0,0,0,0,0,0,0,0,7,11,15,19,35,61,76,96,108,120]
 assert hi[:21]==[0,0,1,3,6,10,15,21,26,33,41,49,58,53,61,70,78,87,97,108,120]
 P={(n,b,comb(n,2))for n in range(21)for b in (lo[n],hi[n])}
 assert all(7*(t-b)<=36*n for n,b,t in P)
 return P
def facets(pts):
 P=list(pts);fs=set()
 for x,y,z in combinations(P,3):
  v=[i-j for i,j in zip(x,y)];w=[i-j for i,j in zip(x,z)];f=[v[(i+1)%3]*w[(i+2)%3]-v[(i+2)%3]*w[(i+1)%3]for i in range(3)];d=reduce(gcd,f)
  if d==0:continue
  f=[i//d for i in f];f.append(-sum(i*j for i,j in zip(f,x))); vals=[sum(a*b for a,b in zip(f,t))+f[-1]for t in P];mi,ma=min(vals),max(vals)
  if mi==0 or ma==0:fs.add(tuple(i*(1 if mi==0 else -1)for i in f))
 return sorted(fs)

if __name__=='__main__':print('PASS all twenty-one levels, 325 nonsingular pivot orbits, 20 maximum, faces',len(facets(table())))

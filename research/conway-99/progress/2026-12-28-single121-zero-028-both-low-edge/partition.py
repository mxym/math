"""Exact signed-shore price on the 23 named singleton cells and five residual role cells."""
from itertools import combinations,combinations_with_replacement,product
from functools import lru_cache
R=((0,1,1,6,6,0,0,0,0,0),(1,0,1,0,0,6,6,0,0,0),(1,1,0,0,0,0,0,0,0,12),(1,0,0,0,1,0,1,0,1,10),(1,0,0,1,0,1,0,1,0,10),(0,1,0,0,1,0,1,0,1,10),(0,1,0,1,0,1,0,1,0,10),(0,0,0,0,2,0,2,0,2,8),(0,0,0,2,0,2,0,2,0,8))
Z=(0,0,0,1,-1,1,-1,2,-2,0);TOTAL=(1,1,1,6,6,6,6,3,3,66);G=(3,4,5,6,9)
AA=tuple(combinations(range(28),2));BB=tuple(combinations_with_replacement(range(28),2))
def bits(m):
 while m:t=m&-m;yield t.bit_length()-1;m^=t
def columns(line,ordinary_masks):
 s,k,*rows=line.split();A=tuple(map(int,rows));b=tuple(map(int,s))+(7,7,7,8,8,8,2);assert len(A)==23
 p=b.index(0);q=b.index(1);roles=b+G;sizes=(1,)*23+tuple(TOTAL[t]-b.count(t)for t in G)
 hms=tuple(sum(1<<i for i,r in enumerate(b) if r==t)for t in range(10))
 fv=[1]*8+[-1]*8+[0]*12
 def field(sg,i,t):
  d=(3 if i==p else -((A[i]>>p&1)if i<23 else t in(3,4)))-(3 if i==q else -((A[i]>>q&1)if i<23 else t in(5,6)))
  assert (sg*Z[t]+d)%2==0;return (sg*Z[t]+d)//2-fv[i]
 Y=tuple(tuple(field(sg,i,t)for i,t in enumerate(roles))for sg in(1,-1))
 def realize(i,t,m):
  cnt=tuple((m&a).bit_count()for a in hms); c=cnt[2];h=2-c;e,d=cnt[7:9]
  plans=[R[t]]if t!=9 else [(0,0,c,u,h-u,v,h-v,e,d,10+c-e-d)for u in range(h+1)for v in (h+d-e-u,)if 0<=v<=h]
  for plan in plans:
   if any(n>p for n,p in zip(cnt,plan)):continue
   ds=tuple((j,1)for j in bits(m))+tuple((j,v)for j,r in enumerate(G,23)for v in (plan[r]-cnt[r],)if v)
   assert sum(v for _,v in ds)==14
   pp=tuple(sum(n for h,n in ds if y[h]==sg)for y in Y for sg in(1,-1))
   if any(pp[2*w]-pp[2*w+1]!=-4*Y[w][i] or min(pp[2*w:2*w+2])>5 for w in range(2)):continue
   yield i,ds,tuple(pp[2*w+(sg<0)] if Y[w][i]==sg else 0 for w in range(2)for sg in(1,-1))
 out=[]
 for i,r in enumerate(b):out.extend(realize(i,r,A[i]))
 bad=tuple(sum(1<<j for j in range(23) if j!=i and (A[i]&A[j]).bit_count()>=2-(A[i]>>j&1))for i in range(23))
 allm=[m for m in ordinary_masks if not any(bad[i]&m for i in bits(m))]
 for i,t in enumerate(G,23):
  ds=range(128)if t==9 else [1<<i for i in (range(3,6)if t in(3,5)else range(3))]
  for base in allm:
   if (base>>p&1,base>>q&1)!=(t in(3,4),t in(5,6)):continue
   for dk in ds:
    m=base|(dk<<16)
    if any(bad[j]&m for j in bits(m)) or any((A[j]&m).bit_count()>2-(m>>j&1)for j in range(23)):continue
    out.extend(realize(i,t,m))
 return sizes,out
def audit(sizes,cols,ep,em,item):
 gap,n,sparse=item
 rhs=[*sizes,*([0]*len(AA)),*(2*sizes[i]*sizes[j]+12*sizes[i]*(i==j)for i,j in BB),2*ep,2*ep,2*em,2*em]
 assert gap>0 and len(dict(sparse))==len(sparse) and all(type(i)is type(w)is int and 0<=i<len(rhs) for i,w in sparse)
 mp=dict(sparse);y=[mp.get(i,0)for i in range(len(rhs))];assert -sum(a*b for a,b in zip(y,rhs))==gap
 lin=[[0]*28 for _ in sizes];quad=[[0]*28 for _ in sizes];k=28
 for i,j in AA:w=y[k];k+=1;lin[i][j]+=w;lin[j][i]-=w
 for i,j in BB:w=y[k];k+=1;lin[i][j]+=w;quad[i][j]=quad[j][i]=w
 edge=(ep,ep,em,em);nc=0;mn=None
 for i,ds,ds0 in cols:
  if any(a>b for a,b in zip(ds0,edge)):continue
  v=y[i]+sum(lin[i][j]*n0 for j,n0 in ds)+sum(quad[x][z]*a*b for (x,a),(z,b)in combinations_with_replacement(ds,2))+sum(u*w for u,w in zip(ds0,y[k:]))
  assert v>=0;nc+=1;mn=v if mn is None else min(mn,v)
 assert nc==n,(nc,n);return n,gap

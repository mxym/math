from functools import lru_cache
import itertools as I,collections as C
@lru_cache(None)
def mult(s,cap):
 if s<0:return []
 if not cap:return [()]if s==0 else []
 return [(x,)+t for x in range(max(0,s-sum(cap[1:])),min(s,cap[0])+1)for t in mult(s-x,cap[1:])]
def atoms(b,L,m,n):
 # part -B: 0=U,1=V,2=W,3=far; part4=Z. Sign on U=f, V=g, W=f=g.
 p=4-b;R=[]
 def add(k,block,s,t,dirs,u=0,v=0):
  if k:R.append((k,block,s,t,dirs,u,v))
 for j in range(2):
  for s in (-1,1):
   for t,num in [(0,2),(1,5)]:add(num,j,s,t,None)
 for s in (-1,1):add(5,2,s,-1,None)
 for f,g,k in ((0,0,b),(0,1,3-b),(1,0,3-b),(1,1,11+b)):add(k,3,0,0,(f,g,-1,-1))
 for f,g,k in [(0,0,28+p),(0,1,8-p),(1,0,8-p),(1,1,p)]:add(k,4,0,0,None,f,g)
 assert sum(r[0]for r in R)==99
 return R
def gen(b,L,m,n):
 R=atoms(b,L,m,n);B=[i for i,r in enumerate(R)if r[1]<4];Z=[i for i,r in enumerate(R)if r[1]==4]
 Fsign=[r[2]if r[1]in(0,2)else 0 for r in R];Gsign=[r[2]if r[1]in(1,2)else 0 for r in R]
 def heights(i):
  num,bl,s,t,d,p,q=R[i]
  if bl==0:return -1,t
  if bl==1:return t,-1
  if bl==2:return -1,-1
  if bl==3:return d[:2]
  return(2+p,2+q)
 h=list(map(heights,range(len(R))))
 K=[[j for j in B if h[j][a]==0]for a in (0,1)]
 bank=[(r[1],r[2])for r in R]
 tags=[(0,-1),(0,1),(1,-1),(1,1),(2,-1),(2,1),(3,0)]
 inds=[[j for j,z in enumerate(bank)if z==tag]for tag in tags]
 for i,(num,bl,s,t,d,p,q)in enumerate(R):
  bd=6 if bl<4 else 10;zd=14-bd;zc=C.defaultdict(list)
  for zs in mult(zd,tuple(R[z][0]-(z==i)for z in Z)):
   ds=tuple(sum(k*R[j][5+l]for k,j in zip(zs,Z))for l in(0,1))
   # global pole result: d_P=2 for support, 3,4 at blind; 0/1 at B height1, 0,1,2 at Z not in P
   gd=[Fsign[i],Gsign[i]]
   if any((g and w!=2)or (h[i][l]==0 and w not in(3,4))or(h[i][l]==1 and w>1)or (bl==4 and (w>(0 if (p,q)[l]else 2)))for l,(g,w)in enumerate(zip(gd,ds))):continue
   zc[ds].append(zs)
  # independent scalar eigenvector equations, in (-,+) order.
  fs=[(h[i][z],h[i][z])if not sg else ((4,0)if sg==1 else(0,4)) for z,sg in enumerate((Fsign[i],Gsign[i]))]
  bs=[];vs=[R[j][0]-(i==j)for j in range(len(R))]
  for w0,w1 in I.product(range(5),repeat=2):
   if bl==3 and w0+w1 and (d[0]==0 or d[1]==0):continue
   if bl in(0,1) and w0+w1!=t:continue
   if bl==2 and not 2<=w0+w1<=4:continue
   cc=(fs[0][0]-w0,fs[0][1]-w1,fs[1][0]-w0,fs[1][1]-w1,w0,w1);cc=cc+(bd-sum(cc),)
   if min(cc)<0:continue
   slots=[mult(k,tuple(vs[j]for j in idx))for k,idx in zip(cc,inds)]
   for blocks in I.product(*slots):
    u=sum(blocks,());dks=[sum(u[j]for j in ks)for ks in K]
    # q1 true127 chosen - on positive support and blind.
    y=(p-int(i in K[0])-int(Fsign[i]==1),q-int(i in K[1])-int(Gsign[i]==1))
    dp=tuple(dks[l]+fs[l][1]-2-4*y[l]for l in (0,1))
    if dp in zc:bs.append((u,dp))
  yield R,B,Z,i,bs,zc

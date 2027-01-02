from small import dfs,diag,options
from itertools import product
from functools import lru_cache
options=lru_cache(None)(options)
W=(-5,-5,-3,3,-3,3,5)
def cap(m,n):
 def cost(s,N):
  q,r=divmod(s,N);return ((N-r)*q*(q-1)+r*q*(q+1))//2
 return max(t for t in range(1,100)if t*m<=18*8 and t*n<=17*8 and cost(t*m,18)+cost(t*n,17)<=(m+n-6)*t*(t-1)//2)
@lru_cache(None)
def pre(B):
 if not B:return 1,[]
 x=B[-1];d,C=pre(B[:-1]);a=[options(x,y)[0]for y in B[:-1]];k=len(a);c=[sum(v*w for v,w in zip(row,a))for row in C];nd=diag(x)*d-sum(v*w for v,w in zip(c,a));assert nd>0
 return nd,[[(nd*C[i][j]+c[i]*c[j])//d for j in range(k)]+[-c[i]]for i in range(k)]+[[-z for z in c]+[d]]
def calc(G,bs,ids):
 B=tuple(G[ids.index(i)] for i in bs);d,C=pre(B);k=len(B)
 cs={(m,n,e,f)for m in range(7)for n in range(9)for e,f in product((-1,1),repeat=2)if diag((m,n))>=0}
 hs=set(G);X=[];U=[];obj=[]
 pairs=[(i,j)for i in range(k)for j in range(i+1)]
 for x in cs:
  m,n,e,f=x;s=m*e;t=n*f
  if diag(x)<900 and x not in hs:continue
  os=[options(y,x) if y!=x else tuple(set(options(y,x))|{diag(x)})for y in B]
  for v in product(*os):
   if x in hs and any(Z!=(diag(x)if x==y else options(y,x)[0])for y,Z in zip(B,v)):continue
   c=[sum(j*z for j,z in zip(r,v))for r in C];q=diag(x)*d-sum(j*z for j,z in zip(c,v));
   if q<0:continue
   if any(sum(options(y,z)[0]*ci for z,ci in zip(B,c))not in [j*d for j in options(y,x)]+([d*diag(x)]if x==y else [])for y in G if y not in B):continue
   h=[(400+72*u*a*s+75*b*w*t-z)//1800 for (u,w,a,b),z in zip(B,v)]
   X.append((1,m,n,m*m,n*n,s,t,s*t,*h,*[a*s for a in h],*[a*t for a in h],*[h[i]*h[j]for i,j in pairs]))
   U.append((e,-e,f,-f,int(m==0),int(n==0),int(m==6),-W[m],*[int(y==x)for y in G]));obj.append(int(m==n==3))
 T=[99,288,272,900,816,0,0,0]+[22]*k+[36*m*e for m,n,e,f in B]+[34*n*f for m,n,e,f in B]
 for i,j in pairs:
  m,n,e,f=B[i];u,v,a,b=B[j];V=25200*(diag(B[i])if i==j else options(B[i],B[j])[0])+15840000+72**2*900*m*u*e*a+75**2*816*n*v*f*b;assert V%3240000==0
  T.append(V//3240000)
 BT=[3,3,7,7,1,7,1,-111]+[cap(m,n) for m,n,e,f in G]

 return X,U,T,BT,obj

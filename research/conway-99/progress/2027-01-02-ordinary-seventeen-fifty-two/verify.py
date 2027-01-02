"""Zhang, Yongxian. Exact cut, population, and named-square audit."""
from pathlib import Path
import sys,json
from itertools import product,combinations
from collections import defaultdict,Counter
from math import comb,gcd
from functools import lru_cache
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from geometry import data,glob,total,row,tar,dot
W={0:5,1:2,5:1,6:3};ST=Counter()
def opps(L,K,x,y):return flags((L,K))(x,y)
@lru_cache(None)
def flags(b):return data(b)[1]
def stim(b,x):return list(glob(x))
def neigh(x,y,h,l):return list(row(x,y,h,l))
def need(b,x):return list(tar(b,x))
def ok(p,cols,t):
 assert len(p)==len(t) and all(type(i)is int for i in p) and dot(p,t)<0
 for c in cols:assert dot(p,c)>=0;ST["price columns"]+=1
def prun(b,S,st,base,T):
 for rules in st:
  gone=set()
  for x,p in rules:
   x=tuple(x);assert x in S and x not in gone;gone.add(x)
   ok(p,(base(y)+neigh(x,y,h,l) for y in S for h,l in opps(*b,x,y)),[a-c for a,c in zip(T,base(x))]+need(b,x))
  S=[x for x in S if x not in gone]
 return S
def psd(a):
 while a:
  i=max(range(len(a)),key=lambda j:a[j][j]);p=a[i][i]
  if p<=0:return not any(any(x)for x in a)
  r=[j for j in range(len(a))if j!=i];a=[[a[j][k]*p-a[i][j]*a[i][k]for k in r]for j in r]
  g=gcd(*(v for row in a for v in row))if a else 0
  if g:a=[[v//g for v in row]for row in a]
 return True
def invcheck(a):
 assert psd(a)
 @lru_cache(None)
 def check(v,q):return psd([r+[s]for r,s in zip(a,v)]+[list(v)+[q]])
 return check
def hists(L,mx):
 C=tuple(product((-1,1),range(7)));inds=[i for i,(e,m)in enumerate(C)if m in W]
 def go(j,cost,H):
  if j<len(inds):
   i=inds[j];m=C[i][1]
   for k in range((mx-cost)//W[m]+1):
    H[i]=k;yield from go(j+1,cost+k*W[m],H)
   H[i]=0;return
  if cost!=mx:return
  G=H.copy()
  for i,e in enumerate((-1,1)):
   h=G[7*i:7*i+7];n=(99+e*L)//2-sum(h);v=136-sum(j*k for j,k in enumerate(h));t=408-sum(j*j*k for j,k in enumerate(h))
   a=(t-7*v+12*n)//2;c=(t-5*v+6*n)//2;d=n-a-c
   if min(a,d,c)<0 or 4*a+9*d+16*c!=t or 2*a+3*d+4*c!=v:return
   G[7*i+2:7*i+5]=[a,d,c]
  yield G
 yield from go(0,0,[0]*14)
def pop(b,H,S):
 from itertools import product
 L,K=b;G=[defaultdict(list),defaultdict(list)]
 def group(ids,V):
  if len(ids)<2:
   if ids or not V:yield [(ids[0],V)]if V else[]
   return
  for u in range(V+1):
   for z in group(ids[1:],V-u):yield ([(ids[0],u)]if u else [])+z
 for no,e in enumerate((-1,1)):
  opts=[]
  for m in range(7):
   n=H[7*no+m];ids=[j for j,x in enumerate(S)if x[0]==m and x[2]==e]
   if n:opts.append([g for g in group(ids,n)])
  Q=(K+e*9*L)//2
  for ks in product(*opts):
   v=tuple(z for g in ks for z in g);q=sum(t*(9-S[i][1])for i,t in v)
   if q!=Q:continue
   q2=sum(t*(9-S[i][1])**2 for i,t in v);mq=sum(t*(9-S[i][1])*S[i][0] for i,t in v)
   if q2<=(7*K+L*L)//2:G[no][q2,mq].append(v)
 for (q2,mq),X in G[0].items():
  for z,w in product(X,G[1].get(((7*K+L*L)//2-q2,-mq),[])):
   yield sorted(z+w)
def kernel(b):
 L,K=b;H=(6237-18*K+L*L)*24-8064*17;J=11*K-L*L
 @lru_cache(None)
 def v(x):
  m,d,e=x;q=9-d;u=e*((63-18*q)*24-504*m)+24*L;w=11*e*q-L
  return u,w,H*((56-9*m)*24+9*m*m)-2*u*u,42*J-2*w*w
 @lru_cache(None)
 def P(x,y,h,l):
  m,d,e=x;n,D,f=y;return (H*((2-18*h-9*e*f*l)*24+9*e*f*m*n)-2*v(x)[0]*v(y)[0],J*(11*h-2)-2*v(x)[1]*v(y)[1])
 @lru_cache(None)
 def tr(x,y,z,h,l,hh,ll,k0,s):
  m,d,e=x;n,D,f=y;r,B,g=z
  if max(0,l+ll-m,l+s-n,ll+s-r)>min(l,ll,s,17-m-n-r+l+ll+s):return False
  u=P(x,y,h,l);vv=P(x,z,hh,ll);w=P(y,z,k0,s)
  for a,b0,c0,i,j,k in zip(v(x)[2:],v(y)[2:],v(z)[2:],u,vv,w):
   if a*b0*c0+2*i*j*k<a*k*k+b0*j*j+c0*i*i:return False
  return True
 return tr
def bip(b,ns,x,y,h,l):
 tr=kernel(b);Z=[];m,d,e=x;n,D,f=y
 R=ns.copy();R[x]-=1;R[y]-=1;T=list(R.values())
 for v,w in ((x,y),(y,x)):T += [u-a for u,a in zip(need(b,v),neigh(v,w,h,l))]
 T += [2-h,14*l+2*m*n-(m+n)*l,-(e*m+f*n)*l,-4*e*l-h*f*n,-4*f*l-h*e*m]
 cols=[]
 for j,(z,num)in enumerate(R.items()):
  if not num:continue
  for aa,ii in opps(*b,x,z):
   for bb,jj in opps(*b,y,z):
    if not tr(x,y,z,h,l,aa,ii,bb,jj):continue
    cols.append([int(i==j)for i in range(len(R))]+neigh(x,z,aa,ii)+neigh(y,z,bb,jj)+[aa*bb,ii*jj,z[2]*ii*jj,aa*z[2]*jj,bb*z[2]*ii])
 return cols,T
def beta(v,d):
 if v<0 or d<0 or not d and v:return 10**9
 if not d:return 0
 u,r=divmod(v,d);return (d-r)*u*(u-1)//2+r*u*(u+1)//2
@lru_cache(None)
def sharp(L,K,x,y):
 from itertools import product
 opts=[]
 for h,l in opps(L,K,x,y):
  if x[2]!=y[2]and any(comb(l,2)+beta(4*m-h*l,d-h)>comb(m,2)for m,d,e in(x,y)):continue
  opts.append((h,l))
 return opts
def geom(b,roots,desc,grp,adj,fs):
 # 4 roots and actual disjoint label classes; two projectors exact physical Schur against roots.
 L,K=b;H=(6237-18*K+L*L)*24-8064*17;J=11*K-L*L
 def f(x):
  m,d,e=x;q=9-d
  return e*((63-18*q)*24-504*m)+24*L,11*e*q-L
 def dot(x,y,h,l,k,same):
  m,d,e=x;n,D,f0=y;v=f(x);w=f(y)
  if k==0:return H*((56 if same else 2-18*h)*24-9*e*f0*l*24+9*e*f0*m*n)-2*v[0]*w[0]
  return J*(42 if same else 11*h-2)-2*v[1]*w[1]
 n=len(roots);O=[invcheck([[dot(x,y,adj[i][j],x[0]if i==j else fs[i][j],k,i==j)for j,y in enumerate(roots)]for i,x in enumerate(roots)])for k in (0,1)]
 def allowed(x,h,v):
  return all(c(tuple(dot(x,y,h[j],v[j],k,False)for j,y in enumerate(roots)),dot(x,x,0,x[0],k,True))for k,c in enumerate(O))
 return allowed
def dg(x):return x[2]*(x[0]+6-x[1])
def quad(b,ns):
 roots=[(5,10,1)]*2+[x for x,t in ns.items()for _ in range(t)if dg(x)<0];assert len(roots)==4
 I=list(range(4));g=[x[0]for x in roots];g+=[17-sum(g)];G=range(5);H=[[int(i//2!=j//2)for j in I]for i in I];zz=[[0]*4 for _ in I];allowed=geom(b,roots,None,g,H,zz);rt=[tuple(g[k]if j==k else 0 for k in G)for j in I]
 cats=list(ns)
 def V(x,h,c):
  n,d,e=x;q=9-d;row=[int(x==a)for a in cats]
  for i,r in enumerate(roots):row+=neigh(r,x,h[i],c[i])
  for i,j in combinations(I,2):row.append(h[i]*h[j])
  for i in G:
   w=c[i];row.extend([w,e*w,q*w,n*w,e*n*w]);row+=[e*w*v for v in h]
   for j in range(i+1):
    vv=w*c[j]if i!=j else comb(w,2);row.extend([vv,e*vv])
    if i==j and i<2:row.append(vv*h[i]*int(e<0))
  return row
 t=list(ns.values())
 for r in roots:t +=[a+v for a,v in zip(need(b,r),neigh(r,r,0,r[0]))]
 t.extend([2-H[i][j]for i,j in combinations(I,2)])
 for i in G:
  w=g[i];t.extend([16*w,0,0,48*w,0]);t+= [-4*rt[k][i] for k in I]
  for j in range(i+1):
   vv=g[i]*g[j]if i!=j else comb(w,2);t += [2*vv,0]
   if i==j and i<2:t.append(vv)
 other=ns.copy()
 for k,r in enumerate(roots):
  t=[a-v for a,v in zip(t,V(r,H[k],rt[k]))];other[r]-=1
 R=[];keys=[]
 for x,num in other.items():
  if not num:continue
  n,d,e=x;val=dg(x)
  for c in product(*(range(min(w,n)+1)for w in g)):
   if sum(c)!=n:continue
   for h in product((0,1),repeat=4):
    if h[0]+h[1]>1 or h[2]+h[3]>1:continue
    if val>0 and (h[0]or h[1]):continue
    if val>0 and h[2]+h[3]+(3-n)*e<0:continue
    if any((h[i],c[i])not in sharp(*b,r,x)for i,r in enumerate(roots)):continue
    if not allowed(x,h,c):continue
    R.append(V(x,h,c));keys.append((x,h,c))
 return R,t,keys,roots,H,g,rt

def pairs(b,ns,p):
 S=list(ns);N=len(S);T=[];Q=[]
 for i,x in enumerate(S):
  for j,y in enumerate(S[:i+1]):
   if i!=j or ns[x]>1:
    T.append(ns[x]*ns[y] if i!=j else comb(ns[x],2));Q.append((i,j))
 for x in S:T.extend(ns[x]*v for v in need(b,x))
 assert len(p)==len(T)and dot(p,T)<0
 for k,(i,j)in enumerate(Q):
  x,y=S[i],S[j]
  for h,l in opps(*b,x,y):
   oi,oj=len(Q)+12*i,len(Q)+12*j
   assert p[k]+dot(p[oi:oi+12],neigh(x,y,h,l))+dot(p[oj:oj+12],neigh(y,x,h,l))>=0;ST["price columns"]+=1
def run(L):
 inp,other,H,st,out=json.loads((D/('cut-%d.json'%L)).read_text());b=(L,23)
 B,prev,ex,S0=inp;assert list(b)==B and not ex
 S0=list(map(tuple,S0));seed,ff=data(b);assert set(prun(b,seed,prev,lambda x:stim(b,x),list(total(b))))==set(S0)
 hist=list(hists(L,2));assert len(hist)==5 and hist[0]==H and [x[0]for x in other]==hist[1:]
 def cut(H):
  cat=[i for i,z in enumerate(H)if z];idx=lambda x:x[0]+7*(x[2]==1)
  return [x for x in S0 if H[idx(x)]], lambda x:stim(b,x)+[int(idx(x)==i)for i in cat], list(total(b))+[H[i]for i in cat]
 for h,r,p in other:
  S,base,T=cut(h);S=prun(b,S,r,base,T);ok(p,(base(x)for x in S),T);ST['small histogram']+=1
 S,base,T=cut(H);S=prun(b,S,st,base,T)
 KEY=[q for q in pop(b,H,S)];assert KEY==[[tuple(v)for v in z[1]]for z in out] and len(KEY)==(31 if L==1 else 11)
 for key,(name,_,pp)in zip(KEY,out):
  ST[name]+=1;ns={S[i]:m for i,m in key}
  if name=='pair':pairs(b,ns,pp)
  elif name=='two':
   x,y=map(tuple,pp[:2]);flags0=opps(*b,x,y);assert ns[x]and ns[y]and (x!=y or ns[x]>=2)
   assert [tuple(z[:2]) for z in pp[2]]==flags0
   for h,l,p in pp[2]:
    cols,T=bip(b,ns,x,y,h,l);ok(p,cols,T)
  elif name=='quad':
   assert b==(3,23)
   assert all(dg(x)in(-1,0,1)for x in ns)
   neg=[x for x in ns for _ in range(ns[x])if dg(x)<0]
   assert len(neg)==2 and all(x[2]==1 for x in neg) and ns[(5,10,1)]==2
   rr,t,_,roots,H0,g,_=quad(b,ns);assert sum(g)==17 and all(w>=0 for w in g);ok(pp,rr,t)
  else:assert False
if __name__=='__main__':
 run(1);run(3);print("PASS",dict(ST),"every coherent seventeen covers at least 52 stations at multiplicity three or above")

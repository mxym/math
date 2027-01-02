"""Integer replay for the two perpendicular seventeens. Zhang, Yongxian."""
from pathlib import Path
from itertools import product
import json,sys,hashlib
here=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'2027-01-02-ordinary-seventeen-triply-covered'
for name,sha in [('geometry.py','365ab5a63c6ea23b2f1c2ae0f3be4e7b159f94152276857c0eb319544b1014c3'),
                 ('marks.json','566791e5287c6791ff37165c52124b8dbaa736a47d4fed9dc3501902f84f7b35')]:
 assert hashlib.sha256((src/name).read_bytes()).hexdigest()==sha
sys.path.insert(0,str(src))
from geometry import glob,total,row,tar,dot,data
A=(1,27);B=(5,23);R=(5,10,1)
M={tuple(k):list(map(tuple,v)) for k,_,_,v in json.loads((src/'marks.json').read_text())}
fa=data(A)[1];fb=data(B)[1]
def delta(X):m,d,e=X;return (m+6-d)*e
def center(a):return ((a,7+a,1),(0,6,1),0,a)
def gram(a,Y):
 (m,d,e),(n,D,f),h,b=Y
 w=448-72*(m+n)+3*(m*m+n*n)
 u=16*(e*(63-18*(9-d)-21*m)+1)
 v=16-144*h-72*e*b+3*a*m*e
 p=448-72*a+3*a*a;q=16*(28-3*a)
 j=640*w-u*u;k=640*p-q*q;l=640*v-u*q
 assert k>0
 return j*k-l*l,k,u,l
def possible(a):
 z,Z,_,_=center(a)
 for x,y,h,b in product(M[A],M[B],(0,1),range(a+1)):
  m,d,e=x;n,D,f=y;s=delta(x)
  if m*n==0 or s not in (0,1):continue
  if (h,b)not in fa(z,x) or (h,0)not in fb(Z,y):continue
  if s and not h and not (a and x==(1,6,1) and b):continue
  if not 0<=1-3*s+(3-m)*e+h<=2-h+a:continue
  if h and y==R:continue
  Y=(x,y,h,b)
  if gram(a,Y)[0]>=0:yield Y
def flags(a,X,Y):
 x,p,_,b=X;y,q,h,c=Y
 m,d,e=x;n,D,f=p;u,dy,g=y;v,dq,k=q
 xx,K,U,L=gram(a,X);yy,_,V,H=gram(a,Y)
 for (r,i),(s,j)in product(fa(x,y),fb(p,q)):
  if r!=s or not b*c<=i<=min(m-b,u-c)+b*c:continue
  w=16-144*r-72*(e*g*i+f*k*j)+3*(e*g*m*u+f*k*n*v)
  if ((640*w-U*V)*K-L*H)**2>xx*yy:continue
  yield r,i,j
def site(Y):
 x,y,h,b=Y;m,d,e=x;n,D,f=y
 return glob(x)+glob(y)+(int(y==R),int(delta(x)>0 and not h),
        int(delta(x)>0 and h and e<0),int(h and not delta(x) and e>0),
        h,h*e,h*e*m,h*e*(9-d),h*f,h*f*n,h*f*(9-D),h*delta(y),h*b)
def extra(Y,i,j):
 (m,d,e),(n,D,f),h,b=Y
 return (e*f*i*j,e*f*j,e*f*m*j,e*f*n*i)
def vector(X,Y,r,i,j):
 return site(Y)+row(X[0],Y[0],r,i)+row(X[1],Y[1],r,j)+extra(Y,i,j)
def target(a,X):
 x,y,h,b=X;Z=center(a)
 tg=total(A)+total(B)+(4,a,2,2,14,-2*a,-4*a,3*(2-a)+1,2,0,14,8,4*a)
 s=tuple(w-u for w,u in zip(tg,site(X)))
 t=s+tar(A,x)+tar(B,y)+tuple(-v for v in extra(X,x[0],y[0]))
 return tuple(v-w for v,w in zip(t,vector(X,Z,h,b,0),strict=True))
def run():
 prices=json.loads((here/'prices.json').read_text())
 it=iter(prices);counts=[]
 for a in (0,1):
  sites=list(possible(a))
  allowed=[]
  for X in sites:
   if X[1]!=R:continue
   if a and X==((1,7,1),R,0,0):
    allowed.append(X);continue
   tag,mark,cost=next(it)
   assert tag==a and mark==json.loads(json.dumps(X))
   assert len(cost)==61 and all(type(k)is int for k in cost)
   demand=dot(target(a,X),cost)
   assert demand<0
   vals=[dot(vector(X,Y,*q),cost)for Y in sites for q in flags(a,X,Y)]
   assert min(vals)>=0
   counts.append((len(vals),demand))
   print(a,X,'columns',len(vals),'minimum',min(vals),'target',demand)
  assert len(allowed)==a
 assert next(it,None)is None
 assert counts==[(475,-5994),(475,-5994),(435,-72),(1004,-126),(964,-162)]
 print('PASS five prices;',sum(i for i,j in counts),'columns. Only singleton center with all four roots of first type (1,7,+) can remain before the final counting argument.')
if __name__=='__main__':run()

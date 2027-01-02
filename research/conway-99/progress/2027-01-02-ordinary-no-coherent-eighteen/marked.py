"""Exact prices on a fixed census, two named sites, and one anchored joint population."""
from geometry import *
def fixed(k,S,ns,p,extra):
 T,st,F,row,tar,tri=build(k,S);n=len(S)
 ij=[(i,j)for i in range(n)for j in range(i+1)if i!=j or ns[i]>=2];o=len(ij)
 if p is not None:
  target=[ns[i]*ns[j]if i!=j else ns[i]*(ns[i]-1)//2 for i,j in ij]+[ns[i]*v for i in range(n)for v in tar(i)]
  def columns():
   for b,(i,j)in enumerate(ij):
    for h,l in F(i,j):
     z=[0]*len(p);z[b]=1
     for x,y in ((i,j),(j,i)):
      for t,v in enumerate(row(x,y,h,l)):z[o+15*x+t]+=v
     yield z
  return ('fixed-pairs',*check(p,columns(),target))
 def demand(i,j,h,l):
  m,e,*_=S[i];n1,f,*_=S[j]
  return tuple(z-(i==u)-(j==u)for u,z in enumerate(ns))+tuple(x-y for x,y in zip(tar(i),row(i,j,h,l)))+tuple(x-y for x,y in zip(tar(j),row(j,i,h,l)))+(2-h,14*l+2*m*n1-(m+n1)*l,-(e*m+f*n1)*l,-4*e*l-h*f*n1,-4*f*l-h*e*m)
 def column(i,j,v,h,l,b,m,b1,l1):
  ez=S[v][1]
  return tuple(int(j==v)for j in range(n))+row(i,v,b,m)+row(j,v,b1,l1)+(b*b1,m*l1,ez*m*l1,b*ez*l1,b1*ez*m)
 kind,body=extra
 if kind=='pair':
  i,j,ps=body;assert (i,j)in ij and [tuple(k)for k,p in ps]==list(F(i,j))
  rows=0;gaps=[]
  for (h,l),p in ps:
   def cols():
    for v in range(n):
     if ns[v]<1+(v==i)+(v==j):continue
     for b,m in F(i,v):
      for b1,l1 in F(j,v):
       if tri(i,j,v,h,l,b,m,b1,l1):yield column(i,j,v,h,l,b,m,b1,l1)
   w,g=check(p,cols(),demand(i,j,h,l));rows+=w;gaps.append(g)
  return 'two-mark',rows,min(gaps,default=1)
 assert kind=='anch';i,mode,p=body;assert mode==0
 states=[(j,h,l)for j in range(n)if ns[j]>(j==i)for h,l in F(i,j)]
 gid=lambda v: (0,v[1],v[2],S[v[0]][1],S[v[0]][0])
 G=sorted(set(map(gid,states)));ng=n+15;d=n+35;assert len(p)==ng+len(G)*d and all(type(v)is int for v in p)
 W={t:p[ng+u*d:ng+(u+1)*d]for u,t in enumerate(G)};goal=tuple(v-(j==i)for j,v in enumerate(ns))+tar(i)
 gap=-dot(p[:ng],goal);assert gap>0;rows=0
 for idx,(j,h,l)in enumerate(states):
  x=(j,h,l);q=W[gid(x)];a=tuple(int(b==j)for b in range(n))+row(i,j,h,l)
  assert dot(p[:ng],a)>=dot(q,demand(i,j,h,l));rows+=1
  for v,b,m in states[:idx+1]:
   if ns[v]<1+(v==i)+(v==j):continue
   for b1,z in F(j,v):
    if not tri(i,j,v,h,l,b,m,b1,z):continue
    y=(v,b,m);t=W[gid(y)]
    assert dot(q,column(i,j,v,h,l,b,m,b1,z))+dot(t,column(i,v,j,b,m,h,l,b1,z))>=0;rows+=1
 return 'anchored',rows,gap

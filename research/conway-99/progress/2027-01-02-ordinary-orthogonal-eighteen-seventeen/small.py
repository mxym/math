from itertools import product
from collections import Counter
def diag(x):
 m,n,*_=x;return 11200-1800*(m+n)+72*m*m+75*n*n
def options(x,y):
 u,v,a,b=x;m,n,e,f=y
 p=a*e;q=b*f;Q=diag(x)*diag(y);z=400+72*u*m*p+75*v*n*q;out=set()
 for h in (0,1):
  for i in range(max(0,u+m-18),1+min(u,m, (0 if h else 2) if p==1 else(4 if h else 3))):
   for j in range(max(0,v+n-17),1+min(v,n,(0 if h else 2)if q==1 else(4 if h else 3))):
    if p==q==1 and i*j>0 or h and i+j>4:continue
    g=z-1800*(2*h+p*i+q*j)
    if g*g<=Q:out.add(g)
 return tuple(sorted(out))
def dfs():
 ss=[(m,n,e,f)for m,n in ((1,7),(2,5),(3,4),(4,3),(5,2))for e,f in product((-1,1),repeat=2)]
 M=[[options(x,y)for y in ss]for x in ss];assert all(len(o)<=1 for row in M for o in row)
 def loop(start,ids,bs,mat,det,grp):
  yield grp,bs,ids
  for j in range(start,len(ss)):
   if not len(ids) and ss[j][2:]!=(-1,-1):continue
   if any(not M[j][i]for i in ids):continue
   a=[M[j][i][0]for i in bs];c=[sum(v*w for v,w in zip(row,a))for row in mat]
   nd=diag(ss[j])*det-sum(v*w for v,w in zip(c,a))
   if nd<0:continue
   if any(sum(w*M[z][i][0]for w,i in zip(c,bs))!=M[j][z][0]*det for z in ids if z not in bs):continue
   if nd==0:
    yield from loop(j+1,ids+[j],bs,mat,det,grp+[ss[j]]);continue
   k=len(bs);T=[[(nd*mat[i][h]+c[i]*c[h])//det for h in range(k)]+[-c[i]]for i in range(k)]+[[-z for z in c]+[det]]
   yield from loop(j+1,ids+[j],bs+[j],T,nd,grp+[ss[j]])
 yield from loop(0,[],[],[],1,[])
if __name__=='__main__':
 from collections import Counter
 C=Counter((len(G),len(B))for G,B,I in dfs());print('all',sum(C.values()),'sizes',C,flush=True)

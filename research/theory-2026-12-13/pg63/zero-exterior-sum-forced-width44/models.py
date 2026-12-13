"""Actual marked sections and orientations; all coordinates in F_3."""
from common import *
from math import prod,factorial
base=Path(__file__).resolve().parent
assert __debug__ and sha256((base/'groups.json').read_bytes()).hexdigest()=='77b681adcb71aadd8f6bed36fc3253e9993785d010b19aeeae01841b0f48bd47'
groups=json.loads((base/'groups.json').read_text())
reps=(0,1,6,7,8,12,13)
Y=list(product(range(3),repeat=4))
F=[h for h in Y if any(h)and h==norm(h)]
mono=lambda x,v:prod(z**e for z,e in zip(x,v))%3
mon={v:[mono(y,v)for y in Y]for v in Y}
center=(0,1,-1)
def action(r,transport=False):
 key=groups[r][0][0]
 g,m,l=key
 H,W,V=geometry(g,m);a=P[l]
 assert len(W)==8 and len(V)==72 and a in H
 R=[]
 for i in W:
  if rank(R+[P[i]])>len(R):R.append(P[i])
 assert len(R)==4
 b,=[v for v in H if v!=a and not any(matmul(R,v))]
 assert not any(matmul(R,a))
 if transport:
  for (t,k,q),M in groups[r]:
   E,U,Z=geometry(t,k)
   assert rank(M)==6 and {norm(matmul(M,x))for x in E}==H and matmul(M,P[q])==a
   for f,h in [(W,U),(V,Z)]:assert {norm(matmul(transpose(M),P[j]))for j in f}=={P[j]for j in h}
  for p in P:assert sum(dot(p,x)**2 for x in H)%3==(dot(p,a)**2+dot(p,b)**2)%3
 extra=next(L for L in combinations(range(6),2)if rank(R+[tuple(int(i==j)for i in range(6))for j in L])==6)
 section={matmul(R,z):z for z in product(range(3),repeat=6)if all(z[i]==0 for i in extra)}
 assert len(section)==81
 w=[h for h in F if norm(matmul(transpose(R),h))in {P[i]for i in W}]
 assert len(w)==8 and all(sum(i)!=1 or i in w for i in Y)
 return key,H,W,V,a,b,R,extra,section,w
def odd(h):
 return [((center[dot(h,y)]-sum(center[j]*center[k]for j,k in zip(h,y)))//3)%3 for y in Y]
def combination(rows,x):
 s=[];idx=[];pr=[]
 for i,row in enumerate(rows):
  q=list(row);t=[int(z==i)for z in range(len(rows))]
  for k,g,c in zip(idx,s,pr):
   z=q[k]
   if z:q=[(r-z*w)%3 for r,w in zip(q,g)];t=[(r-z*w)%3 for r,w in zip(t,c)]
  if any(q):
   k=next(z for z,v in enumerate(q)if v)
   idx.append(k);s.append(scale(q[k],q));pr.append(scale(q[k],t))
 t=[0]*len(rows);q=x
 for k,g,c in zip(idx,s,pr):
  z=q[k]
  if z:q=[(r-z*w)%3 for r,w in zip(q,g)];t=[(r+z*w)%3 for r,w in zip(t,c)]
 assert not any(q)
 return t
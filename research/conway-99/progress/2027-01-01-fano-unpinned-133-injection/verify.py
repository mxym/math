from itertools import product, combinations
def dot(a,b,G):return sum(x*y*G[i][j] for i,x in enumerate(a)for j,y in enumerate(b))
# f,g,h,d_p,d_q (h zero at p,q).
G=[[14,2,2,7,-7],[2,14,2,7,-7],[2,2,14,0,0],[7,7,0,23,-5],[-7,-7,0,-5,23]]
def gram(a,b=None):return dot(a,a if b is None else b,G)
def sub(x,y):return [a-b for a,b in zip(x,y)]
def add(x,y):return [a+b for a,b in zip(x,y)]
f,g,h,p,q=[[int(i==j) for j in range(5)]for i in range(5)]
u=sub(add(f,g),h);d=sub(p,q);b=sub(p,u);c=add(q,u);v=sub(d,u)
assert [gram(u),gram(u,f),gram(u,g),gram(u,h),gram(d),gram(b),gram(c),gram(v),gram(v,f),gram(v,g)]==[38,14,14,-10,56,33,33,38,0,0]
pairs=[(x,y)for x,y in product((2,4),repeat=2)if x+y<=4];assert pairs==[(2,2)]
e=lambda x,y:(x&y).bit_count()%2
n=0
for a,b in product(range(1,8),repeat=2):
 if not e(a,b):continue
 n+=1
 P=[x for x in range(1,8)if not e(x,b)];N=[y for y in range(1,8)if not e(a,y)]
 assert len(P)==len(N)==3
 assert all(sum(e(x,y)for y in N)==2 for x in P)
 assert not any(all(e(x,y)for x,y in product(xx,yy))for xx in combinations(P,2)for yy in combinations(N,2))
assert n==28
assert 38+23-2*7*3==19 and 38+46-10-2*(14+14)==18
assert 38+69+12-6*14==35<33+6
assert 33+23-2*(21+2)==10 and 33+23+2*(-21+2)==18
assert [33+46+2*w-4*16 for w in (-5,2)]==[5,19]
assert [33+46+2*w+4*(-12)for w in(-5,2)]==[21,35]and 35<33+4
assert 23+33-2*9==38
ct=0
for n in range(2,7):
 ed=list(combinations(range(n),2))
 for mask in range(1<<len(ed)):
  es=[(x,y)for i,(x,y)in enumerate(ed)if mask>>i&1];ds=[0]*n
  for x,y in es:ds[x]+=1;ds[y]+=1
  if max(ds)>2:continue
  ct+=1
  W=sum(v*(v-1)//2 for v in ds);E=len(es)
  assert sum(v==1 for v in ds)==2*(E-W)
  if max(ds)<=1:assert sum(v==1 for v in ds)==2*E
print('PASS signed norm/owner identities; 28 Fano far subgraphs square-free; degree-one identity on',ct,'small graphs; 6P<=E-A,E-B and 3P<=E-W-A.')

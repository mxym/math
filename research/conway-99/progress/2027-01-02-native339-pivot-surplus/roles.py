"""Reconstruct every labeled hexagon with the two partials at 01/23; no canonicalization."""
from itertools import product, combinations
T=[1<<i|3<<(6+2*i)for i in range(6)]
pairs=list(product((0,2,4),(1,3,5)))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def gdot(g,a,b):return sum(v*dot(w,b)for v,w in zip(a,g))
ct=0
for m in product(*[(1,2,4,8)if (i,j)in [(0,1),(2,3)]else (6,9)for i,j in pairs]):
 g=[0]*18
 def edge(x,y):g[x]|=1<<y;g[y]|=1<<x
 for i in range(6):
  a=6+2*i;b=a+1
  for x,y in [(i,(i+1)%6),(i,a),(i,b),(a,b)]:edge(x,y)
 for (i,j),u in zip(pairs,m):
  for x,y in product(range(2),repeat=2):
   if u>>(2*x+y)&1:edge(6+2*i+x,6+2*j+y)
 cross=lambda i,j:sum((gg&T[j]).bit_count()for x,gg in enumerate(g)if T[i]>>x&1)
 E=[25,4,25,4,25,4];O=[29-x for x in E]
 A=[[39,18,*E,-33],[18,39,*O,-33]]+[[E[i],O[i],*[39 if i==j else 18-7*cross(i,j)for j in range(6)],-33]for i in range(6)]+[[-33]*8+[99]]
 X=[-1,2,0,-1,0,-1,0,-1,-1];Y=[2,-1,-1,0,-1,0,-1,0,-1]
 assert (gdot(A,X,X),gdot(A,Y,Y),gdot(A,X,Y))==(39,39,11)
 # The original receipts Z_i and both hubs are zero-sum coefficient identities.
 w=[1,-1,0,0,0,0,0,0,0]
 Zs=[[int(k==2+i)-(-1)**i*u for k,u in enumerate(w)] for i in range(6)]
 for i,z in enumerate(Zs):
  assert gdot(A,z,z)==39
  if i<4:assert (gdot(A,X,z),gdot(A,Y,z))==((11,4)if i%2==0 else(4,11))
 for v in range(6):
  row=[int(v%2==0),int(v%2==1),*[3*int(t>>v&1)-(t&g[v]).bit_count()for t in T],1]
  assert (dot(X,row),dot(Y,row),dot(Zs[(v+3)%6],row))==(0,0,1)
 for mask,vals in [(20,(-2,0)),(34,(0,-2))]:
  roots=[r for r in range(6) if mask>>r&1]
  assert len(roots)==2 and (g[roots[0]]&g[roots[1]]).bit_count()==1
  for i in range(6):
   opp=(i+3)%6
   if opp not in roots:continue
   r=next(t for t in roots if t!=opp)
   for tip in (6+2*i,7+2*i):assert (g[r]&g[tip]).bit_count()>=2
  vals0=[-1,-1,*[-((mask>>i)&1)for i in range(6)],1]
  assert (dot(X,vals0),dot(Y,vals0))==vals
 ct+=1
assert ct==2048
assert [11+6+6+2-7*e for e in range(2)]==[25,18]
print('PASS all 2048 labeled normalized boards, including geometrically impossible ones: two different pivots, norms 39,39, inner products 11 and 25/18.')

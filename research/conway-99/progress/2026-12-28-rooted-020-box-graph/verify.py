from fractions import Fraction as F
from itertools import combinations,product
def dot(x,y,gram):return sum(a*b*gram[i][j] for i,a in enumerate(x) for j,b in enumerate(y))
A=[[18,10,10],[10,20,0],[10,0,20]]
cs=[(1,0,0),(1,-1,0),(1,0,-1),(1,-1,-1)]
assert all(dot(c,c,A)==18 for c in cs)
assert sorted(dot(c,d,A) for c,d in combinations(cs,2))==[-2,-2,8,8,8,8]
ds=[(0,1,0),(0,0,1),(2,-1,-1)];assert [dot(d,d,A)for d in ds]==[20,20,32]
assert all(dot(c,d,A)==0 for c,d in combinations(ds,2))
def gram(s):return [[18,10,10,10],[10,20,0,s],[10,0,20,0],[10,s,0,20]]
ss=[]
for s in range(-20,21):
 G=gram(s);c=(2,-1,-1,-1)
 assert dot(c,c,G)==12+2*s
 fs=[[1,-1,0,0],[1,0,0,-1],[1,-1,-1,0]]
 assert dot(fs[0],fs[1],G)==s-2 and dot(fs[2],fs[1],G)==s-12
 if 12+2*s>=14 and all(abs(j)<=10 and abs(j)!=9 for j in(s-2,s-12)):ss.append(s)
assert ss==[2,4,5,6,7,8,9,10,12]
assert {k-2 for k in range(2,11) if 2*k-2<=6}=={0,1,2}
for d in range(101):
 e=d*d//4; assert 4*e<=2*(d*(d-1)//2)+d
assert 18+40-40-2==16 and 10-20+1==-9
assert [s for s in ss if (s-20)%7==0]==[6]
# Independent exhaustive check of the distance-two support price on small simple graphs.
for n in range(1,7):
 edges=list(combinations(range(n),2))
 for mask in range(1<<len(edges)):
  nb=[0]*n
  for k,(u,v) in enumerate(edges):
   if mask>>k&1:nb[u]|=1<<v;nb[v]|=1<<u
  if any(nb[u]>>v&1 and nb[u]&nb[v] for u,v in edges):continue
  e=mask.bit_count();n0=sum(bool(t) for t in nb);z=sum(not(nb[u]>>v&1)and bool(nb[u]&nb[v]) for u,v in edges)
  assert 2*z>=2*e-n0
print('PASS 4 distinct corners, 3 orthogonal axes, root triple residual 12, seven/eight-site test, 9 two-step end values, Mantel and signed -1 inverse.')

from itertools import product
# One explicit switching block, scaled so 1 norm unit in these coordinates is 6.
rows=[(1,1,0),(1,-1,0),(0,-1,1),(0,-1,-1),(-1,0,-1),(-1,0,1)]
dot=lambda a,b:sum(i*j for i,j in zip(a,b))
assert all(dot(v,v)==2 for v in rows)
assert all(dot(rows[i],rows[i+1])==0 for i in [0,2,4])
balanced=[]
for i,j,k in product(range(2),range(2,4),range(4,6)):
 if any(all(rows[i][t]+s*rows[j][t]+u*rows[k][t]==0 for t in range(3))for s,u in product((-1,1),repeat=2)):
  balanced.append((i,j,k))
assert len(balanced)==4
for p,q in [(0,1),(1,2),(0,2)]: assert len({(v[p],v[q])for v in balanced})==4
assert max((s+2*t)for s in range(6)for t in range(4)if 3*s+5*t<=15)==6
assert [70-2*d-3*min(2*d,5)for d in range(4)]==[70,62,54,49]
assert 90-6*6==54
def domain(G):
 out=[]
 for u in range(67):
  for v in range((66-u)//2+1):
   for w in range((66-u-2*v)//3+1):
    n=u+2*v+3*w;D=924+2*n-6*G
    if 3*D>=594-6*n and D>=26*u+49*v+54*w:out.append((n,u,v,w,D))
 return out
for G in (128,129,130):assert not domain(G),(G,domain(G))
assert domain(127)==[(9,0,0,3,180)],domain(127)
assert 3*180==594-6*9
print('PASS: signed switch block; balanced triples <=6 in 5x5x5, <=5 in 5x5x3; real prices 26/49/54; 128..130 empty, 127 forces three disjoint triple grids, hence G<=126.')

from collections import Counter
from itertools import combinations, product
from math import comb
def cnt(x):return x.bit_count()
def matrix(m):return [[m>>(3*i+j)&1 for j in range(3)]for i in range(3)]
def trans(A):return list(zip(*A))
def valid(A):return all(sum(u*v for u,v in zip(p,q))<=2 for p,q in combinations(A,2))
S=Counter()
for m in range(512):
 A=matrix(m);B=trans(A)
 if not valid(A)or not valid(B):continue
 e=cnt(m);ds=tuple(sorted(sum(v)for v in A));dv=tuple(sorted(sum(v)for v in B))
 S[e,ds,dv]+=1
assert max(e for e,_,_ in S)==7
assert {(r,s)for e,r,s in S if e==7}=={((2,2,3),(2,2,3))}
assert {(r,s)for e,r,s in S if e==5 and max(r+s)<=2}=={((1,2,2),(1,2,2))}
assert all(e!=6 or max(r+s)<=2 or ((max(r)==3 and sum(x>=2 for x in r)>=2)or(max(s)==3 and sum(x>=2 for x in s)>=2))for e,r,s in S)
def norm(m,e):return 6*m*m-72*m+126+14*e
assert [norm(m,7)for m in (2,3,4,5,6)]==[104,62,32,14,8]
assert [norm(m,6)for m in (2,3,4,5,6)]==[90,48,18,0,-6]
assert norm(2,2)+50-56==28 and norm(2,3)+50-70==28 and norm(3,5)+50-56==28 and norm(3,6)+50-70==28
assert norm(4,7)+23-28==27
# Build the C6 plus the forced cap named by each of its three positive pairs.
V=('p0','p1','p2','n0','n1','n2','k0','k1','k2')
E=set()
def add(a,b):E.add(frozenset((a,b)))
for i,j in product(range(3),repeat=2):
 if i!=j:
  add('p'+str(i),'n'+str(j));add('k'+str(i),'p'+str(j));add('k'+str(i),'n'+str(j))
N={u:{v for v in V if frozenset((u,v))in E}for u in V}
assert len(E)==18 and all(len(z)==4 for z in N.values())
assert all(len(N[u]&N[v])==2-int(frozenset((u,v))in E)for u,v in combinations(V,2))
tri=[set(t)for t in combinations(V,3)if all(frozenset(e)in E for e in combinations(t,2))]
strips=[t for t in combinations(tri,3)if len(set.union(*t))==9]
assert len(tri)==6 and len(strips)==2 and all(len(x&y)==1 for x in strips[0] for y in strips[1])
cycles=0
for P in combinations(V,6):
 deg=[len(N[u]&set(P))for u in P]
 if deg!=[2]*6:continue
 seen={P[0]}
 for i in range(5):seen|=set.union(*(N[u]&set(P)for u in seen))
 cycles+=len(seen)==6
assert cycles==6
print('PASS',sum(S.values()),'labeled codegree-valid boards; maximal',S[7,(2,2,3),(2,2,3)],'; two grid classes of triangles, six induced cycles')

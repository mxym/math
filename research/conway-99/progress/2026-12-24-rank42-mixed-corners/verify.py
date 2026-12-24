"""Exact local shape and integer cost checks; no solver required."""
from itertools import combinations,product
V=['p','A0','A1','B0','B1','x','y','z','r']
def ed(a,b):return frozenset([a,b])
edges={ed(a,b)for T in [('p','A0','A1'),('p','B0','B1')]for a,b in combinations(T,2)}
for X,a,b in [('x','A0','B0'),('y','A1','B0'),('z','A0','B1'),('r','A1','B1')]:
 edges.update([ed(X,a),ed(X,b)])
edges.update([ed('r','y'),ed('r','z')])
def ch(e):
 return {x:4-sum(x in p for p in e)for x in V}
v=ch(edges)
assert len(edges)==16 and [v[x]for x in V]==[0,0,0,0,0,2,1,1,0]
v1=ch(edges|{ed('x','r')})
assert [v1[x]for x in ['x','y','B0','r']]==[1,1,0,-1]
def w(x):return (3 if x=='x'else -int(ed('x',x)in edges))-v[x]
assert [w(x)for x in V]==[0,-1,0,-1,0,1,-1,-1,0]
neg=[a for a in V if w(a)==-1]
assert {e for e in edges if e.issubset(neg)}=={ed('A0','z'),ed('B0','y')}
assert [p for p in range(16)if 17+4*(p+1)<=30-p]==[0,1]
assert 23+28-2*14==23 and 23+(23+23-10)-2*18==23
print('nine named sites, 16/17 edges, forced signs, exact two disjoint negative edges and S1 pairing PASS')
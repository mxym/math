from fractions import Fraction as Q
from itertools import combinations,product
from collections import Counter

def edge(a,b):return tuple(sorted((a,b)))
# Three size-two centre labels, their internal matching, and the three cross-matchings.
prisms=0;forbidden=0
for ways in product(range(2),repeat=3):
 g={edge(2*i,2*i+1)for i in range(3)}
 for (i,j),w in zip(combinations(range(3),2),ways):
  g.update(edge(2*i+x,2*j+(x^w))for x in (0,1))
 adj=lambda a,b:edge(a,b)in g
 too_many=any(sum(adj(a,x)and adj(b,x)for x in range(6))>2 for a,b in combinations(range(6),2))
 tris=[x for x in combinations(range(6),3)if all(adj(a,b)for a,b in combinations(x,2))]
 if too_many:
  assert not tris;forbidden+=1
 else:
  assert len(tris)==2 and set(tris[0]).isdisjoint(tris[1])
  assert all(sum(adj(a,b)for b in tris[1])==1 for a in tris[0])
  prisms+=1
assert (prisms,forbidden)==(4,4)
# Full neighbourhood on the 39 vertices, prisms labelled by (role, row bit).
C=(0,1,2);rows=[[[3+6*h+2*r+b for r in range(3)]for b in range(2)]for h in range(6)]
G={edge(a,b)for a,b in combinations(C,2)}
for U,V in rows:
 for a,b,c in zip(C,U,V):G.update([edge(a,b),edge(a,c),edge(b,c)])
 for line in (U,V):G.update(edge(a,b)for a,b in combinations(line,2))
def adj(a,b):return edge(a,b)in G
def inn(x,y):return 7*(3*len(set(x)&set(y))-sum(adj(a,b)for a in x for b in y)+1)
assert inn(C,C)==28
assert all([inn(C,u)==inn(C,v)==inn(u,v)==-14 for u,v in rows])
for h,(u,v)in enumerate(rows):
 assert inn(u,u)+inn(v,v)-2*inn(u,v)==84
 for r,s in rows[:h]:
  assert [inn(x,y)for x in(u,v)for y in(r,s)]==[7]*4
 for a,b in combinations((*u,*v),2):
  known=sum(adj(a,x)and adj(b,x)for x in range(39))
  assert known==2-int(adj(a,b))
assert sum(1 for r in range(99)if r>=39)==60 and 60//3==20
assert (14-6,14//2-6)==(8,1)
profiles=0;best=-1
for ms in product(range(4),repeat=6):
 n=sum(m in(0,3)for m in ms);q=sum((3-2*m)**2 for m in ms)
 assert q==6+8*n
 if Q(7,4)+Q(7,12)*q<=28:
  assert n<=4;profiles+=1;best=max(best,n)
assert best==4
assert (99*14//6,13+13-3,3*13-2*3)==(231,23,33)
D=[(u,v,w)for u in range(18)for v in range(11)for w in range(8)if 13*u+23*v+33*w<=231]
n=lambda t:t[0]+2*t[1]+3*t[2]
assert max(map(n,D))==21 and [x for x in D if n(x)==21]==[(0,0,7)]
assert max((6*n(x)+4*(231-n(x)))//6 for x in D)==161
assert [(a,b)for a,b in product((7,0,-14),repeat=2)if a+b==-7]==[(7,-14),(-14,7)]
assert [(a,b)for a,b in product((7,0,-14),repeat=2)if a+b==14]==[(7,7)]
print('PASS: 4/4 labelled prism/forbidden components;',profiles,'Bessel-admissible profiles; at most 4 homogeneous prisms.')
print('PASS: closed neighbourhood prices 13/23/33; full triangles <=21, all grids <=161; equality forces seven spreads.')

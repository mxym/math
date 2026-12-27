from collections import Counter
from itertools import combinations
from math import comb
def part(n,m,pre=()):
 if not n:yield pre
 for a in range(1,min(n,m)+1):yield from part(n-a,a,pre+(a,))
rows=[]
for t in part(14,14):
 k=len(t);s=sum(x%2 for x in t)
 if s and s<8:continue
 # At each root pair there are at most two missing slots.
 # For a set of r exceptional vertices its internal holes contribute twice.
 d=[4*x for x in t]
 if any(sum(d[:r])>2*r*(r-1)+sum(min(2*r,y) for y in d[r:])for r in range(1,k+1)):continue
 rows.append((s,t))
assert len(rows)==13 and Counter(s for s,t in rows)=={0:1,8:5,10:4,12:2,14:1}
assert [t for s,t in rows if not s]==[(2,)*7]
for s in (8,10,12,14):
 for e in range(comb(s,2)+1):
  if s*(s-8)<e or (s*(s-8)-e)%4:continue
  H=(s*(s-8)-e)//4
  if e>s+H:continue
  assert e<={8:0,10:12,12:16,14:28}[s]
Q=((0,14,0),(2,7,5),(0,8,6))
assert [sum(r)for r in Q]==[14]*3
ns=(8,56,35)
assert sum(ns)==99 and all(ns[i]*Q[i][j]==ns[j]*Q[j][i]for i,j in combinations(range(3),2))
for s,t in sorted(rows):print('odd sites',s,'positive defects',*t)
print('PASS: all D=259 possibilities give 13 integral partitions, the all-even case is seven twos; odd-set edge upper bounds 0/12/16/28, and the eight-set equitable parameters.')

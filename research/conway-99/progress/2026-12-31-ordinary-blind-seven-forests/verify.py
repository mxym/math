from itertools import combinations, combinations_with_replacement
from math import comb
from collections import Counter
X=range(8);hub=set(range(5))
opts=[set(a)for k in (3,4,5)for a in combinations(X,k)if len(set(a)&hub)<=1]
z=0
for a,b,c in combinations(opts,3):
 if any(len(s&t)>1 for s,t in ((a,b),(a,c),(b,c))):continue
 assert [len(a),len(b),len(c)]==[3]*3
 assert {tuple(sorted(t-hub))for t in (a,b,c)}==set(combinations((5,6,7),2))
 assert len(set.union(*(t&hub for t in (a,b,c))))==3
 z+=1
assert z==60
four=[set(t)for t in combinations(X,4)]
assert not any(max(len(a&b),len(a&c),len(b&c))<=1 for a,b,c in combinations(four,3))
P=[v for n in range(1,6)for v in combinations_with_replacement((1,2,3),n)if sum(v)==5]
assert len(P)==5
data=[]
for parts in P:data.append((11-sum(v+1 for v in parts),sum(v-1 for v in parts)))
for parts in ((2,),(1,1)):data.append((11-4-sum(v+1 for v in parts),3+sum(v-1 for v in parts)))
assert max(t for t,w in data)==4 and [k for k,t in enumerate(data)if t[1]==4]==[5]
assert 9-max(w for t,w in data)==5 and min(9-w-3 for t,w in data)==2
print('PASS:',z,'labelled claw neighbor triples; 0 /',comb(70,3),'bad three-center diagrams; 5+2 blind forests; min height-one collisions 5.')

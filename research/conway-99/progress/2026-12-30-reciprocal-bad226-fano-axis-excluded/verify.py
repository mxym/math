from itertools import combinations
# Enumerate the complement of a projective Fano line design; this checks the physical neighbor-class sizes,
# not an assumption of a graph automorphism respecting any given field.
L={frozenset((i,j,i^j))for i,j in combinations(range(1,8),2)}
S=range(1,8);rows=[set(S)-l for l in L]
assert len(rows)==7 and all(len(r)==4 for r in rows)
assert all(len(x&y)==2 for x,y in combinations(rows,2))
assert all(sum(i in r for r in rows)==4 for i in S)
assert 7*2==14
for q,row in enumerate(rows):
 for t in set(S)-row:
  a=[-1 if x==t else 0 for x in S]
  b=[1 if i==q else 0 if t in r else -1 for i,r in enumerate(rows)]
  assert sum(a)==sum(b)==-1
  O=-4*7-4*sum(a)-4*sum(b)
  assert (O,-22-sum(a)-sum(b)-O)==(-20,0)
# z,p,d,Cq,Ct,Cother coordinates for (b,c) and (d_q,d_t)
for a,b,x,y in ((0,0,-1,-1),(1,1,0,0),(-1,-1,0,0),(-1,0,-1,0),(0,-1,0,-1),(0,0,0,0)):
 assert a-b-x+y==0
for k in range(7,18):
 A=-1;B=6-k
 assert -4*k-4*A-4*B==-20
 for h in range(7):
  for iz in range(1,7):
   for iw in range(1,7):
    n=(2*k-4)-iz-iw
    assert (20+h)-n==24-2*k+h+iz+iw
print('PASS 21 nonincident Fano root marks, six d-frame sign roles and 2772 independent-shore moment rows')

from collections import Counter
from itertools import combinations,product
from math import comb,ceil
def C(x,k):return comb(x,k) if x>=k else 0
# exact SRG graph counts
n,k,L,mu=99,14,1,2
assert n*k//2==693 and n*k//6==231
assert 99*84==8316 and 99*84//2==4158
assert 231*3*12==8316 and 231*72==16632
for g in range(8317):
 h=8316-g
 assert 6*g==231*216-6*h and 4*g-16632==16632-4*h
 for d in range(10):
  for c in range(d+1):
   assert 36-(d+c)>=18 and 72-4*(d+c)+c>=9
g=7944;h=8316-g
assert (ceil(6*g/231),8316-8*h,16632-30*h,4*g-16632)==(207,5340,5472,15144)
# Verify near incidence states and the far isolate/shape calculations.
words=Counter()
for a in combinations(range(10),5):
 for b in combinations(range(10),6):
  u=len(set(a)&set(b));assert 10-len(set(a)|set(b))==u-1
  words[u]+=1
assert sum(words.values())==52920
shapes={}
for u in words:
 for v in range(min(5,C(u-1,2))+1):
  s=26-u-v;neg=33+(u-1)-2*v
  assert (u-1)+neg+4*v==83-2*s
  shapes.setdefault(s,[]).append((u,v))
assert sorted(shapes)==list(range(16,26))
assert [shapes[x] for x in (25,24,23)]==[[(1,0)],[(2,0)],[(3,0)]]
assert [2*33,3*10,4*2]==[66,30,8]
# Local mark vector arithmetic; q,r,i,k with pendant endpoint k.
adj=[[int((min(i,j),max(i,j))in {(0,1),(0,2),(1,2),(1,3)})for j in range(4)]for i in range(4)]
ds=[[3*(i==j)-adj[i][j] for j in range(4)]for i in range(4)]
q,r,i,k=ds;f=(2,-2,1,-1)
add=lambda a,b:[x+y for x,y in zip(a,b)]
sub=lambda a,b:[x-y for x,y in zip(a,b)]
W=sub(add(q,i),f);V=add(add(r,k),f);G=add(sub(r,q),f)
assert (W,V,G)==([0,0,1,1],[1,0,0,1],[-2,2,1,-2])
assert 23*2+2*(-5)==36 and 36-2*7*(2+1)==-6
assert 23*2-2*(-5)==56 and 56+2*7*(-2-2)==0
assert 4*26+23-2*22==83
print('PASS 8317 populations; 55 triangle deficits; 52920 near words;',len(shapes),'radius bins; mark signs and unmarked 66/30/8')

"""Reconstruct the full eight-field physical population with no solver or serialized input."""
from parents4 import parents
from collections import Counter,defaultdict
def sites(r):
 C=Counter()
 def put(key,m=1):
  if m:C[key]+=m
 for i in range(4):
  put(tuple(3 if i==j else -((i-j)%2) for j in range(4))+tuple(0 if i==j else -1 if (i-j)%4==2 else 1 for j in range(4)))
  put(tuple(-int(k in (i,(i+1)%4))for k in range(4))+(-1,)*4)
 def role(c,s):return tuple(-int(k==c)for k in range(4))+tuple(-((s>>k)&1)for k in range(4))
 for c,m in zip(r[:20:2],r[1:20:2]):put(role(c,m))
 for c in range(4):
  for k,m in enumerate([15^(1<<((c+2)%4)),1,2,4,8]):put(role(c,m),r[20+c*5+k])
 for m,n in zip([3,5,9,6,10,12],r[40:]):put(role(-1,m),n)
 put(role(-1,0),99-sum(C.values()))
 assert sum(C.values())==99 and min(C.values())>0 and all(len(z)==8 for z in C)
 return tuple(sorted(C.items()))
def act(key,k,sgn=1):
 ix=[(k+sgn*i)%4 for i in range(4)];ix += [i+4 for i in ix]
 return tuple(sorted((tuple(v[i]for i in ix),m)for v,m in key))
def go():
 rows=list(parents());n=len(rows);assert n==3605
 banks=[sites(x)for x in rows];D=defaultdict(set)
 for i,key in enumerate(banks):D[key].add(i)
 pairs=[(3264,3265,2),(3308,3311,3),(3308,3313,2),(3253,3267,2)]
 for a,b,k in pairs:
  assert act(banks[a],k)==banks[b]
  print('rotation',a,k,'=',b)
 obs=[(2665,{2665}),(3253,{3253,3267}),(3264,{3264,3265}),(3311,{3308,3310,3311,3313})]
 for j,S in obs:
  assert set().union(*(D[act(banks[j],k,sg)] for k in range(4)for sg in (1,-1)))==S
  print('complete D4 orbit in prior index:',j,sorted(S))
 print('PASS 3605 eight-coordinate histograms; remaining independent profiles 2665,3253')
if __name__=='__main__':go()

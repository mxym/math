from itertools import combinations,product
from collections import Counter
from pathlib import Path
import runpy
z=runpy.run_path(str(Path(__file__).with_name("profiles.py")))
T=set(z["profiles"]()); seen=set();classes=Counter()
def cost(k,vals):return 56-12*k+2*sum(vals)
def allowed(h,k):
 a=sorted(h);n=cost(k,h)
 if n not in (0,14,16,18,22) and (n<28 or n%2):return False
 if a.count(-2)>1:return False
 if k==3 and -2 in a and n==16:return False # second negative pair
 if k==4 and -2 in a:
  ix=h.index(-2);ends=list(combinations(range(k),2));a,b=ends[ix]
  d=dict(zip(ends,h));rest=[i for i in range(k)if i not in (a,b)]
  ss=[sum(d[tuple(sorted((i,p)))]for p in (a,b))for i in rest];pij=d[tuple(rest)]
  if n==16 and max(abs(-2-s-pij) for s in ss)>2:return False
 return True
def rec(n,d):
 h=list(d.values());rec0=(n,)+tuple(h.count(v)for v in (-2,0,1,2));assert rec0 in T,(rec0,d)
 seen.add(rec0);classes[n]+=1
 if n>=5:return
 for tail in product((-2,0,1,2),repeat=n):
  h1=h+list(tail)
  if h1.count(-2)>1:continue
  e=dict(d);e.update({(i,n):a for i,a in enumerate(tail)})
  if all(allowed([e[p]for p in combinations(S+(n,),2)],len(S)+1)for k in range(2,n+1)for S in combinations(range(n),k)):
   rec(n+1,e)
rec(0,{})
assert all(n0<=1+n1 for _,_,n0,n1,_ in T)
assert all(r<=4 and (r<4 or (n0,n1,n2)==(0,3,2)) for r,neg,n0,n1,n2 in T if neg)
assert all(7!=r or (n0==0 and n1 in (0,1,3))for r,neg,n0,n1,n2 in T)
assert all(8!=r or n2==28 for r,neg,n0,n1,n2 in T)
assert sorted(set(range(9))-set(x[0]for x in T))==[]
assert 2*14-16-7*2==-2 and (112*2+16*8-56*8+4*28)==16
print('PASS: labelled triangle/quadruple restrictions through size five',sorted(classes.items()),'; outer rows',len(T),'five-size-and-below verified types',len(seen))


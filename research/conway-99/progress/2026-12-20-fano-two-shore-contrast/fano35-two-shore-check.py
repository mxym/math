import json,itertools,collections
from pathlib import Path
root=Path(__file__).resolve().parent
T=[t for i,t in enumerate(itertools.combinations(range(7),3))if 2908840579>>i&1]
H=[[T.index(tuple(sorted(w[i]for i in t)))for t in T]for w in itertools.permutations(range(7))if {tuple(sorted(w[i]for i in t))for t in T}==set(T)]
L=[tuple(i-1 for i in range(1,8)if (i&j).bit_count()%2==0)for j in range(1,8)]
planes={tuple(sorted(tuple(sorted(v[i]for i in t))for t in L))for v in itertools.permutations(range(7))}
def edgepi(m):return tuple((i,j)for i,j in enumerate(m)if i<j)
def canonical(pi,ma,nu,exchange=True):
 def img(h,m):return tuple(sorted(tuple(sorted((h[a],h[b])))for a,b in m))
 def key(h,rev):
  a,b,d=img(h,pi),img(h,ma),img(h,nu)
  return(d,b,a)if rev else(a,b,d)
 return min(key(h,r)for h in H for r in (range(2)if exchange else range(1)))
def check(rows):
 a,b=set(),set()
 for pi,ma,nu,c,endpoint in rows:
  pi,ma,nu=[tuple(map(tuple,f))for f in(pi,ma,nu)]
  assert sum(c)==0 and all(sorted(sum((list(t)for t in f),[]))==list(range(14))for f in(pi,ma,nu))
  assert all(len(set(T[i])&set(T[j]))<=1 for f in(pi,ma,nu)for i,j in f)
  p=sorted(c[i]+c[j]for i,j in pi);n=sorted((c[i]+c[j]for i,j in nu),reverse=True)
  z=[sum(c[i]for i in range(14)if k in T[i])for k in range(7)]
  score=63*sum(x*x for x in c)-42*sum(c[i]*c[j]for i,j in ma)-7*sum(x*x for x in z)-9*sum(x*x for x in p+n)
  minprod=min(sum(x*y for x,y in zip(sorted(-sum(p[i]for i in l)for l in B),n))for B in planes)
  assert score-6*minprod==endpoint<0
  a.add(canonical(pi,ma,nu,False));b.add(canonical(pi,ma,nu,True))
 print('verified',len(rows),'certificates; ordered-shore design orbits',len(a),'allowing shore exchange',len(b))
if __name__=='__main__':
 check(list(map(json.loads,(root/'fano35-two-shore-fixed.jsonl').read_text().splitlines())))

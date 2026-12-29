from itertools import product,combinations
import runpy
from pathlib import Path
D=runpy.run_path(str(Path(__file__).with_name('physical.py')));vi=D['viable'];me=D['me']
def forms(e,allcap=False):
 # a block: (count, two unique co-caps, magnitude of checkerboard correlation)
 bl=[(0,0,0,0),(1,0,0,1),(2,0,0,2),(2,1,0,0),(2,0,1,0)]
 F=set()
 for a in product(bl,repeat=e*e):
  if any(sum(a[e*i+j][1]for j in range(e))>1 for i in range(e))or any(sum(a[e*i+j][2]for i in range(e))>1 for j in range(e)):continue
  k=sum(c[0]for c in a);u=sum(c[1]for c in a);v=sum(c[2]for c in a)
  bc1=sum(c[3]==1 for c in a);bc2=sum(c[3]==2 for c in a);bc0=e*e-bc1-bc2
  for rr in (range(u,e+1)if allcap else (e,)):
   for ss in (range(v,e+1)if allcap else (e,)):
    st1=20*e-2*k-2*(rr+ss)+2*(u+v);st0=2*e*(13-2*e)-st1
    sE=52-18*e+k;sN=(13-2*e)**2-sE
    if min(st0,st1,sE,sN)>=0:F.add((bc0,bc1,bc2,st0,st1,sE,sN))
 return F
def price(n,F,S):
 # Doubled integer Lagrange multipliers. All lower bounds are exact.
 q=range(-n,n+1,2)
 D=range(-25,6);Ls=range(41)
 from functools import lru_cache
 @lru_cache(None)
 def v(b,c):return min(2*b*x*x-c*x for x in q)
 def vv(f,L,M):
  b0,b1,b2,s0,s1,e,t=f
  return 2*(4*b0+2*s0)*(n%2)+b1*v(4,L)+b2*v(4,2*L)+s1*v(2,L)+e*v(1,L+M)+t*v(1,M)+L*S-M*n
 # choose a single uniformly valid dual, not a pattern-specific optimum.
 best=max((min(vv(f,L,M)for f in F),L,M)for L in Ls for M in D)
 return best[0]
def vb(e,n):
 if n==0:return 0
 pick=list(vi(n,e,0))
 if not pick:return None
 S=min(s for l,s,v in pick);cl=min(v for l,s,v in pick)
 if e in (1,2):cl=max(cl,(price(n,forms(e),S)+1)//2)
 # Nine Split cap proved without accepting n>9. All q=0 and positive e schools acceptable.
 if 39*cl>(169*n+7*n*(n-1))*39+338*n-2*n*n:return None
 return max(0,(cl-169*n-n*(n-1)+15)//16)

def main():
 from math import comb
 expected=[[0,0,0,0,0,0,0,0,0,24],[0,0,0,0,0,0,0,0,4],[0,0,0,0,0,0,0,0,13],[0]*7,[0]*2]
 md=[9,9,9,6,1]
 for e in range(5):
  for w in range(min(21-5*e,2*comb(e,2))+1):
   if w or e>=3 or e==0:assert all(not list(vi(n,e,w))for n in range(md[e]+1,15))
   elif e in (1,2):
    n=10;S=min(s for l,s,v in vi(n,e,0));p=price(n,forms(e,True),S)
    assert (S,p)==((288,5064)if e==1 else(280,4936))
    assert 39*p>2*((169*n+7*n*(n-1))*39+338*n-2*n*n)
  for n in range(15):
   lb=vb(e,n)
   assert lb==(expected[e][n] if n<len(expected[e]) else None),(e,n,lb)
 print('9/9/9/6/1 all palettes; 9/8/8/6/1 on opposite caps/no wedges; exact bottom V-pair table',expected)
 return expected
if __name__=='__main__':main()

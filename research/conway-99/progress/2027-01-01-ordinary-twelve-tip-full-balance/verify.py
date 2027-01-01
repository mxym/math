import ast
from pathlib import Path
D=Path(__file__).resolve().parent
from collections import Counter
from itertools import combinations_with_replacement
Y=Counter(dict(ast.literal_eval((D/'weights.txt').read_text())))
from itertools import product
from math import comb
def all_tips():
 for e in (0,1):
  for c in range(2,12-e):
   for b in range(12-e-c):
    g=11-e-c-b
    for h1,h2,h4,h5 in product(range(c+1),range(c+1),range(c+1),range(2-e)):
     h3=c-h1-h2-h4-h5
     if h3<0:continue
     h=(h1,h2,h3,h4,h5)
     ls=[n for n,p in enumerate(h,1)for _ in range(p)]
     w=b+sum(ls)
     if w%3:continue
     a=w//3
     if not a or b>a:continue
     L=lambda q:comb(q,2)-max(0,q-6)
     if 3*a>L(c+b) or 3*a-2*b>L(c):continue
     X=[max(0,2*n+1-c)for n in ls]
     if any(x>n for x,n in zip(X,ls)):continue
     bump=sorted(max(0,2*n+2-c-x)for n,x in zip(ls,X)if 2*n+2-c<=n)
     j=2*max(0,c-6)
     if len(bump)>=j and sum(X)+sum(bump[:j])<=2*b:yield e,g,a,b,c,h
T=list(all_tips()); tlist=[];lis={};etype=set()
for e,g,a,b,c,h in T:
 t=(e,c,a==b);etype.add(t)
 for n,v in enumerate(h,1):
  if v:lis[t,n]=1
 z=Y['t']+e*Y['e']+g*Y['G']+a*Y['a']+b*Y['b']+min(b,1+e)*Y['O']+(1-e)*a*Y['u']+2*b*Y[t,'p']+(a-b)*Y[t,'n']+sum(Y[t,n]*v for n,v in enumerate(h,1))
 tlist.append(z)
els=[]
for t,w in combinations_with_replacement(sorted(etype),2):
 e,c,d=t;ee,cc,dd=w
 for n in range(1,(10-e-ee)//2+1):
  if (t,n)not in lis or(w,n)not in lis:continue
  for x in range(max(0,2*n+1-c,n if d else 0),n+1):
   for y in range(max(0,2*n+1-cc,n if dd else 0),n-x+1):
    r=n-x-y;z=(not e and not ee)*Y['uu']-Y[t,n]-Y[w,n]-x*Y[t,'p']-y*Y[w,'p']-r*(Y[t,'n']+Y[w,'n']);els.append(z)
assert len(T)==1837 and min(tlist)==-8 and len(els)==2645 and min(els)==-2
assert {q:n for q,n in Y.items()if isinstance(q,str)and n}==dict(G=-109,a=335,b=-888,e=-128,t=1000,uu=2)
for m in range(24):
 for s in range(62):
  top=12*Y['t']+10*Y['e']+2*(61-m-s)*Y['G']+4*m*Y['a']+2*m*Y['b']+Y['uu']
  assert top==-2576+218*(s-m)
  if -96-2*s<=top:assert s>=m+12
print('PASS: tips 1837/min -8, edges 2645/min -2, 220s >= 218m+2480, s >= m+12 for 0<=m<=23.')

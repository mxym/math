from itertools import combinations, product
from math import comb,gcd
def profiles():
 T=set()
 for n in range(5):
  pairs=list(combinations(range(n),2))
  for x in product((-2,0,1,2),repeat=len(pairs)):
   if x.count(-2)>1:continue
   h=dict(zip(pairs,x))
   if any(20+2*sum(h[p]for p in combinations(s,2)) not in (14,16,18,22,28,30,32)for s in combinations(range(n),3)):continue
   if n==4 and 8+2*sum(x) not in (0,14,16,18,22,28,30,32):continue
   if -2 in x:
    a,b=pairs[x.index(-2)]
    if any(sorted((h[tuple(sorted((i,a)))],h[tuple(sorted((i,b)))]))not in ([0,1],[1,2])for i in range(n)if i not in (a,b)):continue
    if n==4 and sorted(x)!=[-2,1,1,1,2,2]:continue
   T.add((n,)+tuple(x.count(j)for j in (-2,0,1,2)))
 for n in range(5,9):
  L=[(1,0)]+[(0,j)for j in range(2*n//3+1)] if n<=6 else [(0,k)for k in (0,1,3)]if n==7 else [(0,0)]
  for z,k in L:T.add((n,0,z,k,comb(n,2)-z-k))
 return sorted(T)
def generate():
 # w0,w1,w2,wn. Genuine E/F accounting optional via upper and lower exceptional occurrence.
 T=profiles();pool=set()
 for a,b,c in product(range(4),repeat=3):
  if not any((a,b,c))or gcd(a,gcd(b,c))>1:continue
  for d in sorted({-3*c,0,1,-2*c,-4*c,-6*c}):
   y=[min(a*z+b*e+c*t+d*n for k,n,z,e,t in T if k==j)for j in range(9)]
   hull=[]
   for j,yj in enumerate(y):
    while len(hull)>=2:
     k,v=hull[-2];l,w=hull[-1]
     if(j-l)*(w-v)<(l-k)*(yj-w):break
     hull.pop()
    hull.append((j,yj))
   for (k,v),(l,w)in zip(hull,hull[1:]):
    if w<=v:continue
    den=l-k;tt=w-v;cc=k*tt-v*den
    assert all(den*(a*z+b*e+c*t+d*n)+cc>=tt*k for k,n,z,e,t in T)
    A=a*2*den;B=b*den;C=c*den;E=(d+3*c)*den
    K=-32*tt;O=693*cc;F=9*c*den
    rows={ (A,B,C,0,F,K,O) } if E==0 else {(A,B,C,0,F,K+5*E,O),(2*A,2*B,2*C,E,2*F,2*K,2*O)} if E>0 else {(A,B,C,0,F,K,O),(A,B,C,0,F-3*E,K+28*E,O-2079*E)}
    for row in rows:
     g=0
     for x in row:g=gcd(g,x)
     pool.add(tuple(x//g for x in row))
 return sorted(pool)
if __name__=='__main__':print(len(profiles()),len(generate()))


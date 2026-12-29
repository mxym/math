"""Independent enumerative check in the unscaled space using a nonsingular reverse-ordered pivot."""
from itertools import product,combinations
from collections import defaultdict,Counter
from functools import lru_cache
from math import prod
# Actual pair signs of midpoint fields; station Gram of the doubled directions below.
plus={(1,2),(1,3),(1,4),(2,3),(2,5),(3,6),(4,5),(4,6),(5,6)}
def s(i,j):return 1 if tuple(sorted((i,j))) in plus else -1
K=[[50 if i==j else 6*s(i,j) for j in range(7)]for i in range(7)]
def det(M):
 if not M:return 1
 return sum((-1)**j*x*det([row[:j]+row[j+1:] for row in M[1:]])for j,x in enumerate(M[0]))
I=next(q for q in combinations(range(6,-1,-1),5) if det([[K[i][j]for j in q]for i in q])%7)
print('audit reversed nonsingular pivot',I,flush=True)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
# w'_j has norm 50; keep every one of the 7^6 coefficient words of this norm.
# The stamp records actual products Q.w'_j and w_i.w'_j, modulo seven.
sphere=[]
for a,r in product(range(7),product(range(7),repeat=5)):
 U=[dot(r,[K[i][j]for j in I])for i in range(7)]
 if (22*a*a+sum(r[k]*U[I[k]] for k in range(5))-50)%7==0:
  sphere.append(([a]+list(r),[U[i]for i in I],U,22*a%7))
pool=defaultdict(list)
for old in combinations(range(7),2):
 i,j=old;si=s(i,j)
 for z,du,U,qz in sphere:
  if (U[i]-si*U[j])%7==0:pool[old,qz,U[i]].append((z,[qz]+du,U))
S={0,1,2,3,4,7,-1,-2,-3,-4,-7}
@lru_cache(None)
def triple(A,B,C):
 # Three oriented fields: P, alpha*F, beta*G.
 return not any(54+2*(aa*A+bb*B+aa*bb*C)in (24,26)for aa,bb in product((1,-1),repeat=2))
def run():
 counts=Counter();forms=Counter()
 for a,b in combinations(range(7),2):
  t=s(a,b)
  for c,d in combinations(range(7),2):
   r=s(c,d)
   for sig in (-1,1):
    lists=[]
    for j in range(7):
     if j in (c,d):continue
     A=(3*s(c,j)-3*r*s(d,j))//2;T=sig*(3*s(c,j)+3*r*s(d,j))//2
     avail={}
     for i in range(7):
      if i in (a,b):continue
      B=(3*s(a,i)-3*t*s(b,i))//2;seen=set()
      for w in S:  # scalar product of the positive old and new summands
       ww=[[w,B-w],[A-w,w-A-B]]
       if any(val not in S for row in ww for val in row):continue
       keep=True
       for o in (a,b):
        z=11 if o==a else -11*t;v=T if o==a else t*T
        for k,e,f in product((1,-1),repeat=3):
         p=(22+e*k*6*s(o,i))//4
         q2=f*A+k*z+k*f*v
         assert q2%2==0
         if not triple(p,q2//2,ww[e==-1][f==-1]):keep=False;break
        if not keep:break
       if keep:seen.add((4*w-2*A-2*B)%7)
      avail[i]=seen
     vals=[(z,du)for z,du,U in pool[(a,b),2*A%7,2*T%7] if all(U[i]in l for i,l in avail.items())]
     lists.append((j,vals))
    k=sum(not v for j,v in lists);counts[k]+=1
    if k:continue
    # Reverse ordering from the other check; do literal recursive finite products.
    choices=[[]]
    for j,V in reversed(lists):
     choices=[C+[(j,du)]for C in choices for z,du in V if all(dot(z,dy)==K[j][i]%7 for i,dy in C)]
    forms[len(choices)]+=1
 assert counts=={0:504,1:54,2:108,3:216} and forms=={0:504}
 print('PASS independent doubled-vector enumeration',len(sphere),'norm-50 vectors; 882 signs/edges -> 504 joint -> 0')
if __name__=='__main__':run()

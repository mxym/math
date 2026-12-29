from itertools import product,combinations
from collections import Counter


from math import comb
def calc(a,b,z):
 # Fourier over F3 weighted by a symbol for +, another for -; use pair of integer coefficients for 1 and primitive third root.
 P={(0,0):(1,0)}
 for j in [1]*a+[2]*b+[0]*z:
  Q=Counter();R=Counter()
  for (p,m),(x,y)in P.items():
   for dx,dy,k in ((0,0,0),(1,0,j),(0,1,-j)):
    X,Y=[(x,y),(-y,x-y),(y-x,-x)][k%3]
    Q[p+dx,m+dy]+=X;R[p+dx,m+dy]+=Y
  P={k:(v,R[k])for k,v in Q.items()}
 return {k:2*x-y for k,(x,y)in P.items()}
H=[(6,6,10),(9,9,4),(0,15,7),(3,12,7),(6,9,7)]
A=[calc(*v)for v in H]
def req():
 C=Counter({(4,0):77,(4,4):2310,(3,3):3080,(2,2):231,(4,2):231,(6,1):1540,(8,0):165})
 # include cyclic shifts of coefficient patterns since all-ones word lies in the dual, and reversal.
 T=Counter()
 for (p,m),v in C.items():
  for q in set(__import__('itertools').permutations((p,m,22-p-m))):T[q[:2]]=max(T[q[:2]],v)
 return T
R=req()

def K(i,j):return sum((-1)**v*2**(i-v)*comb(j,v)*comb(22-j,i-v)for v in range(max(0,i-22+j),min(j,i)+1))
def trueEnum(h):
 n=3**h;b=(n-1)//2;kij=[[K(i,w) for w in (12,18,15)] for i in range(5)]
 remaining=[]
 for a in range(b+1):
  for c in range(b-a+1):
   d=b-a-c;w=(a,c,d);v=[2**i*comb(22,i)+2*sum(x*y for x,y in zip(w,kij[i]))for i in range(5)]
   if any(x<0 or x%n for x in v)or v[4]<385*n:continue
   remaining.append(w)
 R=req()
 # all levels
 keys=sorted(R,key=lambda k:k[0]+k[1]) + [(i,j)for i in range(23)for j in range(i+1)if i+j<=22 and (i,j) not in R]
 keys=list(dict.fromkeys(keys))
 cr=[(k,[p[k]for p in A],comb(22,k[0])*comb(22-k[0],k[1]))for k in keys]
 yes=[]
 for a,c,d in remaining:
  for zz in range(d+1):
   for v in range(d-zz+1):
    w=(a,c,zz,v,d-v-zz)
    for k,fv,start in cr:
     val=start+sum(x*y for x,y in zip(fv,w))
     if val<n*R[k] or val%n:break
    else:
     yes.append(w)

 assert len(remaining)==10 and yes==[(36,25,3,6,51),(54,16,3,6,42)]
 print("PASS: 10 radial profiles, 2 complete profiles, each asks for 3 distinct monosign words; maximum 1.")
trueEnum(5)

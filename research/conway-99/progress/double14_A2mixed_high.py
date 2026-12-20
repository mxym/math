"""Conway rank-38: finite local norm shells only. No imports beyond the standard library."""
from itertools import product
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
def sphere(d,r):return [x for x in product(range(7),repeat=d)if dot(x,x)==r]
def cost(p,s,r):
 if not p:return min((z-5)*(z+6)//242 for z in range(-80,81) if z%11==5 and z%7==r)
 return min(((z+1)**2-121*(z%2==0))//484 for z in range(-155,156) if z%11==10 and z%7==2*r%7 and(s or not z%2))
def enumerate_shell(p,anchor):
 V=sphere(2,(p-4)%7);B=18 if p==0 else 16;n=len(V);assert n==8
 W=[[cost(p,p,dot(a,b)) for b in V]for a in V];z=(0,3)
 az=[cost(0,p,dot(z,b)) for b in V];za=[cost(p,0,dot(z,b)) for b in V];limit=B+W[0][0]
 ct,bm=0,0;occ=[0]*n;rem=[limit-(v if anchor else 0) for v in za]
 def go(k,ar,sm):
  nonlocal ct,bm
  if k==n:ct+=1;bm=max(bm,sm);return
  cap=rem[k]//W[k][k]
  if anchor and az[k]:cap=min(cap,ar//az[k])
  for j in range(k):
   if occ[j]and W[j][k]:cap=min(cap,rem[j]//W[j][k])
  go(k+1,ar,sm)
  for t in range(1,cap+1):
   occ[k]=t
   for j in range(n):rem[j]-=W[j][k]
   go(k+1,ar-t*az[k],sm+t)
  for j in range(n):rem[j]+=W[j][k]*max(0,cap)
  occ[k]=0
 go(0,2,0);return ct,bm
def psd():
 V=sphere(3,3);n=len(V);assert n==56;tab=(-1,-2,0,2,0,-2,0)
 B=[[10 if a==b else -4 if all((x+y)%7==0 for x,y in zip(a,b)) else tab[dot(a,b)] for b in V]for a in V]
 # Symmetry + annihilating polynomial with exclusively nonnegative roots proves PSD.
 for i in range(n):
  for j in range(n):assert B[i][j]==B[j][i]<=2*(cost(0,0,dot(V[i],V[j]))-1)
 P=[[int(i==j)for j in range(n)]for i in range(n)]
 for r in [0,14,18,24,26]:P=[[sum(P[i][k]*B[k][j]for k in range(n))-r*P[i][j] for j in range(n)]for i in range(n)]
 assert not any(any(row)for row in P);print('56 signatures: exact PSD and pointwise domination')
if __name__=='__main__':
 for p,h,ans in [(0,0,(4900,9)),(1,0,(1086544,24)),(0,1,(222,8)),(1,1,(2002,15))]:
  got=enumerate_shell(p,h);print(p,h,got,flush=True);assert got==ans
 psd()

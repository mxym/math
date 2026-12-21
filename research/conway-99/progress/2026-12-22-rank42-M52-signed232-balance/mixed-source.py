"""Exploratory residue-resolved polar rows for rank42 with no eligible Fano."""
from pathlib import Path
import sys
p=PUBLIC
sys.path.insert(0,str(p/'user/unpublished-neighbor-sieve/shared-norm-18'))
from higher_moments import projections,root_projections,SHIFTS,GRAM,dot,times
from flint import fmpq_mat as Q
from itertools import product
from collections import Counter
from fractions import Fraction as F
Z={};exec((p/'hoff-source.py').read_text().split('def main():')[0],Z)
Z['illegal']={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,26),(2,28),(3,37)}
basic=Z['basic'];harm=Z['harmonic']
def anti(x):return min(x,tuple((-r)%7 for r in x))
G=[((i,j),((-t*j)%7,(t*i)%7)) for i,j in product(range(7),repeat=2) if (i*i+j*j)%7==1 for t in (1,-1)]
def phase(w,scale,g):
 x=tuple((w[i]+5*w[i+1])*pow(scale,-1,7)%7 for i in (0,2))
 return anti(tuple(v%7 for v in times(g,x)))
S=[None,*SHIFTS]
P={(sh,n):{at:W for at,W in projections(sh,n).items() if basic(*at)}for sh in S for n in (1,2,3)}
def N(n,sh,g,h,k):
 row=Counter();scale=1 if sh is None else 3;v2=9*dot(h,times(GRAM,h))
 for (a,t),ww in P[sh,n].items():
  for w in ww:
   x=3*dot(w,h)//scale
   z=harm(k,x,v2,2*n)
   if z:row[a,t,phase(w,scale,g)]+=(1+(a!=0))*z
 return row
def sub(z,x,f=1):
 z=z.copy()
 for k,w in x.items():z[k]+=f*w
 return z
H=[(int(i==j)for i in range(4))for j in range(4)]
H=[tuple(int(i==j)for i in range(4))for j in range(4)]
H+= [(1,2,3,1),(1,-1,1,-2),(2,-1,1,2),(0,1,0,1),(1,0,1,0),(1,1,-1,-1)]
O=[]
for k in (2,4,6,8,10,14):
 for sh,g,h in product(S,G,H):
  a,b,c=[N(n,sh,g,h,k)for n in (1,2,3)]
  if k==2: O.extend([sub(b,a,48),sub(c,a,195804)])
  else:
   u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312),14:(-2700,-72)}[k]
   O.append(sub(sub(c,a,-u),b,-v))
 print('harm',k,len(O),flush=True)
K=sorted(set().union(*(set(r)for r in O)))
ix={x:i for i,x in enumerate(K)}
A=[]
for ii in range(0,len(O),130):
 R,r=Q(A+[[z[x]for x in K]for z in O[ii:ii+130]]).rref()
 A=[[R[i,j]for j in range(len(K))]for i in range(r)]
print('orbits',len(K),'rank',r,flush=True)
Piv=[next(j for j,k in enumerate(row)if k)for row in A]
def red(row):
 R=[Q(row.get(k,0))for k in K] if False else [F(row.get(k,0))for k in K]
 for i,j in enumerate(Piv):
  if R[j]:
   z=R[j];R=[a-z*F(str(b))for a,b in zip(R,A[i])]
 return {k:str(v)for k,v in zip(K,R)if v}
def counts(a,t):return {k[2]for k in K if k[:2]==(a,t)}
for at in [(0,26),(1,25),(2,30),(2,32),(3,35),(4,44)]:
 V=sorted(counts(*at))
 print('residue',at,V,[red({(*at,V[0]):1,(*at,b):-1})for b in V[1:]],flush=True)
pair=((2,32),(3,35))
V=sorted(counts(*pair[0]));u=V[0]
for v in V[1:]:print('COMBO',v,red({(*at,z):sg for at in pair for z,sg in [(u,1),(v,-1)]}),flush=True)

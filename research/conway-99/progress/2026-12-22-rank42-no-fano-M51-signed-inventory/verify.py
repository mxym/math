"""Standard-library exact rank42 signed-inventory sieve; 56 is the only M51-specific input."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter,defaultdict
from math import lcm,gcd
import json

def rref(A,width):
 A=[list(map(Q,r))for r in A];j0=0;pv=[]
 for j in range(width):
  h=next((k for k in range(j0,len(A))if A[k][j]),None)
  if h is None:continue
  A[h],A[j0]=A[j0],A[h];q=A[j0][j];A[j0]=[v/q for v in A[j0]]
  for i in range(len(A)):
   if i!=j0 and A[i][j]:
    q=A[i][j];A[i]=[v-q*u for v,u in zip(A[i],A[j0])]
  pv.append(j);j0+=1
 return A,pv

def comp4(t):return [(a,b,c,t-a-b-c)for a in range(t+1)for b in range(t-a+1)for c in range(t-a-b+1)]

def main():
 J=json.loads(Path(__file__).with_name('signed-matrix.json').read_text());V=list(map(tuple,J['V']));B=[list(map(Q,r))+[int(i==j)for j in range(14)]for i,r in enumerate(J['R'])];R,pv=rref(B,8);assert len(pv)==6;L=[r[8:]for r in R[len(pv):]]
 E=[[-sum(r[:7]),*r[:7],-sum(r[7:]),*r[7:]]for r in L];ax=[j for j,u in enumerate(V)if 0 in u];di=[j for j,u in enumerate(V)if 0 not in u];chi=[1 if j in ax else -1 for j in range(8)];_,p=rref(E,16);assert len(p)==8
 for row in (chi+[0]*8,[0]*8+chi):assert len(rref(E+[row],16)[1])==8
 A,p=rref([v+[0]for v in E]+[[1]*16+[56]],16);assert p==list(range(9));den=lcm(*(v.denominator for r in A[:8]for v in r));F=[[0]+[-int(den*A[j][k])for k in range(9,16)]for j in range(8)];b=[int(den*A[j][-1])for j in range(8)];assert den==23
 ans=[];counts={};by=lambda h,ii:tuple(sum(r[i]*z for z,i in zip(h,ii))for r in F)
 for m in range(15):
  out=[];B=defaultdict(list)
  for y in comp4(m):
   d=by(y,di);B[tuple(v%den for v in d)].append((y,d))
  for x in comp4(m):
   a=by(x,ax);need=[-u-v for u,v in zip(a,b)]
   for y,d in B.get(tuple(v%den for v in need),()):
    X=[(u-w)//den for u,w in zip(d,need)];Y=[None]*8
    for group,idx in ((x,ax),(y,di)):
     for v,i in zip(group,idx):Y[i]=v
    if all(v>=w for v,w in zip(X,Y)):out.append((X,Y))
  ans.extend(out);counts[2*m]=len(out)
 expected=[]
 for j in range(4):expected.append(([7-j]*8,[j]*8))
 for j in range(2):
  for x in set(min(V[i],tuple(-v%7 for v in V[i]))for i in ax):
   for d in set(min(V[i],tuple(-v%7 for v in V[i]))for i in di):
    sel=[int(min(r,tuple(-v%7 for v in r))in(x,d))for r in V];expected.append(([3-j+7*v for v in sel],[j+v for v in sel]))
 assert sorted(ans)==sorted(expected);print('VERIFIED',len(ans),{k:v for k,v in counts.items()if v});assert all((x-y)%2 for X,Y in ans for x,y in zip(X,Y))
if __name__=='__main__':main()

from itertools import product,combinations
from collections import Counter
from fractions import Fraction as F
from math import ceil
def v4_census():
 V=[x for x in product(range(7),repeat=4) if x<tuple(-a%7 for a in x) and sum(a*a for a in x)%7==1]
 def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
 A={x:{y for y in V if x!=y and dot(x,y) in (0,1,6)} for x in V}
 H=Counter()
 def run(C,P,X):
  if not (P or X):
   H[len(C)]+=1
   if len(C)>4:
    assert len(C)==7 and all(dot(x,y)*dot(y,z)*dot(x,z)%7==1 for x,y,z in combinations(C,3))
   return
  v=max(P|X,key=lambda x:len(P&A[x]))
  for a in sorted(P-A[v]):
   run(C+[a],P&A[a],X&A[a]);P.remove(a);X.add(a)
 x=V[0];run([x],A[x].copy(),set())
 assert H=={4:1358,7:8}
v4_census()
u=F(2239139,2160231);v=F(162274,2160231);w=F(11867800,213862869);b=F(843941271446,71287623)
H=[]
for h in product(range(39),range(20),range(14),range(6)):
 s,t,j,k=h;N=sum(h);n=s+2*t+3*j+4*k;d=t+3*j+6*k
 if n<1 or n>38 or k==5:continue
 if k>=2 and N>5 or (k==1 and N>8) or j+k>5 or (j+k>=2 and t+j+k>5) or (j+k==1 and t>7):continue
 # All normalized directions have square 1, mutual products in {0,+1,-1}. An orthonormal 5-basis admits no further such direction.
 if j+k==5 and N>5:continue
 failed=False;D=[]
 for i in range(1,5):
  if not h[i-1]:D.append(0);continue
  # At most 4 distinct directions can be perpendicular to this one.
  others=sorted(l for l in range(1,5) for _ in range(h[l-1]-(l==i)))
  needed=max(0,N-5)
  if needed and (others[needed-1]+i>4 or sum(others[:needed])>6*(4-i)):failed=True;break
  D.append(min(6*(4-i),sum(l for l in others if l+i<=4)))
 if failed:continue
 z=min(sum(i*h[i-1]*D[i-1] for i in range(1,5))//2,9*n-6*d,s*D[0]+min(2*t*(t-1),t*D[1]))
 if 63*n*n>1440*n+80*(d+z):continue
 H.append((u*d+v*z,h,d,z,n))
M=max(x[0] for x in H);assert M==27*u and [x[1] for x in H if x[0]==M]==[(0,0,1,4)]
M0=max(x[0] for x in H if x[2]==0)
assert (ceil((b+1772*w)/M),ceil((b+1772*w)/M0))==(427,768)
assert max(x[-1] for x in H)==23 and M0==207*v
print('PASS: orthogonal neighbor degree <=4. Maximum and no-native prices:',M,M0,'; implied L024>=427, >=768 if T0=0.')
print('Maximum split population upper bound',max(x[-1] for x in H),'; no native excepted',max(x[-1] for x in H if x[2]==0))


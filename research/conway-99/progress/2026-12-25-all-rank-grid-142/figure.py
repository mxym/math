from itertools import product,permutations,combinations
from collections import Counter
import sys
C=((0,1),(1,2),(0,2))
def pattern(u):
 O=[]
 for V in product(range(-1,2),repeat=4):
  if sum(V):continue
  for Z in [V]:
   if sum(x*x for x in Z)!=2*u:continue
   O.append(Z)
 return O
def zips(u):
 # Fano positive/negative residual each two root endpoints of each of 3 directions covered; forces 1 positive per cell; non-Fano u2 square12 implies cell4.
 O=pattern(u)
 for a,b,c in product(O,repeat=3):
  if a[0]+a[1]+c[0]+c[1] or a[0]+a[2]+b[0]+b[1] or b[0]+b[2]+c[0]+c[2]:continue
  if u==1:
   good=True
   for j in range(3):
    for bit in (0,1):
     N=[Z[k]for e,Z in zip(C,(a,b,c))for k in range(4)if j in e and ((k>>(1-e.index(j)))&1)==bit]
     if N.count(1)!=1 or N.count(-1)!=1:good=False
   if not good:continue
  yield a+b+c
def Achoices(v):
 G=[]
 for ed in combinations(list(combinations(range(4),2)),4-v):
  d=[sum(i in uv for uv in ed)for i in range(4)]
  if min(d)<1 or max(d)>2:continue
  if any(all(tuple(sorted(y))in ed for y in combinations(x,2))for x in combinations(range(4),3)):continue
  G.append((ed,tuple(i for i,x in enumerate(d)if x==1)))
 return G
def actual(v):
 for (a,ea),(b,eb)in product(Achoices(v),repeat=2):
  for p in permutations(eb):
   E=list(a)+[(x+4,y+4)for x,y in b]+[(i,j+4)for i,j in zip(ea,p)]+[(8+i,8+(i^k))for i in range(4)for k in(1,2)if i<(i^k)]
   E+= [(12+2*j+i,18)for j,i in product(range(3),range(2))]
   E+= [(12+2*j,13+2*j)for j in range(3)]
   E+=[(4*m+i,12+2*j+((i>>(1-l))&1))for m,e in enumerate(C)for l,j in enumerate(e)for i in range(4)]
   N=[0]*19
   for i,j in E:N[i]|=1<<j;N[j]|=1<<i
   if any((N[i]&N[j]).bit_count()>2-(N[i]>>j&1)for i,j in combinations(range(19),2)):continue
   yield N,ea,eb
def stay(u,v):
 Z=list(zips(u)); R=Counter()
 for N,ea,eb in actual(v):
  for h in Z:
   pos=sum(1<<i for i,y in enumerate(h)if y==1);neg=sum(1<<i for i,y in enumerate(h)if y==-1)
   if u==2:
    if any((N[i]&pos).bit_count()!=(N[i]&neg).bit_count()for i in range(12)):continue
   else:
    if any(N[i]&pp for pp in (pos,neg)for i in range(12)if pp>>i&1):continue
    if any(any((N[i]&N[j] & ~(nn)).bit_count() for i,j in combinations([k for k in range(12)if pp>>k&1],2))for pp,nn in [(pos,neg),(neg,pos)]):continue
    if any(((~N[i])&(~N[j])&nn).bit_count()>1 for pp,nn in [(pos,neg),(neg,pos)]for i,j in combinations([k for k in range(12)if pp>>k&1],2)):continue
   R['hist']+=1
 return len(list(actual(v))),len(Z),R
if __name__=='__main__':
 ans={(u,v):stay(u,v)[2]['hist'] for u,v in product((1,2),repeat=2)}
 assert ans=={(1,1):0,(1,2):136,(2,1):0,(2,2):24}
 # Both missing cells' two equally signed groups have to be opposite corners because of the cross K2,2.
 left=[]
 for N,_,_ in actual(2):
  for z in zips(2):
   if any(z[4*k]!=z[4*k+3] or z[4*k+1]!=z[4*k+2] for k in range(2)):continue
   if any(sum(z[j] for j in range(12) if (N[i]>>j)&1) for i in range(12)):continue
   left.append((N,z))
 assert not left
 for n in range(22):
  D=max(6*n,132-2*n)
  assert (924+2*n-D)//6<=142
 print('PASS: physical sides',ans,'both-sides K2,2-compatible',len(left),'; G<=142 (without full triangles, G<=132)')

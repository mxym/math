from itertools import product
from collections import defaultdict
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
A=[x for x in product(range(7),repeat=5)if dot(x,x)==1];assert len(A)==2450
x=(1,0,0,0,0);ds={4,6};p={}
for s in (4,6):
 y=next(y for y in A if dot(y,x)==s and any(y[1:]));V=[z for z in A if dot(x,z)in ds and dot(y,z)in ds]
 H=[sum(1<<j for j,v in enumerate(V)if i!=j and dot(u,v)in ds)for i,u in enumerate(V)]
 B=[sum(1<<j for j,v in enumerate(V)if i!=j and dot(u,v)==4)for i,u in enumerate(V)];base=[int(dot(x,v)==4)+int(dot(y,v)==4)for v in V]
 def visit(mask,picked,n,b):
  p.setdefault(n,set()).add(b)
  while mask:
   z=mask&-mask;mask^=z;i=z.bit_length()-1;visit(mask&H[i],picked|z,n+1,b+base[i]+(B[i]&picked).bit_count())
 visit((1<<len(V))-1,0,2,int(s==4))
expect={2:{0,1},3:set(range(4)),4:set(range(7)),5:{0,2,3,4,5,6,7,8,9},6:set(range(3,11)),7:{6,7,8,9,12,13},8:{9,10,12,16},9:{12,20},10:{15}}
assert p==expect;print('PASS rooted finite pencils',p)
p[0]={0};p[1]={0}
def beta(k,n):
 a,b=divmod(k,n);return (n*a*(a-1))//2+a*b
tabs=[]
for j in range(5):
 tab={}
 for n,bset in sorted(p.items()):
  c=beta((4-j)*n,14-2*j)
  keep=[n*(n-1)//2-b for b in bset if c<=n*(n-1)//2-b and 2*(5*n+2*b-2*c)>=j*n*n]
  if keep:tab[n]=min(keep)
 tabs.append(tab);print('height',j,tab)


assert [max(q) for q in tabs]==[7,8,7,5,4]
assert not any(18<=28-b and 2*(40+2*b-36)>=64 for b in p[8])
assert (79*7+40)//8==74
# Some upstream numerical discovery permitted j=5..7, though a real edgeless 020 has j<=4. Retaining these safe supersets makes the public certificates byte-exact.
from itertools import product
from math import gcd
HH=[]
for a3,a4,a5,a6,a7 in product(range(11),range(6),range(4),range(3),range(2)):
 h=[0,0,0,a3,a4,a5,a6,a7];h[2]=30-sum(j*(j-1)*h[j]//2 for j in range(3,8));h[1]=100-sum(j*h[j] for j in range(2,8));h[0]=79-sum(h)
 if min(h)>=0:HH.append(h)
assert len(HH)==27
tabs+= [{0:0} for _ in range(3)]
edge=[{n:beta((4-j)*n,14-2*j) if n>=3 else 0 for n in col} if j<=4 else {0:0} for j,col in enumerate(tabs)]
def tariff(cols,t,den):
 w=[max(t*n-den*g for n,g in c.items())for c in cols]
 return max(sum(i*j for i,j in zip(h,w))for h in HH)
assert tariff(edge,2,1)==674
if __name__=='__main__': print('PASS 27 height profiles; nonnative mixed and positive-edge tariffs')


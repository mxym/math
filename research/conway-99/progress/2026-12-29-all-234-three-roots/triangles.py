from fractions import Fraction as Q
from itertools import combinations,product
from math import ceil,comb
assert __debug__
def root(e):
 X=[[Q(3*(i==j)-int(i!=j and(i+j==1 and e>=1 or i+j==3 and e==2)))+Q(1,9) for j in range(3)]+[Q(1)]for i in range(3)]
 for i in range(3):
  a=X[i][i];assert a>0;X[i]=[v/a for v in X[i]]
  for k in range(3):
   if k!=i:X[k]=[x-X[k][i]*y for x,y in zip(X[k],X[i])]
 return Q(44,9)+Q(847,81)*sum(z[-1]for z in X)
rho=[root(e)for e in range(3)]
assert rho==[Q(143,10),Q(528,31),Q(1595,76)]
tri=231;path=99*comb(14,2)-3*tri;edge=693*97-2*path-3*tri
bins=[comb(99,3)-tri-path-edge,edge,path];assert bins==[98406,49896,8316]
def tau(n):return 6*comb(n//6,2)+(n%6)*(n//6)
def price(i,n):return max(0,(rho[i]-14)*n*n/2-10*n+tau(n))
caps=[max(n for n in range(100)if not price(i,n)) for i in range(3)]
assert caps==[44,6,2];un=sum(x*y for x,y in zip(bins,caps))//20
assert un==232293
# brute all 4-splitting Gram signs, not requiring PSD or any charge4 feature
edges=list(combinations(range(4),2))
def split4(r):
 trials=surv=0
 for col in product((14,16),repeat=6):
  for bits in product((-1,1),repeat=3):
   signs=(1,1,1)+bits
   H=[[r*(i==j)for j in range(4)]for i in range(4)]
   for (i,j),L,sg in zip(edges,col,signs):H[i][j]=H[j][i]=sg*(r-L)
   trials+=1
   for e,e2 in combinations(range(6),2):
    i,j=edges[e];k,l=edges[e2];a,b=col[e],col[e2];s,t=signs[e],signs[e2]
    v=abs(H[i][k]-s*H[j][k]-t*H[i][l]+s*t*H[j][l])
    if len({i,j,k,l})==4 and a==b and v==2*a:continue
    if a==b==14 and v not in (2,4,8) or a==b==16 and v>8 or a!=b and v>12:break
   else:surv+=1
 assert (trials,surv)==(512,0)
 return trials,surv
for r in (17,18,19):print('half-distance',r,split4(r))
assert max((21-r)*(1 if r<14 else 2 if r<=16 else 3)for r in range(7,20))==14
for M,slope,target in [(349108,Q(614,31),Q(3215087378,95)),(564502,Q(779,20),Q(951577575227,5890))]:
 mids=[]
 for i in range(3):
  def f(n):return price(i,n)-slope*n
  assert f(201)>=f(200) and price(i,200)>0
  mids.append(min(f(n)for n in range(201)))
 out=slope*20*M+sum(x*y for x,y in zip(bins,mids))
 assert out==target
 print('G=',M,'matching >=',ceil(Q(M-un,2)),'pair weighted flag >=',out,'distinct long sums >=',ceil(out/280))
assert ceil(Q(3215087378,95*280))==120868 and ceil(Q(951577575227,5890*280))==576994
print('PASS')

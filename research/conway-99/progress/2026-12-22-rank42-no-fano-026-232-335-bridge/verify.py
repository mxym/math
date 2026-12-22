from projection import *
from colors import enum
ABSENT.remove((3,35))
def scalar(s,h):
 denom=9*dot(h,times(GRAM,h));R=Counter()
 for n,c0 in [(1,48),(2,1)]:
  for k,xs in hist(s,False,h,n).items():
   R[k]+=c0*(1+int(k[0]!=0))*sum(y*sum(c*x**(2-2*i)*(denom*2*n)**i for i,c in enumerate(coeffs(2)))for x,y in xs)
 g=gcd(*R.values())
 return {k:z//g for k,z in R.items()if z}
assert scalar(0,(1,2,3,1))=={(0,26):-1,(3,35):10}
assert scalar(1,(0,0,1,0))=={(0,26):-1,(2,32):-1,(3,35):-1,(4,44):-2}
print('SCALAR: sigma026=sigma444=0 given sigma232=sigma335=0')
for s,dst in [(0,{(0,26):4,(3,35):8}),(1,{(0,26):4,(2,32):4,(3,35):4,(4,44):8})]:
 for n in (1,2):
  R={k:(1+int(k[0]!=0))*sum(y for _,y in xs)for k,xs in hist(s,True,(0,0,0,0),n).items()}
  assert {k:z for k,z in R.items()if z}==(dst if n==2 else {})
print('QUADRATIC: T026+2T335=0; T232-T335+2T444=0')
p,tot,keep=0,Counter(),Counter()
for k in enum():
 short=any(sum(n*(v[a]-v[b])**2 for v,n in k)in(22,32)and any(abs(v[a]-v[b])>1 for v,n in k)for a,b in combinations(range(4),2))
 h=max(v[0]+v[1] for v,n in k);q=sum(n for v,n in k if v[0]+v[1]==-2)
 tag=tuple(sorted((sum(n*(v[0]-v[2])**2 for v,n in k),sum(n*(v[0]-v[3])**2 for v,n in k))))
 tot[tag]+=1
 if short or q<4*h-2:continue
 ds=set(((v[0]-v[2])%2,(v[0]-v[3])%2)for v,n in k)
 assert sum(z!=(0,0)for z in ds)>=2
 keep[tag]+=1;p+=1
assert sorted(tot.values())==[12,12,12]and sorted(keep.values())==[6,6,6]and p==18
print('REMAIN: three Gram cases, six physical histograms each; both parity directions independent in every one')

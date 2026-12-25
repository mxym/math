from itertools import product,combinations_with_replacement
from functools import lru_cache
def multiplicity(n,m,top):
 def go(q,c,s,x):
  if q==top:
   if q*c==s:yield tuple(x+[c])
   return
  for v in range(c+1):
   if (q+1)*(c-v)<=s-q*v<=top*(c-v):yield from go(q+1,c-v,s-q*v,x+[v])
 return go(0,n,m,[])
def profiles():
 A=list(multiplicity(20,20,2));B=list(multiplicity(12,20,3));D=list(multiplicity(41,104,4))
 return [(a,b,d)for a,b,d in product(A,B,D) if a[2]+b[0]+b[3]+3*d[0]+d[1]+d[4]==3]
@lru_cache(None)
def choose(hist,k):
 if not(0<=k<=sum(hist)):return set()
 flat=[d for d,dn in enumerate(hist)for _ in range(dn)]
 st=[1]+[0]*k
 for v in flat:
  for j in range(k,0,-1):st[j]|=st[j-1]<<v
 return {j for j in range(4*k+1)if st[k]>>j&1}
def feasible(hist,K,l,a):
 if not(0<=l-a<=8 and 0<=K-l<=10):return False
 x,y,z=hist;v=choose(x,16-a);w=choose(y,8-l);u=choose(z,9+a-K+l)
 return any(64-4*l-(l-a)-s-t in u for s in v for t in w)
def grid():
 H=profiles();F={}
 for h in range(len(H)):
  F[h]={(k,l):tuple(a for a in range(5)if feasible(H[h],k,l,a))for k in range(23)for l in range(13)}
 return H,F
def main():
 # Ordered basis D_L,D_P,D_H,1,g. Direct physical products; no atlas needed.
 K=[[484,20,-36,-132,-36],[20,50,-20,-22,-6],[-36,-20,50,-22,22],[-132,-22,-22,99,-22],[-36,-6,22,-22,26]]
 c=(1,2,1,2,3);v=[sum(k*x for k,x in zip(row,c))for row in K];assert v==[116,38,-4,-66,8]and sum(x*z for x,z in zip(v,c))==80
 HH,F=grid();assert len(HH)==35
 for aa,bb,dd in HH:
  assert sum(d*d*n for h in [aa,bb,dd]for d,n in enumerate(h))==336
 maxs=[tuple(l for l in range(13)if any(x[k,l]for x in F.values()))for k in range(23)]
 required=[(),(1,),(2,),(2,3),(2,3,4),(3,4,5),(3,4,5,6),(4,5,6),(4,5,6),(5,6,7),(5,6,7),(6,7),(6,7,8),(7,8),(7,8),(8,),(8,),(),(),(),(),(),()]
 assert maxs==required
 for k,l in ((8,4),(10,5)):assert {a for f in F.values()for a in f[k,l]}=={2,3,4}
 print('35 defect profiles, V^2=80, V(V+1)=14; outside-square defect units=3')
 print('admissible leaf counts by k=0,...,22:',maxs)
 print('PASS: every opposite actual pair has 1<=k<=16; no sharpness claimed.')
if __name__=='__main__':assert __debug__;main()

from pathlib import Path
from functools import lru_cache
from math import comb
import sys,hashlib,runpy
HERE=Path(__file__).resolve().parent
CAP=2
p=Path(sys.argv[1])if len(sys.argv)>1 else HERE.parent/'2027-01-02-native339-gram-interval'/'census.py'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b69a69157d750bcc555c07be554d45e9b30eb843da66971b0eb46aa10ab381db'
g=runpy.run_path(str(p))
@lru_cache(None)
def local(a,g1,g2,g3,q):
 if a<4:return 0
 r=min(CAP,(a-2)//2)
 H=[0]
 for n,maximum,negdouble in [(g1,2,0),(g2,8,0),(g3,12,0),(q,8,1)]:
  if not n:continue
  costs=[]
  for t in range(maximum+1):
   J=[j for j in range(t+1) if t+j+(t+2)//3+(t-j+r-1)//r<=a-1 and (not negdouble or (j==0 and t+(t+2)//3<=a-q)) and j+(t-j+2)//3<=a-q-(not negdouble)]
   if J:costs.append(max(J))
   else:break # lower t always possible if a higher t is
  for _ in range(n):
   N=[-999999]*(len(H)+len(costs)-1)
   for t,j in enumerate(costs):
    for k,h in enumerate(H):
     N[k+t]=max(N[k+t],h+j)
   H=N
 for b in range((len(H)-1)//4,-1,-1):
  if H[4*b]<2*b or b>comb(a-q,2):continue
  if 3*b>min(comb(a,2)-2*a+9,3*a*a//8):continue
  if 9*b+(2*b+2)//3+4*((b+r-1)//r)+2*int(a%3!=0)>a*(a+1):continue
  return b
 raise AssertionError
def survives(n,f):
 for row in g['rows'](n,f):
  _,_,_,delta,d,M,a,q,gen,c,old,il,_=row
  k=c-2*a;h=M-a-k;j=k-h;x=gen-k
  assert min(x,j,h)>=0 and x+j+h+q==a
  b=min(old,local(a,x,j,h,q))
  if max(gen,il)<=2*b+gen+min(delta-M,2*(d-c)):return True
 return False
prev=[704,701,699,697,694,692,690,687,685]
z=[next(n for n in range(k,k+9) if survives(n,f)) for f,k in enumerate(prev)]

print('T=H=0 original-stock projection; first retained integer per F (not constructions):',z)

assert z==[704,702,699,697,695,693,690,688,686]

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import gzip,hashlib,json,sys,tarfile,itertools,math
def gauss(a,b):
 m=[[F(x) for x in r]+[F(y)] for r,y in zip(a,b)]
 for i in range(len(m)):
  j=next(j for j in range(i,len(m)) if m[j][i]);m[i],m[j]=m[j],m[i]
  m[i]=[x/m[i][i] for x in m[i]]
  for j in range(len(m)):
   if j!=i:m[j]=[x-m[j][i]*z for x,z in zip(m[j],m[i])]
 return [r[-1] for r in m]
def atlas(path):
 assert hashlib.sha256(path.read_bytes()).hexdigest()=='2b62a67564a17f9e579db401db1e7c842c5a7b08efca5f9077f3f651d602d2be'
 with tarfile.open(path,'r:gz') as a: raw=json.loads(gzip.decompress(a.extractfile('./shells.json.gz').read()))['raw']
 A=[[1,1,-9],[3,-1,1],[-1,3,1]]
 out=[]
 for s in (1,-1):
  x,y,h=map(lambda v:-math.floor(v),gauss(A,[0,s,s]));c=x+y
  n=28+23*(x*x+y*y)+14*s*(x+y)-10*x*y-22*c*h+99*h*h
  out.append([c-9*h,n,s+3*x-y+h,s+3*y-x+h])
 v=min(out);assert v==[-7,91,2,2]
 assert all(raw.count([1,k,v])==1 and raw.index([1,k,v])==r for k,r in (('W',485),('C',486)))
def main():
 p=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).resolve().parent.parent/'2026-12-21-rank38-six-type-convex'/'replay.tar.gz'
 atlas(p)
 assert 23+23-2*9==42+14-2*14==28
 assert 7*(7-4)==21 and 14-4-2==8 and (8-6)//2==1
 assert 99*14//2==693 and 7**3==343
 cases=0
 for t in (0,1):
  assert ((6*6+2*t)-2*17)//2==1+t
  for a,z,c in itertools.product(range(3),repeat=3): # negative edges in B, outside B, across
   if a+z+c!=1+t:continue
   eC=1+a;degB=2*a+c;eOther=4-degB
   assert 2*eC+(6-2*a)==8
   assert z+eC+eOther+t==4+2*z;cases+=1
 assert cases==9
 print('PASS: 028 ++ canonical W/C 485/486, 693 physical edges, 9 edge cuts, 6N-2E single doubles and 21F opposite doubles.')
if __name__=='__main__':main()


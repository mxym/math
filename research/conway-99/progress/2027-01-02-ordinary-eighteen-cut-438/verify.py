from pathlib import Path
import sys,json
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from rows import build,kmins
def dot(x,y):
 assert len(x)==len(y)
 return sum(a*b for a,b in zip(x,y))
def check19():
 from itertools import product
 pairs=[(m,d,2*m*(d-9)+30-13*m+m*m) for m in range(13) for d in range(min(kmins(m)),15)]
 assert min(p for m,d,p in pairs)>=0
 cheap=[(m,d,p) for m,d,p in pairs if p<=6]
 assert cheap==[(2,7,0),(2,8,4),(3,9,0),(3,10,6),(4,10,2),(5,10,0)]
 hits=[]
 for k in range(4):
  for a,b,c in product(range(2),range(2),range(4)):
   if 4*a+6*b+2*c!=6-2*k:continue
   for j in range(100):
    # j sites have occupancy five. The first moment determines the two- and three-site counts.
    n3=304-2*99-2*c-3*j;n2=99-c-j-n3
    if min(n3-b,n2-a)<0 or 4*n2+9*n3+16*c+25*j!=988-2*k:continue
    v=[(n2-a,7),(a,8),(n3-b,9),(b,10),(c+j,10)]
    hits.append((k,n2,n3,c,j,sum(t*d for t,d in v),sum(t*(2*(9-d)**2-7*(9-d)) for t,d in v)))
 assert hits==[(0,14,74,1,10,875,16),(1,13,76,0,10,876,13)],hits
 print('nineteen:',hits)
def single(L,K):
 sel=[(m,d,e) for m in range(13) for d in range(min(kmins(m)),15) for e in (1,-1) if 2*m*(d-9)+30-13*m+m*m<=126]
 cols=[[1,m,m*m,e,e*m,2*(9-d)**2-7*(9-d),e*(9-d),m*(d-9)]+([9-d] if K is not None else []) for m,d,e in sel]
 t=[99,288,900,L,0,L*L,9*L,0]+([K] if K is not None else [])
 return cols,t
def main():
 check19()
 certificates=json.loads((P/'one-site.json').read_text())
 seen=set()
 for L,K,p in certificates:
  assert (L,K) not in seen; seen.add((L,K))
  cs,t=single(L,K)
  assert min(dot(p,row) for row in cs)>=0 and dot(p,t)<0
 rem=[]
 for L in range(1,26,2):
  if (L,None) in seen:continue
  for K in range(-99*5,99*9+1):
   if K%4!=3 or 7*K+L*L<18*L or 11*K<L*L or (6237-18*K+L*L)*25<8064*18:continue
   if (L,K) not in seen:rem.append((L,K))
 assert rem==[(1,11),(1,15),(1,19),(3,15),(3,19)],rem
 print('single-site',len(certificates),'certificates; remaining',rem)
 for L,K in [v for v in rem if v[1]!=15]:
  sites,target,c=build(18,L,K)
  p=json.loads((P/f'pair-{L}-{K}.json').read_text())
  assert p[8]==0 and all(type(x)==int for x in p)
  gap=-dot(p,target)
  lo=min(sum(p[i]*v for i,v in col) for col in c)
  assert gap>0 and lo>=0
  print('pair',L,K,'site types',len(sites),'columns',len(c),'gap',gap,'minimum',lo)
 print('PASS |L|=1 or 3; K=15, cut=438, monochromatic triangles=12')
if __name__=='__main__':main()

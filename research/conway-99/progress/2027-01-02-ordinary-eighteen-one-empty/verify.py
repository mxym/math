"""Zhang, Yongxian. Integer replay of the two-empty eighteen-family obstruction."""
from itertools import product
from pathlib import Path
import json
C=lambda x:x*(x-1)//2
def rows(U,a,B):
 out={}
 for m,e,t,c,w,g in product(range(6),(-1,1),range(3),range(2),range(2),range(2)):
  if not m:
   if (e,t,c,w,g)!=(1,0,0,0,0):continue
   d=7
  else:
   if c>a or w>B or g>U-14 or c and m<2 or w and m<3:continue
   n2=C(m)-c-3*w;n1=4*m-2*n2-3*w
   if min(n2,n1)<0:continue
   used=n1+n2+w
   if w and used<10:continue
   d=used+g+t*int(e==-1)
   if d>14 or n2 and d<7:continue
  q=9-d
  out[(m,e,t,c,w,g)]=(1,m,m*m,e,e*m,q*q,e*q,m*q,q,int(m==0),t,e*t,C(t),e*t*m,e*t*q,c,w,e*w,g,e*g)
 return out,(99,288,900,3,0,57,27,0,15,2,28,0,2,0,18,2*a,2*B,0,2*(U-14),0)
def main():
 if not __debug__:raise RuntimeError('enable assertions')
 ds=json.loads(Path(__file__).with_name('prices.json').read_text());assert len(ds)==3
 for (U,a,B),n,r in zip(((15,0,0),(14,1,0),(14,0,1)),(61,55,49),ds,strict=True):
  S,t=rows(U,a,B);assert len(S)==n and len(r)==len(t)==20 and all(type(x)is int for x in r)
  dot=lambda v:sum(x*y for x,y in zip(v,r,strict=True))
  mn=min(map(dot,S.values()));gap=-dot(t);print((U,a,B),len(S),'minimum',mn,'contradiction',gap)
  assert mn>=0 and gap>0
 print('PASS: at most one uncovered station in a coherent ordinary eighteen-family')
if __name__=='__main__':main()

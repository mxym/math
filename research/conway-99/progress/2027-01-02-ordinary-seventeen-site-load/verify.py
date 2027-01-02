"""Zhang, Yongxian. A marked-site reduction with eleven exact prices."""
from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from geometry import *
def main():
 cases=json.loads((D/'front.json').read_text());assert [b for b,p in cases]==[[1,3],[1,7],[1,11],[1,15],[1,19],[1,23],[1,27],[3,7],[3,11],[3,15],[3,19],[3,23],[5,15],[5,19],[5,23],[7,23]]
 tests=columns=0;gap=10**30
 for b,cert in cases:
  s,flags=data(tuple(b));high={x for x in s if x[0]>=7};pmap={tuple(x):p for x,p in cert}
  assert len(pmap)==len(cert) and high==set(pmap)
  for x,p in pmap.items():
   rhs=tuple(a-b for a,b in zip(total(b),glob(x)))+tar(b,x);g=-dot(p,rhs)
   assert g>0 and all(type(t)is int for t in p);gap=min(gap,g)
   for y in s:
    for h,l in flags(x,y):
     assert dot(p,glob(y)+row(x,y,h,l))>=0;columns+=1
   tests+=1
 assert tests==11;print('17-field cut budgets',len(cases),'marked cases',tests,'columns',columns,'minimum positive gap',gap,'ordinary site cap 6')
if __name__=='__main__':main()

from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import combinations
from collections import Counter
import json,os,subprocess
P=Path(__file__).resolve().parent
def check(text,packed):
 boards=[list(map(int,t.split()))for t in text.splitlines()]
 columns=[list(map(int,t.split()))for t in packed.splitlines()]
 prices=json.loads((P/'prices.json').read_text())
 assert len(boards)==len(columns)==len(prices)==226
 count=Counter();tested=0
 for b,points,(typ,sparse) in zip(boards,columns,prices):
  _,kind,n=b[:3];assert kind==-1 and n==27;R=b[3:6];A=b[6:];assert len(A)==n
  I=range(n); roots=[i for i in I if R[0]>>i&1];C=A[roots[0]]|A[roots[1]]
  nu=[12+8*((R[0]>>i&1)-(C>>i&1))+2*((A[i]&R[0]).bit_count()-(A[i]&C).bit_count())for i in I]
  z=[14-nu[i]-A[i].bit_count()for i in I]; ps=list(combinations(I,2));Nrows=2+2*n+len(ps)
  rhs=[49-n,50,*z,*nu,*[2-(A[i]>>j&1)-(A[i]&A[j]).bit_count()for i,j in ps]]
  assert min(rhs)>=0 and points[0]==len(points)-1 and len(rhs)==Nrows
  price=dict(sparse);assert len(price)==len(sparse) and all(0<=k<Nrows and isinstance(v,int)for k,v in sparse)
  assert sum(rhs[k]*v for k,v in sparse)<0
  def coeff(k,t,y):
   if k<2:return int(y==k)
   if k<2+n:return (1-y)*(t>>(k-2)&1)
   if k<2+2*n:return y*(t>>(k-2-n)&1)
   i,j=ps[k-2-2*n];return (t>>i&t>>j&1)
  assert all(sum(v*coeff(k,code>>1,code&1)for k,v in sparse)>=0 for code in points[1:])
  tested+=points[0];count[typ]+=1
 assert count=={'emptyrow':160,'price':66} and tested==103482
 print('PASS 226 integral prices on',tested,'exhaustive exterior columns:',dict(count))
def run():
 with TemporaryDirectory()as d:
  data=None;boards=None
  for i,src in enumerate(('traces.cpp','complete.cpp','columns.cpp')):
   exe=Path(d)/str(i);subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(P/src),'-o',str(exe)],check=True)
   data=subprocess.run([str(exe)],input=data,stdout=subprocess.PIPE,text=True,check=True).stdout
   if i==1:boards=data
  check(boards,data)
if __name__=='__main__':run()

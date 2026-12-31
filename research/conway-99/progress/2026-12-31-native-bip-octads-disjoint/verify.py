"""Pure integer/rational replay. No optimizer."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from tailmod import *
from last import shapes
assert __debug__
base=Path(__file__).resolve().parent
def read(f):return json.loads((base/f).read_text())
def confirm(model,price):
 M,b,cols=model;assert cols and price
 p=[0]*len(cols);rhs=0
 for i,w in price:
  assert type(w)==type(i)==int and w>0 and 0<=i<len(M);r=M[i]
  p=[x+w*y for x,y in zip(p,r)];rhs+=w*b[i]
 deficit=93*min(0,min(p))-rhs
 assert deficit>0,deficit
 return len(price),len(cols),deficit
def run():
 cnt=Counter();ts=cs=0;small=None
 def check(mod,weights,stage):
  nonlocal ts,cs,small
  terms,columns,d=confirm(mod,weights);ts+=terms;cs+=columns;small=d if small is None else min(small,d);cnt[stage]+=1
 for s,remain in [((2,0),{11,12}),((1,1),{8})]:
  P=read('stage-%d%d.json'%s);nc=0;open0=set()
  for i,(labels,h) in enumerate(charts(s)):
   prob=problem(s,i);nc+=1
   if prob is None:cnt['initial indefinite']+=1
   elif str(i) in P:check(prob,P.pop(str(i)),'initial priced')
   else:open0.add(i)
  assert nc==({(2,0):29,(1,1):26}[s]) and open0==remain and not P
  I=(3,)if s==(2,0)else(0,);P=read('tail-%d%d-%s.json'%(*s,str(I[0])))
  for f in range(4 if s==(2,0) else 1):
   unpriced=[]
   for u,S,p,T,A,k in emit(s,f,I):
    model=makecase(s,I,S,p,T,A,k);key=f'{f}:{u}'
    if model is None:cnt['seventh indefinite']+=1
    elif key in P:check(model,P.pop(key),'seventh priced')
    else:unpriced.append((u,S,p,T,A))
   if s==(1,1)or f<2:assert not unpriced
   else:
    assert [o[0] for o in unpriced]==[9,10]
    for _,S,p,T,A in unpriced:
     assert [i for i in range(6)if A[p[0]][i]] in ([0,3],[1,3])
  assert not P
 I=(0,1,3);P=read('same-final.json')
 for sig,S,p,T,A,k in shapes():
  model=makecase((2,0),I,S,p,T,A,k)
  if model is None:cnt['ninth indefinite']+=1
  else:check(model,P.pop(str(sig)),'ninth priced')
 assert not P
 print('PASS',dict(cnt),'prices terms',ts,'physical columns',cs,'minimum exact deficit',small)
if __name__=='__main__':run()

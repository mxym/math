from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import strips as m
D=m.strip()
f=sum(map(len,D.values()))
j=sum(len(v)*len(D.get(m.trans(K),())) for K,v in D.items())
assert (len(D),f,j)==(34,122,173)
r=m.double(D)
hist=Counter()
for a,b,ops in r:
 for i,delta in ops:
  C=a[2][:3]; assert C==m.trans(b[2][:3])
  l=(C[1]>>1)&1
  # j counts residual opposite neighbors of the center of the input path
  ja,jb=a[1],b[1]
  assert i==l==0
  if delta==4:
   assert ja==jb==5
   assert 3*jb>2*8-2
  else:
   assert delta==2 and ja==jb==4
   # opposite center bit in at least one endpoint mask, in either orientation.
   assert any((H[k]>>1)&1 for H in (C,m.trans(C)) for k in (0,2))
   # b's four residual neighbors require twelve other contacts. All its old
   # neighbors need at least two matched sites; a leaf of a needs three.
   assert 3*jb+(5-min(5,2+1)-1)+(5-min(5,1+1)-1)>2*8-2
  hist[delta]+=1
assert len(r)==23 and hist=={2:6,4:17}
possible=set()
for e in range(6):
 for p,q in product(range(e//2+1),repeat=2):
  if not(p+q):continue
  for d in range(max(p,q),e+1):
   if min(p,q)==0 and p+q==1 and e==5 and d==1:continue
   if p==q==1 and e==5 and d==1:continue
   for c in range(2*e+1):
    h=2*e-p-q-2*d-c
    if h>4:possible.add((e,min(p,q),max(p,q),d,c,h))
assert possible=={(4,0,1,1,0,5),(5,0,1,2,0,5)}
print("path hit-mask strips / distinct intersections / matching products:",f,len(D),j)
print("center-budget survivors",dict(sorted(hist.items())),"all impossible: 15 > 14")
print("residual cases before one-path tests:",sorted(possible),"PASS")


import single,os,subprocess,tempfile
assert list(single.gen(4))==[]
assert list(single.gen(5))==[(((1,1),(4,4),(0,1),(2,2),(3,4)),3,0,1)]
with tempfile.TemporaryDirectory() as td:
 exe=str(Path(td)/'last');subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(Path(__file__).with_name('last.cpp')),'-o',exe],check=True)
 ans=subprocess.check_output([exe],text=True); row=list(map(int,ans.split()));assert row==[27200,23840,64,0],row
 print('single-path final board and two exact decks',row,'PASS')

shapes=set()
for e in range(6):
 for p,q in product(range(e//2+1), repeat=2):
  if not p+q or (max(p,q)>=2 and min(p,q)==0):continue
  for d in range(max(p,q),e+1):
   if p+q==1 and ((e==4 and d==1) or (e==5 and d<=2)):continue
   if e==5 and p==q==d==1:continue
   for c in range(2*e+1):
    h=2*e-p-q-2*d-c
    assert h<=4 and (p+q!=1 or h<=3)
    if h==4:shapes.add((e,p,q,d,c))
assert shapes=={(4,1,1,1,0),(5,1,1,2,0)}
print('possible nonmatching four-flag roles:',sorted(shapes),'PASS')

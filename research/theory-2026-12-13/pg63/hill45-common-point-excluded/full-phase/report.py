"""Link all retained masks to their full restorations and bad cells."""
from phase import *
from itertools import product
assert __debug__
for L,(tables,lives,wanted) in zip(orbits(),[(160,1552,1840),(620,1408,1536)]):
 items=list(vsetup(L))
 assert len(items)==tables
 a=[];j=0;local=[]
 for line in Path(str(L)+'.out').read_text().splitlines():
  tag,*values=line.split()
  if tag=='KEEP':
   x,z=map(int,values)
   local.append((j,x,z))
  else:
   assert tag=='END' and int(values[0])==j and int(values[-1])==len(local)
   a.extend(local);local=[];j+=1
 assert not local and j==tables and len(a)==lives==len(set(a))
 rec=json.loads(Path(str(L)+'.inv').read_text())
 assert a==[(j,x,z)for j,x,z,q in rec]
 n=0
 for j,x,z,q in rec:
  E=items[j][4]
  assert len(q)==3**E.count(9)
  assert sorted(r[1]for r in q)==[''.join(t)for t in product('012',repeat=E.count(9))]
  for sol,s,ck,bad,digest,good in q:
   assert len(sol)==E.count(3) and not good and 0<=bad[0]<243 and bad[1]not in(0,27)
   n+=1
 assert n==wanted
 print('ALL FAILED',L,tables,len(a),n)

"""Verify the recorded 67,899 cases; optional second argument: concatenated live Node logs, with RAY i before each run."""
import json,sys
from pathlib import Path
p=Path(sys.argv[1]);data=json.load(open(p/'certificate.json'));ref=json.load(open(p/'cap-rows.json'));total=0
if len(sys.argv)>2:
 live={};ir=None
 for l in open(sys.argv[2]):
  a=l.split()
  if not a:continue
  if a[0]=='RAY':ir=a[1];live[ir]=[]
  if a[0]=='XCAP':
   assert ir is not None
   live[ir].append([int(x) for x in a[1:7]]+[[int(x) for x in a[7].split('/')]])
 assert live==ref
for ir,rows in ref.items():
 _,n,nz,goal=data['fibers'][int(ir)]['proof']
 assert len(rows)==n
 for j,(h,u,mul,norm,done,allz,gate)in enumerate(rows):
  assert h==j and mul==1 and done==allz==nz==sum(gate)and gate[3:]==[0,0]
 counts=[sum(x[6][i]for x in rows)for i in range(5)];assert counts==goal
 total+=n*nz;print(ir,n,nz,counts)
assert total==67899;print('all cap pairs',total)

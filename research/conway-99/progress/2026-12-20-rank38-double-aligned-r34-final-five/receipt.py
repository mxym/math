"""Audit full per-cap receipts compressed with zlib, and optionally compare all rows of a fresh Node run."""
import sys,json,zlib,base64
from pathlib import Path
doc=json.load(open(sys.argv[1]));live=None
if len(sys.argv)>2:
 live={};k=None
 for row in open(sys.argv[2]):
  v=row.split()
  if not v:continue
  if v[0]=='RAY': k=int(v[1]);assert k not in live;live[k]=[]
  if v[0]=='XCAP':
   assert k is not None;live[k].append(list(map(int,v[1:7]))+[list(map(int,v[7].split('/')))])
total=0
for i,case in enumerate(doc['fibers']):
 p=case['proof']
 if p[0]!='STAR':continue
 _,n,second,goal=p
 rows=json.loads(zlib.decompress(base64.b64decode(case['cap_table_zlib'],validate=True)))
 assert len(rows)==n
 if live is not None:assert live.pop(i)==rows
 for j,(h,idx,mul,norm,done,nz,gates)in enumerate(rows):
  assert h==j and mul==1 and done==nz==second==sum(gates)and len(gates)==5 and gates[3:]==[0,0]
 counts=[sum(row[6][k]for row in rows)for k in range(5)]
 assert goal==counts
 total+=n*second
 print(i,n,second,counts)
assert live is None or not live
assert total==doc['cap_pair_total']
print(doc['key'],'ordered cap pairs',total)

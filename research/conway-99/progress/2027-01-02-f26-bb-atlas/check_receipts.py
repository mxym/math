"""Verify the discovery receipts against the independently rebuilt chart order.
Optional argument: the stdout file from a fresh verify.py replay or shard.
A receipt checksum is not a substitute for replaying full.cpp.
"""
from pathlib import Path
import hashlib,subprocess,sys,collections
D=Path(__file__).resolve().parent
raw=(D/'receipts.txt').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='215e1594213b95f58a7ecdf8983101bcbf2ef4e1a33a1e753eae0e5e05b836be'
seed=subprocess.check_output([sys.executable,'-IB',str(D/'charts.py')])
assert hashlib.sha256(seed).hexdigest()=='190bf243a0a3b8133e60c112667daa7f88309c5d516c03bcfefab05fbd8983cd'
ss=seed.splitlines();rows=[list(map(int,l.split())) for l in raw.splitlines()]
assert len(ss)==len(rows)==786
for i,(x,s) in enumerate(zip(rows,ss)):
 assert len(x)==32 and x[:4]==[i]+list(map(int,s.split()[:3])) and x[5:7]==[0,0]
 assert x[11]==1 and x[7]==sum(x[11:]) and min(x[7:])>=0
T=[sum(x[j]for x in rows)for j in range(7,11)]
assert T==[52413465,43627957,3417626611,10941470]
print('Receipt table verified:',len(rows),'charts',T)
if len(sys.argv)>1:
 matched=set()
 for fn in sys.argv[1:]:
  for line in Path(fn).read_text().splitlines():
   a=line.split()
   if not a or not a[0].isdecimal():continue
   p=list(map(int,a));assert len(p)==11 and p==rows[p[0]][:11]
   matched.add(p[0])
 print('Direct replay rows matched:',len(matched),'of',len(rows))

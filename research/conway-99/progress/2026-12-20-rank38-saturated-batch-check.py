"""Count and integrity replay for all attached complete saturated t=12 shells.
Usage: python3 saturated-batch-check.py saturated-first-additional.json
Standard library only. To rerun generation, use the generic triangle star
bank/check and the exact physical dict under 'input'; no rounding or cutoff.
"""
import base64,json,sys,zlib
def check(case):
 k=case['k'];data=json.loads(zlib.decompress(base64.b64decode(case['rows_zlib_b64'],validate=True)))
 assert len(data)==case['num'] and [r[0] for r in data]==list(range(len(data)))
 assert len(set(r[1] for r in data))==len(data)
 assert sum(r[2] for r in data)==case['raw'] and all(r[2]>0 and case['group']%r[2]==0 for r in data)
 for r in data:
  assert len(r)==11 and r[3] in range(7) and r[4]==r[5]==case['nz']
  assert min(r[6:])>=0 and sum(r[6:9])==r[4] and r[9:]==[0,0]
 assert [sum(r[i] for r in data) for i in range(6,11)]==case['gate']
 assert all(sorted(m)==list(range(12)) for m in case['input']['maps'])
 print(k,len(data),sum(r[4] for r in data),case['gate'])
for f in sys.argv[1:]:
 for c in json.load(open(f)):check(c)

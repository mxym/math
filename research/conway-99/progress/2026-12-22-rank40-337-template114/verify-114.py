"""Recompute full rank<=40 near coverage and exact far contradiction for 114."""
from collections import Counter
import hashlib,json,runpy,sys,time
base=runpy.run_path(sys.argv[1]);ix=(1,1,4);start=time.monotonic()
if '--literal' in sys.argv:
 import zlib,lzma,base64
 ixarg=sys.argv.index('--literal')+1
 enc=''.join(open(sys.argv[ixarg],encoding='ascii').read().split())
 raw=lzma.decompress(base64.b85decode(enc))
 assert len(raw)==832400 and hashlib.sha256(raw).hexdigest()=='8edce1ca386987e9ccf5e71df09a2bdc512d6c3b1a14392872830826df666f6f'
 reps=tuple(tuple(tuple(int.from_bytes(raw[k+n*5+i*20:k+n*5+i*20+5],'little') for n in range(4)) for i in range(2)) for k in range(0,len(raw),40))
 print('literal canonical 114: 20810, binary SHA',hashlib.sha256(raw).hexdigest(),flush=True)
else:
 S=base['join'](ix); reps,full,grp=base['orbit_subset'](base['getgs'](ix),S)
 assert (len(S),len(reps),full,grp)==(41614,20810,1331648,64)
 print('114 near coverage',len(S),len(reps),full,grp,'seconds',round(time.monotonic()-start,2),flush=True)
raw=b''.join(int(x).to_bytes(5,'little') for row in reps for side in row for x in side)
assert hashlib.sha256(raw).hexdigest()=='8edce1ca386987e9ccf5e71df09a2bdc512d6c3b1a14392872830826df666f6f'
sha=hashlib.sha256(json.dumps(sorted(reps),separators=(',',':')).encode()).hexdigest()
assert sha=='b0a20650d8c8d977828e52471c2364918e701ea8cb4c555a7f239a5ef7945062',sha
H=Counter()
for i,row in enumerate(reps):
 r,u,v,g,p,k=base['test_anchor_ix'](ix,row)
 assert u is not None and k==0,(i,row,r)
 H[r]+=1
 if (i+1)%5000==0:print('114 checked',i+1,sorted(H.items()),flush=True)
assert H=={38:1,39:34,40:20775}
print('114 exhaustive PASS',sorted(H.items()),'seconds',round(time.monotonic()-start,2),flush=True)

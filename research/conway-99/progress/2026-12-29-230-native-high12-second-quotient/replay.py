from pathlib import Path
import argparse,base64,gzip,json,runpy
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--base',type=Path,default=here.parent/'2026-12-29-230-native-high12-clusters');p.add_argument('--quotient',type=Path,default=here.parent/'2026-12-29-230-native-high12-first-quotient');a=p.parse_args()
B=runpy.run_path(str(a.base/'verify.py'));Q=runpy.run_path(str(a.quotient/'verify.py'))['check'];n=list(map(int,B['pops'][1]));words=B['census'](n)[-1]
old0=json.loads(gzip.decompress(base64.b64decode(b''.join(f.read_bytes() for f in sorted(a.base.glob('prices-*.b64'))),validate=True)))
old1=json.loads(gzip.decompress(base64.b64decode((a.quotient/'proofs.b64').read_bytes(),validate=True)));old={tuple(d['case']) for v in old1.values()for d in v}|{(1,0),(1,3),(2,0)}
docs=json.loads(gzip.decompress(base64.b64decode((here/'proofs.b64').read_bytes(),validate=True)));ids=[tuple(d['case'])for d in docs]
assert ids==[(2,k)for k in [4,5,6,7,8,9,10,17,19]] and not(old&set(ids)) and not any(f'{j}-{k}' in old0 for j,k in ids)
total=[0,0,0];gs=[]
for d in docs:
 j,k=d['case'];r=Q(n,words[k],d['dual'],d['rays'],B)
 assert r[3]>0 and r[4]>=0
 for t in range(3):total[t]+=r[t]
 gs.append(r[3]); print('chart',k,'columns, edges, auxiliaries and strict gap:',*r[:4],flush=True)
print('PASS nine new charts after previous ten; total',total,'min',min(gs),'remaining by population (38,22,6)=66')

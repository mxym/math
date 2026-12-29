from pathlib import Path
import argparse,base64,gzip,json,runpy
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--base',type=Path,default=here.parent/'2026-12-29-230-native-high12-clusters');args=p.parse_args()
B=runpy.run_path(str(args.base/'verify.py'));Q=runpy.run_path(str(here/'verify.py'))['check'];R=runpy.run_path(str(here/'residual.py'))['verify'];tot=[0,0,0];margins=[];ids=[];bank={}
blob=json.loads(gzip.decompress(base64.b64decode((here/'proofs.b64').read_bytes(),validate=True)))
for name in ('quotient','residual'):
 for d in blob[name]:
  j,k=d['case'];ids.append((j,k));n=list(map(int,B['pops'][j-1]))
  if j not in bank:bank[j]=B['census'](n)[-1]
  word=bank[j][k]
  if name=='quotient':
   cols,edges,sl,gap,mm=Q(n,word,d['dual'],d['rays'],B);assert mm>=0;tot[1]+=edges;tot[2]+=sl
  else:
   cols,gap=R(B['make'](n,word),d['dual'],d['rays']);edges=sl=0
  assert gap>0;tot[0]+=cols;margins.append(gap);print(name,j,k,cols,edges,sl,gap,flush=True)
assert sorted(ids)==[(2,1),(2,2),(2,3),(2,24),(2,31),(3,4),(3,10),(3,13),(3,14),(3,19)]
# The list contains only new rows, not previous base or three-fiber exclusions.
old=json.loads(gzip.decompress(base64.b64decode(b''.join(f.read_bytes()for f in sorted(args.base.glob('prices-*.b64'))),validate=True)))
assert all(f'{j}-{k}'not in old for j,k in ids) and not(set(ids)&{(1,0),(1,3),(2,0)})
print('PASS ten new of 85. columns, edge types, auxiliary variables:',tot,'minimum gap',min(margins),'remaining by population', (38,31,6))

"""Final standard-library replay for all same-anchor reciprocals of a four-product pair. Zhang, Yongxian."""
from pathlib import Path
from collections import Counter
import base64,gzip,hashlib,json,runpy,sys
root=Path(__file__).resolve().parent
ns=runpy.run_path(str(root/'b4same_complete_verify.py'),run_name='b4_profile_checker')
files=Path(sys.argv[1]);M=[(x,y,s)for x,y,ss in json.loads((root/'b4same-residual-114.json').read_text())for s in ss]
assert len(M)==114 and len(set(tuple(map(tuple,row))for row in M))==114
# Any change of LP discovery bases is allowed only if all trees cold-replay and cover this same exact remaining branch.
vol=0;rest=[];tally=Counter()
for i,K in enumerate(M):
 b=(files/f'{i:03d}.gz').read_bytes();z=json.loads(gzip.decompress(b));assert tuple(z[:3])==K
 v,re,hh=ns['full'](z);vol+=v;tally+=hh
 rest.extend([*K,ij]for ij in re)
 print(i,v,len(re),hashlib.sha256(b).hexdigest(),flush=True)
assert vol==142589 and len(rest)==1
b=base64.b64decode((root/'b4same-last-17.b64').read_bytes())
assert hashlib.sha256(b).hexdigest()=='f44dc919da156a6e0962969b8d6e6130366898d64db6ba2261a4dcd548c391a7'
a=json.loads(gzip.decompress(b));assert rest==[a[:4]] and a[3]==[21,21] and a[4:6]==[2,'B']
dv=runpy.run_path(str(root/'deep_named_station_verify.py'),run_name='b4_extra_checker')
n,ct=dv['verify_deep'](*a);assert n==9 and ct=={'split':8,'price':17}
print('PASS all 114 boards, 142589 ordered profile pairs, final 9 stars/8 binary branches/17 strict integer prices. Zero unresolved. Initial tree summary:',dict(tally))

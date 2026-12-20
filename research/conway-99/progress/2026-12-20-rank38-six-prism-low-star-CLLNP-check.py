"""Check the last marked edge, including all its low-rank positions. Python+NumPy."""
from pathlib import Path
import json,sys,ast,subprocess
from collections import Counter
p=Path(__file__).resolve().parent
d='2026-12-20-rank38-six-prism-'
refs=json.loads((p/(d+'necessary-edge-types.json')).read_text())
co=next(x for x in refs if x['k']=='CLLNP')
rows=json.loads((p/(d+'low-star-CLLNP.json')).read_text())
assert [(z['third'],z['word'])for z in rows]==list(enumerate(co['third']))
assert len(rows)==co['num']==31
rank=Counter();reasons=Counter();tail=[]
for z in rows:
 assert z['pair']=='CLLNP'
 rank.update(z['rank']);reasons.update(z['proof'])
 assert sum(z['rank'].values())==z['total']['pass']==sum(z['proof'].values())+len(z['unresolved'])
 for rr,w,m,*rest in z['unresolved']:
  assert rr==5
  tail.append((z['third'],w,m))
assert rank=={'7':149576,'6':919,'5':1} and reasons=={'missing_contact_pair':150495}
assert len(tail)==1 and tail[0][0]==25
i,w,m=tail[0]
result=ast.literal_eval(subprocess.check_output([sys.executable,str(p/(d+'low-rank-star-fallback.py')),json.dumps({'rows':w,'match':m})],text=True))
assert result=={'rank':36,'disc':3,'witt':1,'fronts':{'zero':1,'line':400},'zero':7,'isotropic_orthogonal':1,'live':0}
print('CLLNP: 31/31 ports; 150495 basic exclusions; direct 49-site zero branch and 400 residual lines, none live')

import runpy,hashlib,json
from pathlib import Path
P=Path(__file__).resolve().parent
g=runpy.run_path(str(P/'physical.py'));p=runpy.run_path(str(P/'check020.py'))['p']
assert p==g['bp'];cols=g['columns']();assert len(cols)==988 and len(set().union(*cols))==55
assert [sum(str((s,'L0')) in c for c in cols)for s in (10,11,12)]==[487,187,252]
print('PASS physical columns/rows',len(cols),55,'sha',hashlib.sha256(json.dumps(cols,sort_keys=True,separators=(',',':')).encode()).hexdigest())
